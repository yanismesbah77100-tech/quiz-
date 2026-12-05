"""Style « scene-vivante » (05/12/2026) : UN SEUL paysage lumineux qui se transforme verset après verset.

Idée : au lieu d'images séparées, le spectateur regarde un monde (ciel étoilé, soleil couchant,
montagnes, mer) réagir à ce qui est récité. Fait pour les sourates du Jour du Jugement
(At-Takwir, Al-Infitar, Al-Inshiqaq, Az-Zalzala, Al-Qari'a…) : le soleil s'enroule, les étoiles
tombent, les montagnes partent en poussière, la mer s'embrase… puis la nuit, puis l'aube.

Chaque « événement » est déclenché au moment où s'affiche le morceau de traduction (Hamidullah,
venu de l'API) qui contient le mot correspondant. Si un mot n'est pas trouvé, l'événement n'a
simplement pas lieu : l'image ne dit jamais rien que le texte affiché ne dise.
Aucun personnage, aucune photo.
"""
import math
import random
import re

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

W, H = 1080, 1920
HORIZON = 1500
SUN = (W / 2, 1250)

# (événement, expression cherchée dans la traduction, couleur d'accent du texte)
EVENTS = [
    ("soleil", r"soleil", (255, 190, 110)),
    ("etoiles", r"[ée]toiles?|astres? .*(dispers|tomb|terni)", (200, 215, 255)),
    ("montagnes", r"montagnes?", (220, 200, 170)),
    ("betes", r"b[êe]tes|fauves", (230, 210, 160)),
    ("mers", r"\bmers?\b|oc[ée]ans?", (255, 140, 80)),
    ("ames", r"accoupl|r[ée]unies|âmes .*(appari|jointes)", (190, 200, 255)),
    ("lumiere", r"fillette|enterr[ée]e", (240, 240, 255)),
    ("tombes", r"tombeaux|tombes|boulevers", (220, 220, 240)),
    ("feuilles", r"feuilles|registres?|[ée]crits? .*d[ée]ploy", (240, 230, 200)),
    ("ciel", r"\bciel\b.*([ée]corch|fend|rompu|d[ée]chir|ouvert)|([ée]corch|fend|d[ée]chir)\w* .*\bciel", (255, 245, 220)),
    ("terre", r"terre .*(secou|tremble|tendue|[ée]tendue|rejet)|s[ée]isme", (230, 200, 160)),
    ("enfer", r"fournaise|enfer|\bfeu\b|brasier", (255, 110, 90)),
    ("paradis", r"paradis|jardin", (255, 214, 120)),
    ("bilan", r"saura|conna[îi]tra|chaque [âa]me", (255, 255, 255)),
    ("planetes", r"plan[èe]tes|astres|gravit", (190, 165, 255)),
    ("nuit", r"\bnuit\b", (170, 185, 255)),
    ("aube", r"aube|matin|aurore", (255, 205, 130)),
]
ACCENT = {e: c for e, _, c in EVENTS}


def find_events(pages, starts):
    """Premier morceau de traduction qui contient chaque mot-clé -> instant de déclenchement."""
    ev = {}
    for pg, st in zip(pages, starts):
        for name, rx, _ in EVENTS:
            if name not in ev and re.search(rx, pg["fr"], re.I):
                ev[name] = st + 0.4
    return ev


