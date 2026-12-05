"""Style « etoiles-neon » (05/12/2026, modèle envoyé par Yanis : Al-Imran 139-140, @cj.v1ce).

- fond noir étoilé (petites étoiles qui scintillent + quelques étincelles en croix) ;
- en haut : un court morceau de verset en arabe ; les mots se colorent au fil de la récitation
  (couleur d'accent qui change à chaque écran) ; traduction Hamidullah juste dessous ;
- en bas : une petite illustration au trait lumineux (néon) choisie d'après les mots de la
  traduction affichée (balance, escalier, lanternes, roue jour/nuit, faisceau de lumière,
  calligraphie « الله » entourée de particules, flammes, pluie, montagnes, vagues, arbre…).
  Aucun personnage, aucune photo.
Le texte vient uniquement de l'API (rien n'est réécrit) ; seul le découpage en morceaux est fait ici.
"""
import math
import random
import re

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920
ACCENTS = [(255, 214, 120), (120, 220, 255), (190, 165, 255), (130, 240, 180), (255, 140, 170)]
WHITE = (255, 255, 255)
TEXT_TOP = 400
TEXT_BOTTOM = 1030          # haut du bloc texte
MOTIF_Y0, MOTIF_H = 1070, 520   # zone de l'illustration
GROUND_Y = 1530        # ligne d'horizon lumineuse (coordonnée écran)
SPLIT_FR, SPLIT_AR = 85, 9  # morceaux plus courts que le style noir-halo


# ---------------------------------------------------------------- fond étoilé
class StarBackground:
    def __init__(self, seed=1):
        rnd = random.Random(seed)
        base = np.zeros((H, W, 3), np.float32)
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        # voile très léger bleuté au centre (profondeur), quasi noir
        g = np.exp(-(((x - W / 2) / (W * 0.8)) ** 2 + ((y - H * 0.5) / (H * 0.6)) ** 2))
        base += g[..., None] * np.array([6, 7, 14], np.float32)
        self.base = Image.fromarray(np.clip(base + 2, 0, 255).astype(np.uint8), "RGB")
        self.dots = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.choice([1.2, 1.6, 2.2]), rnd.uniform(0, 6.28),
                      rnd.uniform(0.3, 1.1)) for _ in range(170)]
        self.sparks = [(rnd.uniform(60, W - 60), rnd.uniform(150, H - 300), rnd.uniform(9, 16), rnd.uniform(0, 6.28),
                        rnd.uniform(0.25, 0.6)) for _ in range(11)]

    def frame(self, t):
        img = self.base.copy()
        d = ImageDraw.Draw(img, "RGBA")  # sur une image RGB : l'opacité des étoiles est bien respectée
        for x, y, r, ph, sp in self.dots:
            a = int(70 + 120 * (0.5 + 0.5 * math.sin(t * sp + ph)))
            d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 240, 255, a))
        for x, y, s, ph, sp in self.sparks:
            k = 0.5 + 0.5 * math.sin(t * sp + ph)
            L = s * (0.6 + 0.6 * k)
            a = int(90 + 140 * k)
            d.line((x - L, y, x + L, y), fill=(255, 255, 255, a), width=2)
            d.line((x, y - L, x, y + L), fill=(255, 255, 255, a), width=2)
            d.ellipse((x - 2.5, y - 2.5, x + 2.5, y + 2.5), fill=(255, 255, 255, 255))
        return img.convert("RGBA")


# ---------------------------------------------------------------- texte
def ar_lines(d, words, fnt, maxw):
    kw = dict(direction="rtl", language="ar")
    lines, cur = [], []
    for i, w in enumerate(words):
        test = " ".join([words[j] for j in cur] + [w])
        if cur and d.textlength(test, font=fnt, **kw) > maxw:
            lines.append(cur)
            cur = [i]
        else:
            cur.append(i)
    if cur:
        lines.append(cur)
    return lines


