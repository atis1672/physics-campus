"""Tab 2: collective behaviour. Debye shielding of a charged plate (finite differences and Newton against Gouy–Chapman and
Grahame), the two waves of a cold magnetised plasma (eigenvalues of the dielectric tensor against Appleton–Hartree) and the
two-stream instability in a particle-in-cell code (its growth rate against linear theory)."""
from __future__ import annotations

import math

import numpy as np
from scipy import constants as K

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from lab_common.scene import _font
from plasma_lab import pic as PIC
from plasma_lab import waves as WV

W, H = 640, 480
BG, INK, LINE = (14, 17, 26), (205, 210, 220), (110, 118, 138)
ION, ELEC, PLATE = (248, 113, 113), (96, 165, 250), (253, 224, 71)


def debye_image(x, psi, u, psi0):
    """A strip of plasma in front of the plate: dots for ions and electrons, as dense as the Boltzmann densities n₀e^(∓ψ) say
    (positions from a fixed lattice, so the picture is the same each time), and the potential above."""
    from PIL import Image

    from lab_common.decimals import pen
    img = Image.new("RGB", (W, H), BG)
    d = pen(img)
    left, right, top, bot = 70, W - 30, 200, H - 50
    xmax = 8.0
    d.rectangle((left - 16, top - 10, left - 4, bot + 10), fill=PLATE)
    d.text((left - 10, top - 26), "+" if psi0 > 0 else "−", fill=PLATE, font=_font(22), anchor="mm")
    rng = np.random.default_rng(7)                                # a fixed scatter, the same picture every time
    for dens, col, sgn in ((np.exp(-psi), ION, 1), (np.exp(psi), ELEC, -1)):
        n = 1400
        xs = rng.random(n) * xmax
        ys = rng.random(n)
        keep = rng.random(n) * 3.0 < np.interp(xs, x, dens)
        jig = 0.012 * np.sin(2 * math.pi * (u * 3 + rng.random(n)))
        for a, b, j in zip(xs[keep], ys[keep], jig[keep]):
            px = left + (a + j) / xmax * (right - left)
            py = top + b * (bot - top)
            d.ellipse((px - 2, py - 2, px + 2, py + 2), fill=col)
    # the potential above the strip
    ptop, pbot = 50, 180
    xx = np.linspace(0, xmax, 300)
    pp = np.interp(xx, x, psi) / max(abs(psi0), 1e-30)
    pts = [(left + a / xmax * (right - left), pbot - max(b, 0) * (pbot - ptop)) for a, b in zip(xx, np.abs(pp))]
    d.line([(left, pbot), (right, pbot)], fill=LINE, width=1)
    d.line(pts, fill=PLATE, width=2)
    for q in range(0, int(xmax) + 1, 2):
        px = left + q / xmax * (right - left)
        d.text((px, bot + 18), f"{q} λ_D", fill=INK, font=_font(14), anchor="mm")
    d.text((left + 8, ptop - 14), "|φ(x)| / |φ₀|", fill=INK, font=_font(14), anchor="lm")
    return img


