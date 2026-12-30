#!/usr/bin/env python3
"""Modèle « billes » (30/12/2026, demandé par Yanis) pour le haut des vidéos Coran :
billes de verre brillantes dans un cercle à double anneau blanc, DEUX barres métalliques qui
tournent en sens opposés ; une seule bille au départ, lancée au hasard ; chaque bille écrasée
par une barre en fait naître de nouvelles, jusqu'à remplir le cercle au maximum. Ensuite les
billes dessinent des motifs (spirale arc-en-ciel, fleur, soleil, anneaux…), se dispersent
d'un coup, puis forment un nouveau motif.

Tout est calculé à l'avance (physique numba, pas fixe 1/240 s) à la création, puis frame(t)
dessine l'image. Aucune image reprise d'un autre compte.
"""
import colorsys
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

try:
    from numba import njit
except ImportError:  # secours (beaucoup plus lent)
    def njit(*a, **k):
        def deco(f):
            return f
        return deco(a[0]) if a and callable(a[0]) else deco

DT = 1.0 / 240
RB = 0.036  # rayon des billes (rayon du cercle = 1)
NMAX = 640  # cercle rempli au maximum (au-delà les billes « bouillonnent » et le motif se brouille)
ARM_L, ARM_W = 0.99, 0.03
ARM_L2 = 0.72  # 2e barre plus courte : les billes coincées entre les deux peuvent s'échapper par le bout
CYCLE = 23.0  # un motif toutes les 23 s


