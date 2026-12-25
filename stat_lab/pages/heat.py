"""Tab 4: heat capacity. The Debye and Einstein models of a solid with the electronic term of a metal, a fit to the user's
own measured (T, C) data (or to an example made by the program), and the Schottky anomaly of a two-level system."""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from stat_lab import heat as H

SIZE = 480
BG, ATOM, BOND, LEVEL, DOT = (250, 250, 247), (37, 99, 235), (200, 200, 195), (150, 150, 150), (37, 99, 235)
OWN = "own"


def lattice_image(T, theta, phase=0.0, seed=3):
    """A square lattice whose atoms move about their sites (a picture). The amplitude follows the Einstein mean square
    displacement ⟨u²⟩ ∝ coth(θ_E/2T): zero-point motion when cold, ⟨u²⟩ ∝ T when hot; it is drawn larger than life."""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (SIZE, SIZE), BG)
    dr = ImageDraw.Draw(img)
    n, pad = 9, 50
    a = (SIZE - 2 * pad) / (n - 1)
    te = H.einstein_match(theta)
    x = te / (2 * max(T, 1e-6))
    coth = 1 / math.tanh(x) if x < 350 else 1.0
    amp = 0.07 * a * math.sqrt(coth)
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 2 * math.pi, (n, n, 2))
    w = rng.uniform(0.7, 1.3, (n, n, 2))
    pos = np.zeros((n, n, 2))
    for i in range(n):
        for j in range(n):
            pos[i, j] = (pad + i * a + amp * math.sin(w[i, j, 0] * phase + ph[i, j, 0]),
                         pad + j * a + amp * math.sin(w[i, j, 1] * phase + ph[i, j, 1]))
    for i in range(n):
        for j in range(n):
            if i + 1 < n:
                dr.line([tuple(pos[i, j]), tuple(pos[i + 1, j])], fill=BOND, width=2)
            if j + 1 < n:
                dr.line([tuple(pos[i, j]), tuple(pos[i, j + 1])], fill=BOND, width=2)
    r = 0.17 * a
    for i in range(n):
        for j in range(n):
            x0, y0 = pos[i, j]
            dr.ellipse((x0 - r, y0 - r, x0 + r, y0 + r), fill=ATOM)
    return img


