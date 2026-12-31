"""Tab 3: quantum distributions. The ideal Fermi, Bose and classical gases, Bose–Einstein condensation of N atoms in a
harmonic trap (exact canonical sums next to the grand canonical ensemble and the thermodynamic limit), and black-body
radiation."""
from __future__ import annotations

import functools

import math

import numpy as np

from lab_common.kinds import KindPage, shade
from lab_common.page import C1, C2, C3, C4
from stat_lab import qstat as Q

SIZE = 480
BG, LEVEL, DOT, MU = (250, 250, 247), (150, 150, 150), (37, 99, 235), (220, 38, 38)
COL = {"fd": C1, "be": C4, "mb": C3}


@functools.lru_cache(maxsize=64)          # a font found once per size: looking a name up searches the font folders every time
def _font(size):
    from PIL import ImageFont
    for name in ("segoeui.ttf", "DejaVuSans.ttf", "Arial.ttf", "/System/Library/Fonts/Helvetica.ttc"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


DOTS_PER_PARTICLE = 10
ROW_DOTS = 12                                  # dots that fit on a level; a fuller level ends in an arrow and its ⟨n⟩


def levels_image(stat, t, mu, n0=0.0):
    """Equally spaced levels with ten dots for one particle of mean occupation at (μ, T); a level that holds more than a row
    ends in an arrow and its ⟨n⟩. The dashed red line is μ. For bosons below T_c the ground level gets a bar whose length is
    the condensed fraction N₀/N of all atoms."""
    from PIL import Image

    from lab_common.decimals import pen
    img = Image.new("RGB", (SIZE, SIZE), BG)
    dr = pen(img)
    font = _font(15)
    nlev, top, pad = 14, 3.0, 30            # energies in units of kT_F
    span = SIZE - 2 * pad

    def Y(e):
        return SIZE - pad - span * e / top
    for j in range(nlev):
        e = top * (j + 0.5) / nlev if stat != "be" else top * j / nlev
        y = Y(e)
        dr.line((90, y, SIZE - 40, y), fill=LEVEL, width=2)
        if stat == "be" and j == 0:
            continue                         # the ground level of bosons: the condensate bar below
        occ = float(Q.occupancy((e - mu) / t, stat))
        if not math.isfinite(occ):
            continue
        k = int(round(occ * DOTS_PER_PARTICLE))
        cut = k > ROW_DOTS
        for i in range(ROW_DOTS - 1 if cut else k):
            x = 100 + i * 20
            dr.ellipse((x, y - 8, x + 14, y + 6), fill=DOT)
        if cut:
            x = 100 + (ROW_DOTS - 1) * 20
            dr.polygon([(x, y - 9), (x + 14, y - 1), (x, y + 7)], fill=DOT)
            dr.text((x + 20, y - 1), f"{occ:.3g}", fill=(30, 30, 30), font=font, anchor="lm")
    if stat == "be" and n0 > 0:
        dr.rectangle((100, Y(0) - 8, 100 + (SIZE - 220) * n0, Y(0) + 6), fill=DOT)
        dr.text((108 + (SIZE - 220) * n0, Y(0) - 1), f"N₀/N = {n0:.3f}", fill=(30, 30, 30), font=font, anchor="lm")
    if mu < top:
        y = Y(max(mu, -0.2))
        for x in range(60, SIZE - 30, 14):
            dr.line((x, y, x + 7, y), fill=MU, width=2)
    return img


def cloud_image(n0, t, tc):
    """The column density of an ideal trapped cloud (a picture) in oscillator lengths: the condensate as the ground-state
    Gaussian (rms width 1/√2), the thermal atoms as a Gaussian of rms width √(kT/ħω); the frame holds the cloud at 1.5 T_c."""
    half = 3.2 * math.sqrt(1.5 * tc)
    x = np.linspace(-half, half, 241)
    X, Y = np.meshgrid(x, x)
    r2 = X ** 2 + Y ** 2
    s2 = max(t * tc, 0.5)
    thermal = (1 - n0) * np.exp(-r2 / (2 * s2)) / (2 * math.pi * s2)
    cond = n0 * np.exp(-r2) / math.pi
    peak_th = 1 / (2 * math.pi * 0.25 * tc)                  # a thermal cloud at T_c/4 is drawn bright, so a warm cloud stays visible
    return shade(thermal + cond, (120, 170, 255), gamma=0.45, top=peak_th).resize((SIZE, SIZE), 0)


def body_image(temp):
    """A disc in the colour of a black body at temp (CIE fit, a picture); only the halo around it grows with the brightness."""
    from PIL import Image

    from lab_common.decimals import pen
    img = Image.new("RGB", (SIZE, SIZE), (10, 12, 18))
    dr = pen(img)
    c = Q.colour(temp)
    glow = min(1.0, (temp / 6000.0) ** 2)
    for r, f in ((205, 0.10 * glow), (180, 0.25 * glow)):
        cc = tuple(int(10 + (v - 10) * f) for v in c)
        dr.ellipse((SIZE / 2 - r, SIZE / 2 - r, SIZE / 2 + r, SIZE / 2 + r), fill=cc)
    dr.ellipse((SIZE / 2 - 150, SIZE / 2 - 150, SIZE / 2 + 150, SIZE / 2 + 150), fill=tuple(c))
    return img


class QstatPage(KindPage):
    key, kinds, seconds, repeats = "qstat", ("gas", "trap", "blackbody"), 6.0, False

    def form(self, kind):
        if kind == "gas":
            self.field("qs", "q_stat", "fd", {"fd": self.t("q_fd"), "be": self.t("q_be"), "mb": self.t("q_mb")})
            self.field("T", "q_t", 0.2)
        elif kind == "trap":
            self.field("N", "q_N", 500)
            self.field("T", "q_t_trap", 0.6)
        else:
            self.field("TK", "q_TK", 5772)

    def start(self):
        """A calculation that finishes at once still plays its animation: the run is marked as playing before it."""
        self.u = 0.0
        self.playing = self.running = True
        try:
            self.compute()
        except Exception:
            self.playing = self.running = False
            raise
        self.app.say(self.t("running"))

    def uses_seed(self) -> bool:
        return False

    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend = [], [], []
        self.ready, self.res, self.at = False, None, -1
        getattr(self, "c_" + self.kind)()

    def done_(self):
        self.ready = True
        if not self.playing:
            self.u = 1.0
        self.show()
        self.app.view.draw()

    # ----------------------------------------------------------------------------------------------------- start
    def c_gas(self):
        stat = self.get("qs") if self.get("qs") in Q.STATS else "fd"
        t = self.num("T", "q_t", 0.005, 50)
        self.par = dict(stat=stat, t=t)

        def run(put, stopped):
            grid = np.unique(np.concatenate([np.geomspace(0.02, 3.0, 80), [t, Q.TC_OVER_TF]]))
            curves = {}
            for s in Q.STATS:
                rows = []
                for tt in grid:
                    if stopped():
                        return
                    rows.append(Q.gas_tf(s, float(tt)))
                curves[s] = rows
            put("gas", (grid, curves, {s: Q.gas_tf(s, t) for s in Q.STATS}))
        self.app.work(self, run)
        self.app.say(self.t("computing"))

    def c_trap(self):
        n = int(self.num("N", "q_N", 1, 5000, True))
        t = self.num("T", "q_t_trap", 0.05, 3.0)
        self.par = dict(N=n, t=t)

        def run(put, stopped):
            grid = np.unique(np.round(np.concatenate([np.linspace(0.1, 1.5, 22), [t]]), 6))
            # the heat capacity peaks just below T_c: the cheap grand canonical sum also gets a fine grid there
            fine = np.unique(np.round(np.concatenate([grid, np.arange(0.70, 1.0801, 0.01)]), 6))
            can, gra = [], []
            for tt in grid:
                if stopped():
                    return
                can.append(Q.trap_canonical(n, float(tt)))
            for tt in fine:
                if stopped():
                    return
                gra.append(Q.trap_grand(n, float(tt)))
            put("trap", (grid, can, fine, gra, Q.trap_canonical(n, t), Q.trap_grand(n, t)))
        self.app.work(self, run)
        self.app.say(self.t("computing"))

    def c_blackbody(self):
        temp = self.num("TK", "q_TK", 100, 1e6)
        self.par = dict(T=temp)
        self.res = {"T": temp}
        self.done_()

    def message(self, kind, data):
        if kind in ("gas", "trap"):
            self.res = data
            self.done_()

    # ----------------------------------------------------------------------------------------------------- results
    def show(self):
        if not self.ready or self.res is None:
            return
        getattr(self, "s_" + self.kind)()

    def s_gas(self):
        t, pl, v, p = self.t, self.app.plots, self.app.view, self.par
        grid, curves, here = self.res
        stat = p["stat"]
        # the animation cools the gas from 3 T_F down to the chosen temperature
        if self.u >= 1 or p["t"] >= 3:
            tt, cur = p["t"], here[stat]
        else:
            tt = 3.0 * (p["t"] / 3.0) ** self.u
            cur = curves[stat][int(np.argmin(np.abs(grid - tt)))]
        v.show_image(levels_image(stat, tt, cur["mu"], cur["n0"]))
        v.caption = [t("cap_gas", s=t("q_" + stat)), t("cap_t", t=tt), t("cap_mu", m=cur["mu"])]
        if self.at == "drawn":
            return
        self.at = "drawn"
        tc = Q.TC_OVER_TF
        e = np.linspace(0.0, 3.0, 400)
        occ = []
        for s in Q.STATS:
            y = np.asarray(Q.occupancy((e - here[s]["mu"]) / p["t"], s), float)
            y = np.where(y < 1.6, y, np.nan)                    # above the frame: not drawn, so it shows no false flat top
            occ.append(("line", e, y, COL[s], t("q_" + s)))
        mu = here[stat]["mu"]
        pl[0].show(t("p_occ"), occ, "ε / kT_F", "⟨n⟩", ylim=(0, 1.6), xlim=(0, 3), marks=[(mu, C2, "μ")] if 0 < mu < 3 else ())
        mus = [("line", grid, [r["mu"] for r in curves[s]], COL[s], t("q_" + s)) for s in Q.STATS]
        g2 = grid[grid < 0.6]
        mus.append(("line", g2, Q.sommerfeld_mu(g2), C2, t("l_sommerfeld")))
        pl[1].show(t("p_mu"), mus, "T / T_F", "μ / kT_F", ylim=(-3, 1.2), logx=True, marks=[(p["t"], "#888888", ""), (tc, C4, "T_c")])
        cs = [("line", grid, [r["c"] for r in curves[s]], COL[s], t("q_" + s)) for s in Q.STATS]
        g2 = grid[grid < 0.25]
        cs.append(("line", g2, Q.sommerfeld_c(g2), C2, t("l_sommerfeld")))
        pl[2].show(t("p_cv"), cs, "T / T_F", "C/Nk", ylim=(0, 2.1), logx=True, marks=[(p["t"], "#888888", ""), (tc, C4, "T_c")])
        h = here[stat]
        lines = [t("i_note_gas", tc=tc), t("i_gas_mu", m=h["mu"], e=h["eta"]), t("i_gas_e", e=h["e"], k=h["ekt"], p=h["p"]), t("i_gas_c", c=h["c"])]
        if stat == "fd":
            lines.append(t("i_sommerfeld", m=float(Q.sommerfeld_mu(p["t"])), c=float(Q.sommerfeld_c(p["t"]))))
        elif stat == "be":
            lines.append(t("i_bec", n=h["n0"], tc=tc, c=Q.C_TC))
        else:
            lines.append(t("i_classical", l=math.exp(h["eta"])))
        self.lines_ = lines
        self.info(lines)
        self.rows = (["T_over_TF", "mu_over_kTF", "mu_over_kT", "E_over_NkTF", "E_over_NkT", "P_over_nkT", "C_over_Nk", "N0_over_N"],
                     [[float(g), q["mu"], q["eta"], q["e"], q["ekt"], q["p"], q["c"], q["n0"]] for g, q in zip(grid, curves[stat])],
                     f"Ideal {stat} gas in 3D, spinless, temperature in units of the Fermi temperature at the same density (exact integrals)")

    def s_trap(self):
        t, pl, v, p = self.t, self.app.plots, self.app.view, self.par
        grid, can, gfine, gra, here, hg = self.res
        n = p["N"]
        tc = Q.trap_tc(n)
        tt = 1.5 + (p["t"] - 1.5) * self.u
        n0 = float(np.interp(tt, grid, [c["n0"] for c in can]))
        v.show_image(cloud_image(n0, tt, tc))
        v.caption = [t("cap_trap", n=n), t("cap_t_c", t=tt), t("cap_n0", f=n0)]
        if self.at == "drawn":
            return
        self.at = "drawn"
        fine = np.linspace(0.05, 1.5, 300)
        pl[0].show(t("p_n0"), [("line", fine, Q.trap_limit(fine), C3, t("l_limit")), ("line", fine, Q.trap_limit(fine, n), C2, t("l_finite")),
                               ("line", gfine, [g["n0"] for g in gra], C1, t("l_grand")), ("dots", grid, [c["n0"] for c in can], C4, t("l_canonical"))],
                   "T/T_c", "N₀/N", ylim=(0, 1.02), marks=[(p["t"], "#888888", "")])
        climit = Q.trap_limit_c(fine)
        pl[1].show(t("p_ctrap"), [("line", fine, climit, C3, t("l_limit")), ("line", gfine, [g["c"] for g in gra], C1, t("l_grand")),
                                  ("dots", grid, [c["c"] for c in can], C4, t("l_canonical"))], "T/T_c", "C/Nk", marks=[(p["t"], "#888888", "")])
        kt = p["t"] * tc
        e = np.arange(0, 12)
        g = (e + 1) * (e + 2) / 2
        a = -hg["mu"] / kt
        occ = g / np.expm1(e / kt + a) / n
        pl[2].show(t("p_levels"), [("bars", np.arange(-0.5, 12.5, 1.0), occ, C1, t("l_grand"))], t("q_level_ax"), t("q_frac_ax"))
        lines = [t("i_note_trap"), t("i_trap_tc", n=n, tc=tc),
                 t("i_trap_n0", c=here["n0"], g=hg["n0"], l=float(Q.trap_limit(p["t"])), f=float(Q.trap_limit(p["t"], n))),
                 t("i_trap_c", c=here["c"], g=hg["c"])]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["T_over_Tc", "N0_over_N_canonical", "N0_over_N_grand", "C_over_Nk_canonical", "C_over_Nk_grand", "N0_over_N_limit", "N0_over_N_finite_size"],
                     [[float(x), c["n0"], g_["n0"], c["c"], g_["c"], float(Q.trap_limit(x)), float(Q.trap_limit(x, n))]
                      for x, c, g_ in zip(grid, can, (gra[int(np.argmin(np.abs(gfine - x)))] for x in grid))],
                     f"{n} bosons in an isotropic harmonic trap (exact canonical recursion and grand canonical sums)")

    def s_blackbody(self):
        t, pl, v, p = self.t, self.app.plots, self.app.view, self.par
        temp = p["T"]
        cur = 1000.0 + (temp - 1000.0) * self.u if temp > 1000 else temp
        v.show_image(body_image(cur))
        v.caption = [t("cap_body"), t("cap_TK", T=cur)]
        if self.at == "drawn":
            return
        self.at = "drawn"
        temps = [temp * 1.5, temp, temp / 1.5]
        lam = np.linspace(0.05, 6.0, 600) * Q.peak_lambda(temp)
        series = [("line", lam * 1e9, Q.planck_lambda(lam, T) / 1e12, col, t("l_TK", T=T)) for T, col in zip(temps, (C1, C4, C2))]
        pl[0].show(t("p_blambda"), series, "λ (nm)", "B_λ (kW sr⁻¹ m⁻² nm⁻¹)", marks=[(380, "#7c3aed", ""), (750, "#b91c1c", "")])
        nu = np.linspace(0.02, 4.0, 600) * Q.peak_nu(temp)
        pl[1].show(t("p_bnu"), [("line", nu / 1e12, Q.planck_nu(nu, T) * 1e9, col, t("l_TK", T=T)) for T, col in zip(temps, (C1, C4, C2))],
                   "ν (THz)", "B_ν (nW sr⁻¹ m⁻² Hz⁻¹)")
        ts = np.geomspace(300, 30000, 25)
        pl[2].show(t("p_sb"), [("line", ts, Q.SIGMA * ts ** 4, C1, "σT⁴"), ("dots", ts[::3], [Q.exitance_numeric(T) for T in ts[::3]], C4, t("l_numeric"))],
                   "T (K)", "M (W m⁻²)", logx=True, logy=True, marks=[(temp, "#888888", "")])
        from scipy.optimize import minimize_scalar
        k0 = int(np.argmax(Q.planck_lambda(lam, temp)))
        lam_num = float(minimize_scalar(lambda x: -Q.planck_lambda(x, temp), bounds=(lam[max(k0 - 1, 0)], lam[min(k0 + 1, len(lam) - 1)]),
                                        method="bounded", options={"xatol": 1e-15}).x)
        m_num = Q.exitance_numeric(temp)
        lines = [t("i_note_body"), t("i_wien", l=Q.peak_lambda(temp) * 1e9, n=lam_num * 1e9, b=Q.peak_lambda(temp) * temp * 1e3),
                 t("i_wien_nu", f=Q.peak_nu(temp) / 1e12, l=K_C / Q.peak_nu(temp) * 1e9),
                 t("i_sb", m=m_num, s=Q.SIGMA * temp ** 4, r=m_num / (Q.SIGMA * temp ** 4) - 1), t("i_photons", n=Q.photon_density(temp))]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["wavelength_nm", "B_lambda_W_sr_m3"], np.column_stack([lam * 1e9, Q.planck_lambda(lam, temp)]).tolist(),
                     f"Black body at {temp:g} K, Planck's law (CODATA constants)")

    def table(self):
        return self.rows if self.ready and self.res is not None else None


K_C = 299792458.0
