#!/usr/bin/env python3
"""Fond « satisfaisant » (30/12/2026, demande de Yanis) : petites simulations physiques
originales (billes dans un cercle, sur fond noir), calculées ici image par image.
Aucune vidéo reprise d'un autre compte, aucune personne, aucun texte.

Scènes :
  ecraser  : (30/12, demandé par Yanis) une barre tourne dans le cercle ; une seule boule au départ,
             chaque boule écrasée par la barre en fait naître une nouvelle, petit à petit, jusqu'à
             remplir le cercle de couleurs ; puis tout se vide et recommence
  moulin   : des billes tombent dans le cercle et sont brassées par 3 pales courbes qui tournent
  anneaux  : une bille rebondit dans des anneaux qui tournent ; elle s'échappe par l'ouverture
             et l'anneau éclate en morceaux, puis tout recommence
  sablier  : deux cônes ; les boules arrivent une à une et s'empilent par couches de couleurs ;
             quand c'est plein, le sablier se retourne et les boules coulent par le milieu
  engrenages : couronne dentée + 3 roues dentées qui tournent ; chaque boule écrasée par une dent
             en fait naître une nouvelle (petites boules couleur sable)
  spirale  : une spirale tourne ; les boules naissent au centre et sont poussées vers l'extérieur
  grandir  : une bille rebondit et grandit un peu à chaque rebond, en laissant des cercles fins

Utilisation : bg = Satisfaisant(W, H, cx, cy, R, scene, palette, seed) ; bg.frame(t) -> image RGBA
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SCENES = ("billes", "ecraser", "sablier", "engrenages", "spirale", "moulin", "anneaux", "grandir")
# 30/12 (Yanis) : modèles qui tournent d'une vidéo à l'autre (jamais deux pareils de suite)
ROTATION = ("billes", "sablier", "engrenages", "spirale")  # « billes » : coran/billes.py (2 barres, billes de verre)
PALETTES = {
    # fond doré (par défaut) : billes or, ambre, crème, sable
    "or": [(242, 198, 112), (226, 150, 70), (250, 236, 205), (205, 120, 60), (255, 214, 150)],
    # fond nuit (Jugement, mort) : bleus, sarcelle, blanc bleuté
    "nuit": [(90, 150, 255), (60, 200, 210), (190, 215, 255), (40, 110, 220), (120, 235, 230)],
}
SS = 2  # suréchantillonnage (bords lisses)


class Satisfaisant:
    def __init__(self, W, H, cx, cy, R, scene="moulin", palette="or", seed=1, fps=30):
        self.W, self.H, self.cx, self.cy, self.R = W, H, cx, cy, R
        self.scene = scene if scene in SCENES else "billes"
        if self.scene == "billes":
            import os, sys
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            from billes import Billes
            self.impl = Billes(W, H, cx, cy, R, palette, seed, fps)
            return
        self.cols = PALETTES.get(palette, PALETTES["or"])
        self.rng = np.random.default_rng(seed)
        self.t = 0.0
        self.dt = 1.0 / (fps * 4)  # 4 pas de calcul par image
        self.S = int(2 * R + 40)  # carré de dessin (coordonnées locales, centre = S/2)
        # fond noir + très léger halo autour du cercle
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        r2 = ((x - cx) / (R * 1.9)) ** 2 + ((y - cy) / (R * 1.9)) ** 2
        tint = np.array([60, 36, 10] if palette != "nuit" else [14, 26, 60], np.float32)
        self.base = Image.fromarray(np.clip(np.exp(-r2 * 1.4)[..., None] * tint + 0.5, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
        getattr(self, "_init_" + self.scene)()

    # ------------------------------------------------------------------ ecraser
    def _init_ecraser(self):
        R = self.R
        self.br = R * 0.046
        self.Nmax = 360
        self.T_fill = 45.0  # secondes pour remplir le cercle
        self.omega = 2.0
        self.ang = -math.pi / 2
        self.bw = R * 0.03  # demi-largeur de la barre
        self.L = R * 0.93
        self._reset_ecraser()

    def _reset_ecraser(self):
        R = self.R
        self.start = self.t
        self.p = np.array([[0.25 * R, 0.6 * R]])
        self.pp = self.p.copy()
        self.cool = np.zeros(1)
        self.hue = [self.rng.uniform(0, 1)]
        self.h0 = self.hue[0]
        self.flash = []  # (x, y, âge)
        self.full_at = None
        self.fade = None

    def _hsv(self, h):
        import colorsys
        r, g, b = colorsys.hsv_to_rgb(h % 1.0, 0.62, 1.0)
        return (int(r * 255), int(g * 255), int(b * 255))

    def _step_ecraser(self, dt):
        R, r = self.R, self.br
        self.ang += self.omega * dt
        el = self.t - self.start
        if self.fade is not None:
            self.fade += dt
            if self.fade > 1.6:
                self._reset_ecraser()
            return
        g = np.array([0, 2.0 * R])
        v = (self.p - self.pp) * 0.992
        self.pp = self.p.copy()
        self.p = self.p + v + g * dt * dt
        self.cool -= dt
        u = np.array([math.cos(self.ang), math.sin(self.ang)])
        hit = np.zeros(len(self.p), bool)
        for it in range(3):
            if len(self.p) > 1:
                d = self.p[:, None, :] - self.p[None, :, :]
                dist = np.sqrt((d ** 2).sum(-1)) + np.eye(len(self.p)) * 1e9
                ov = np.clip(2 * r - dist, 0, None)
                self.p += ((d / dist[..., None]) * (ov[..., None] * 0.5)).sum(1)
            # barre (masse infinie)
            tt = np.clip(self.p @ u, 0, self.L)
            q = tt[:, None] * u[None, :]
            dv = self.p - q
            dist = np.sqrt((dv ** 2).sum(-1)) + 1e-9
            ov = np.clip(r + self.bw - dist, 0, None)
            if it == 0:
                hit |= ov > 0.01 * r
            self.p += (dv / dist[:, None]) * ov[:, None]
            dd = np.sqrt((self.p ** 2).sum(-1)) + 1e-9
            out = dd > R - r
            self.p[out] *= ((R - r) / dd[out])[:, None]
        # boules écrasées -> une nouvelle boule naît (rythme limité : le cercle se remplit petit à petit)
        allowed = 1 + (self.Nmax - 1) * min(1.0, el / self.T_fill) ** 1.5
        for i in np.where(hit & (self.cool <= 0))[0]:
            if len(self.p) >= allowed:
                break
            off = self.rng.normal(0, 0.3 * r, 2)
            self.p = np.vstack([self.p, self.p[i] + off])
            self.pp = np.vstack([self.pp, self.pp[i] + off])
            self.cool[i] = 0.25
            self.cool = np.append(self.cool, 0.4)
            self.hue.append(self.h0 + len(self.hue) / 140.0)
            self.flash.append([self.p[i][0], self.p[i][1], 0.0])
        self.flash = [[x, y, a + dt] for x, y, a in self.flash if a + dt < 0.35]
        if self.full_at is None and len(self.p) >= self.Nmax:
            self.full_at = self.t
        if self.full_at is not None and self.t - self.full_at > 14:
            self.fade = 0.0

    def _draw_ecraser(self, d, k):
        o = self.S / 2
        a = 1.0 if self.fade is None else max(0.0, 1 - self.fade / 1.2)
        r = self.br * k
        for (x, y), h in zip(self.p, self.hue):
            X, Y = (x + o) * k, (y + o) * k
            col = self._hsv(h)
            d.ellipse((X - r, Y - r, X + r, Y + r), fill=col + (int(255 * a),))
            hl = r * 0.36
            d.ellipse((X - r * 0.42 - hl / 2, Y - r * 0.42 - hl / 2, X - r * 0.42 + hl / 2, Y - r * 0.42 + hl / 2),
                      fill=(255, 255, 255, int(140 * a)))
        for x, y, age in self.flash:
            X, Y = (x + o) * k, (y + o) * k
            rr = r * (1 + 2.2 * age / 0.35)
            d.ellipse((X - rr, Y - rr, X + rr, Y + rr), outline=(255, 255, 255, int(200 * (1 - age / 0.35))), width=int(2 * k))
        # la barre
        u = (math.cos(self.ang), math.sin(self.ang))
        w = 2 * self.bw * k
        x0, y0 = o * k, o * k
        x1, y1 = (o + u[0] * self.L) * k, (o + u[1] * self.L) * k
        d.line((x0, y0, x1, y1), fill=(165, 165, 172), width=int(w))
        for X, Y in ((x0, y0), (x1, y1)):
            d.ellipse((X - w / 2, Y - w / 2, X + w / 2, Y + w / 2), fill=(165, 165, 172))
        d.line((x0, y0, x1, y1), fill=(205, 205, 210), width=max(1, int(w * 0.25)))
        d.ellipse((x0 - w * 0.35, y0 - w * 0.35, x0 + w * 0.35, y0 + w * 0.35), fill=(90, 90, 96))

    # ------------------------------------------------------------------ moulin
    def _init_moulin(self):
        R = self.R
        self.N = 190
        self.br = R * 0.042  # rayon des billes
        self.p = np.zeros((0, 2))
        self.pp = np.zeros((0, 2))
        self.bc = []
        self.next_drop = 0.0
        self.omega = 0.9  # rad/s
        self.ang = 0.0
        # 3 pales courbes, du centre jusqu'au bord, échantillonnées en petits disques
        arcs = []
        for k in range(3):
            a0 = k * 2 * math.pi / 3
            for u in np.linspace(0.10, 0.86, 34):
                th = a0 + 1.1 * u
                arcs.append((u * R * math.cos(th), u * R * math.sin(th)))
        self.blade = np.array(arcs)
        self.bth = R * 0.022  # demi-épaisseur des pales

    def _step_moulin(self, dt):
        R = self.R
        if len(self.p) < self.N and self.t >= self.next_drop:
            x = self.rng.uniform(-0.25, 0.25) * R
            pos = np.array([[x, -0.88 * R]])
            self.p = np.vstack([self.p, pos])
            self.pp = np.vstack([self.pp, pos - np.array([[0, 0.6 * dt * R]])])
            self.bc.append(self.cols[len(self.bc) % len(self.cols)])
            self.next_drop = self.t + 0.07
        self.ang += self.omega * dt
        if not len(self.p):
            return
        g = np.array([0, 2.2 * R])
        v = (self.p - self.pp) * 0.995
        self.pp = self.p.copy()
        self.p = self.p + v + g * dt * dt
        c, s = math.cos(self.ang), math.sin(self.ang)
        bl = self.blade @ np.array([[c, s], [-s, c]])
        r = self.br
        for _ in range(3):
            # billes entre elles
            d = self.p[:, None, :] - self.p[None, :, :]
            dist = np.sqrt((d ** 2).sum(-1)) + np.eye(len(self.p)) * 1e9
            ov = np.clip(2 * r - dist, 0, None)
            push = (d / dist[..., None]) * (ov[..., None] * 0.5)
            self.p += push.sum(1)
            # pales (masse infinie)
            d = self.p[:, None, :] - bl[None, :, :]
            dist = np.sqrt((d ** 2).sum(-1)) + 1e-9
            ov = np.clip(r + self.bth - dist, 0, None)
            self.p += ((d / dist[..., None]) * ov[..., None]).sum(1)
            # bord du cercle
            dd = np.sqrt((self.p ** 2).sum(-1)) + 1e-9
            out = dd > R - r
            self.p[out] *= ((R - r) / dd[out])[:, None]

    def _draw_moulin(self, d, k):
        c, s = math.cos(self.ang), math.sin(self.ang)
        bl = self.blade @ np.array([[c, s], [-s, c]])
        o = self.S / 2
        w = int(2 * self.bth * k)
        for i in range(3):
            pts = [((x + o) * k, (y + o) * k) for x, y in bl[i * 34:(i + 1) * 34]]
            d.line(pts, fill=(150, 150, 158), width=w, joint="curve")
            for x, y in (pts[0], pts[-1]):
                d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=(150, 150, 158))
        d.ellipse(((o - 10) * k, (o - 10) * k, (o + 10) * k, (o + 10) * k), fill=(190, 190, 196))
        r = self.br * k
        for (x, y), col in zip(self.p, self.bc):
            X, Y = (x + o) * k, (y + o) * k
            d.ellipse((X - r, Y - r, X + r, Y + r), fill=col)
            hl = r * 0.38
            d.ellipse((X - r * 0.45 - hl / 2, Y - r * 0.45 - hl / 2, X - r * 0.45 + hl / 2, Y - r * 0.45 + hl / 2), fill=(255, 255, 255, 150))

    # ------------------------------------------------------------------ anneaux
    def _init_anneaux(self):
        self.br = self.R * 0.035
        self._new_rings()
        self.frag = []  # morceaux d'anneaux qui tombent : [x, y, vx, vy, age, col, a0, a1, rr]

    def _new_rings(self):
        R = self.R
        n = 6
        self.rings = []
        for i in range(n):
            rr = R * (0.26 + 0.66 * i / (n - 1))
            sp = (0.9 - 0.06 * i) * (1 if i % 2 == 0 else -1)
            self.rings.append(dict(r=rr, ang=self.rng.uniform(0, 6.28), sp=sp, gap=0.95 - 0.06 * i,
                                   col=self.cols[i % len(self.cols)], alive=True))
        self.bp = np.array([0.0, 0.0])
        a = self.rng.uniform(0, 6.28)
        self.bv = np.array([math.cos(a), math.sin(a)]) * R * 0.9
        self.reset_at = None

    def _step_anneaux(self, dt):
        R = self.R
        for rg in self.rings:
            rg["ang"] += rg["sp"] * dt
        g = np.array([0, 1.1 * R])
        self.bv = self.bv + g * dt
        sp = np.linalg.norm(self.bv)
        lo, hi = 1.1 * R, 2.0 * R  # la bille ne s'arrête jamais
        if sp < lo or sp > hi:
            self.bv *= min(max(sp, lo), hi) / (sp + 1e-9)
        self.bp = self.bp + self.bv * dt
        r = self.br
        dist = np.linalg.norm(self.bp) + 1e-9
        n = self.bp / dist
        for rg in self.rings:
            if not rg["alive"]:
                continue
            th = R * 0.012
            if dist < rg["r"] + r + th and dist > rg["r"] - r - th:
                ang = (math.atan2(n[1], n[0]) - rg["ang"]) % (2 * math.pi)
                in_gap = ang < rg["gap"]
                if in_gap:
                    if dist > rg["r"]:  # elle est passée : l'anneau éclate
                        rg["alive"] = False
                        self._burst(rg)
                elif dist < rg["r"]:
                    if np.dot(self.bv, n) > 0:
                        self.bv = self.bv - 2 * np.dot(self.bv, n) * n
                    self.bp = n * (rg["r"] - r - th)
                else:
                    if np.dot(self.bv, n) < 0:
                        self.bv = self.bv - 2 * np.dot(self.bv, n) * n
                    self.bp = n * (rg["r"] + r + th)
                break
        dist = np.linalg.norm(self.bp)
        if dist > R - r:  # bord extérieur
            n = self.bp / dist
            if np.dot(self.bv, n) > 0:
                self.bv = self.bv - 2 * np.dot(self.bv, n) * n
            self.bp = n * (R - r)
        if self.reset_at is None and not any(rg["alive"] for rg in self.rings):
            self.reset_at = self.t + 1.5
        if self.reset_at is not None and self.t >= self.reset_at:
            self._new_rings()
        for f in self.frag:
            f[3] += 1.6 * R * dt
            f[0] += f[2] * dt
            f[1] += f[3] * dt
            f[4] += dt
        self.frag = [f for f in self.frag if f[4] < 1.6]

    def _burst(self, rg):
        n = 18
        for i in range(n):
            a0 = rg["ang"] + rg["gap"] + i * (2 * math.pi - rg["gap"]) / n
            a1 = a0 + (2 * math.pi - rg["gap"]) / n * 0.8
            am = (a0 + a1) / 2
            x, y = rg["r"] * math.cos(am), rg["r"] * math.sin(am)
            v = self.R * self.rng.uniform(0.3, 0.7)
            self.frag.append([x, y, math.cos(am) * v, math.sin(am) * v - 0.3 * self.R, 0.0, rg["col"], a0 - am, a1 - am, rg["r"]])

    def _draw_anneaux(self, d, k):
        o = self.S / 2
        w = max(2, int(self.R * 0.024 * k))
        for rg in self.rings:
            if not rg["alive"]:
                continue
            rr = rg["r"] * k
            a0 = math.degrees(rg["ang"] + rg["gap"])
            a1 = math.degrees(rg["ang"] + 2 * math.pi)
            d.arc((o * k - rr, o * k - rr, o * k + rr, o * k + rr), a0, a1, fill=rg["col"], width=w)
        for x, y, vx, vy, age, col, da0, da1, rr in self.frag:
            a = max(0.0, 1 - age / 1.6)
            am = math.atan2(y, x)
            # petit arc qui garde sa courbure, centré sur sa position actuelle
            ccx, ccy = (x - rr * math.cos(am) + o) * k, (y - rr * math.sin(am) + o) * k
            R_ = rr * k
            d.arc((ccx - R_, ccy - R_, ccx + R_, ccy + R_), math.degrees(am + da0), math.degrees(am + da1),
                  fill=col + (int(255 * a),), width=w)
        r = self.br * k
        X, Y = (self.bp[0] + o) * k, (self.bp[1] + o) * k
        d.ellipse((X - r, Y - r, X + r, Y + r), fill=(255, 255, 255))

    # ------------------------------------------------------------------ grandir
    def _init_grandir(self):
        self._new_grow()

    def _new_grow(self):
        R = self.R
        self.br = R * 0.05
        self.bp = np.array([self.rng.uniform(-0.2, 0.2) * R, -0.3 * R])
        a = self.rng.uniform(0, 6.28)
        self.bv = np.array([math.cos(a), math.sin(a)]) * R * 1.0
        self.trail = []  # cercles laissés à chaque rebond
        self.ci = 0
        self.fade = None

    def _step_grandir(self, dt):
        R = self.R
        if self.fade is not None:
            self.fade += dt
            if self.fade > 1.2:
                self._new_grow()
            return
        self.bv = self.bv + np.array([0, 1.3 * R]) * dt
        sp = np.linalg.norm(self.bv)
        lo = 1.5 * R
        if sp < lo:
            self.bv *= lo / (sp + 1e-9)
        self.bp = self.bp + self.bv * dt
        dist = np.linalg.norm(self.bp) + 1e-9
        if dist > R - self.br:
            n = self.bp / dist
            if np.dot(self.bv, n) > 0:
                self.bv = self.bv - 2 * np.dot(self.bv, n) * n
            self.trail.append((self.bp[0], self.bp[1], self.br, self.cols[self.ci % len(self.cols)]))
            self.trail = self.trail[-40:]
            self.ci += 1
            self.br += R * 0.022
            self.bp = n * (R - self.br)
            if self.br > R * 0.8:
                self.fade = 0.0

    def _draw_grandir(self, d, k):
        o = self.S / 2
        a = 1.0 if self.fade is None else max(0.0, 1 - self.fade / 1.2)
        for i, (x, y, r, col) in enumerate(self.trail):
            X, Y, rr = (x + o) * k, (y + o) * k, r * k
            al = int(a * 90 * (0.4 + 0.6 * (i + 1) / len(self.trail)))
            d.ellipse((X - rr, Y - rr, X + rr, Y + rr), outline=col + (al,), width=max(2, int(1.5 * k)))
        col = self.cols[self.ci % len(self.cols)]
        X, Y, rr = (self.bp[0] + o) * k, (self.bp[1] + o) * k, self.br * k
        d.ellipse((X - rr, Y - rr, X + rr, Y + rr), fill=col + (int(255 * a),))

    # ------------------------------------------------------------------ moteur commun (boules)
    def _eng_init(self, br, Nmax, T_fill):
        self.br, self.Nmax, self.T_fill = br, Nmax, T_fill
        self._eng_reset()

    def _eng_reset(self):
        self.p = np.zeros((0, 2))
        self.pp = np.zeros((0, 2))
        self.cool = np.zeros(0)
        self.bcol = []
        self.flash = []
        self.start = self.t
        self.full_at = None
        self.fade = None

    def _eng_add(self, pos, col, vel=(0.0, 0.0), flash=False):
        pos = np.asarray(pos, float)
        self.p = np.vstack([self.p, pos[None]])
        self.pp = np.vstack([self.pp, (pos - np.asarray(vel) * self.dt)[None]])
        self.cool = np.append(self.cool, 0.4)
        self.bcol.append(col)
        if flash:
            self.flash.append([pos[0], pos[1], 0.0])

    def _eng_crush(self, hit, colfn, per=2, cool=0.25):
        """30/12 (Yanis) : une bille ne se multiplie que lorsqu'elle est écrasée."""
        allowed = min(self.Nmax, self._eng_allowed())
        for i in np.where(hit & (self.cool <= 0))[0]:
            if len(self.p) >= allowed:
                break
            for _k in range(per):
                if len(self.p) >= allowed:
                    break
                self._eng_add(self.p[i] + self.rng.normal(0, 0.3 * self.br, 2), colfn(len(self.p)))
                self.cool[-1] = 0.3
            self.cool[i] = cool
            self.flash.append([self.p[i][0], self.p[i][1], 0.0])

    def _eng_allowed(self):
        el = self.t - self.start
        return 1 + (self.Nmax - 1) * min(1.0, el / self.T_fill) ** 1.5

    def _eng_physics(self, dt, obs, obs_r, wall_r=None, grav=2.0):
        """Verlet : billes entre elles, obstacles (petits disques de masse infinie), bord du cercle.
        Renvoie les billes poussées par un obstacle (pour « écraser »)."""
        R, r = self.R, self.br
        wall_r = R if wall_r is None else wall_r
        hit = np.zeros(len(self.p), bool)
        if not len(self.p):
            return hit
        v = (self.p - self.pp) * 0.992
        self.pp = self.p.copy()
        self.p = self.p + v + np.array([0, grav * R]) * dt * dt
        self.cool -= dt
        for it in range(3):
            if len(self.p) > 1:
                d = self.p[:, None, :] - self.p[None, :, :]
                dist = np.sqrt((d ** 2).sum(-1)) + np.eye(len(self.p)) * 1e9
                ov = np.clip(2 * r - dist, 0, None)
                self.p += ((d / dist[..., None]) * (ov[..., None] * 0.5)).sum(1)
            if obs is not None and len(obs):
                d = self.p[:, None, :] - obs[None, :, :]
                dist = np.sqrt((d ** 2).sum(-1)) + 1e-9
                ov = np.clip(r + obs_r - dist, 0, None)
                if it == 0:
                    hit |= ov.max(1) > 0.01 * r
                self.p += ((d / dist[..., None]) * ov[..., None]).sum(1)
            dd = np.sqrt((self.p ** 2).sum(-1)) + 1e-9
            out = dd > wall_r - r
            self.p[out] *= ((wall_r - r) / dd[out])[:, None]
        self.flash = [[x, y, a + dt] for x, y, a in self.flash if a + dt < 0.35]
        return hit

    def _eng_draw(self, d, k, style="brillant"):
        o = self.S / 2
        a = 1.0 if self.fade is None else max(0.0, 1 - self.fade / 1.2)
        r = self.br * k
        A = int(255 * a)
        for (x, y), col in zip(self.p, self.bcol):
            X, Y = (x + o) * k, (y + o) * k
            if style == "plat":  # boule mate avec un fin contour plus foncé
                d.ellipse((X - r, Y - r, X + r, Y + r), fill=col + (A,), outline=tuple(int(c * 0.6) for c in col) + (A,), width=max(1, int(0.18 * r)))
            elif style == "grain":  # petit grain sans reflet
                d.ellipse((X - r, Y - r, X + r, Y + r), fill=col + (A,))
            else:
                d.ellipse((X - r, Y - r, X + r, Y + r), fill=col + (A,))
                hl = r * 0.36
                d.ellipse((X - r * 0.42 - hl / 2, Y - r * 0.42 - hl / 2, X - r * 0.42 + hl / 2, Y - r * 0.42 + hl / 2),
                          fill=(255, 255, 255, int(140 * a)))
        for x, y, age in self.flash:
            X, Y = (x + o) * k, (y + o) * k
            rr = r * (1 + 2.2 * age / 0.35)
            d.ellipse((X - rr, Y - rr, X + rr, Y + rr), outline=(255, 255, 255, int(200 * (1 - age / 0.35))), width=int(2 * k))

    @staticmethod
    def _rot(pts, ang, c=(0.0, 0.0)):
        cs, sn = math.cos(ang), math.sin(ang)
        q = pts - np.asarray(c)
        return np.stack([q[:, 0] * cs - q[:, 1] * sn, q[:, 0] * sn + q[:, 1] * cs], 1) + np.asarray(c)

    # ------------------------------------------------------------------ sablier
    SAB_COLS = [(255, 138, 170), (255, 170, 102), (255, 222, 110), (150, 225, 120), (100, 220, 210), (110, 165, 255), (175, 135, 245), (240, 120, 220)]

    def _init_sablier(self):
        R = self.R
        self._eng_init(R * 0.05, 250, 46.0)
        self.br_obs = R * 0.022
        pts = []
        for sgn in (-1, 1):  # cône du haut (-1) et du bas (+1)
            apex = np.array([0.0, sgn * 0.075 * R])
            for side in (-1, 1):
                base = np.array([side * 0.2 * R, sgn * 0.985 * R])
                for u in np.linspace(0, 1, 40):
                    pts.append(apex + (base - apex) * u)
        self.cone = np.array(pts)
        self.ang = 0.0
        self.flip = None  # (début, angle de départ)
        self.next_drop = 0.0
        self.side = 1

    def _step_sablier(self, dt):
        R = self.R
        if self.fade is not None:
            self.fade += dt
            if self.fade > 1.6:
                self._eng_reset()
                self.ang = 0.0
                self.flip = None
            return
        n = len(self.p)
        if n == 0:  # une seule bille au départ ; les cônes tournent et l'écrasent
            self._eng_add((0.45 * R, 0.75 * R), self.SAB_COLS[0])
        if self.full_at is None:
            self.ang += 0.9 * dt
            self.ang0 = self.ang
        if self.full_at is None and n >= self.Nmax:
            self.full_at = self.t
        # plein -> on retourne le sablier toutes les 16 s (rotation de 3 s), 3 fois, puis on recommence
        if self.full_at is not None:
            el = self.t - self.full_at
            cyc = int((el - 3) // 16) if el >= 3 else -1
            if cyc >= 3:
                self.fade = 0.0
                return
            if cyc >= 0:
                ph = (el - 3) - cyc * 16
                k = min(1.0, ph / 3.0)
                k = k * k * (3 - 2 * k)
                self.ang = self.ang0 + math.pi * (cyc + k)
        obs = self._rot(self.cone, self.ang)
        hit = self._eng_physics(dt, obs, self.br_obs)
        if self.full_at is None:
            self._eng_crush(hit, lambda k: self.SAB_COLS[(k // 30) % len(self.SAB_COLS)], per=3, cool=0.12)

    def _draw_sablier(self, d, k):
        o = self.S / 2
        a = 1.0 if self.fade is None else max(0.0, 1 - self.fade / 1.2)
        self._eng_draw(d, k, "plat")
        R = self.R
        for sgn in (-1, 1):
            tri = np.array([[0, sgn * 0.075 * R], [-0.2 * R, sgn * 0.985 * R], [0.2 * R, sgn * 0.985 * R]])
            tri = self._rot(tri, self.ang)
            d.polygon([((x + o) * k, (y + o) * k) for x, y in tri], fill=(150, 152, 160, 255), outline=(200, 202, 210, 255))

    # ------------------------------------------------------------------ engrenages
    ENG_COLS = [(222, 200, 160), (196, 140, 96), (150, 170, 120), (130, 170, 210), (240, 232, 214), (210, 120, 90), (180, 160, 200)]

    @staticmethod
    def _gear(rg, h, nt, npts):
        th = np.linspace(0, 2 * math.pi, npts, endpoint=False)
        ph = (th * nt / (2 * math.pi)) % 1.0
        prof = np.clip(np.minimum(ph, 1 - ph) * 4 - 0.3, 0, 1)  # dent trapézoïdale
        rr = rg + h * prof
        return np.stack([rr * np.cos(th), rr * np.sin(th)], 1)

    def _init_engrenages(self):
        R = self.R
        self._eng_init(R * 0.037, 400, 45.0)
        self.gear = self._gear(0.17 * R, 0.05 * R, 11, 110)
        th = np.linspace(0, 2 * math.pi, 300, endpoint=False)  # couronne : dents vers l'intérieur
        ph = (th * 40 / (2 * math.pi)) % 1.0
        prof = np.clip(np.minimum(ph, 1 - ph) * 4 - 0.3, 0, 1)
        rr = R - 0.05 * R * prof
        self.ring = np.stack([rr * np.cos(th), rr * np.sin(th)], 1)
        self.ga, self.ra, self.oa = 0.0, 0.0, 0.0
        self.next_drop = 0.0

    def _gear_centers(self):
        R = self.R
        return [np.array([0.52 * R * math.cos(self.oa + i * 2 * math.pi / 3), 0.52 * R * math.sin(self.oa + i * 2 * math.pi / 3)]) for i in range(3)]

    def _step_engrenages(self, dt):
        R = self.R
        if self.fade is not None:
            self.fade += dt
            if self.fade > 1.6:
                self._eng_reset()
            return
        self.ga += 1.6 * dt   # roues sur elles-mêmes
        self.oa += 0.35 * dt  # les 3 roues tournent ensemble autour du centre
        self.ra -= 0.25 * dt  # couronne
        n = len(self.p)
        if n == 0:  # une seule bille au départ, ensuite elles naissent écrasées
            self._eng_add((0.1 * R, 0.85 * R), self.ENG_COLS[0])
        obs = [self._rot(self.ring, self.ra)] + [self._rot(self.gear, self.ga + i) + c for i, c in enumerate(self._gear_centers())]
        obs = np.vstack(obs)
        hit = self._eng_physics(dt, obs, R * 0.012, wall_r=R * 0.99)
        self._eng_crush(hit, lambda k: self.ENG_COLS[int(self.rng.integers(len(self.ENG_COLS)))], per=3, cool=0.12)
        if self.full_at is None and len(self.p) >= self.Nmax:
            self.full_at = self.t
        if self.full_at is not None and self.t - self.full_at > 14:
            self.fade = 0.0

    def _draw_engrenages(self, d, k):
        o = self.S / 2
        R = self.R
        ring = self._rot(self.ring, self.ra)
        outer = [((x + o) * k, (y + o) * k) for x, y in (ring / np.linalg.norm(ring, axis=1)[:, None] * R * 1.0)]
        d.polygon([((x + o) * k, (y + o) * k) for x, y in ring], outline=(190, 192, 200, 255), width=int(3 * k))
        self._eng_draw(d, k, "grain")
        for i, c in enumerate(self._gear_centers()):
            g = self._rot(self.gear, self.ga + i) + c
            d.polygon([((x + o) * k, (y + o) * k) for x, y in g], fill=(176, 178, 186, 255), outline=(220, 222, 228, 255))
            cx, cy = (c[0] + o) * k, (c[1] + o) * k
            for rr, col in ((0.1 * R, (140, 142, 150)), (0.04 * R, (70, 72, 78))):
                d.ellipse((cx - rr * k, cy - rr * k, cx + rr * k, cy + rr * k), fill=col + (255,))
        del outer

    # ------------------------------------------------------------------ spirale
    def _init_spirale(self):
        R = self.R
        self._eng_init(R * 0.04, 360, 50.0)
        pts = []
        th = 0.0
        while True:  # spirale d'Archimède, points espacés régulièrement
            rr = 0.1 * R + (0.85 * R) * th / (2.6 * 2 * math.pi)
            if rr > 0.95 * R:  # le bout de la spirale frôle le bord : il écrase les billes
                break
            pts.append((rr * math.cos(th), rr * math.sin(th)))
            th += (0.018 * R) / rr
        self.spi = np.array(pts)
        self.ang = 0.0
        self.next_drop = 0.0
        self.hue0 = self.rng.uniform(0, 1)

    def _step_spirale(self, dt):
        R = self.R
        if self.fade is not None:
            self.fade += dt
            if self.fade > 1.6:
                self._eng_reset()
            return
        self.ang -= 1.1 * dt
        if len(self.p) == 0:  # une seule bille au départ
            self._eng_add((0.0, 0.8 * R), self._hsv(self.hue0))
        hit = self._eng_physics(dt, self._rot(self.spi, self.ang), R * 0.018, grav=1.6)
        self._eng_crush(hit, lambda k: self._hsv(self.hue0 + k / 90.0), per=3, cool=0.12)
        if self.full_at is None and len(self.p) >= self.Nmax:
            self.full_at = self.t
        if self.full_at is not None and self.t - self.full_at > 14:
            self.fade = 0.0

    def _draw_spirale(self, d, k):
        o = self.S / 2
        sp = self._rot(self.spi, self.ang)
        d.line([((x + o) * k, (y + o) * k) for x, y in sp], fill=(160, 162, 170, 255), width=int(self.R * 0.036 * k), joint="curve")
        for x, y in (sp[0], sp[-1]):
            X, Y, rr = (x + o) * k, (y + o) * k, self.R * 0.018 * k
            d.ellipse((X - rr, Y - rr, X + rr, Y + rr), fill=(160, 162, 170, 255))
        self._eng_draw(d, k, "brillant")

    # ------------------------------------------------------------------ image
    def frame(self, t):
        if self.scene == "billes":
            return self.impl.frame(t)
        step = getattr(self, "_step_" + self.scene)
        while self.t < t:
            step(self.dt)
            self.t += self.dt
        k = SS
        S = self.S
        layer = Image.new("RGBA", (S * k, S * k), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer, "RGBA")
        o = S / 2 * k
        Rk = self.R * k
        d.ellipse((o - Rk - 3 * k, o - Rk - 3 * k, o + Rk + 3 * k, o + Rk + 3 * k), outline=(235, 235, 235), width=int(2.5 * k))
        getattr(self, "_draw_" + self.scene)(d, k)
        layer = layer.resize((S, S), Image.LANCZOS)
        img = self.base.copy()
        img.alpha_composite(layer, (int(self.cx - S / 2), int(self.cy - S / 2)))
        return img


if __name__ == "__main__":  # test : python3 coran/satisfy.py sortie_dossier
    import subprocess
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    W, H = 1080, 1920
    scenes = sys.argv[2].split(",") if len(sys.argv) > 2 else SCENES
    secs = float(sys.argv[3]) if len(sys.argv) > 3 else 12
    for sc in scenes:
        bg = Satisfaisant(W, H, 540, 620, 300, sc, "or" if sc != "anneaux" else "nuit", seed=3)
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30",
                              "-i", "-", "-vf", "scale=540:960", "-pix_fmt", "yuv420p", f"{out}/test_{sc}.mp4"], stdin=subprocess.PIPE)
        for f in range(int(30 * secs)):
            p.stdin.write(bg.frame(f / 30).convert("RGB").tobytes())
        p.stdin.close()
        p.wait()
        print("ok", sc)
