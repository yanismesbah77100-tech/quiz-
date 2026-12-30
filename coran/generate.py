#!/usr/bin/env python3
"""Vidéos verticales « verset + traduction » pour TikTok.

Le texte arabe (édition quran-uthmani), la traduction française (Hamidullah)
et la récitation (Mishary Alafasy) sont récupérés depuis api.alquran.cloud :
aucun texte n'est écrit à la main.

Modes :
  recit       : récitation, texte arabe + traduction affichés
  recit_trad  : pour chaque verset, récitation puis traduction lue en français

Usage :
  python3 coran/generate.py --queue coran/queue.json --out out
  python3 coran/generate.py --demo --out /tmp/x       (test local sans réseau)
"""
import argparse
import asyncio
import json
import math
import os
import random
import re
import subprocess
import sys
import tempfile
import urllib.request
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
FPS = 30
SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.alquran.cloud/v1/ayah/{s}:{a}/editions/quran-uthmani,fr.hamidullah"
AUDIO = "https://everyayah.com/data/{folder}/{s:03d}{a:03d}.mp3"
FR_VOICE = "fr-FR-HenriNeural"
GOLD = (232, 196, 110)
# style « satisfaisant » (30/12) : cercle d'animation en haut, texte dessous
SAT_CY, SAT_R = 650, 300
SAT_TITLE, SAT_TEXT, SAT_CAP = 262, (1000, 1450), 1480
CREAM = (250, 244, 228)
SOFT = (210, 225, 220)


# ---------------------------------------------------------------- polices
def find_font(cands):
    out = subprocess.run(["fc-list", "--format", "%{file}\n"], capture_output=True, text=True).stdout.split("\n")
    for c in cands:
        for f in out:
            if c.lower() in os.path.basename(f).lower():
                return f
    return None


AR_FONT = find_font(["AmiriQuran", "Amiri-Regular", "amiri-regular", "NotoNaskhArabic-Regular", "DejaVuSans.ttf"])
LAT_B = find_font(["DejaVuSans-Bold.ttf"])
LAT = find_font(["DejaVuSans.ttf"])
LAT_SERIF_I = find_font(["DejaVuSerif-Italic", "DejaVuSerif.ttf"]) or LAT


# polices livrées avec le dépôt (coran/fonts, licence OFL) : style « noir-halo »
FONTS_DIR = os.path.join(HERE, "fonts")


def local_font(name, fallback):
    p = os.path.join(FONTS_DIR, name)
    return p if os.path.exists(p) else fallback


AR_QURAN = local_font("AmiriQuran.ttf", AR_FONT)
FR_SERIF = local_font("Amiri-Regular.ttf", find_font(["LiberationSerif-Regular", "DejaVuSerif.ttf"]) or LAT)
FR_SERIF_I = local_font("Amiri-Italic.ttf", LAT_SERIF_I)


def F(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- données
def fetch(s, a):
    url = API.format(s=s, a=a)
    for _ in range(4):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                d = json.load(r)["data"]
            ar, fr = d
            text = ar["text"].strip()
            # l'API colle la basmala au 1er verset de chaque sourate (sauf 1 et 9)
            if a == 1 and s not in (1, 9) and text.startswith("بِسْمِ"):
                text = " ".join(text.split(" ")[4:]).strip()
            return dict(s=s, a=a, ar=text, fr=fr["text"].strip(),
                        surah_ar=ar["surah"]["name"], surah=ar["surah"]["englishName"],
                        n_ayahs=ar["surah"]["numberOfAyahs"])
        except Exception as e:
            print("erreur API, nouvel essai :", e, file=sys.stderr)
    raise RuntimeError(f"verset {s}:{a} introuvable")


def download(url, path):
    for _ in range(4):
        try:
            urllib.request.urlretrieve(url, path)
            return path
        except Exception as e:
            print("erreur téléchargement :", e, file=sys.stderr)
    raise RuntimeError("téléchargement impossible : " + url)


def trim_edges(sig, keep=0.35, thr=0.01):
    """Coupe seulement le silence en trop au début et à la fin d'un fichier de verset."""
    loud = np.where(np.abs(sig) > thr)[0]
    if len(loud) == 0:
        return sig
    a = max(0, loud[0] - int(keep * SR))
    b = min(len(sig), loud[-1] + int(keep * SR))
    return sig[a:b]


def read_audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


async def _edge(text, path):
    import edge_tts
    await edge_tts.Communicate(text, FR_VOICE, rate="-5%").save(path)


def tts(text, path):
    for _ in range(3):
        try:
            asyncio.run(_edge(text, path))
            return read_audio(path)
        except Exception as e:
            print("edge-tts erreur :", e, file=sys.stderr)
    from gtts import gTTS
    gTTS(text, lang="fr").save(path)
    return read_audio(path)


# ---------------------------------------------------------------- fond
def star_tile(size=360, alpha=22):
    """Motif géométrique (étoile à 8 branches) répété, très discret."""
    t = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(t)
    c = size / 2
    for rot in (0, 45):
        pts = []
        for k in range(4):
            ang = math.radians(rot + k * 90 - 45)
            pts.append((c + math.cos(ang) * size * 0.32, c + math.sin(ang) * size * 0.32))
        d.polygon(pts, outline=(255, 255, 255, alpha), width=3)
    d.ellipse((c - size * 0.12, c - size * 0.12, c + size * 0.12, c + size * 0.12), outline=(255, 255, 255, alpha), width=3)
    return t


class PhotoBackground:
    """Vraie photo de paysage (libre de droits) avec lent zoom et déplacement, voile sombre pour le texte."""

    def __init__(self, path, total, seed):
        im = Image.open(path).convert("RGB")
        # on travaille sur une version dont la hauteur fait au moins 2100 px
        scale = max(2100 / im.height, 1300 / im.width, 1.0)
        if scale > 1:
            im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        self.im, self.total = im, total
        rnd = random.Random(seed)
        self.dir = rnd.choice([-1, 1])
        shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        g = np.zeros((H, 1), np.float32)
        y = np.linspace(0, 1, H)[:, None]
        g = 70 + 70 * np.abs(y - 0.45) * 2  # voile léger, plus sombre en haut et en bas
        a = np.repeat(np.clip(g, 0, 200).astype(np.uint8), W, axis=1)
        shade.putalpha(Image.fromarray(a, "L"))
        self.shade = shade

    def frame(self, t):
        p = t / max(self.total, 1)
        z = 1.0 + 0.12 * p
        ch = self.im.height / z
        cw = ch * W / H
        if cw > self.im.width:
            cw = self.im.width
            ch = cw * H / W
        room = self.im.width - cw
        x0 = room * (0.5 + self.dir * (p - 0.5) * 0.8)
        y0 = (self.im.height - ch) / 2
        img = self.im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)).convert("RGBA")
        img.alpha_composite(self.shade)
        return img