def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def phase(t):
    """(omega, gravité, échelle du rayon, numéro de cycle, temps dans le cycle)."""
    k = int(t // CYCLE)
    u = t - k * CYCLE
    om, g, rs = 1.5, 2.4, 1.0
    if k >= 1 and u < 7.5:  # dispersion au début de chaque nouveau cycle
        rs = 1.0 - 0.4 * smooth(u / 0.35) if u < 3.5 else 0.6 + 0.4 * smooth((u - 3.5) / 4.0)
        g = 0.0 if u < 3.5 else 2.4 * smooth((u - 3.5) / 1.5)
        om = 3.2 * smooth(u / 0.6) if u < 3.5 else 3.2 + (1.5 - 3.2) * smooth((u - 3.5) / 4.0)
    if u >= 15.0:  # les barres ralentissent puis s'arrêtent : le motif apparaît
        om = 1.5 * (1 - smooth((u - 15.0) / 2.5))
    return om, g, rs, k, u


def allowed(t):
    return int(min(NMAX, 1 + (NMAX - 1) * min(1.0, t / 13.0) ** 2.0))


@njit(cache=True)
def _step(pos, prev, n, r, g, a1, a2, dt, hit, om):
    # barres arrêtées : frottement fort, les billes se posent et le motif reste net
    damp = 0.9995 if abs(om) > 0.3 else 0.9995 - 0.015 * (1 - abs(om) / 0.3)
    for i in range(n):
        vx = (pos[i, 0] - prev[i, 0]) * damp
        vy = (pos[i, 1] - prev[i, 1]) * damp
        sp = math.sqrt(vx * vx + vy * vy)
        mx = 0.6 * r
        if sp > mx:
            vx *= mx / sp
            vy *= mx / sp
        prev[i, 0] = pos[i, 0]
        prev[i, 1] = pos[i, 1]
        pos[i, 0] += vx
        pos[i, 1] += vy + g * dt * dt
    d2 = 2 * r
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[i, 0] - pos[j, 0]
            if dx > d2 or dx < -d2:
                continue
            dy = pos[i, 1] - pos[j, 1]
            if dy > d2 or dy < -d2:
                continue
            dd = dx * dx + dy * dy
            if dd < d2 * d2 and dd > 1e-12:
                d = math.sqrt(dd)
                ov = (d2 - d) * 0.5 * 0.8
                pos[i, 0] += dx / d * ov
                pos[i, 1] += dy / d * ov
                pos[j, 0] -= dx / d * ov
                pos[j, 1] -= dy / d * ov
    keep = 1.0 - min(1.0, abs(om) / 0.5)  # barre arrêtée : elle bloque comme un mur, sans relancer les billes
    for i in range(n):
        hit[i] = 0
        nc = 0
        for b in range(2):
            aa = a1 if b == 0 else a2
            Lb = 0.99 if b == 0 else 0.72
            ux = math.cos(aa)
            uy = math.sin(aa)
            t = pos[i, 0] * ux + pos[i, 1] * uy
            lim = r + 0.03
            if t <= Lb and t >= 0.0:
                # côté de la barre : celui d'où vient la bille (jamais à travers la barre)
                sn = -pos[i, 0] * uy + pos[i, 1] * ux
                sp = -prev[i, 0] * uy + prev[i, 1] * ux
                side = 1.0 if sp >= 0 else -1.0
                if sn * side < lim:
                    if lim - sn * side > 0.004 * r:
                        hit[i] = 1
                    dlt = side * lim - sn
                    cx_ = -uy * dlt
                    cy_ = ux * dlt
                    pos[i, 0] += cx_
                    pos[i, 1] += cy_
                    prev[i, 0] += cx_ * keep
                    prev[i, 1] += cy_ * keep
                    nc += 1
            else:  # bouts arrondis
                tt = min(max(t, 0.0), Lb)
                dx = pos[i, 0] - tt * ux
                dy = pos[i, 1] - tt * uy
                d = math.sqrt(dx * dx + dy * dy) + 1e-12
                if d < lim:
                    if lim - d > 0.004 * r:
                        hit[i] = 1
                    pos[i, 0] += dx / d * (lim - d)
                    pos[i, 1] += dy / d * (lim - d)
        if nc == 2:  # bille coincée entre les deux barres : on lui retire sa vitesse
            prev[i, 0] = pos[i, 0]
            prev[i, 1] = pos[i, 1]
        dd = math.sqrt(pos[i, 0] ** 2 + pos[i, 1] ** 2) + 1e-12
        if dd > 1.0 - r:
            k = (1.0 - r) / dd
            pos[i, 0] *= k
            pos[i, 1] *= k


PATTERNS = ("spirale", "fleur", "soleil", "anneaux", "spirale2")


def pattern_hue(name, p):
    th = np.arctan2(p[:, 1], p[:, 0])
    rr = np.linalg.norm(p, axis=1)
    if name == "spirale":
        return (th / (2 * np.pi) * 2 + rr * 1.6) % 1.0
    if name == "spirale2":
        return (-th / (2 * np.pi) * 3 + rr * 1.2) % 1.0
    if name == "fleur":
        f = rr * (1 + 0.22 * np.cos(6 * th)) + 0.06 * np.cos(12 * th) * rr
        return (f * 2.4 + 0.55) % 1.0
    if name == "soleil":
        return (th / (2 * np.pi) * 4 + 0.15 * np.sin(rr * 9)) % 1.0
    return (rr * 3.0 + 0.08 * np.cos(4 * th)) % 1.0  # anneaux


def marble_sprite(rgb, rad):
    """Bille de verre brillante vue de dessus (ombre douce, reflet, lueur interne)."""
    k = 4
    s = int(math.ceil(rad * 2 + 6))
    big = s * k
    c = big / 2
    rr = rad * k
    yy, xx = np.mgrid[0:big, 0:big].astype(np.float32)
    dx, dy = (xx - c) / rr, (yy - c) / rr
    d2 = dx * dx + dy * dy
    inside = d2 <= 1.0
    sh = np.clip(1.25 - np.sqrt((dx - 0.18) ** 2 + (dy - 0.28) ** 2), 0, 1) ** 2 * 0.55
    z = np.sqrt(np.clip(1 - d2, 0, 1))
    base = np.array(rgb, np.float32) / 255.0
    L = np.array([-0.45, -0.55, 0.70])
    L /= np.linalg.norm(L)
    ndl = np.clip(dx * L[0] + dy * L[1] + z * L[2], 0, 1)
    col = base[None, None, :] * (0.35 + 0.75 * ndl[..., None]) * (0.75 + 0.35 * z[..., None])
    rim = np.clip((np.sqrt(d2) - 0.82) / 0.18, 0, 1)[..., None]
    col = col * (1 - 0.35 * rim)
    gl = np.exp(-(((dx - 0.35) ** 2 + (dy - 0.40) ** 2) / 0.10))[..., None]
    col = col + gl * (base[None, None, :] * 0.6 + 0.25)
    sp = np.exp(-(((dx + 0.38) ** 2 + (dy + 0.42) ** 2) / 0.022))
    sp2 = np.exp(-(((dx - 0.30) ** 2 + (dy - 0.42) ** 2) / 0.006)) * 0.35
    col = np.clip(col + (sp + sp2)[..., None], 0, 1)
    alpha = np.where(inside, 1.0, sh)
    rgbv = np.where(inside[..., None], col, 0.0)
    arr = np.dstack([rgbv * 255, alpha * 255]).astype(np.uint8)
    return Image.fromarray(arr, "RGBA").resize((s, s), Image.LANCZOS)


class Billes:
    def __init__(self, W, H, cx, cy, R, palette="or", seed=1, fps=30, duree=120.0):
        self.W, self.H, self.cx, self.cy, self.R, self.fps = W, H, cx, cy, R, fps
        rng = np.random.default_rng(seed)
        nf = int(duree * fps) + 2
        sub = int(round(1.0 / (fps * DT)))
        pos = np.zeros((NMAX, 2))
        prev = np.zeros((NMAX, 2))
        hit = np.zeros(NMAX, np.int64)
        cool = np.zeros(NMAX)
        a0 = rng.uniform(0, 2 * math.pi)  # la première bille, lancée au hasard
        pos[0] = (0.5 * math.cos(a0), 0.5 * math.sin(a0))
        va = rng.uniform(0, 2 * math.pi)
        prev[0] = pos[0] - np.array([math.cos(va), math.sin(va)]) * 1.4 * DT
        n = 1
        a1, a2 = rng.uniform(0, 6.28), rng.uniform(0, 6.28)
        self.P = np.zeros((nf, NMAX, 2), np.float32)
        self.n = np.zeros(nf, np.int32)
        self.A = np.zeros((nf, 2))
        self.RS = np.zeros(nf)
        self.flash = []
        exploded = set()
        for f in range(nf):
            for s in range(sub):
                t = (f * sub + s) * DT
                om, g, rs, k, u = phase(t)
                if k >= 1 and k not in exploded:  # dispersion soudaine
                    exploded.add(k)
                    p = pos[:n]
                    d = np.linalg.norm(p, axis=1)[:, None] + 1e-6
                    rad = p / d
                    tan = np.stack([-rad[:, 1], rad[:, 0]], 1)
                    v = rad * rng.uniform(0.6, 1.6, (n, 1)) + tan * rng.uniform(-0.8, 0.8, (n, 1))
                    prev[:n] = pos[:n] - v * DT
                a1 += om * DT
                a2 -= om * 0.85 * DT  # la 2e barre tourne dans l'autre sens
                _step(pos, prev, n, RB * rs, g, a1, a2, DT, hit, om)
                if k == 0 and n < NMAX:  # multiplication par écrasement
                    cool[:n] -= DT
                    al = allowed(t)
                    for i in np.where((hit[:n] == 1) & (cool[:n] <= 0))[0]:
                        for _ in range(5):
                            if n >= al:
                                break
                            # la nouvelle bille naît à côté, seulement s'il y a de la place
                            # (sinon le cercle trop serré « bouillonne »)
                            for _try in range(4):
                                ang = rng.uniform(0, 2 * math.pi)
                                q = pos[i] + 2.05 * RB * np.array([math.cos(ang), math.sin(ang)])
                                if np.hypot(q[0], q[1]) > 1 - RB:
                                    continue
                                if np.min(np.hypot(pos[:n, 0] - q[0], pos[:n, 1] - q[1])) < 1.9 * RB:
                                    continue
                                pos[n] = q
                                prev[n] = q - (pos[i] - prev[i])
                                cool[n] = 0.2
                                n += 1
                                break
                        cool[i] = 0.08
                        self.flash.append((f, float(pos[i, 0]), float(pos[i, 1])))
                        if n >= al:
                            break
            self.P[f] = pos
            self.n[f] = n
            self.A[f] = (a1, a2)
            self.RS[f] = phase(f / fps)[2]
        # couleurs : motif du cycle k pris là où sont les billes à l'instant du motif
        ncyc = int(duree // CYCLE) + 1
        self.H = []
        for k in range(ncyc):
            fk = min(nf - 1, int((k * CYCLE + 19.0) * fps))
            self.H.append(pattern_hue(PATTERNS[k % len(PATTERNS)], self.P[fk].astype(np.float64)))
        self.fl_f = np.array([x[0] for x in self.flash] or [-10 ** 9])
        self.fl_xy = np.array([x[1:] for x in self.flash] or [(0.0, 0.0)])
        # décor : fond, double anneau blanc, barre métallique
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        r2 = ((x - cx) / (R * 1.9)) ** 2 + ((y - cy) / (R * 1.9)) ** 2
        tint = np.array([34, 22, 8] if palette != "nuit" else [8, 16, 40], np.float32)
        bg = Image.fromarray(np.clip(np.exp(-r2 * 1.4)[..., None] * tint + 0.5, 0, 255).astype(np.uint8), "RGB")
        kk = 3
        ring = Image.new("L", (W * kk, H * kk), 0)
        d = ImageDraw.Draw(ring)
        for rad, w in ((R + 2, 2.6), (R + 11, 4.2)):
            rr = rad * kk
            d.ellipse((cx * kk - rr - w * kk / 2, cy * kk - rr - w * kk / 2, cx * kk + rr + w * kk / 2, cy * kk + rr + w * kk / 2), outline=255, width=int(w * kk))
        self.ring_mask = ring.resize((W, H), Image.LANCZOS)
        glow = self.ring_mask.filter(ImageFilter.GaussianBlur(7))
        bg = Image.composite(Image.new("RGB", (W, H), (120, 120, 125)), bg, glow.point(lambda v: v * 0.35))
        self.bg = bg
        self.ring_rgb = Image.new("RGB", (W, H), (245, 245, 248))
        self.arm = self._arm()
        self.arm2 = self._arm(ARM_L2)
        self.NH = 64
        self.sizes = [RB * s_ * R for s_ in np.linspace(0.6, 1.0, 9)]
        self.spr = {}

    def _arm(self, Lr=ARM_L):
        k = 3
        R = self.R
        L, w = Lr * R, ARM_W * R
        side = int(2 * ARM_L * R + 6 * w) // 2 * 2
        big = side * k
        img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
        c = big / 2
        sh = Image.new("L", (big, big), 0)
        ImageDraw.Draw(sh).rounded_rectangle((c - w * k + 2 * k, c - w * k + 4 * k, c + L * k + w * k + 2 * k, c + w * k + 4 * k), radius=w * k, fill=150)
        img.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(4 * k)))
        bh, bl = int(2 * w * k), int((L + 2 * w) * k)
        yy = np.linspace(-1, 1, bh)[:, None]
        prof = 0.55 + 0.35 * np.cos(yy * 1.4) + 0.25 * np.exp(-((yy + 0.35) ** 2) / 0.02) - 0.18 * np.clip(yy, 0, 1)
        v = np.clip(prof + np.random.default_rng(3).normal(0, 0.02, (bh, 1)) + np.zeros((1, bl)), 0, 1.15)
        met = np.clip(np.dstack([v * 178, v * 184, v * 196, np.ones_like(v) * 255]), 0, 255).astype(np.uint8)
        mask = Image.new("L", (bl, bh), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, bl - 1, bh - 1), radius=bh // 2, fill=255)
        img.paste(Image.fromarray(met, "RGBA"), (int(c - w * k), int(c - w * k)), mask)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((c - w * k, c - w * k, c - w * k + bl, c - w * k + bh), radius=bh // 2, outline=(225, 228, 235, 255), width=k)
        for rr, col in ((w * 1.25, (120, 124, 132)), (w * 0.95, (205, 208, 215)), (w * 0.38, (70, 72, 78))):
            d.ellipse((c - rr * k, c - rr * k, c + rr * k, c + rr * k), fill=col + (255,))
        return img.resize((side, side), Image.LANCZOS)

    def _sprite(self, hb, sb):
        key = (hb, sb)
        if key not in self.spr:
            r, g, b = colorsys.hsv_to_rgb(hb / self.NH, 0.78, 1.0)
            self.spr[key] = marble_sprite((r * 255, g * 255, b * 255), self.sizes[sb])
        return self.spr[key]

    def frame(self, t):
        f = min(len(self.n) - 1, int(round(t * self.fps)))
        n = int(self.n[f])
        p = self.P[f, :n]
        k = int(t // CYCLE)
        u = t - k * CYCLE
        h = self.H[min(k, len(self.H) - 1)][:n]
        if k >= 1 and u < 5.0:  # les couleurs passent doucement au motif suivant pendant la dispersion
            h0 = self.H[k - 1][:n]
            dd = ((h - h0 + 0.5) % 1.0) - 0.5
            h = (h0 + dd * smooth((u - 0.5) / 4.5)) % 1.0
        hb = np.round(h * self.NH).astype(int) % self.NH
        sb = int(min(8, max(0, round((self.RS[f] - 0.6) / 0.4 * 8))))
        img = self.bg.copy()
        X = self.cx + p[:, 0] * self.R
        Y = self.cy + p[:, 1] * self.R
        for i in np.argsort(Y):
            s = self._sprite(hb[i], sb)
            hs = s.size[0] / 2
            img.paste(s, (int(X[i] - hs), int(Y[i] - hs)), s)
        for aa, arm in ((self.A[f][1], self.arm2), (self.A[f][0], self.arm)):
            rot = arm.rotate(-math.degrees(aa), resample=Image.BICUBIC)
            img.paste(rot, (int(self.cx - rot.size[0] / 2), int(self.cy - rot.size[1] / 2)), rot)
        fd = ImageDraw.Draw(img, "RGBA")
        lo = np.searchsorted(self.fl_f, f - int(0.3 * self.fps))
        hi = np.searchsorted(self.fl_f, f, side="right")
        for j in range(lo, hi):
            age = (f - self.fl_f[j]) / (0.3 * self.fps)
            x, y = self.cx + self.fl_xy[j][0] * self.R, self.cy + self.fl_xy[j][1] * self.R
            rr = RB * self.R * (1.0 + 2.4 * age)
            fd.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(255, 255, 255, int(230 * (1 - age))), width=2)
        img.paste(self.ring_rgb, (0, 0), self.ring_mask)
        return img.convert("RGBA")