def text_layer(F, AR_QURAN, FR_SERIF, FR_SERIF_I, page, n_lit, accent, caption):
    """Calque texte. n_lit : nombre de mots arabes déjà récités (colorés)."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d, dg = ImageDraw.Draw(layer), ImageDraw.Draw(glow)
    kw = dict(direction="rtl", language="ar")
    words = []
    for w in page["words"]:  # un signe de pause seul reste collé au mot précédent (sinon cercle pointillé)
        if words and all(c in "ۖۗۚۛۙۘۜ۝" for c in w):
            words[-1] += " " + w
        else:
            words.append(w)
    fr = page["fr"]
    for size, fs in ((84, 42), (78, 40), (72, 38), (66, 36), (60, 34), (56, 32), (52, 30), (48, 28)):
        af, ff = F(AR_QURAN, size), F(FR_SERIF, fs)
        lines = ar_lines(d, words, af, W - 160)
        fl = wrap_lat(d, fr, ff, W - 180)
        if TEXT_TOP + len(lines) * int(size * 1.9) + 18 + len(fl) * int(fs * 1.4) <= TEXT_BOTTOM:
            break
    lh = int(size * 1.9)
    sp = d.textlength(" ", font=af, **kw) or size * 0.25
    y = TEXT_TOP
    for line in lines:
        lt_, ltop, lr_, lbot = d.textbbox((0, 0), " ".join(words[i] for i in line), font=af, **kw)
        widths = [d.textlength(words[i], font=af, **kw) for i in line]
        total = sum(widths) + sp * (len(line) - 1)
        x = (W + total) / 2  # on part de la droite
        for i, wd in zip(line, widths):
            x -= wd
            l, t, r, b = d.textbbox((0, 0), words[i], font=af, **kw)
            pos = (x - l, y - ltop + (lh - (lbot - ltop)) / 2)
            lit = i < n_lit
            col = accent if lit else WHITE
            d.text(pos, words[i], font=af, fill=col + (255,), **kw)
            dg.text(pos, words[i], font=af, fill=(accent if lit else (200, 210, 255)) + ((230 if lit else 70),), **kw)
            x -= sp
        y += lh
    # traduction
    y += 18
    flh = int(fs * 1.4)
    for line in fl:
        tw = d.textlength(line, font=ff)
        x = (W - tw) / 2
        # « Allah » en doré, comme sur le modèle
        for tok in re.split(r"(\bAllah\b)", line):
            if not tok:
                continue
            col = (255, 214, 120) if tok == "Allah" else (238, 238, 245)
            d.text((x, y), tok, font=ff, fill=col + (255,))
            if tok == "Allah":
                dg.text((x, y), tok, font=ff, fill=(255, 214, 120, 200))
            x += d.textlength(tok, font=ff)
        y += flh
    if caption:
        cf = F(FR_SERIF_I, 30)
        tw = d.textlength(caption, font=cf)
        d.text(((W - tw) / 2, 300), caption, font=cf, fill=(210, 210, 225, 170))
    g = glow.resize((W // 3, H // 3)).filter(ImageFilter.GaussianBlur(6)).resize((W, H))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(g)
    out.alpha_composite(g)
    out.alpha_composite(layer)
    return out


def wrap_lat(d, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=fnt) <= maxw or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- illustrations au néon
MOTIFS = [
    ("lanternes", r"paradis|jardin|martyr|r[ée]compens|d[ée]lice|f[ée]licit|honor|demeure"),
    ("feu", r"\bfeu|enfer|br[ûu]l|flamm|fournaise|châtiment|chatiment|tourment"),
    ("balance", r"\bjuste|injust|balance|pes[ée]e|poids|r[ée]tribu|\bjug|[ée]quit"),
    ("escalier", r"[ée]lev|sup[ée]rieur|degr[ée]|mont[ée]|rang|haut"),
    ("roue", r"\bjours?\b|\bnuits?\b|altern|soleil|lune|ann[ée]es|matin|soir|aube"),
    ("pluie", r"pluie|\beaux?\b|nuage|vents?\b|orage|tonnerre"),
    ("vagues", r"\bmer\b|\bmers\b|oc[ée]an|flots|vague|poisson|bateau|arche|navire"),
    ("montagnes", r"montagne|\bterre\b|\bsol\b|collines?"),
    ("arbre", r"arbre|fruit|plante|grain|v[ée]g[ée]t|palmier|vigne"),
    ("ciel", r"[ée]toile|\bciel\b|\bcieux\b|astre|constellation"),
    ("sablier", r"\bmort|mourir|meurt|\bheure\b|d[ée]lai|terme|tombe"),
    ("livre", r"\blivre|[ée]crit|r[ée]v[ée]l|coran|registre|parole"),
    ("lumiere", r"lumi[èe]re|guid|croyant|\bfoi\b|droit chemin|cœur|coeur|patien"),
    ("allah", r"\bAllah\b|seigneur|mis[ée]ricord|pardon|repentir|mis[ée]ricordieux"),
]
FALLBACK = ["allah", "ciel", "lumiere"]


def choose_motifs(pages):
    out, prev = [], None
    for k, p in enumerate(pages):
        m = None
        for name, rx in MOTIFS:
            if re.search(rx, p["fr"], re.I):
                m = name
                break
        if m is None:
            m = prev or FALLBACK[k % len(FALLBACK)]
        out.append(m)
        prev = m
    return out


def _ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def _partial_line(d, pts, p, col, w):
    """Trace la polyligne pts jusqu'à la fraction p de sa longueur (effet « dessin »)."""
    segs = list(zip(pts, pts[1:]))
    lens = [math.dist(a, b) for a, b in segs]
    tot = sum(lens) or 1
    left = tot * p
    for (a, b), L in zip(segs, lens):
        if left <= 0:
            break
        k = min(1.0, left / L) if L else 1
        d.line((a, (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)), fill=col, width=w, joint="curve")
        left -= L