class VideoBackground:
    """Vraie vidéo de paysage (libre de droits) en boucle, recadrée en vertical, couleurs ravivées."""

    def __init__(self, path, total):
        vf = ("scale='if(gt(a,9/16),-2,1080)':'if(gt(a,9/16),1920,-2)',crop=1080:1920,"
              "eq=saturation=1.25:contrast=1.06,fps=30")
        self.proc = subprocess.Popen(
            ["ffmpeg", "-v", "quiet", "-stream_loop", "-1", "-i", path, "-t", f"{total + 1:.2f}", "-an",
             "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        y = np.linspace(0, 1, H)[:, None]
        g = 60 + 80 * np.abs(y - 0.45) * 2
        a = np.repeat(np.clip(g, 0, 200).astype(np.uint8), W, axis=1)
        self.shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.shade.putalpha(Image.fromarray(a, "L"))
        self.last = None

    def frame(self, t):
        raw = self.proc.stdout.read(W * H * 3)
        if len(raw) == W * H * 3:
            self.last = Image.frombytes("RGB", (W, H), raw)
        img = (self.last or Image.new("RGB", (W, H), (10, 30, 40))).convert("RGBA")
        img.alpha_composite(self.shade)
        return img


class HaloBackground:
    """Style « noir-halo » : fond noir profond, léger halo chaud (rouge-orangé / doré très sombre)
    au centre derrière le texte, qui « respire » très lentement. Aucune image."""

    def __init__(self):
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        r2 = ((x - W / 2) / (W * 0.56)) ** 2 + ((y - H * 0.45) / (H * 0.27)) ** 2
        g = np.exp(-r2 * 1.7)
        self.base = g[..., None] * np.array([86, 31, 9], np.float32)
        self.cache = {}

    def frame(self, t):
        k = round(0.80 + 0.20 * (0.5 + 0.5 * math.sin(2 * math.pi * t / 10.0)), 2)  # respiration ~10 s
        if k not in self.cache:
            arr = np.clip(self.base * k + 0.5, 0, 255).astype(np.uint8)
            self.cache[k] = Image.fromarray(arr, "RGB").convert("RGBA")
        return self.cache[k].copy()


class FondAnime:
    """Fonds sombres animés pour le style noir-halo (14/12, demande de Yanis : changer le fond).
    nuit   : bleu nuit, halo bleuté, petites étoiles qui scintillent et dérivent lentement
    or     : noir, halo doré, fines poussières de lumière dorée qui montent doucement
    aurore : voiles de lumière (bleu, sarcelle, violet) qui ondulent lentement, comme une aurore
    Aucune image, aucune personne, aucun texte."""

    def __init__(self, kind, seed=1):
        self.kind = kind
        rng = np.random.default_rng(seed)
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        r2 = ((x - W / 2) / (W * 0.58)) ** 2 + ((y - H * 0.45) / (H * 0.28)) ** 2
        g = np.exp(-r2 * 1.6)[..., None]
        if kind == "nuit":
            grad = (1 - y / H)[..., None] * np.array([6, 10, 26], np.float32) + np.array([2, 3, 9], np.float32)
            self.base = grad + g * np.array([18, 34, 70], np.float32)
            n = 170
            self.p = dict(x=rng.uniform(0, W, n), y=rng.uniform(0, H, n), r=rng.uniform(0.8, 2.4, n),
                          ph=rng.uniform(0, 6.28, n), sp=rng.uniform(0.4, 1.4, n), vx=rng.uniform(2, 6, n))
        elif kind == "or":
            self.base = g * np.array([70, 44, 12], np.float32) + 1
            n = 70
            self.p = dict(x=rng.uniform(0, W, n), y=rng.uniform(0, H, n), r=rng.uniform(1.5, 4.5, n),
                          ph=rng.uniform(0, 6.28, n), sp=rng.uniform(0.3, 0.9, n), vy=rng.uniform(12, 35, n))
        else:  # aurore : calculée en petit puis agrandie (rapide)
            self.sw, self.sh = 108, 192
            yy, xx = np.mgrid[0:self.sh, 0:self.sw].astype(np.float32)
            self.xx, self.yy = xx / self.sw, yy / self.sh
            self.base = None

    @staticmethod
    def zone(x, y):
        """Particules presque éteintes derrière le texte (lisibilité), transition douce."""
        dx = max(0.0, abs(x - W / 2) - 330) / 120
        dy = max(0.0, abs(y - 880) - 470) / 120
        return 0.12 + 0.88 * min(1.0, math.hypot(dx, dy))

    def frame(self, t):
        if self.kind == "aurore":
            xx, yy = self.xx, self.yy
            img = np.zeros((self.sh, self.sw, 3), np.float32) + np.array([2, 3, 8], np.float32)
            for cx, cy, col, sx, sy, per in ((0.3, 0.35, (10, 70, 80), 0.35, 0.22, 23.0),
                                             (0.7, 0.5, (55, 20, 85), 0.32, 0.25, 29.0),
                                             (0.45, 0.62, (12, 38, 95), 0.4, 0.2, 31.0)):
                ox = cx + 0.12 * math.sin(2 * math.pi * t / per)
                oy = cy + 0.06 * math.cos(2 * math.pi * t / (per * 1.3))
                band = np.exp(-(((xx - ox) / sx) ** 2 + ((yy - oy - 0.05 * np.sin(xx * 6 + t / 4)) / sy) ** 2))
                img += band[..., None] * np.array(col, np.float32)
            small = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
            return small.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6)).convert("RGBA")
        if not hasattr(self, "_base_img"):
            self._base_img = Image.fromarray(np.clip(self.base + 0.5, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
        img = self._base_img.copy()
        d = ImageDraw.Draw(img)
        p = self.p
        if self.kind == "nuit":
            xs = (p["x"] + p["vx"] * t) % W
            al = 0.35 + 0.65 * (0.5 + 0.5 * np.sin(p["ph"] + t * p["sp"]))
            for x_, y_, r_, a_ in zip(xs, p["y"], p["r"], al):
                a_ *= self.zone(x_, y_)
                c = int(20 + 230 * a_)
                d.ellipse((x_ - r_, y_ - r_, x_ + r_, y_ + r_), fill=(c, c, min(255, c + 20), 255))
        else:
            ys = (p["y"] - p["vy"] * t) % H
            xs = p["x"] + 14 * np.sin(p["ph"] + t * p["sp"])
            al = 0.4 + 0.6 * (0.5 + 0.5 * np.sin(p["ph"] * 2 + t * p["sp"] * 1.7))
            for x_, y_, r_, a_ in zip(xs, ys, p["r"], al):
                a_ *= self.zone(x_, y_)
                d.ellipse((x_ - r_, y_ - r_, x_ + r_, y_ + r_), fill=(int(10 + 220 * a_), int(6 + 160 * a_), int(2 + 58 * a_), 255))
        return img


class SolidBackground:
    """Fond noir uni."""

    def __init__(self):
        self.img = Image.new("RGBA", (W, H), (0, 0, 0, 255))

    def frame(self, t):
        return self.img.copy()


class Background:
    def __init__(self, seed):
        rnd = random.Random(seed)
        hh = H * 2
        t = (np.arange(hh) / hh)[:, None]
        cols = [np.array(c, np.float32) for c in [(6, 22, 34), (8, 52, 58), (14, 70, 56), (10, 30, 44)]]
        ph = (np.sin(t * 2 * np.pi * 2) + 1) / 2
        ph2 = (np.sin(t * 2 * np.pi * 2 + 2.1) + 1) / 2
        col = cols[0] * (1 - ph) + cols[1] * ph
        col = col * (1 - 0.5 * ph2) + cols[2] * 0.5 * ph2
        arr = np.repeat(col[:, None, :], W // 4, axis=1).astype(np.uint8)
        self.grad = Image.fromarray(arr, "RGB").resize((W, hh), Image.BILINEAR)
        tile = star_tile()
        self.pattern = Image.new("RGBA", (W + 360, H + 360), (0, 0, 0, 0))
        for y in range(0, H + 360, 360):
            for x in range(0, W + 360, 360):
                self.pattern.alpha_composite(tile, (x, y))
        # vignette
        vg = Image.new("L", (W, H), 0)
        ImageDraw.Draw(vg).ellipse((-300, -200, W + 300, H + 200), fill=255)
        vg = vg.filter(ImageFilter.GaussianBlur(220))
        self.vignette = Image.composite(Image.new("RGBA", (W, H), (0, 0, 0, 0)), Image.new("RGBA", (W, H), (0, 0, 0, 150)), vg)
        self.stars = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 4), rnd.uniform(0, 6.28), rnd.uniform(0.4, 1.2))
                      for _ in range(90)]
        glow = Image.new("RGBA", (600, 600), (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse((150, 150, 450, 450), fill=(232, 196, 110, 40))
        self.glow = glow.filter(ImageFilter.GaussianBlur(90))

    def frame(self, t):
        off = int((t * 25) % H)
        img = self.grad.crop((0, off, W, off + H)).convert("RGBA")
        p = int(t * 12) % 360
        img.alpha_composite(self.pattern.crop((p, p, p + W, p + H)))
        gx = int(W / 2 - 300 + math.sin(t * 0.3) * 200)
        img.alpha_composite(self.glow, (gx, 500))
        d = ImageDraw.Draw(img)
        for x, y, r, ph, sp in self.stars:
            a = int(110 + 110 * math.sin(t * sp + ph))
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 230, max(0, a)))
        img.alpha_composite(self.vignette)
        return img