def _e(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


class Scene:
    def __init__(self, events, seed=81):
        self.ev = events
        rnd = random.Random(seed)
        self.stars = [(rnd.uniform(0, W), rnd.uniform(0, HORIZON - 40), rnd.choice([1.3, 1.8, 2.4]), rnd.uniform(0, 6.3),
                       rnd.uniform(0.3, 1.0), rnd.uniform(0, 2.5), rnd.uniform(500, 900)) for _ in range(190)]
        self.new_stars = [(rnd.uniform(0, W), rnd.uniform(0, HORIZON - 60), rnd.uniform(1.2, 2.2), rnd.uniform(0, 6.3),
                           rnd.uniform(0, 4)) for _ in range(120)]
        # montagnes : silhouette fixe
        xs = np.linspace(-20, W + 20, 140)
        hs = [HORIZON - (115 + 65 * math.sin(x / 130 + 1) + 45 * math.sin(x / 57 + 2) + 18 * math.sin(x / 23)) for x in xs]
        self.mount = list(zip(xs, hs))
        self.dust = [(rnd.uniform(0, W), rnd.uniform(HORIZON - 220, HORIZON), rnd.uniform(-30, 30), rnd.uniform(40, 120),
                      rnd.uniform(1.5, 3.5)) for _ in range(260)]
        self.beasts = [(rnd.choice([-40, W + 40]), rnd.uniform(HORIZON - 30, HORIZON + 120), rnd.uniform(0, 1.5)) for _ in range(60)]
        self.souls = [(rnd.uniform(120, W - 120), rnd.uniform(HORIZON - 500, HORIZON - 150), rnd.uniform(0, 6.3)) for _ in range(9)]
        self.pages_ = [(rnd.uniform(120, W - 220), rnd.uniform(700, 1250), rnd.uniform(-0.4, 0.4), rnd.uniform(0, 1.2)) for _ in range(9)]
        self.embers = [(rnd.uniform(0, W), rnd.uniform(0, 1), rnd.uniform(40, 110), rnd.uniform(1.5, 3.5)) for _ in range(90)]
        self.lanterns = [(140 + i * 100, rnd.uniform(60, 220), rnd.uniform(0, 6.3)) for i in range(9)]
        self.orbits = [(170, 0.0, 0.35), (260, 2.0, 0.22), (340, 4.0, 0.15)]
        y = np.arange(H, dtype=np.float32)[:, None]
        self.vgrad = np.clip((y - 300) / (HORIZON - 300), 0, 1)

    def since(self, name, t):
        return t - self.ev[name] if name in self.ev and t >= self.ev[name] else None

    def mood(self, t):
        best, bt = None, -1
        for n, tt in self.ev.items():
            if tt <= t and tt > bt:
                best, bt = n, tt
        return best

    def _sky(self, t):
        """Ciel : crépuscule chaud au départ ; s'assombrit quand le soleil s'enroule ; rougit (enfer) ;
        bleu nuit ; puis réchauffé par l'aube."""
        warm = 1.0
        s = self.since("soleil", t)
        if s is not None:
            warm = 1 - _e(s / 5)
        red = 0.0
        s = self.since("enfer", t)
        if s is not None:
            red = _e(s / 3)
        b = self.since("bilan", t)
        if b is not None:
            red *= 1 - _e(b / 4)
        dawn = 0.0
        s = self.since("aube", t)
        if s is not None:
            dawn = _e(s / 8)
        top = np.array([3, 3, 10], np.float32)
        bottom = (np.array([10, 10, 26], np.float32) + warm * np.array([70, 30, 12], np.float32)
                  + red * np.array([90, 12, 4], np.float32) + dawn * np.array([120, 70, 30], np.float32))
        topc = top + dawn * np.array([20, 24, 50], np.float32)
        col = topc[None, None, :] * (1 - self.vgrad[..., None]) + bottom[None, None, :] * self.vgrad[..., None]
        arr = np.repeat(col, 1, axis=1)
        img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8).reshape(H, 1, 3), "RGB").resize((W, H))
        return img

    def frame(self, t):
        img = self._sky(t)
        glow = Image.new("RGB", (W, H), (0, 0, 0))  # dessin en mode « RGBA » sur RGB = vrai mélange
        d, g = ImageDraw.Draw(img, "RGBA"), ImageDraw.Draw(glow, "RGBA")
        sky_gone = self.since("ciel", t)
        bilan = self.since("bilan", t)
        reset = _e(bilan / 3) if bilan is not None else 0.0   # après « chaque âme saura » : tout s'efface
        keep = 1 - reset
        nuit = self.since("nuit", t)

        # --- étoiles (qui tombent si « étoiles »)
        fall = self.since("etoiles", t)
        for x, y, r, ph, sp, delay, speed in self.stars:
            a = (80 + 140 * (0.5 + 0.5 * math.sin(t * sp + ph))) * keep
            if sky_gone is not None:
                a *= 1 - _e((sky_gone - (HORIZON - y) / 900) / 1.2)
            if fall is not None and fall > delay:
                dt = fall - delay
                ny = y + speed * dt * dt * 0.5
                if ny > HORIZON:
                    continue
                d.line((x, ny - 50 - 10 * dt, x, ny), fill=(220, 230, 255, int(min(255, a))), width=2)
                g.ellipse((x - 5, ny - 5, x + 5, ny + 5), fill=(220, 230, 255, int(a)))
            elif a > 2:
                d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 240, 255, int(a)))
        # nouvelles étoiles calmes (la nuit), puis elles pâlissent à l'aube
        if nuit is not None:
            dawn = self.since("aube", t)
            for x, y, r, ph, delay in self.new_stars:
                k = _e((nuit - delay * 0.6) / 1.5) * (1 - (_e(dawn / 6) if dawn is not None else 0))
                a = k * (90 + 120 * (0.5 + 0.5 * math.sin(t * 0.8 + ph)))
                if a > 2:
                    d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 240, 255, int(a)))

        # --- ciel « écorché » : une déchirure lumineuse s'ouvre et laisse passer une lumière blanche
        if sky_gone is not None:
            k = _e(sky_gone / 3) * keep
            yy = 820
            wdt = 40 + 900 * k
            pts = [(W / 2 - wdt / 2 + i * wdt / 12, yy + (14 if i % 2 else -14) * k) for i in range(13)]
            g.line(pts, fill=(255, 250, 230, int(255 * k)), width=int(6 + 30 * k))
            d.line(pts, fill=(255, 255, 255, int(230 * k)), width=4)

        # --- soleil couchant qui s'enroule en spirale et s'éteint
        sx, sy = SUN
        s = self.since("soleil", t)
        k = 1 - _e(s / 4.5) if s is not None else 1.0
        if k > 0.01:
            R = 150 * k
            g.ellipse((sx - R * 1.8, sy - R * 1.8, sx + R * 1.8, sy + R * 1.8), fill=(255, 150, 60, int(110 * k)))
            d.ellipse((sx - R, sy - R, sx + R, sy + R), fill=(255, 175, 90, int(255 * min(1, k * 1.3))))
            if s is not None:  # lignes en spirale : il « s'enroule »
                for j in range(5):
                    a0 = j * 1.26 + s * 2.2
                    pts = [(sx + (R * (1 - i / 30)) * math.cos(a0 + i * 0.25), sy + (R * (1 - i / 30)) * math.sin(a0 + i * 0.25))
                           for i in range(30)]
                    d.line(pts, fill=(120, 50, 20, int(200 * k)), width=4)

        # --- aube : un nouveau soleil, doré, qui se lève derrière l'horizon
        dawn = self.since("aube", t)
        if dawn is not None:
            k = _e(dawn / 7)
            R = 120
            cy = HORIZON + 60 - 150 * k - min(260, 4 * max(0, dawn - 7))  # puis il continue de monter doucement
            g.ellipse((sx - R * 2.6, cy - R * 2.6, sx + R * 2.6, cy + R * 2.6), fill=(255, 200, 110, int(70 * k)))
            d.ellipse((sx - R, cy - R, sx + R, cy + R), fill=(255, 215, 140, int(255 * k)))
            for j in range(16):  # rayons
                a = math.pi + j * math.pi / 15
                L = 220 + 60 * math.sin(t * 1.5 + j)
                g.line((sx + 140 * math.cos(a), cy + 140 * math.sin(a), sx + L * 1.6 * math.cos(a), cy + L * 1.6 * math.sin(a)),
                       fill=(255, 210, 130, int(120 * k)), width=4)

        # après l'aube : poussière dorée qui monte lentement (la scène reste vivante jusqu'à la fin)
        if dawn is not None:
            k = _e((dawn - 3) / 4)
            for x, ph, sp, r in self.embers[:60]:
                y = HORIZON - ((t * sp * 0.35 + ph * 900) % 1100)
                xx = x + 25 * math.sin(t * 0.5 + ph * 10)
                al = int(170 * k * (0.5 + 0.5 * math.sin(t * 1.5 + ph * 20)))
                if al > 2:
                    g.ellipse((xx - r * 2, y - r * 2, xx + r * 2, y + r * 2), fill=(255, 210, 140, al // 2))
                    d.ellipse((xx - r * 0.8, y - r * 0.8, xx + r * 0.8, y + r * 0.8), fill=(255, 235, 190, al))

        # --- planètes qui gravitent puis se cachent
        pl = self.since("planetes", t)
        if pl is not None:
            nx = self.since("nuit", t)
            hide = _e(nx / 3) if nx is not None else 0
            cx, cy = W / 2, 1180
            for R, ph, sp in self.orbits:
                d.ellipse((cx - R, cy - R * 0.35, cx + R, cy + R * 0.35), outline=(170, 160, 230, int(90 * _e(pl / 2) * (1 - hide))), width=2)
                a = ph + t * sp
                x, y = cx + R * math.cos(a), cy + R * 0.35 * math.sin(a)
                al = int(255 * _e(pl / 2) * (1 - hide))
                g.ellipse((x - 16, y - 16, x + 16, y + 16), fill=(200, 180, 255, al))
                d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(235, 225, 255, al))

        # --- montagnes : silhouette lumineuse qui se soulève et part en poussière
        m = self.since("montagnes", t)
        lift = _e(m / 4) if m is not None else 0
        alpha_m = (1 - _e((m - 2) / 3) if m is not None else 1) * keep
        if alpha_m > 0.01:
            pts = [(x + math.sin(t * 3 + x) * 6 * lift, y - 260 * lift) for x, y in self.mount]
            d.polygon(pts + [(W + 20, HORIZON), (-20, HORIZON)], fill=(8, 8, 18, int(255 * alpha_m)))
            d.line(pts, fill=(200, 205, 240, int(200 * alpha_m)), width=3)
            g.line(pts, fill=(170, 180, 255, int(120 * alpha_m)), width=8)
        if m is not None and m > 0.5:
            for x, y, vx, vy, r in self.dust:
                dt = m - 0.5
                a = 200 * (1 - _e(dt / 9)) * keep
                if a > 2:
                    px, py = x + vx * dt, y - vy * dt - 120 * lift
                    d.ellipse((px - r, py - r, px + r, py + r), fill=(230, 215, 190, int(a)))

        # --- mer sous l'horizon (bleue, puis en feu)
        sea = self.since("mers", t)
        fire = _e(sea / 3) if sea is not None else 0
        renew = _e(dawn / 5) if dawn is not None else 0   # à l'aube la mer revient, calme et dorée
        fire *= 1 - renew
        for k in range(6):
            y0 = HORIZON + 28 + k * 34
            col = tuple(int(c0 * (1 - fire) + c1 * fire) for c0, c1 in zip((90, 160, 230), (255, 110 + k * 15, 40)))
            col = tuple(int(c * (1 - renew) + c2 * renew) for c, c2 in zip(col, (255, 205, 140)))
            amp = 6 + 10 * fire
            pts = [(x, y0 + amp * math.sin(x / (60 + k * 8) + t * (1 + k * 0.15 + fire * 2) + k)) for x in range(0, W + 1, 12)]
            al = int((150 - k * 18) * (max(keep, renew) if sea is not None else 1))
            d.line(pts, fill=col + (max(0, al),), width=3)
            if fire > 0.3:
                g.line(pts, fill=(255, 90, 30, int(110 * fire * keep)), width=10)
        d.line((0, HORIZON, W, HORIZON), fill=(180, 190, 240, 140), width=2)

        # --- les bêtes rassemblées : des lucioles qui convergent vers le centre
        b = self.since("betes", t)
        if b is not None:
            for x0, y0, delay in self.beasts:
                k = _e((b - delay) / 4)
                x = x0 + (W / 2 + (x0 - W / 2) * 0.08 - x0) * k
                y = y0 + (HORIZON - 30 - y0) * k
                a = int(220 * min(1, (b - delay) * 2) * keep) if b > delay else 0
                if a > 0:
                    g.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 220, 140, a))
                    d.ellipse((x - 2.5, y - 2.5, x + 2.5, y + 2.5), fill=(255, 240, 200, a))

        # --- les âmes réunies : des paires de lumières qui se rejoignent
        a_ = self.since("ames", t)
        if a_ is not None:
            for x, y, ph in self.souls:
                k = _e(a_ / 3)
                off = 70 * (1 - k)
                yy = y - 30 * a_ ** 0.5
                al = int(230 * _e(a_ / 1) * keep)
                for sgn in (-1, 1):
                    px = x + sgn * off + 6 * math.sin(t * 2 + ph)
                    g.ellipse((px - 14, yy - 14, px + 14, yy + 14), fill=(190, 200, 255, al))
                    d.ellipse((px - 5, yy - 5, px + 5, yy + 5), fill=(240, 245, 255, al))

        # --- une petite lumière douce qui monte, seule
        li = self.since("lumiere", t)
        if li is not None:
            y = HORIZON - 20 - 90 * li
            al = int(255 * _e(li / 1.5) * keep * (1 - _e((li - 6) / 3)))
            if y > 300 and al > 0:
                g.ellipse((W / 2 - 30, y - 30, W / 2 + 30, y + 30), fill=(240, 240, 255, al))
                d.ellipse((W / 2 - 7, y - 7, W / 2 + 7, y + 7), fill=(255, 255, 255, al))

        # --- tombes / terre bouleversée : le sol se fissure de lumière
        for name in ("tombes", "terre"):
            tb = self.since(name, t)
            if tb is not None:
                k = _e(tb / 2.5) * keep
                for j in range(7):
                    x0 = 110 + j * 145
                    shake = 4 * math.sin(t * 25 + j) * (1 - _e(tb / 4))
                    pts = [(x0 + shake, HORIZON), (x0 + 18 + shake, HORIZON + 40 * k), (x0 - 10, HORIZON + 80 * k), (x0 + 12, HORIZON + 130 * k)]
                    g.line(pts, fill=(255, 220, 160, int(200 * k)), width=8)
                    d.line(pts, fill=(255, 245, 220, int(240 * k)), width=2)

        # --- feuilles déployées : des pages lumineuses qui s'ouvrent dans le ciel
        fe = self.since("feuilles", t)
        if fe is not None:
            for x, y, rot, delay in self.pages_:
                k = _e((fe - delay) / 1.5)
                if k <= 0:
                    continue
                wdt, hgt = 110 * k, 70
                yy = y - 8 * (fe - delay)
                al = int(220 * keep * k)
                pts = [(x, yy), (x + wdt, yy + rot * 20), (x + wdt, yy + hgt + rot * 20), (x, yy + hgt), (x, yy)]
                g.line(pts, fill=(255, 235, 190, al), width=8)
                d.line(pts, fill=(255, 245, 225, al), width=2)
                for r_ in range(3):
                    ly = yy + 18 + r_ * 17
                    d.line((x + 12, ly, x + 12 + (wdt - 24) * 0.9, ly + rot * 20 * 0.3), fill=(255, 245, 225, al // 2), width=2)

        # --- fournaise attisée : braises qui montent du bas
        en = self.since("enfer", t)
        if en is not None:
            k = _e(en / 2) * keep
            for x, ph, sp, r in self.embers:
                y = H - ((t * sp + ph * 1000) % 700)
                g.ellipse((x - r * 2, y - r * 2, x + r * 2, y + r * 2), fill=(255, 90, 30, int(150 * k)))
                d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 170, 80, int(230 * k)))

        # --- paradis rapproché : lanternes dorées qui descendent doucement d'en haut
        pa = self.since("paradis", t)
        if pa is not None:
            for x, ln, ph in self.lanterns:
                k = _e(pa / 3) * keep
                L = (ln + 80) * k + 6 * math.sin(t + ph)
                al = int(255 * k)
                d.line((x, 0, x, L), fill=(230, 210, 160, al // 2), width=2)
                g.ellipse((x - 34, L - 4, x + 34, L + 64), fill=(255, 200, 100, al // 2))
                d.ellipse((x - 20, L, x + 20, L + 52), fill=(255, 210, 120, al))
                d.ellipse((x - 9, L + 12, x + 9, L + 40), fill=(255, 248, 220, al))

        # --- « chaque âme saura » : tout s'efface, il reste un seul point de lumière qui pulse
        if bilan is not None:
            k = _e(bilan / 2) * (1 - (_e(nuit / 3) if nuit is not None else 0))
            r = 10 + 4 * math.sin(t * 2.5)
            g.ellipse((W / 2 - r * 5, 1230 - r * 5, W / 2 + r * 5, 1230 + r * 5), fill=(255, 255, 255, int(160 * k)))
            d.ellipse((W / 2 - r, 1230 - r, W / 2 + r, 1230 + r), fill=(255, 255, 255, int(255 * k)))

        gsmall = glow.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(5)).resize((W, H))
        img = ImageChops.add(img, gsmall)
        img = ImageChops.add(img, gsmall).convert("RGBA")
        # léger voile sombre derrière le texte pour la lisibilité
        img.alpha_composite(self._veil())
        return img

    def _veil(self):
        if not hasattr(self, "veil"):
            y = np.arange(H, dtype=np.float32)
            a = np.clip(1 - np.abs(y - 640) / 520, 0, 1) * 110
            arr = np.zeros((H, 1, 4), np.uint8)
            arr[:, 0, 3] = a.astype(np.uint8)
            self.veil = Image.fromarray(arr, "RGBA").resize((W, H))
        return self.veil
