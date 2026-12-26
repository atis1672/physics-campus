"""Tab 1: bound states of a particle in one dimension. Six potentials (infinite and finite square well, harmonic oscillator,
double well, Morse oscillator, linear wall); the lowest levels from finite differences against the exact energies, the wave
functions, and how a superposition of the two lowest states moves (closed form next to a Crank–Nicolson run)."""
from __future__ import annotations

import math

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from quantum_lab import schro as S
from quantum_lab.pages.draw import Scene

NLEV = 6
COLS = [(96, 165, 250), (251, 191, 36), (74, 222, 128), (248, 113, 113), (192, 132, 252), (45, 212, 191)]
HEX = [C1, C2, C3, C4, "#7c3aed", "#0d9488"]
DENS = (236, 238, 246)

# field -> (label key, default, low, high) of each potential
PARAMS = {
    "infinite": (("a", "b_L", 1.0, 0.05, 100.0),),
    "finite": (("a", "b_a", 1.0, 0.05, 100.0), ("V0", "b_V0", 2.0, 0.001, 100.0)),
    "harmonic": (("hw", "b_hw", 0.5, 0.001, 20.0),),
    "double": (("V0", "b_V0d", 0.3, 0.001, 100.0), ("b", "b_b", 1.0, 0.05, 50.0)),
    "morse": (("V0", "b_D", 4.7446, 0.01, 50.0), ("alpha", "b_alpha", 19.449, 0.05, 200.0)),
    "linear": (("F", "b_F", 1.0, 0.001, 100.0),),
}
MASS = {"morse": 918.58}                       # H₂: half the mass of a hydrogen atom, in electron masses


def parameters(kind, get_num):
    """{field: value} of the potential, read through get_num(name, label, lo, hi)."""
    """The form calls the width a and the depth V0 in every potential; schro calls them L and D in the infinite well and the Morse
    oscillator."""
    p = {name: get_num(name, label, lo, hi) for name, label, _v, lo, hi in PARAMS[kind]}
    p["m"] = get_num("m", "b_m", 1e-3, 1e5)
    if kind == "infinite":
        p["L"] = p.pop("a")
    if kind == "morse":
        p["D"] = p.pop("V0")
    return p


def solve(kind, p):
    """Levels, wave functions and the superposition of the lowest two: everything the tab shows, without the window."""
    x, v, e, psi = S.levels(kind, p, NLEV, points=4000)
    top = S.bound_below(kind, p)
    keep = np.isfinite(e) & (e < top)
    e, psi = e[keep], psi[keep]
    exact = S.exact_levels(kind, p, len(e))
    out = {"x": x, "v": v, "e": e, "psi": psi, "exact": exact, "top": top, "p": dict(p), "kind": kind}
    if len(e) >= 2:
        period = S.H_EV_FS / (e[1] - e[0])
        times = np.linspace(0.0, 2 * period, 49)
        start = (psi[0] + psi[1]) / math.sqrt(2)
        cx, cn = S.evolve_cn(x, v, start, p["m"], times, sub=60)
        out.update(period=period, times=times, x_form=S.superposition_x(x, psi, e, times), x_cn=cx, norm=cn)
    return out