# ---------------------------------------------------------------- mise en page
def wrap(d, text, fnt, maxw, rtl=False):
    kw = dict(direction="rtl", language="ar") if rtl else {}
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=fnt, **kw) <= maxw:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, lines, fnt, y, lh, fill, rtl=False, stroke=0):
    kw = dict(direction="rtl", language="ar") if rtl else {}
    for line in lines:
        # on cale le haut réel des glyphes (les polices arabes ont de grandes marges)
        l, t, r, b = d.textbbox((0, 0), line, font=fnt, **kw)
        d.text(((W - (r - l)) / 2 - l, y - t + (lh - (b - t)) / 2), line, font=fnt, fill=fill,
               stroke_width=stroke, stroke_fill=(0, 0, 0, 120), **kw)
        y += lh
    return y


# 14/12 (Yanis) : mots forts de la traduction en couleur (le texte n'est pas modifié, seule la couleur change)
MOTS_ROUGES = {"enfer", "feu", "châtiment", "châtiments", "géhenne", "fournaise", "brasier", "supplice", "tourment",
               "mort", "morts", "jugement", "résurrection", "rétribution", "douloureux", "perdants", "menace", "Heure", "Trompe"}
MOTS_OR = {"paradis", "jardin", "jardins", "pardon", "pardonneur", "pardonne", "pardonnera", "miséricorde",
           "miséricordieux", "récompense", "patience", "patients", "repentir", "repentez", "lumière", "paix",
           "délices", "bienfaisants", "agréé", "agréés", "satisfait", "satisfaits"}
ROUGE = (235, 92, 80)
OR_ = (242, 198, 112)


def mot_couleur(w, fill):
    m = w.strip("«»“”\"'’.,;:!?()[]-–… ")
    for pre in ("l'", "d'", "qu'", "s'", "n'", "j'", "c'", "l’", "d’", "qu’", "s’", "n’"):
        if m.lower().startswith(pre):
            m = m[len(pre):]
            break
    # « Heure » et « Trompe » seulement avec majuscule (sens du Jour dernier) ; les autres sans tenir compte de la casse
    if m in MOTS_ROUGES or (m.lower() in MOTS_ROUGES and m.lower() not in ("heure", "trompe")):
        return ROUGE
    if m.lower() in MOTS_OR:
        return OR_
    return fill


def text_block_couleur(d, lines, fnt, y, lh, fill):
    """Comme text_block (texte latin), mais chaque mot fort prend sa couleur."""
    sp = d.textlength(" ", font=fnt)
    for line in lines:
        l, t, r, b = d.textbbox((0, 0), line, font=fnt)
        x = (W - (r - l)) / 2 - l
        yy = y - t + (lh - (b - t)) / 2
        for w in line.split(" "):
            d.text((x, yy), w, font=fnt, fill=mot_couleur(w, fill))
            x += d.textlength(w, font=fnt) + sp
        y += lh
    return y