def levels2_image(frac_up, g0, g1, total=40):
    """Two levels with `total` particles shared in proportion to their mean populations (a picture)."""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (SIZE, SIZE), BG)
    dr = ImageDraw.Draw(img)
    up = int(round(frac_up * total))
    for y, k in ((150, up), (350, total - up)):
        dr.line((60, y, SIZE - 60, y), fill=LEVEL, width=3)
        for i in range(k):
            x = 75 + (i % 20) * 17
            yy = y - 12 - (i // 20) * 17
            dr.ellipse((x, yy - 6, x + 12, yy + 6), fill=DOT)
    return img


class HeatPage(KindPage):
    key, kinds, seconds, repeats = "heat", ("solid", "fit", "schottky"), 6.0, False

    def form(self, kind):
        t = self.t
        if kind == "solid":
            self.field("mat", "h_mat", "Cu", {**{k: k for k in H.MATERIALS}, OWN: t("h_own")})
            self.vars["mat"].trace_add("write", lambda *_a: self.fill_material())
            self.field("theta", "h_theta", 343)
            self.field("gamma", "h_gamma", 0.695)
            self.field("T", "h_T", 20)
        elif kind == "fit":
            self.wide("file", "h_file", "")
            self.button("h_pick", self.pick_file)
            self.field("atoms", "h_atoms", 1)
            self.field("metal", "h_metal", "yes", {"yes": t("h_yes"), "no": t("h_no")})
            self.field("tfit", "h_tfit", 12)
        else:
            self.field("gap", "h_gap", 10)
            self.pair("h_deg", ("g0", 1), ("g1", 1))
            self.field("T", "h_T", 4)

    def fill_material(self):
        m = self.get("mat")
        if m in H.MATERIALS and "theta" in self.vars:
            th, g = H.MATERIALS[m]
            self.put("theta", f"{th:g}")
            self.put("gamma", f"{g:g}" if g is not None else "0")

    def pick_file(self):
        from tkinter import filedialog
        path = filedialog.askopenfilename(parent=self.app.root, filetypes=[("CSV, TXT", "*.csv *.txt *.dat *.tsv"), ("*", "*.*")])
        if path:
            self.put("file", path)
            self.app.guard(self.compute)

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
        self.ready = True
        if not self.playing:
            self.u = 1.0
        self.show()
        self.app.view.draw()

    # ----------------------------------------------------------------------------------------------------- start
    def c_solid(self):
        th = self.num("theta", "h_theta", 1, 5000)
        g = self.num("gamma", "h_gamma", 0, 100)
        T = self.num("T", "h_T", 0.01, 5000)
        self.par = dict(theta=th, gamma=g, T=T, mat=self.get("mat"))
        self.res = True

    def c_fit(self):
        path = self.get("file").strip()
        atoms = int(self.num("atoms", "h_atoms", 1, 50, True))
        metal = self.get("metal") != "no"
        tfit = self.num("tfit", "h_tfit", 1, 1000)
        words = {H.ERR_ROWS: "h_err_rows", H.ERR_LOW: "h_err_low", H.ERR_BETA: "h_err_beta", H.ERR_SIGMA: "h_err_sigma"}
        dropped = 0
        try:
            if path:
                T, C, s = H.read_data(path)
                src = Path(path).name
            else:
                T, C, s = H.example_data()
                src = None
            if s is not None:                                 # an error of 0 or below cannot weight a point: leave that row out and say so
                good = np.isfinite(s) & (s > 0)
                dropped = int(np.sum(~good))
                T, C, s = T[good], C[good], s[good]
                if len(T) < 3:
                    raise ValueError(H.ERR_SIGMA)
            try:                                              # the low-T line can fail (no points that cold, β < 0): the whole curve is still fitted
                lo, why = H.low_fit(T, C, s, tmax=tfit, atoms=atoms), None
            except ValueError as exc:
                if str(exc) not in words:
                    raise
                lo, why = None, words[str(exc)]
            full = H.debye_fit(T, C, s, atoms=atoms, metal=metal, theta0=lo["theta"] if lo else 300.0)
        except OSError:
            raise ValueError(self.t("h_err_file", f=Path(path).name)) from None
        except ValueError as exc:
            if str(exc) in words:
                raise ValueError(self.t(words[str(exc)])) from None
            raise
        except RuntimeError:                                  # curve_fit found no minimum
            raise ValueError(self.t("h_err_fit")) from None
        self.par = dict(atoms=atoms, metal=metal, tfit=tfit, src=src, why=why, dropped=dropped)
        self.res = (T, C, s, lo, full)

    def c_schottky(self):
        gap = self.num("gap", "h_gap", 1e-3, 1e5)
        g0 = int(self.num("g0", "h_deg", 1, 100, True))
        g1 = int(self.num("g1", "h_deg", 1, 100, True))
        T = self.num("T", "h_T", 1e-3, 1e6)
        self.par = dict(gap=gap, g0=g0, g1=g1, T=T)
        self.res = True

    # ----------------------------------------------------------------------------------------------------- results
    def show(self):
        if not self.ready or self.res is None:
            return
        getattr(self, "s_" + self.kind)()

    def s_solid(self):
        t, pl, v, p = self.t, self.app.plots, self.app.view, self.par
        th, g, T = p["theta"], p["gamma"], p["T"]
        tt = max(T * self.u, 0.01 * T) if self.u < 1 else T             # the animation warms the solid up to T
        v.show_image(lattice_image(tt, th, phase=12 * self.u))
        v.caption = [t("cap_solid", th=th), t("cap_T", T=tt)]
        if self.at == "drawn":
            return
        self.at = "drawn"
        te = H.einstein_match(th)
        top = max(1.6 * th, 1.3 * T)
        x = np.linspace(top / 400, top, 400)
        deb = H.total(x, th, 0.0)
        ein = H.total(x, te, 0.0, model="einstein")
        series = [("line", x, deb, C1, t("l_debye")), ("line", x, ein, C3, t("l_einstein", te=te)),
                  ("line", [0, top], [3 * H.R, 3 * H.R], "#888888", t("l_dulong"))]
        if g > 0:
            series.append(("line", x, deb + g * 1e-3 * x, C4, t("l_total")))
        pl[0].show(t("p_heat"), series, "T (K)", "C (J mol⁻¹ K⁻¹)", ylim=(0, 3.4 * H.R), marks=[(T, "#888888", "")])
        beta = H.DEBYE_LOW * H.R / th ** 3
        lo = np.linspace(th / 400, th / 12, 200)
        exact = H.total(lo, th, g) / lo
        pl[1].show(t("p_hct"), [("line", lo ** 2, exact, C1, t("l_debye_g")), ("line", lo ** 2, g * 1e-3 + beta * lo ** 2, C2, t("l_lowlaw"))],
                   "T² (K²)", "C/T (J mol⁻¹ K⁻²)")
        wide = np.geomspace(th / 1000, 3 * th, 300)
        ll = [("line", wide, H.total(wide, th, 0.0), C1, t("l_debye")), ("line", wide, np.where(beta * wide ** 3 < 10 * H.R, beta * wide ** 3, np.nan), C2, t("l_t3"))]
        if g > 0:
            ll.append(("line", wide, g * 1e-3 * wide, C4, t("l_electron")))
        pl[2].show(t("p_loglog"), ll, "T (K)", "C (J mol⁻¹ K⁻¹)", logx=True, logy=True, marks=[(T, "#888888", "")],
                   ylim=(max(float(H.total(wide[0], th, 0.0)), 1e-9), 40.0))
        cd, ce = float(H.total(T, th, 0.0)), float(H.total(T, te, 0.0, model="einstein"))
        lines = [t("i_note_solid"), t("i_solid_c", T=T, d=cd, f=cd / (3 * H.R), e=ce),
                 t("i_solid_low", b=beta * 1e3, x=beta * T ** 3, th=th)]
        if g > 0:
            cross = math.sqrt(g * 1e-3 / beta)
            lines.append(t("i_solid_el", g=g, c=g * 1e-3 * T, x=cross))
        lines.append(t("i_solid_src") if p["mat"] in H.MATERIALS else t("i_solid_own"))
        if p["mat"] in H.T_SC:                                # Al, Pb: γ is the normal-state value
            lines.append(t("i_solid_sc", m=p["mat"], tc=H.T_SC[p["mat"]]))
        self.lines_ = lines
        self.info(lines)
        grid = np.unique(np.concatenate([np.geomspace(max(th / 200, 0.1), 2 * th, 60), [T]]))
        self.rows = (["T_K", "C_Debye", "C_Einstein", "C_electronic", "C_total"],
                     np.column_stack([grid, H.total(grid, th, 0.0), H.total(grid, te, 0.0, model="einstein"), g * 1e-3 * grid,
                                      H.total(grid, th, g)]).tolist(),
                     f"Heat capacity per mole of atoms, J/(mol K): Debye theta = {th:g} K, Einstein theta = {te:.4g} K, gamma = {g:g} mJ/(mol K^2)")

    def s_fit(self):
        t, pl, v, p = self.t, self.app.plots, self.app.view, self.par
        T, C, s, lo, full = self.res
        v.show_image(lattice_image(full["theta"] / 2, full["theta"], phase=12 * self.u))
        v.caption = [t("cap_fit"), t("cap_theta_fit", th=full["theta"])]
        if self.at == "drawn":
            return
        self.at = "drawn"
        atoms, metal = p["atoms"], p["metal"]
        gam = full.get("gamma", 0.0)
        x = np.linspace(max(T.min() / 2, 0.1), T.max() * 1.05, 400)
        model = H.total(x, full["theta"], gam, atoms)
        err = s if s is not None else None
        pl[0].show(t("p_fitc"), [("line", x, model, C1, t("l_fitcurve")), ("dots", T, C, C4, t("l_data"), err),
                                 ("line", [0, x[-1]], [3 * atoms * H.R] * 2, "#888888", t("l_dulong"))], "T (K)", "C (J mol⁻¹ K⁻¹)")
        sel = T <= 2 * p["tfit"]
        if np.sum(sel) < 2:                                   # no data that cold: show the coldest few points instead
            sel = T <= np.sort(T)[min(5, len(T) - 1)]
        t2 = np.linspace(0, float(np.max(T[sel])) ** 2, 100)
        series = [("dots", T[sel] ** 2, C[sel] / T[sel], C4, t("l_data"), (s[sel] / T[sel]) if s is not None else None)]
        if lo:
            series.append(("line", t2, lo["gamma"] * 1e-3 + lo["beta"] * t2, C2, t("l_lowfit")))
        pl[1].show(t("p_ctfit"), series, "T² (K²)", "C/T (J mol⁻¹ K⁻²)", marks=[(p["tfit"] ** 2, "#888888", "")])
        fitv = H.total(T, full["theta"], gam, atoms)
        resid = (C - fitv) / (s if s is not None else np.maximum(np.abs(fitv) * 0.01, 1e-12))
        pl[2].show(t("p_resid"), [("dots", T, resid, C4, t("l_data")), ("line", [0, T.max() * 1.05], [0, 0], "#888888", "0")], "T (K)",
                   t("q_resid_ax") if s is not None else t("q_resid_rel"))
        lines = [t("i_note_fit"), t("i_fit_src", f=p["src"]) if p["src"] else t("i_fit_example")]
        if p.get("dropped"):
            lines.append(t("i_fit_dropped", n=p["dropped"]))
        lines += [t("i_fit_low", tm=p["tfit"], n=lo["n"], g=lo["gamma"], dg=lo["gamma_err"], th=lo["theta"], dth=lo["theta_err"], c=lo["chi2"]) if lo
                  else t("i_fit_nolow", why=t(p["why"])),
                 (t("i_fit_full", th=full["theta"], dth=full["theta_err"], g=gam, dg=full["gamma_err"], c=full["chi2"], n=full["n"]) if metal else
                  t("i_fit_full_ins", th=full["theta"], dth=full["theta_err"], c=full["chi2"], n=full["n"]))]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["T_K", "C", "sigma", "C_fit", "pull"],
                     np.column_stack([T, C, s if s is not None else np.zeros_like(T), fitv, resid]).tolist(),
                     f"Heat capacity fit: Debye theta = {full['theta']:.6g} +- {full['theta_err']:.3g} K"
                     + (f", gamma = {gam:.6g} +- {full['gamma_err']:.3g} mJ/(mol K^2)" if metal else "") + f", {atoms} atom(s) per formula unit, "
                     + (f"file {p['src']}" if p["src"] else "example data made by the program (not a measurement)"))

    def s_schottky(self):
        t, pl, v, p = self.t, self.app.plots, self.app.view, self.par
        gap, g0, g1, T = p["gap"], p["g0"], p["g1"], p["T"]
        tt = T * self.u if self.u < 1 else T
        frac = float(H.schottky_energy(max(tt, 1e-9), gap, g0, g1)) / gap
        v.show_image(levels2_image(frac, g0, g1))
        v.caption = [t("cap_schottky", d=gap), t("cap_T", T=tt), t("cap_up", f=frac)]
        if self.at == "drawn":
            return
        self.at = "drawn"
        tp, cp = H.schottky_peak(gap, g0, g1)
        x = np.linspace(gap / 200, 3 * gap, 500)
        pl[0].show(t("p_schottky"), [("line", x, H.schottky(x, gap, g0, g1), C1, t("l_schottky"))], "T (K)", "C/Nk",
                   marks=[(tp, C2, t("l_peak")), (T, "#888888", "")])
        up = H.schottky_energy(x, gap, g0, g1) / gap
        pl[1].show(t("p_pop"), [("line", x, 1 - up, C1, t("l_lower")), ("line", x, up, C4, t("l_upper"))], "T (K)", t("q_pop_ax"),
                   ylim=(0, 1.02), marks=[(T, "#888888", "")])
        cold, hot, rise = H.schottky_entropy_limits(g0, g1)    # S/Nk is absolute: ln g₀ when cold, ln(g₀ + g₁) when hot
        ent = [("line", x, H.schottky_entropy(x, gap, g0, g1), C1, "S/Nk"), ("line", [0, x[-1]], [hot, hot], "#888888", t("l_shot"))]
        if g0 > 1:
            ent.append(("line", [0, x[-1]], [cold, cold], C2, t("l_scold")))
        pl[2].show(t("p_entropy"), ent, "T (K)", "S/Nk", ylim=(0, hot * 1.1), marks=[(T, "#888888", "")])
        self.slim = (0.0, hot * 1.1)
        lines = [t("i_note_schottky"), t("i_sch_peak", tp=tp, r=tp / gap, c=cp),
                 t("i_sch_now", T=T, c=float(H.schottky(T, gap, g0, g1)), f=float(H.schottky_energy(T, gap, g0, g1)) / gap),
                 t("i_sch_s", s=float(H.schottky_entropy(T, gap, g0, g1)), a=cold, b=hot, d=rise)]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["T_K", "C_over_Nk", "upper_fraction", "S_over_Nk"],
                     np.column_stack([x, H.schottky(x, gap, g0, g1), up, H.schottky_entropy(x, gap, g0, g1)]).tolist(),
                     f"Two-level system: gap {gap:g} K, degeneracies {g0} and {g1}")

    def table(self):
        return self.rows if self.ready and self.res is not None else None