def polar_image(modes, theta, u, texts):
    """The field E of each wave in the plane across B (B out of the screen), turning in time; modes: list of (n², E vector)."""
    from PIL import Image

    from lab_common.decimals import pen
    img = Image.new("RGB", (W, H), BG)
    d = pen(img)
    cols = [(96, 165, 250), (251, 146, 60)]
    for i, (n2, e, name) in enumerate(modes):
        cx, cy, R = W * (0.27 + 0.46 * i), H * 0.5, 120
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=LINE, width=1)
        d.line([(cx - R - 10, cy), (cx + R + 10, cy)], fill=LINE)
        d.line([(cx, cy - R - 10), (cx, cy + R + 10)], fill=LINE)
        d.text((cx + R + 12, cy), "x", fill=INK, font=_font(14), anchor="lm")
        d.text((cx, cy - R - 14), "y", fill=INK, font=_font(14), anchor="mm")
        d.text((cx, 40), name, fill=cols[i], font=_font(17), anchor="mm")
        if n2 is None or n2 <= 0 or e is None:
            d.text((cx, cy + R + 40), texts["evan"], fill=INK, font=_font(15), anchor="mm")
            continue
        ph = np.linspace(0, 2 * math.pi, 120)
        exy = np.array([e[0], e[1]])
        nrm = max(np.abs(e).max(), 1e-30)
        tr = [(cx + R * 0.9 * float((exy[0] * np.exp(-1j * f)).real) / nrm, cy - R * 0.9 * float((exy[1] * np.exp(-1j * f)).real) / nrm) for f in ph]
        d.line(tr + [tr[0]], fill=cols[i], width=2)
        f = 2 * math.pi * u * 3
        px, py = cx + R * 0.9 * float((exy[0] * np.exp(-1j * f)).real) / nrm, cy - R * 0.9 * float((exy[1] * np.exp(-1j * f)).real) / nrm
        d.line([(cx, cy), (px, py)], fill=(253, 224, 71), width=3)
        d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=(253, 224, 71))
        d.text((cx, cy + R + 30), f"n² = {n2:.4g}", fill=INK, font=_font(15), anchor="mm")
        d.text((cx, cy + R + 52), texts["ez"].format(r=abs(e[2]) / nrm), fill=INK, font=_font(14), anchor="mm")
    d.text((W / 2, H - 16), texts["bk"].format(t=theta), fill=INK, font=_font(14), anchor="mm")
    return img