def layout_noir(pages, idx, titre=None):
    """Style « noir-halo » : un verset (ou morceau de verset) à la fois, arabe blanc en grand
    avec son numéro ﴿…﴾, traduction Hamidullah dessous ; petite mention en bas à gauche."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    a = pages[idx]
    ar = a["ar"] if (a.get("basmala") or a.get("nonum")) else f"{a['ar']} ﴿{to_ar_digits(a['a'])}﴾"
    fr = a["fr"]
    # 06/12 (Yanis : « texte trop gros ») : tailles réduites et marges larges pour rester
    # dans la zone visible de TikTok (boutons à droite, légende en bas)
    top, bottom = 430, 1330
    satis = cfg_global.get("_satis")
    if satis:  # 30/12 (Yanis) : animation satisfaisante en haut, verset dessous
        top, bottom = SAT_TEXT
    # 25/12 : public à 85 % en France → traduction française plus grande, arabe un peu réduit
    for size in (60, 56, 52, 48, 44, 40, 36):
        af = F(AR_QURAN, size)
        al = wrap(d, ar, af, W - 440, rtl=True)
        alh = int(size * 1.85)
        if len(al) * alh <= (bottom - top) * 0.52:
            break
    gap = 50
    for fsize in (48, 46, 44, 42, 40, 38, 36, 34, 32, 30, 28, 26):
        ff = F(FR_SERIF, fsize)
        fl = wrap(d, fr, ff, W - 380)
        flh = int(fsize * 1.38)
        if len(al) * alh + gap + len(fl) * flh <= bottom - top:
            break
    total = len(al) * alh + gap + len(fl) * flh
    y = top + (bottom - top - total) / 2
    y = text_block(d, al, af, y, alh, (255, 255, 255), rtl=True)
    if cfg_global.get("mots_couleur"):
        text_block_couleur(d, fl, ff, y + gap, flh, (236, 232, 226))
    else:
        text_block(d, fl, ff, y + gap, flh, (236, 232, 226))
    if titre:  # 14/12 : thème affiché en haut pendant toute la vidéo
        for ts in (66, 60, 54, 48):
            tf = F(FR_SERIF, ts)
            if d.textlength(titre, font=tf) <= W - 300:
                break
        l, t, r, b = d.textbbox((0, 0), titre, font=tf)
        d.text(((W - (r - l)) / 2 - l, (SAT_TITLE if satis else 290) - t), titre, font=tf, fill=(240, 202, 140, 245))
    cap = cfg_global.get("_caption")
    if cap:
        cf = F(FR_SERIF_I, 28)
        l, t, r, b = d.textbbox((0, 0), cap, font=cf)
        d.text((130 - l, (SAT_CAP if satis else 1400) - t), cap, font=cf, fill=(215, 205, 192, 190))
    return layer


def layout(ayahs, cfg, highlight_fr=False, idx=None, theme=None):
    """Calque transparent : en-tête, texte arabe, traduction, pied de page.
    theme : titre court du passage, affiché en grand à la place de la référence (accroche des 1res secondes)."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    shown0 = ayahs[idx] if idx is not None else ayahs[0]
    first = shown0
    ref = "Basmala" if shown0.get("basmala") else f"{shown0['s']}:{shown0['a']}"
    # en-tête
    minimal = cfg.get("minimal", False)  # fond noir : uniquement le verset et sa traduction (demande de Yanis, 01/12)
    if not minimal:
        hf = F(AR_FONT, 70)
        text_block(d, [first["surah_ar"]], hf, 130, 110, GOLD, rtl=True)
        sub = F(LAT_B, 38)
        if theme:
            tf = F(LAT_B, 64)
            tl = wrap(d, theme, tf, W - 140)[:2]
            if len(tl) > 1:
                tf = F(LAT_B, 50)
                tl = wrap(d, theme, tf, W - 140)[:2]
            lh = 70 if len(tl) == 1 else 56
            ty = 288 - len(tl) * lh / 2 - 8
            pw = max(d.textlength(x, font=tf) for x in tl) + 70
            d.rounded_rectangle((W / 2 - pw / 2, ty - 8, W / 2 + pw / 2, ty + len(tl) * lh + 6), 26, fill=(0, 0, 0, 110))
            text_block(d, tl, tf, ty, lh, GOLD, stroke=2)
        else:
            text_block(d, [f"Sourate {first['surah']}  •  {ref}"], sub, 255, 50, SOFT)
        d.line((W / 2 - 160, 330, W / 2 + 160, 330), fill=GOLD + (180,), width=3)

    shown = ayahs if idx is None else [ayahs[idx]]
    ar = " ".join(a["ar"] if (a.get("basmala") or a.get("nonum")) else f"{a['ar']} ﴿{to_ar_digits(a['a'])}﴾" for a in shown)
    fr = " ".join(a["fr"] for a in shown)
    # taille adaptée : arabe en haut (jusqu'à ~55 % de la place), traduction dessous
    # style minimal : texte plus petit et un peu plus bas (demande de Yanis, 02/12)
    # (taille max réduite ; les petites tailles restent pour les longs versets)
    top, bottom = (380, H - 240) if minimal else (380, H - 260)
    amax, fmax = (88, 42) if minimal else (999, 999)
    for size in [x for x in (118, 108, 98, 90, 88, 82, 74, 66, 58, 52, 46, 42) if x <= amax]:
        af = F(AR_FONT, size)
        al = wrap(d, ar, af, W - 140, rtl=True)
        alh = int(size * 1.9)
        if len(al) * alh <= (bottom - top) * 0.58:
            break
    show_fr = cfg.get("translation", True)
    if not show_fr:
        # sans traduction : l'arabe prend toute la place
        for size in (124, 112, 102, 94, 86, 78, 70, 62, 56, 50, 44):
            af = F(AR_FONT, size)
            al = wrap(d, ar, af, W - 140, rtl=True)
            alh = int(size * 1.9)
            if len(al) * alh <= (bottom - top) * 0.92:
                break
        y = top + (bottom - top - len(al) * alh) / 2
        text_block(d, al, af, y, alh, CREAM, rtl=True)
        credit = "Récitation : " + cfg_global.get("_reciter", "")
    else:
        for fsize in [x for x in (56, 52, 48, 44, 42, 40, 36, 32, 29, 26) if x <= fmax]:
            ff = F(LAT_SERIF_I, fsize)
            fl = wrap(d, fr, ff, W - 160)
            flh = int(fsize * 1.4)
            if len(al) * alh + 110 + len(fl) * flh <= bottom - top:
                break
        total = len(al) * alh + 110 + len(fl) * flh
        y = top + (bottom - top - total) / 2
        y = text_block(d, al, af, y, alh, CREAM, rtl=True)
        if not minimal:
            d.line((W / 2 - 60, y + 50, W / 2 + 60, y + 50), fill=GOLD + (150,), width=2)
        text_block(d, fl, ff, y + 110, flh, (255, 255, 255) if highlight_fr else SOFT)
        credit = "Traduction : Muhammad Hamidullah  •  Récitation : " + cfg_global.get("_reciter", "")

    if minimal:
        return layer
    small = F(LAT, 28)
    if d.textlength(credit, font=small) > W - 80:  # nom de récitateur long : on passe sur 2 lignes
        parts = credit.split("  •  ")
        text_block(d, parts, small, H - 250, 34, (200, 210, 205))
    else:
        text_block(d, [credit], small, H - 230, 34, (200, 210, 205))
    if cfg.get("handle"):
        text_block(d, [cfg["handle"]], F(LAT_B, 42), H - 170, 50, GOLD)
    return layer