class BoundPage(KindPage):
    key, kinds, seconds, repeats = "bound", ("infinite", "finite", "harmonic", "double", "morse", "linear"), 8.0, True

    def form(self, kind):
        pars = PARAMS[kind]
        if len(pars) == 2:
            (n1, l1, v1, _a, _b), (n2, l2, v2, _c, _d) = pars
            self.pair(f"b_pair_{kind}", (n1, v1), (n2, v2))
        else:
            n1, l1, v1, _a, _b = pars[0]
            self.field(n1, l1, v1)
        self.field("m", "b_m", MASS.get(kind, 1.0))

    def uses_seed(self) -> bool:
        return False

    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend = [], [], []
        self.ready, self.res, self.at = False, None, -1
        p = parameters(self.kind, self.num)
        self.res = solve(self.kind, p)
        self.ready = True
        self.show()

    # ------------------------------------------------------------------------------------------------ the picture
    def frame_of(self, r):
        x, v, e = r["x"], r["v"], r["e"]
        top_e = e[-1]
        inside = np.where(v <= top_e)[0]
        lo, hi = x[inside[0]], x[inside[-1]]
        span = hi - lo
        if self.kind == "infinite":
            lo, hi = -0.06 * span, x[-1] + 0.06 * span
        elif self.kind == "linear":
            lo, hi = -0.06 * span, hi + 0.35 * span
        else:
            big = np.where((np.abs(r["psi"]) > 0.03 * np.abs(r["psi"]).max(axis=1, keepdims=True)).any(axis=0))[0]
            lo = max(x[0], min(lo - 0.1 * span, x[big[0]]))
            hi = min(x[-1], max(hi + 0.1 * span, x[big[-1]]))
        gap = float(np.median(np.diff(e))) if len(e) > 1 else max(abs(e[0]), 1e-3)
        ymax = top_e + 0.9 * gap
        if math.isfinite(r["top"]):                      # the edge of the well in view, unless it lies far above the levels shown
            ymax = max(ymax, min(1.12 * r["top"], top_e + 2.5 * gap))
        ymin = min(float(v.min()), 0.0) - 0.06 * (ymax - min(float(v.min()), 0.0))
        return (lo, hi), (ymin, ymax), gap

    def picture(self, tnow):
        r = self.res
        x, v, e, psi = r["x"], r["v"], r["e"], r["psi"]
        xlim, ylim, gap = self.frame_of(r)
        sc = Scene(xlim, ylim)
        vv = np.minimum(v, ylim[1] * 1.5)
        sc.potential(x, vv)
        if self.kind == "infinite":
            sc.walls([0.0, x[-1] + (x[1] - x[0])])
        elif self.kind == "linear":
            sc.walls([0.0])
        if "period" in r:
            w = (e[1] - e[0]) / S.HBAR_EV_FS
            dens = 0.5 * (psi[0] ** 2 + psi[1] ** 2) + psi[0] * psi[1] * math.cos(w * tnow)
            scale = 0.9 * gap / max(float((0.5 * (np.abs(psi[0]) + np.abs(psi[1])) ** 2).max()), 1e-30)
            sc.curve(x, e[0] + scale * dens, DENS, width=2, base=e[0], alpha=0.3)
        peak = max(float(np.abs(psi).max()), 1e-30)
        d = np.diff(e)
        for n in range(len(e)):
            col = COLS[n % len(COLS)]
            sides = ([d[n - 1]] if n > 0 else []) + ([d[n]] if n < len(d) else [])
            near = min(sides) if sides else gap
            amp = 0.42 * max(near, 0.35 * gap) / peak               # a doublet (double well) keeps a visible wave
            sc.level(e[n], xlim[0], xlim[1], col, f"n={n}")
            sc.curve(x, e[n] + amp * psi[n], col, width=2)
        return sc.img

    # ------------------------------------------------------------------------------------------------ results
    def show(self):
        if not self.ready or self.res is None:
            return
        t, r, v = self.t, self.res, self.app.view
        tnow = self.u * 2 * r["period"] if "period" in r else 0.0
        v.show_image(self.picture(tnow))
        cap = [t("cap_" + self.kind), t("cap_levels", n=len(r["e"]))]
        if "period" in r:
            xm = float(S.superposition_x(r["x"], r["psi"], r["e"], [tnow])[0])
            cap.append(t("cap_super", t=tnow, x=xm))
        v.caption = cap
        if self.at == "drawn":
            return
        self.at = "drawn"
        self.draw_plots()

    def draw_plots(self):
        t, r, pl = self.t, self.res, self.app.plots
        e, ex, x, psi = r["e"], r["exact"], r["x"], r["psi"]
        n = np.arange(len(e))
        series = [("points", n, e, C1, t("l_numeric"))]
        if ex is not None:
            series.insert(0, ("line", n, ex, C3, t("l_exact")))
        pl[0].show(t("p_levels"), series, "n", "E (eV)", xlim=(-0.5, len(e) - 0.5))
        xlim, _yl, _g = self.frame_of(r)
        sel = (x >= xlim[0]) & (x <= xlim[1])
        pl[1].show(t("p_psi"), [("line", x[sel], psi[k][sel], HEX[k], f"ψ{k}") for k in range(min(4, len(e)))], "x (nm)", "ψ (1/√nm)", xlim=xlim)
        if "period" in r:
            pl[2].show(t("p_xt"), [("line", r["times"], r["x_form"], C1, t("l_formula")), ("points", r["times"][::2], r["x_cn"][::2], C4, t("l_cn"))],
                       "t (fs)", "⟨x⟩ (nm)")
        else:
            pl[2].show(t("p_xt"), [], "t (fs)", "⟨x⟩ (nm)")
        self.info(self.lines())
        self.rows = (["n", "E_numerical_eV", "E_exact_eV"], [[int(k), float(e[k]), (float(ex[k]) if ex is not None else float("nan"))] for k in n],
                     f"Bound states, {self.kind} potential, parameters {r['p']} (x in nm, E in eV, m in electron masses); finite differences "
                     "with Richardson extrapolation")

    def lines(self):
        t, r = self.t, self.res
        e, ex, p = r["e"], r["exact"], r["p"]
        out = [t("i_note_bound"), t("i_levels", v=", ".join(f"{v:.6g}" for v in e[:5]) + (" …" if len(e) > 5 else ""))]
        if ex is not None:
            ok = np.isfinite(ex)
            err = float(np.max(np.abs(e[ok] / ex[ok] - 1))) if ok.any() else float("nan")
            out.append(t("i_exact_" + self.kind, r=err))
        else:
            out.append(t("i_exact_double"))
        k = self.kind
        if k == "finite":
            kap = math.sqrt((p["V0"] - e[0]) * p["m"] / S.C0)
            out.append(t("i_finite", n=len(e), z=p["a"] / 2 * math.sqrt(p["V0"] * p["m"] / S.C0), d=1 / kap))
        elif k == "harmonic":
            out.append(t("i_harmonic", w=p["hw"], l=math.sqrt(S.C0 / p["m"] / p["hw"])))
        elif k == "double" and len(e) >= 2:
            out.append(t("i_double", d=e[1] - e[0], s=S.H_EV_FS / (2 * (e[1] - e[0]))))
        elif k == "morse":
            hw = p["alpha"] * math.sqrt(4 * p["D"] * S.C0 / p["m"])
            lam = math.sqrt(p["D"] * p["m"] / S.C0) / p["alpha"]
            out.append(t("i_morse", w=hw, c=hw / 1.23984198e-4, n=int(math.ceil(lam - 0.5)), d=p["D"] - e[0]))
        elif k == "linear":
            out.append(t("i_linear", l=(S.C0 / p["m"] / p["F"]) ** (1 / 3)))
        elif k == "infinite":
            out.append(t("i_infinite", r=e[1] / e[0] if len(e) > 1 else float("nan")))
        if "period" in r:
            out.append(t("i_super", T=r["period"], a=float(np.ptp(r["x_form"])) / 2, d=float(np.max(np.abs(r["x_cn"] - r["x_form"]))),
                         n=float(np.max(np.abs(r["norm"] - 1)))))
        else:
            out.append(t("i_one_level"))
        return out

    def table(self):
        return self.rows if self.ready and self.res is not None else None