def draw_motif(name, d, p, t, accent, F, AR_QURAN):
    """Dessine dans un calque de MOTIF_H de haut ; y = 0 en haut de la zone. Sol à gy."""
    cx, gy = W / 2, GROUND_Y - MOTIF_Y0
    wcol = (235, 240, 255, 255)
    acol = accent + (255,)
    pulse = 0.5 + 0.5 * math.sin(t * 2.2)
    if name == "balance":
        tilt = math.sin(t * 0.9) * 0.10 * _ease(p)
        top = gy - 330
        _partial_line(d, [(cx, gy), (cx, top)], p, wcol, 6)
        bx = 240
        a = (cx - bx * math.cos(tilt), top - bx * math.sin(tilt))
        b = (cx + bx * math.cos(tilt), top + bx * math.sin(tilt))
        _partial_line(d, [a, b], p, wcol, 6)
        for (x, y), col in ((a, wcol), (b, acol)):
            if p > 0.5:
                d.line(((x, y), (x - 60, y + 130)), fill=col, width=3)
                d.line(((x, y), (x + 60, y + 130)), fill=col, width=3)
                d.chord((x - 85, y + 95, x + 85, y + 175), 0, 180, outline=col, width=5)
        d.ellipse((cx - 12, top - 12, cx + 12, top + 12), outline=wcol, width=4)
        d.line((cx - 90, gy, cx + 90, gy), fill=wcol, width=6)
    elif name == "escalier":
        pts, x, y = [(120, gy)], 120, gy
        for _ in range(7):
            y -= 52
            pts.append((x, y))
            x += 100
            pts.append((x, y))
        pts.append((W - 60, y))
        _partial_line(d, pts, p, wcol, 5)
        # petite lumière qui monte les marches
        k = (t * 0.12) % 1.0
        i = int(k * 7)
        sx, sy = 170 + i * 100, gy - 52 * (i + 1) - 26
        r = 14 + 6 * pulse
        d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=acol)
    elif name == "lanternes":
        xs = [220, 360, 500, 640, 780, 900]
        for j, x in enumerate(xs):
            q = _ease(p * 1.6 - j * 0.1)
            if q <= 0:
                continue
            ln = 60 + (j % 3) * 45 + math.sin(t * 1.3 + j) * 6
            d.line((x, 0, x, ln * q), fill=(200, 190, 150, 200), width=2)
            if q >= 1:
                y = ln
                sway = math.sin(t * 1.1 + j) * 4
                d.ellipse((x - 26 + sway, y, x + 26 + sway, y + 64), fill=(255, 205, 110, 235))
                d.ellipse((x - 12 + sway, y + 14, x + 12 + sway, y + 48), fill=(255, 245, 210, 255))
        for j in range(14):  # petites feuilles / lucioles vertes qui montent
            x = 160 + (j * 61) % 780
            y = gy - ((t * 30 + j * 47) % 330)
            d.line((x - 10, y, x, y - 6, x + 10, y), fill=(120, 240, 160, int(200 * _ease(p))), width=3)
    elif name == "roue":
        cy, R = gy - 230, 200
        ang = t * 0.25
        d.arc((cx - R, cy - R, cx + R, cy + R), 0, 360 * _ease(p), fill=wcol, width=5)
        d.arc((cx - R + 26, cy - R + 26, cx + R - 26, cy + R - 26), 0, 360 * _ease(p), fill=(170, 170, 220, 200), width=3)
        if p >= 0.9:
            for j in range(24):
                a = ang + j * math.pi / 12
                d.line((cx + (R - 26) * math.cos(a), cy + (R - 26) * math.sin(a), cx + R * math.cos(a), cy + R * math.sin(a)),
                       fill=(170, 170, 220, 180), width=2)
            sx, sy = cx + (R - 13) * math.cos(ang + math.pi / 2), cy + (R - 13) * math.sin(ang + math.pi / 2)
            for j in range(8):
                a = j * math.pi / 4
                d.line((sx, sy, sx + 26 * math.cos(a), sy + 26 * math.sin(a)), fill=(255, 210, 110, 255), width=3)
            d.ellipse((sx - 11, sy - 11, sx + 11, sy + 11), fill=(255, 210, 110, 255))
            mx, my = cx + (R - 13) * math.cos(ang - math.pi / 2), cy + (R - 13) * math.sin(ang - math.pi / 2)
            d.arc((mx - 20, my - 20, mx + 20, my + 20), 60, 300, fill=(190, 165, 255, 255), width=5)
    elif name == "lumiere":
        q = _ease(p)
        top_w, bot_w = 40, 330
        poly = [(cx - top_w, 0), (cx + top_w, 0), (cx + bot_w * q, gy), (cx - bot_w * q, gy)]
        d.polygon(poly, fill=accent + (int(28 + 14 * pulse),))
        d.line((cx - top_w, 0, cx - bot_w * q, gy), fill=accent + (160,), width=2)
        d.line((cx + top_w, 0, cx + bot_w * q, gy), fill=accent + (160,), width=2)
        for j in range(18):
            x = cx + ((j * 37) % 500 - 250) * q * (0.3 + 0.7 * ((t * 0.2 + j * 0.13) % 1))
            y = ((t * 60 + j * 53) % gy)
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255, 200))
    elif name == "allah":
        f = F(AR_QURAN, 170)
        kw = dict(direction="rtl", language="ar")
        word = "الله"
        l, tt, r, b = d.textbbox((0, 0), word, font=f, **kw)
        x, y = cx - (r - l) / 2 - l, gy - 330 - tt
        d.text((x, y), word, font=f, fill=(255, 214, 120, int(255 * _ease(p))), **kw)
        rnd = random.Random(7)
        for j in range(70):
            a = rnd.uniform(0, 6.28) + t * 0.08 * (1 if j % 2 else -1)
            rr = rnd.uniform(130, 230) * (0.6 + 0.4 * _ease(p))
            px, py = cx + rr * math.cos(a), gy - 250 + rr * 0.75 * math.sin(a)
            s = rnd.uniform(1.5, 4)
            al = int(220 * _ease(p) * (0.5 + 0.5 * math.sin(t * 2 + j)))
            d.ellipse((px - s, py - s, px + s, py + s), fill=(255, 210, 120, max(0, al)))
    elif name == "feu":
        q = _ease(p)
        for j in range(9):
            x = cx - 280 + j * 70
            hgt = (120 + 90 * abs(math.sin(j * 1.7))) * q * (0.85 + 0.15 * math.sin(t * 6 + j * 1.3))
            pts = [(x - 32, gy), (x - 12, gy - hgt * 0.5), (x + math.sin(t * 4 + j) * 10, gy - hgt), (x + 14, gy - hgt * 0.45), (x + 32, gy)]
            d.line(pts, fill=(255, 110 + (j % 3) * 30, 60, 255), width=5, joint="curve")
        for j in range(16):
            x = cx - 260 + (j * 43) % 520
            y = gy - 120 - ((t * 70 + j * 41) % 260)
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 150, 80, 220))
    elif name == "pluie":
        q = _ease(p)
        for k, (ox, oy, s) in enumerate(((cx - 170, 70, 1.0), (cx + 140, 40, 1.2))):
            pts = []
            for a in range(0, 361, 12):
                rr = 70 * s * (1 + 0.25 * math.sin(math.radians(a) * 5))
                pts.append((ox + rr * 1.5 * math.cos(math.radians(a)), oy + rr * 0.6 * math.sin(math.radians(a))))
            _partial_line(d, pts, q, wcol, 4)
        if p >= 0.8:
            for j in range(40):
                x = cx - 330 + (j * 53) % 660
                y = 120 + ((t * 300 + j * 61) % (gy - 140))
                d.line((x, y, x - 4, y + 22), fill=(130, 200, 255, 220), width=3)
    elif name == "vagues":
        for k in range(4):
            y0 = gy - 40 - k * 60
            pts = [(x, y0 + 16 * math.sin(x / 70 + t * (1.2 + k * 0.2) + k)) for x in range(60, W - 59, 12)]
            _partial_line(d, pts, _ease(p * 1.4 - k * 0.12), (110, 200, 255, 255 - k * 40), 5)
    elif name == "montagnes":
        pts = [(60, gy), (260, gy - 200), (380, gy - 120), (560, gy - 330), (720, gy - 150), (840, gy - 230), (W - 60, gy)]
        _partial_line(d, pts, _ease(p), wcol, 5)
        if p > 0.8:
            d.line((520, gy - 270, 560, gy - 330, 600, gy - 270), fill=acol, width=4)
            r = 34 + 4 * pulse
            d.ellipse((800 - r, gy - 430 - r, 800 + r, gy - 430 + r), outline=(255, 214, 120, 255), width=4)
    elif name == "arbre":
        q = _ease(p)
        _partial_line(d, [(cx, gy), (cx, gy - 220)], q, (210, 190, 150, 255), 8)
        for j, (dx, dy) in enumerate(((-110, -300), (110, -300), (-60, -360), (60, -360), (0, -390))):
            _partial_line(d, [(cx, gy - 180 - abs(dx) * 0.3), (cx + dx, gy + dy)], _ease(p * 1.5 - 0.3), (210, 190, 150, 255), 5)
        if p > 0.8:
            rnd = random.Random(3)
            for j in range(36):
                a = rnd.uniform(0, 6.28)
                rr = rnd.uniform(30, 170)
                x, y = cx + rr * math.cos(a), gy - 350 + rr * 0.6 * math.sin(a)
                s = 6 + 2 * math.sin(t * 2 + j)
                d.ellipse((x - s, y - s, x + s, y + s), fill=(130, 240, 160, 220) if j % 4 else (255, 200, 110, 240))
    elif name == "ciel":
        rnd = random.Random(11)
        pts = [(rnd.uniform(200, 880), rnd.uniform(60, gy - 80)) for _ in range(7)]
        pts.sort()
        _partial_line(d, pts, _ease(p), (190, 200, 255, 200), 2)
        for j, (x, y) in enumerate(pts):
            s = 7 + 4 * math.sin(t * 2 + j)
            d.line((x - s * 2, y, x + s * 2, y), fill=(255, 255, 255, 255), width=3)
            d.line((x, y - s * 2, x, y + s * 2), fill=(255, 255, 255, 255), width=3)
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=accent + (255,))
    elif name == "sablier":
        cy, hw, hh = gy - 220, 110, 190
        q = _ease(p)
        _partial_line(d, [(cx - hw, cy - hh), (cx + hw, cy - hh), (cx + 8, cy), (cx + hw, cy + hh), (cx - hw, cy + hh),
                          (cx - 8, cy), (cx - hw, cy - hh)], q, wcol, 5)
        if p > 0.8:
            k = (t * 0.05) % 1.0
            top = hh * (1 - k) * 0.85
            d.polygon([(cx - hw * top / hh + 10, cy - top), (cx + hw * top / hh - 10, cy - top), (cx, cy - 6)], fill=(255, 214, 120, 220))
            bot = hh * k * 0.85
            d.polygon([(cx - hw + 12, cy + hh - 4), (cx + hw - 12, cy + hh - 4), (cx, cy + hh - 4 - bot)], fill=(255, 214, 120, 220))
            for j in range(6):
                y = cy + ((t * 120 + j * 30) % (hh - 10))
                d.ellipse((cx - 2, y - 2, cx + 2, y + 2), fill=(255, 214, 120, 255))
    elif name == "livre":
        cy = gy - 160
        q = _ease(p)
        for side in (-1, 1):
            pts = [(cx, cy + 40), (cx + side * 240, cy + 10), (cx + side * 240, cy - 150), (cx, cy - 120), (cx, cy + 40)]
            _partial_line(d, pts, q, wcol, 5)
            for k in range(4):
                y = cy - 95 + k * 30
                if p > 0.7:
                    d.line((cx + side * 30, y, cx + side * 200, y - 12), fill=(200, 200, 230, 150), width=2)
        if p > 0.8:
            for j in range(20):
                x = cx + ((j * 47) % 300 - 150)
                y = cy - 170 - ((t * 40 + j * 29) % 240)
                d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=accent + (220,))
    # sol lumineux (sauf vagues)
    if name not in ("vagues",):
        d.line((0, gy, W, gy), fill=(150, 170, 230, 150), width=2)


def motif_layer(name, p, t, accent, F, AR_QURAN):
    lay = Image.new("RGBA", (W, MOTIF_H), (0, 0, 0, 0))
    draw_motif(name, ImageDraw.Draw(lay, "RGBA"), p, t, accent, F, AR_QURAN)
    g = lay.resize((W // 3, MOTIF_H // 3)).filter(ImageFilter.GaussianBlur(5)).resize((W, MOTIF_H))
    out = Image.new("RGBA", (W, MOTIF_H), (0, 0, 0, 0))
    out.alpha_composite(g)
    out.alpha_composite(g)
    out.alpha_composite(lay)
    return out