def to_ar_digits(n):
    return str(n).translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩"))


def end_layer(cfg):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # écran de fin sobre, sans appel à liker / s'abonner / partager (règles TikTok : pas d'« engagement bait »)
    text_block(d, ["سُبْحَانَ اللَّهِ وَبِحَمْدِهِ"], F(AR_FONT, 84), 760, 140, GOLD, rtl=True)
    text_block(d, ["Récitation : " + cfg_global.get("_reciter", "")], F(LAT, 40), 960, 56, SOFT)
    text_block(d, ["Traduction : Muhammad Hamidullah"], F(LAT, 34), 1020, 50, SOFT)
    if cfg.get("handle"):
        text_block(d, [cfg["handle"]], F(LAT_B, 52), 1250, 60, GOLD)
    return layer


# ---------------------------------------------------------------- montage
HOOKS = [
    ("Prends une minute", "et écoute ce rappel"),
    ("Écoute jusqu'à la fin", "ce rappel est pour toi"),
    ("Que ces versets", "apaisent ton cœur"),
    ("Arrête-toi un instant", "et écoute la Parole d'Allah"),
    ("Ce rappel est peut-être", "un signe pour toi"),
]
MIN_DUR = 62.0
# INTRO = 0 : la récitation commence dès la 1re image (demande de Yanis, 17/10)
# END = 0.8 : plus d'écran de fin de 3 s ni de fondu au noir (26/11) : la vidéo se termine sur le dernier
# verset et repart proprement en boucle sur TikTok (moins de départs pendant l'écran de fin)
THEME_SECS = 3.5  # durée d'affichage du titre du thème au début
INTRO, END, GAP_REC, GAP_FR = 0.0, 0.8, 0.0, 0.8
FADE = 0.02  # micro-fondu (20 ms) au début/fin de chaque verset : pas de clic, pas de coupure sèche
MAX_EDGE_SILENCE = 0.35  # on garde la respiration naturelle du récitateur, sans blanc ajouté


def close_gaps(sig, max_gap=0.7, keep=0.5, thr=0.008):
    """Raccourcit les longs blancs À L'INTÉRIEUR d'un fichier de verset (pause du récitateur
    de plusieurs secondes) : au-delà de max_gap s, on ne garde que keep s de silence.
    La voix n'est jamais coupée, seul le silence est raccourci (avec micro-fondus)."""
    win = int(0.02 * SR)
    n = len(sig) // win
    if n < 3:
        return sig
    rms = np.sqrt(np.mean(sig[: n * win].reshape(n, win) ** 2, axis=1))
    quiet = rms < thr
    out, pos, i = [], 0, 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            if (j - i) * win > max_gap * SR and i > 0 and j < n:  # blanc interne trop long
                a = i * win + int(keep / 2 * SR)
                b = j * win - int(keep / 2 * SR)
                out.append(soften(sig[pos:a]))
                pos = b
            i = j
        else:
            i += 1
    out.append(sig[pos:])
    return np.concatenate(out) if len(out) > 1 else sig