def phase_image(x, v, L, vmax=2.5):
    """Phase space of the electrons: position across, velocity up, one dot per particle (a sample of them)."""
    from PIL import Image

    from lab_common.decimals import pen
    img = Image.new("RGB", (W, H), BG)
    d = pen(img)
    left, right, top, bot = 60, W - 20, 30, H - 50
    d.rectangle((left, top, right, bot), outline=LINE)
    d.line([(left, (top + bot) / 2), (right, (top + bot) / 2)], fill=(40, 46, 60))
    n = len(x)
    step = max(1, n // 6000)
    xs = left + x[::step] / L * (right - left)
    ys = (top + bot) / 2 - v[::step] / vmax * (bot - top) / 2
    half = len(x) // 2
    idx = np.arange(0, n, step)
    for a, b, i in zip(xs, ys, idx):
        if top < b < bot:
            d.point((a, b), fill=ELEC if i < half else (251, 146, 60))
    d.text((left - 8, top), f"+{vmax:g}", fill=INK, font=_font(13), anchor="rm")
    d.text((left - 8, bot), f"−{vmax:g}", fill=INK, font=_font(13), anchor="rm")
    d.text((left - 8, (top + bot) / 2), "v/v₀ 0", fill=INK, font=_font(13), anchor="rm")
    d.text(((left + right) / 2, bot + 20), "x / L", fill=INK, font=_font(14), anchor="mm")
    return img


class WavesPage(KindPage):
    key, kinds, seconds, repeats = "waves", ("debye", "cold", "twostream"), 8.0, True
    advanced = ("np", "ng", "tend")

    def form(self, kind):
        if kind == "debye":
            self.pair("w_pair_nt", ("n0", 1e16), ("T", 2.0))
            self.field("phi0", "w_phi0", 10.0)
        elif kind == "cold":
            self.pair("w_pair_nb", ("ne", 1e18), ("B", 0.2))
            self.pair("w_pair_tw", ("theta", 60.0), ("wf", 1.5))
        else:
            self.pair("w_pair_kn", ("kappa", 0.6124), ("np", 10000))
            self.pair("w_pair_gt", ("ng", 64), ("tend", 50.0))

    def uses_seed(self) -> bool:
        return False

    def apply(self, act, val):
        if self.kind == "cold":                                   # "density" and "angle" of a command mean ne and θ here
            act = {"n0": "ne", "pitch": "theta"}.get(act, act)
        return super().apply(act, val)

    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend = [], [], []
        self.ready, self.res, self.at = False, None, -1
        if self.kind == "debye":
            n0, T = self.num("n0", "w_n0", 1e6, 1e32), self.num("T", "w_T", 1e-3, 1e5)
            phi0 = self.num("phi0", "w_phi0", -1e6, 1e6)
            psi0 = phi0 / T
            if abs(psi0) > 10:
                raise ValueError(self.t("w_psi_big", p=psi0))
            if abs(psi0) < 1e-6:
                raise ValueError(self.t("w_psi_zero"))
            x, psi, it = WV.solve_pb(psi0)
            sweep = []
            for p0 in (0.5, 1, 2, 4, 6, 8, 10):
                xx, pp, _ = WV.solve_pb(p0)
                sweep.append((p0, WV.shielding_charge(xx, pp)))
            self.par = dict(n0=n0, T=T, phi0=phi0, psi0=psi0)
            self.res = {"x": x, "psi": psi, "it": it, "lam": WV.debye_length(n0, T), "lam_e": WV.debye_length(n0, T, 1),
                        "ND": WV.plasma_parameter(n0, T), "sweep": sweep, "sigma": WV.shielding_charge(x, psi)}
            self.done_()
        elif self.kind == "cold":
            ne, B = self.num("ne", "w_ne", 1e6, 1e32), self.num("B", "w_B", 0.0, 1e3)
            th, wf = self.num("theta", "w_theta", 0.0, 90.0), self.num("wf", "w_wf", 0.05, 5.0)
            wp = WV.plasma_frequency(ne)
            wc = K.e * B / K.m_e
            ws = np.linspace(0.05, 3.0, 600) * wp
            eig = np.full((len(ws), 2), np.nan)
            for i, w in enumerate(ws):
                g = WV.n2_eigen(w, wp, wc, th)
                if len(g) == 2:
                    eig[i] = [g[0][0], g[1][0]]
            ah = np.sort(np.column_stack(WV.appleton_hartree(ws, wp, wc, th)), axis=1)
            at = WV.n2_eigen(wf * wp, wp, wc, th)
            self.par = dict(ne=ne, B=B, theta=th, wf=wf)
            self.res = {"wp": wp, "wc": wc, "ws": ws, "eig": eig, "ah": ah, "at": at, "cut": WV.cutoffs(wp, wc)}
            self.done_()
        else:
            kap = self.num("kappa", "w_kappa", 0.25, 0.99)
            npb = int(self.num("np", "w_np", 1000, 400000, True))
            ng = int(self.num("ng", "w_ng", 16, 1024, True))
            tend = self.num("tend", "w_tend", 5, 200)
            if npb * tend / 0.05 > 4e8:
                raise ValueError(self.t("w_too_long"))
            self.par = dict(kappa=kap, np=npb, ng=ng, tend=tend)

            def run(put, stopped):
                r = PIC.two_stream(kap, per_beam=npb, cells=ng, t_end=tend, stopped=stopped)
                if r is not None and not stopped():
                    put("pic", r)
            self.app.work(self, run)
            self.app.say(self.t("computing"))

    def message(self, kind, data):
        if kind == "pic":
            data["fit"] = PIC.fit_growth(data["t"], data["e1"])
            self.res = data
            self.done_()

    def done_(self):
        self.ready = True
        self.show()
        self.app.view.draw()

    def show(self):
        if not self.ready or self.res is None:
            return
        t, v, p, r = self.t, self.app.view, self.par, self.res
        if self.kind == "debye":
            v.show_image(debye_image(r["x"], r["psi"], self.u, p["psi0"]))
            v.caption = [t("cap_debye"), t("cap_lam", l=r["lam"] * 1e6)]
        elif self.kind == "cold":
            names = [t("l_mode1"), t("l_mode2")]
            at = r["at"]
            modes = [((at[i][0] if len(at) == 2 else None), (at[i][1] if len(at) == 2 else None), names[i]) for i in range(2)]
            v.show_image(polar_image(modes, p["theta"], self.u, {"evan": t("w_evan"), "ez": t("w_ez"), "bk": t("w_bk")}))
            v.caption = [t("cap_cold"), t("cap_wf", w=p["wf"])]
        else:
            i = min(int(self.u * (len(r["snaps"]) - 1) + 0.5), len(r["snaps"]) - 1)
            ts, xs, vs, _ne = r["snaps"][i]
            v.show_image(phase_image(xs, vs, r["L"]))
            v.caption = [t("cap_twostream"), t("cap_tw", t=ts)]
        if self.at == "drawn":
            return
        self.at = "drawn"
        getattr(self, "s_" + self.kind)()

    def s_debye(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        x, psi, T, p0 = r["x"], r["psi"], p["T"], p["psi0"]
        sel = x <= 8
        xx = np.linspace(0, 8, 200)
        k = max(1, int(np.sum(sel)) // 60)
        pl[0].show(t("p_phi"), [("line", xx, T * WV.gouy_chapman(xx, p0), C3, t("l_gchap")), ("line", xx, T * p0 * np.exp(-xx), C4, t("l_dh")),
                                ("points", x[sel][::k], T * psi[sel][::k], C1, t("l_fd"))], "x / λ_D", "φ (V)")
        pl[1].show(t("p_dens"), [("line", x[sel], np.exp(-psi[sel]), C4, "n_i / n₀"), ("line", x[sel], np.exp(psi[sel]), C1, "n_e / n₀")], "x / λ_D", "n / n₀",
                   ylim=(0, min(3.0, float(np.exp(abs(p0)))) * 1.05))
        pp = np.linspace(0.05, 10, 200)
        pl[2].show(t("p_sigma"), [("line", pp, 2 * np.sinh(pp / 2), C3, "Grahame"), ("line", pp, pp, C4, t("l_dh")),
                                  ("points", [s[0] for s in r["sweep"]], [s[1] for s in r["sweep"]], C1, t("l_fd"))], "eφ₀ / kT", "σ / (ε₀kT/eλ_D)", logy=True)
        err = float(np.max(np.abs(psi - WV.gouy_chapman(x, p0)))) / abs(p0)
        lin1 = abs(math.exp(-1) * p0 - float(WV.gouy_chapman([1.0], p0)[0])) / abs(float(WV.gouy_chapman([1.0], p0)[0]))
        lines = [t("i_note_debye"), t("i_lam", l=r["lam"] * 1e6, e=r["lam_e"] * 1e6, n=r["ND"]),
                 t("i_pb", e=err, k=r["it"], p=p0), t("i_grahame", s=r["sigma"], g=WV.grahame(p0)), t("i_lin", e=lin1)]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["x_over_lambdaD", "phi_V", "phi_exact_V"], [[float(a), float(b) * T, float(c) * T] for a, b, c in zip(x, psi, WV.gouy_chapman(x, p0))],
                     f"Plate at {p['phi0']} V in a plasma of n0 = {p['n0']:g} m^-3, kT = {p['T']} eV: Debye shielding")

    def s_cold(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        wp, ws, eig, ah, cut = r["wp"], r["ws"] / r["wp"], r["eig"], r["ah"], r["cut"]
        k = 12
        inside = (lambda a: np.where((a > -4) & (a < 6), a, np.nan))  # noqa: E731   (cut, do not clamp, what leaves the graph)
        ahc, eic = inside(ah), inside(eig)
        px_, py_ = np.tile(ws[::k], 2), eic[::k].T.ravel()
        keep = np.isfinite(py_)                                   # points off the graph are left out (a NaN is no screen place)
        pl[0].show(t("p_n2"), [("line", ws, ahc[:, 0], C3, "Appleton–Hartree"), ("line", ws, ahc[:, 1], C3, ""),
                               ("points", px_[keep], py_[keep], C1, t("l_eig"))], "ω / ω_p", "n²", ylim=(-4, 6))
        ser = []
        for j, col in ((0, C1), (1, C4)):
            ok = ah[:, j] > 0
            ser.append(("line", np.where(ok, np.sqrt(np.clip(ah[:, j], 0, None)) * ws, np.nan), np.where(ok, ws, np.nan), col, t("l_mode1" if j == 0 else "l_mode2")))
        ser.append(("line", [0, 3], [0, 3], "#888888", "ω = ck"))
        pl[1].show(t("p_disp"), ser, "ck / ω_p", "ω / ω_p", xlim=(0, 6), ylim=(0, 3))
        yy = np.linspace(0, 2.0, 100)
        r_ = np.sqrt(yy ** 2 + 4)
        pl[2].show(t("p_cut"), [("line", yy, (r_ + yy) / 2, C1, "ω_R"), ("line", yy, (r_ - yy) / 2, C4, "ω_L"), ("line", yy, np.ones_like(yy), "#888888", "ω_p"),
                                ("line", yy, np.sqrt(1 + yy ** 2), C2, "ω_UH"), ("line", yy, yy, C3, "ω_c")], "ω_c / ω_p", "ω / ω_p", marks=[(r["wc"] / wp, "#888888", "")])
        good = np.isfinite(eig).all(axis=1) & np.isfinite(ah).all(axis=1)
        err = float(np.max(np.abs(eig[good] - ah[good]) / np.maximum(1, np.abs(ah[good])))) if good.any() else float("nan")
        at = r["at"]
        lines = [t("i_note_cold"), t("i_freq", p=wp / (2 * math.pi) / 1e9, c=r["wc"] / (2 * math.pi) / 1e9),
                 t("i_cut", l=cut["wL"] / wp, r=cut["wR"] / wp, u=cut["wUH"] / wp), t("i_cold_err", e=err)]
        if len(at) == 2:
            lines.append(t("i_at", w=p["wf"], a=at[0][0], b=at[1][0]))
        self.lines_ = lines
        self.info(lines)
        self.rows = (["omega_over_wp", "n2_eigen_1", "n2_eigen_2", "n2_AH_1", "n2_AH_2"], [[float(a), *map(float, b), *map(float, c)] for a, b, c in zip(ws, eig, ah)],
                     f"Cold electron plasma n = {p['ne']:g} m^-3, B = {p['B']} T, theta = {p['theta']} deg: refractive indices")

    def s_twostream(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        g, win, line = r["fit"]
        tt, e1 = r["t"], r["e1"]
        k = max(1, len(tt) // 300)
        ser = [("line", tt[::k], e1[::k], C1, "|E₁|")]
        if line is not None:
            t0 = line[0][0]
            a0 = line[1][0]
            tl = np.linspace(0.0, tt[-1], 200)
            yl = a0 * np.exp(r["gamma_exact"] * (tl - t0))
            ser.append(("line", tl, np.where(yl < float(e1.max()) * 3, yl, np.nan), C3, t("l_linear")))   # cut where it leaves the graph
        pl[0].show(t("p_growth"), ser, "t ω_p", "|E₁|", logy=True, ylim=(max(float(e1.min()), 1e-12) * 0.5, float(e1.max()) * 3))
        kk = np.linspace(0.01, 1.2, 200)
        pl[1].show(t("p_gamma"), [("line", kk, PIC.growth_exact(kk), C3, t("l_theory")), ("points", [p["kappa"]], [g if math.isfinite(g) else 0.0], C1, "PIC")],
                   "k v₀ / ω_p", "γ / ω_p", ylim=(0, 0.4))
        e0 = r["ke"][0] + r["fe"][0]
        pl[2].show(t("p_energy"), [("line", tt[::k], (r["ke"][::k] - r["ke"][0]) / e0, C4, t("l_kin")), ("line", tt[::k], r["fe"][::k] / e0, C1, t("l_field")),
                                   ("line", tt[::k], (r["ke"][::k] + r["fe"][::k]) / e0 - 1, C3, t("l_total"))], "t ω_p", "ΔW / W₀")
        lines = [t("i_note_twostream"), t("i_pic", n=2 * p["np"], g=p["ng"], d=r["dt"], L=r["L"]),
                 t("i_gamma", m=g, e=r["gamma_exact"], r=g / r["gamma_exact"] - 1 if r["gamma_exact"] else float("nan"), a=win[0], b=win[1]),
                 t("i_energy", e=abs((r["ke"][-1] + r["fe"][-1]) / e0 - 1), f=float(r["fe"].max()) / e0)]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["t_wp", "E1", "kinetic", "field"], [[float(a), float(b), float(c), float(d)] for a, b, c, d in zip(tt, e1, r["ke"], r["fe"])],
                     f"Two-stream instability, k v0/wp = {p['kappa']}, {2 * p['np']} particles, {p['ng']} cells: PIC")

    def table(self):
        return self.rows if self.ready and self.res is not None else None