def soften(sig):
    n = min(int(FADE * SR), len(sig) // 2)
    if n > 0:
        sig = sig.copy()
        sig[:n] *= np.linspace(0, 1, n)
        sig[-n:] *= np.linspace(1, 0, n)
    return sig


def place(buf, sig, at):
    i = int(at * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i]


def hook_layer(lines, cfg):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    text_block(d, ["بِسْمِ اللَّهِ"], F(AR_FONT, 90), 520, 150, GOLD, rtl=True)
    text_block(d, [lines[0]], F(LAT_B, 76), 780, 100, CREAM, stroke=3)
    text_block(d, [lines[1]], F(LAT_SERIF_I, 58), 890, 80, SOFT)
    return layer


def cta_banner():
    b = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    d.rounded_rectangle((130, 1560, W - 130, 1660), 50, fill=(232, 196, 110, 235))
    text_block(d, ["Abonne-toi pour ne rien rater"], F(LAT_B, 42), 1585, 50, (12, 40, 40))
    return b


cfg_global = {}


def gather(v, tmp, folder):
    """Récupère le passage demandé. Si la vidéo fait moins de MIN_DUR secondes :
    - on continue le passage dans la même sourate (suite cohérente) ;
    - si la sourate est finie, on ajoute la sourate suivante EN ENTIER.
    On ne coupe jamais une sourate commencée par une extension. Avant chaque
    sourate commencée au verset 1 (sauf 1 et 9), on met la basmala récitée."""
    mode = v["mode"] if cfg_global.get("spoken_translation", True) else "recit"
    items = []
    basm_cache = {}

    def add_basmala(s):
        if "t" not in basm_cache:
            b = fetch(1, 1)
            b["rec"] = trim_edges(read_audio(download(AUDIO.format(folder=folder, s=1, a=1),
                                                      os.path.join(tmp, "basmala.mp3"))), MAX_EDGE_SILENCE / 2)
            basm_cache["t"] = b
        ref = fetch(s, 1)
        b = dict(basm_cache["t"], s=s, a=0, basmala=True, surah_ar=ref["surah_ar"], surah=ref["surah"],
                 n_ayahs=ref["n_ayahs"])
        items.append(b)

    def add(s, a):
        if a == 1 and s not in (1, 9):
            add_basmala(s)
        ay = fetch(s, a)
        ay["rec"] = close_gaps(trim_edges(read_audio(download(AUDIO.format(folder=folder, s=s, a=a),
                                                    os.path.join(tmp, f"r{s}_{a}.mp3"))), MAX_EDGE_SILENCE / 2))
        if mode == "recit_trad":
            ay["frv"] = tts(ay["fr"], os.path.join(tmp, f"f{s}_{a}.mp3"))
        items.append(ay)

    def duration():
        t = INTRO + END
        for ay in items:
            t += len(ay["rec"]) / SR + GAP_REC
            if "frv" in ay:
                t += len(ay["frv"]) / SR + GAP_FR
        return t

    for n in range(v["from"], v["to"] + 1):
        add(v["surah"], n)
    min_dur = float(v.get("min_dur", MIN_DUR))  # vidéos courtes (25/12) : "min_dur": 0, pas d'extension
    while duration() < min_dur:
        last = items[-1]
        if last["a"] < last["n_ayahs"]:
            add(last["s"], last["a"] + 1)
        elif last["s"] < 114:
            nxt = last["s"] + 1
            first = fetch(nxt, 1)
            if first["n_ayahs"] > 45:  # on n'ajoute pas une longue sourate entière
                break
            for n in range(1, first["n_ayahs"] + 1):
                add(nxt, n)
        else:
            break
    return items, duration()


# ---------------------------------------------------------------- versets longs en plusieurs écrans
SPLIT_FR, SPLIT_AR = 150, 20  # au-delà (caractères FR / mots arabes), le verset est affiché en plusieurs écrans
WAQF = "ۖۗۚۛۙۘ"


def split_verse(ay, split_fr=None, split_ar=None, waqf_only=False):
    """Découpe un long verset en morceaux plus courts (texte complet, rien n'est retiré ni réécrit).
    Arabe coupé de préférence aux signes de pause (waqf), traduction coupée à la ponctuation
    la plus proche de la même proportion. Renvoie [(ar, fr, part_du_temps), ...]."""
    ar_w, fr = ay["ar"].split(" "), ay["fr"]
    k = max(math.ceil(len(fr) / (split_fr or SPLIT_FR)), math.ceil(len(ar_w) / (split_ar or SPLIT_AR)))
    if ay.get("basmala") or k <= 1:
        return [(ay["ar"], fr, 1.0)]
    total = sum(len(w) + 1 for w in ar_w)
    cum, pos = [], 0
    for w in ar_w:
        pos += len(w) + 1
        cum.append(pos / total)
    cuts, last = [], 0
    for j in range(1, k):
        target = j / k
        cands = [i for i in range(last + (1 if split_ar else 2), len(ar_w) - 2)]
        if waqf_only:  # on ne coupe qu'aux pauses marquées dans le texte (le sens reste aligné avec la traduction)
            cands = [i for i in cands if any(c in ar_w[i] for c in WAQF) or (i + 1 < len(ar_w) and ar_w[i + 1] in WAQF)]
            cands = [i for i in cands if i + 1 not in cuts and (i + 2) not in cuts]
        if not cands:
            break
        def score(i):
            pause = any(c in ar_w[i] for c in WAQF) or (i + 1 < len(ar_w) and ar_w[i + 1] in WAQF)
            return abs(cum[i] - target) - (0.08 if pause else 0)
        i = min(cands, key=score)
        if i + 1 < len(ar_w) and ar_w[i + 1] in WAQF:
            i += 1
        cuts.append(i + 1)
        last = i + 1
    ar_parts = [" ".join(ar_w[a:b]) for a, b in zip([0] + cuts, cuts + [len(ar_w)])]
    fracs = [sum(len(w) + 1 for w in p.split(" ")) / total for p in ar_parts]
    # traduction : coupure à la ponctuation proche de la même proportion
    fr_cuts, acc, lastc = [], 0.0, 0
    for f in fracs[:-1]:
        acc += f
        target = acc * len(fr)
        mg = 15 if not split_fr else 8
        cands = [m for m in range(lastc + mg, len(fr) - mg) if fr[m] == " " and fr[m - 1] in ".;:!?»,)"]
        strong = [m for m in cands if fr[m - 1] in ".;:!?»" and abs(m - target) < len(fr) * 0.18]
        pool = strong or cands or [m for m in range(lastc + mg, len(fr) - mg) if fr[m] == " "]
        if not pool:
            break
        m = min(pool, key=lambda m: abs(m - target))
        fr_cuts.append(m)
        lastc = m
    if len(fr_cuts) != len(ar_parts) - 1:
        return [(ay["ar"], fr, 1.0)]
    fr_parts = [fr[a:b].strip() for a, b in zip([0] + fr_cuts, fr_cuts + [len(fr)])]
    return [(a, f, fr_) for a, f, fr_ in zip(ar_parts, fr_parts, fracs)]


def build(items, mode, out_path, cfg, hook, bg_path=None, theme=None):
    neon_style = cfg.get("style") in ("etoiles-neon", "scene-vivante")
    with tempfile.TemporaryDirectory() as tmp:
        # le tout premier verset démarre sans blanc
        first = items[0]["rec"]
        loud = np.where(np.abs(first) > 0.01)[0]
        if len(loud):
            items[0] = dict(items[0], rec=first[max(0, loud[0] - int(0.03 * SR)):])
        segs, sounds = ([("hook", 0.0, INTRO, None, False)] if INTRO > 0 else []), []
        t = INTRO
        pages = []  # écrans affichés (un long verset peut en donner plusieurs)
        for i, ay in enumerate(items):
            r = len(ay["rec"]) / SR + GAP_REC
            sounds.append((soften(ay["rec"]), t))
            if "frv" in ay:
                parts = [(ay["ar"], ay["fr"], 1.0)]
            elif neon_style:
                import neon
                parts = split_verse(ay, neon.SPLIT_FR, neon.SPLIT_AR, waqf_only=True)
                if len(parts) == 1:
                    parts = split_verse(ay)  # pas de pause marquée : découpage habituel (versets longs seulement)
            else:
                parts = split_verse(ay)
            tp = t
            for j, (pa, pf, fr_) in enumerate(parts):
                pages.append(dict(ay, ar=pa, fr=pf, nonum=j < len(parts) - 1))
                segs.append(("page", tp, r * fr_, len(pages) - 1, False))
                tp += r * fr_
            t += r
            if "frv" in ay:
                f = len(ay["frv"]) / SR + GAP_FR
                segs.append(("page", t, f, len(pages) - 1, True))
                sounds.append((ay["frv"] * 0.9, t + 0.2))
                t += f
        if cfg.get("end_screen", False):
            segs.append(("end", t, END, None, False))
        total = t + END
        cta_from, cta_to = total * 0.45, total * 0.45 + 4.0

        audio = np.zeros(int(SR * total) + SR)
        for sig, at in sounds:
            place(audio, sig, at)
        audio = audio[: int(SR * total)]
        peak = float(np.max(np.abs(audio))) or 1.0
        audio = audio / max(1.0, peak / 0.95)
        wav = os.path.join(tmp, "a.wav")
        with wave.open(wav, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((audio * 32767).astype(np.int16).tobytes())

        if neon_style:
            render_neon(pages, segs, total, wav, out_path, items[0]["s"], scene_mode=cfg.get("style") == "scene-vivante")
            return total
        noir = cfg.get("style") == "noir-halo"
        fade = 0.45 if noir else 0.25  # apparition en fondu doux
        if noir and cfg.get("satisfaisant"):
            sys.path.insert(0, HERE)
            import satisfy
            bg = satisfy.Satisfaisant(W, H, W // 2, SAT_CY, SAT_R, cfg.get("scene", "ecraser"),
                                      "nuit" if cfg.get("fond") == "nuit" else "or",
                                      seed=items[0]["s"] * 1000 + items[0]["a"], fps=FPS)
        elif noir and cfg.get("fond", "halo") != "halo":
            bg = FondAnime(cfg["fond"], seed=items[0]["s"] * 1000 + items[0]["a"])
        elif noir:
            bg = HaloBackground()
        elif cfg.get("minimal", False):
            bg = SolidBackground()
        elif bg_path and bg_path.endswith((".webm", ".mp4", ".mov")):
            bg = VideoBackground(bg_path, total)
        elif bg_path:
            bg = PhotoBackground(bg_path, total, items[0]["s"])
        else:
            bg = Background(seed=items[0]["s"] * 1000 + items[0]["a"])
        cache = {}
        banner = cta_banner()
        empty = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        black = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        proc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
             "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-maxrate", "1500k", "-bufsize", "3000k", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
        si = 0
        for f in range(int(total * FPS)):
            tt = f / FPS
            while si + 1 < len(segs) and tt >= segs[si + 1][1]:
                si += 1
            kind, st, dur, idx, fr_on = segs[si]
            th = theme if (theme and kind == "page" and tt < THEME_SECS and not cfg.get("minimal", False)) else None
            key = (kind, idx, fr_on, th)
            if key not in cache:
                if kind == "hook":
                    cache[key] = hook_layer(hook, cfg)
                elif kind == "end":
                    cache[key] = end_layer(cfg)
                elif noir:
                    cache[key] = layout_noir(pages, idx, theme if cfg.get("titre_haut") else None)
                else:
                    cache[key] = layout(pages, cfg, fr_on, idx, th)
            frame = bg.frame(tt)
            lt = tt - st
            lay = cache[key]
            # pas de fondu quand on passe de la récitation à la traduction du même verset
            same = kind == "page" and fr_on and lt < 0.5
            if lt < fade and not same and tt >= fade:  # 1re image : texte visible tout de suite
                lay = Image.blend(empty, lay, lt / fade)
            frame.alpha_composite(lay)
            if cfg.get("cta_banner", False) and cta_from <= tt <= cta_to and kind == "page":  # désactivé : pas d'appel à s'abonner
                k = min(1.0, (tt - cta_from) / 0.4, (cta_to - tt) / 0.4)
                frame.alpha_composite(Image.blend(empty, banner, max(0.0, k)))
            if not cfg.get("minimal", False):  # barre de progression
                d = ImageDraw.Draw(frame)
                d.rectangle((0, 0, W, 10), fill=(255, 255, 255, 40))
                d.rectangle((0, 0, int(W * tt / total), 10), fill=GOLD + (230,))
            if INTRO > 0 and tt < 0.5:
                frame = Image.blend(black, frame, tt / 0.5)
            if cfg.get("end_screen", False) and tt > total - 0.6:
                frame = Image.blend(black, frame, max(0.0, (total - tt) / 0.6))
            proc.stdin.write(frame.convert("RGB").tobytes())
        proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError("ffmpeg a échoué")
    return total


def render_neon(pages, segs, total, wav, out_path, seed, scene_mode=False):
    """Style « etoiles-neon » : voir coran/neon.py."""
    sys.path.insert(0, HERE)
    import neon
    for pg in pages:
        w = []
        for x in pg["ar"].split():  # signe de pause seul : collé au mot précédent
            if w and all(c in "ۖۗۚۛۙۘۜ\u06dd" for c in x):
                w[-1] += " " + x
            else:
                w.append(x)
        if not (pg.get("basmala") or pg.get("nonum")):
            w.append(f"﴿{to_ar_digits(pg['a'])}﴾")
        pg["words"] = w
    motifs = neon.choose_motifs(pages)
    # début de chaque « série » de la même illustration (on ne la redessine pas si elle continue)
    seg_of = {s[3]: s for s in segs if s[0] == "page"}
    mstart, prev = {}, None
    for i in range(len(pages)):
        if motifs[i] != prev:
            run = seg_of[i][1] if i in seg_of else 0.0
        mstart[i] = run
        prev = motifs[i]
    if scene_mode:  # style « scene-vivante » : un seul paysage qui réagit au texte (coran/scene.py)
        import scene
        starts = [seg_of[i][1] if i in seg_of else 0.0 for i in range(len(pages))]
        bg = scene.Scene(scene.find_events(pages, starts), seed)
        print("événements :", {k: round(v, 1) for k, v in sorted(bg.ev.items(), key=lambda x: x[1])})
    else:
        bg = neon.StarBackground(seed)
    cap = cfg_global.get("_caption")
    tcache, mcache = {}, {}
    empty = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    proc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-maxrate", "1500k", "-bufsize", "3000k",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_path],
        stdin=subprocess.PIPE)
    page_segs = [s for s in segs if s[0] == "page"]
    si = 0
    for f in range(int(total * FPS)):
        tt = f / FPS
        while si + 1 < len(page_segs) and tt >= page_segs[si + 1][1]:
            si += 1
        _, st, dur, idx, _ = page_segs[si]
        pg = pages[idx]
        accent = neon.ACCENTS[idx % len(neon.ACCENTS)]
        if scene_mode:
            accent = scene.ACCENT.get(bg.mood(st + 0.5), (255, 214, 120))
        # mots arabes colorés au fil de la récitation (proportionnel à la longueur des mots)
        ws = pg["words"]
        lens = np.cumsum([len(w) + 1 for w in ws]) / sum(len(w) + 1 for w in ws)
        prog = (tt - st) / max(0.1, dur * 0.92)
        n_lit = int(np.searchsorted(lens, prog, side="right")) + (1 if prog > 0.02 else 0)
        n_lit = min(len(ws), n_lit)
        key = (idx, n_lit)
        if key not in tcache:
            tcache.clear() if len(tcache) > 40 else None
            tcache[key] = neon.text_layer(F, AR_QURAN, FR_SERIF, FR_SERIF_I, pg, n_lit, accent, cap)
        frame = bg.frame(tt)
        p = (tt - mstart[idx]) / 1.4
        mq = round(tt * 15) / 15 if p >= 1 else tt  # animation lente : 15 im/s suffisent
        mkey = (motifs[idx], round(min(p, 1.0), 2), mq, accent)
        if scene_mode:
            pass
        elif mkey not in mcache:
            if len(mcache) > 8:
                mcache.clear()
            mcache[mkey] = neon.motif_layer(motifs[idx], min(1.0, max(0.0, p)), mq, accent, F, AR_QURAN)
        if not scene_mode:
            frame.alpha_composite(mcache[mkey], (0, neon.MOTIF_Y0))
        lay = tcache[key]
        lt = tt - st
        if lt < 0.3 and tt >= 0.3:
            lay = Image.blend(empty, lay, lt / 0.3)
        frame.alpha_composite(lay)
        proc.stdin.write(frame.convert("RGB").tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg a échoué")


def fond_selon_theme(texte, num):
    """Jugement, mort, enfer -> nuit / aurore (en alternance) ; paradis, miséricorde, pardon,
    patience, réconfort -> lumière dorée ; le reste (prophètes, signes...) -> les 3 en alternance."""
    t = texte.lower()
    # 27/12 : « heure » en mot entier (sinon « heureuse » donnait le fond nuit)
    if any(m in t for m in ("jugement", "mort", "enfer", "résurrection", "châtiment", "fin du monde", "menace")) or re.search(r"\bheure\b", t):
        return "nuit"  # 25/12 : plus de fond « aurore » bleu-violet
    if any(m in t for m in ("paradis", "jardin", "miséricord", "pardon", "patience", "réconfort", "repentir",
                            "apaisée", "espoir", "invocation", "lumière", "parents")):
        return "or"
    return "or"  # 25/12 : fond doré chaud par défaut


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--queue")
    ap.add_argument("--out", default="out")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--bg", help="photo de fond (test)")
    ap.add_argument("--fonds", default="fonds", help="dossier des photos de fond")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    cfg_path = os.path.join(HERE, "config.json")
    cfg = json.load(open(cfg_path, encoding="utf-8")) if os.path.exists(cfg_path) else {}
    cfg_global.update(cfg)
    print("police arabe :", AR_FONT)
    if a.demo:
        items = [dict(s=1, a=i, ar="بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ", fr="(texte de démonstration)",
                      surah_ar="سُورَةُ ٱلْفَاتِحَةِ", surah="Al-Faatiha", rec=np.zeros(SR * 4),
                      frv=np.zeros(SR * 3)) for i in (1, 2)]
        build(items, "recit_trad", os.path.join(a.out, "demo.mp4"), cfg, HOOKS[0], a.bg)
        return
    jobs = json.load(open(a.queue, encoding="utf-8"))["videos"]
    for v in jobs:
        if a.only is not None and v["name"] not in a.only:
            continue
        out = os.path.join(a.out, f"{v['name']}.mp4")
        with tempfile.TemporaryDirectory() as tmp:
            recs = cfg.get("reciters") or [{"name": "Mishary Alafasy", "folder": "Alafasy_128kbps"}]
            rec = next((r for r in recs if r["folder"] == v.get("reciter")), None) or recs[int(v["name"].lstrip("c") or 0) % len(recs)]
            cfg_global["_reciter"] = rec["name"]
            passage = {}
            pp = os.path.join(HERE, "passages.json")
            for p in (json.load(open(pp, encoding="utf-8")) if os.path.exists(pp) else []):
                if (p["surah"], p["from"], p["to"]) == (v["surah"], v["from"], v["to"]):
                    passage = p
            if cfg.get("satisfaisant") or v.get("satisfaisant"):  # 30/12 (Yanis) : au moins 1 minute
                v = dict(v, min_dur=max(float(v.get("min_dur", 0)), float(cfg.get("min_dur_satisfaisant", 60))))
            items, _ = gather(v, tmp, rec["folder"])
            nom = v.get("nom") or passage.get("nom") or items[0]["surah"]
            _v1, _v2 = items[0]['a'] or 1, items[-1]['a']
            cfg_global["_caption"] = f"Sourate {nom} ({_v1 if _v1 == _v2 else f'{_v1}–{_v2}'})  •  {rec['name']}"
            num = int(v["name"].lstrip("c") or 0)
            hook = HOOKS[num % len(HOOKS)]
            bgs = json.load(open(os.path.join(HERE, "backgrounds.json"), encoding="utf-8"))
            bg_path = os.path.join(a.fonds, v.get("bg") or bgs[(num * 5) % len(bgs)]["file"])
            if not os.path.exists(bg_path):
                print("fond introuvable :", bg_path, file=sys.stderr)
                bg_path = None
            theme = v.get("hook")
            if theme is None:
                pp = os.path.join(HERE, "passages.json")
                for p in (json.load(open(pp, encoding="utf-8")) if os.path.exists(pp) else []):
                    if (p["surah"], p["from"], p["to"]) == (v["surah"], v["from"], v["to"]):
                        theme = p.get("hook")
            vcfg = dict(cfg, style=v["style"]) if v.get("style") else dict(cfg)
            for k in ("fond", "titre_haut", "mots_couleur", "satisfaisant", "scene"):  # réglages par vidéo (aperçus)
                if k in v:
                    vcfg[k] = v[k]
            if vcfg.get("fond") == "theme":  # 14/12 (Yanis) : fond choisi selon le thème
                vcfg["fond"] = fond_selon_theme(" ".join(str(x) for x in (theme, passage.get("theme"), passage.get("cible")) if x), num)
            cfg_global["mots_couleur"] = vcfg.get("mots_couleur", False)
            cfg_global["_satis"] = bool(vcfg.get("satisfaisant"))
            if vcfg.get("satisfaisant") and not vcfg.get("scene"):  # 30/12 (Yanis) : un modèle différent à chaque vidéo
                sys.path.insert(0, HERE)
                import satisfy
                vcfg["scene"] = satisfy.ROTATION[num % len(satisfy.ROTATION)]
            dur = build(items, v["mode"] if cfg.get("spoken_translation", True) else "recit", out, vcfg, hook, bg_path, theme)
        print(f"ok {out} ({dur:.1f}s, {cfg_global['_reciter']}, versets {items[0]['s']}:{items[0]['a']} -> {items[-1]['s']}:{items[-1]['a']})")


if __name__ == "__main__":
    main()
