"""Tab 2: tunnelling. A rectangular barrier and two barriers (resonant tunnelling) by transfer matrices against the closed
formulas, and a Gaussian wave packet in time (Crank–Nicolson) whose transmitted part is compared with T(E) averaged over the
packet's own energies."""
from __future__ import annotations

import math

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from lab_common.plotview import log_limits
from quantum_lab import schro as S
from lab_common.scene import Scene

WAVE, ENV, DENS = (96, 165, 250), (148, 163, 184), (253, 224, 71)


def barrier_result(v0, a, e, m):
    bounds, pots = S.regions_barrier(v0, a)
    top = max(3 * v0, 2 * e)
    grid = np.linspace(top / 1500, top, 1500)
    T, amp = S.transmission(grid, bounds, pots, m)
    Te, ampe = S.transmission([e], bounds, pots, m)
    R = float(np.abs(ampe[0, 0, 1]) ** 2)
    widths = np.linspace(0.02 * a, 3 * a, 300)
    tw = np.array([S.transmission([e], *S.regions_barrier(v0, w), m)[0][0] for w in widths])
    out = {"grid": grid, "T": T, "exact": S.barrier_exact(grid, v0, a, m), "e": e, "Te": float(Te[0]), "R": R,
           "Te_exact": float(S.barrier_exact([e], v0, a, m)[0]), "widths": widths, "Tw": tw, "bounds": bounds, "pots": pots}
    if e < v0:
        kap = math.sqrt((v0 - e) * m / S.C0)
        out["kappa"] = kap
        out["Tw_thick"] = 16 * e * (v0 - e) / v0 ** 2 * np.exp(-2 * kap * widths)
    return out


def double_result(v0, a, w, e, m):
    from scipy.optimize import brentq, minimize_scalar
    bounds, pots = S.regions_double(v0, a, w)
    top = 1.5 * v0
    grid = np.linspace(top / 8000, top, 8000)
    T, _amp = S.transmission(grid, bounds, pots, m)
    peaks = []
    for r0 in S.resonances(grid, T, 0.5):
        f = minimize_scalar(lambda x: -S.transmission([x], bounds, pots, m)[0][0], bounds=(r0 - 2 * (grid[1] - grid[0]), r0 + 2 * (grid[1] - grid[0])),
                            method="bounded", options={"xatol": 1e-13})
        peaks.append((float(f.x), float(-f.fun)))
    out = {"grid": grid, "T": T, "peaks": peaks, "e": e, "Te": float(S.transmission([e], bounds, pots, m)[0][0]), "bounds": bounds, "pots": pots,
           "well": S.finite_well_levels(w, v0, m, 4)}
    if peaks:
        er, tmax = peaks[0]

        def half(x):
            return S.transmission([x], bounds, pots, m)[0][0] - tmax / 2
        step = max(grid[1] - grid[0], 1e-9)
        lo = er
        while half(lo) > 0 and lo > step:
            lo -= step
        hi = er
        while half(hi) > 0 and hi < top * 2:
            hi += step
        e1, e2 = brentq(half, max(lo, 1e-12), er, xtol=1e-14), brentq(half, er, hi, xtol=1e-14)
        gam = e2 - e1
        zoom = np.linspace(er - 4 * gam, er + 4 * gam, 400)
        out.update(gamma=gam, zoom=zoom, Tz=S.transmission(zoom, bounds, pots, m)[0], bw=tmax * (gam / 2) ** 2 / ((zoom - er) ** 2 + (gam / 2) ** 2))
        xs = np.linspace(-0.5 * w, 2 * a + 1.5 * w, 800)
        out["xs"] = xs
        out["dens_res"] = np.abs(S.wave_on(xs, er, bounds, pots, m)) ** 2
        out["dens_e"] = np.abs(S.wave_on(xs, e, bounds, pots, m)) ** 2
    return out


class TunnelPage(KindPage):
    key, kinds, seconds, repeats = "tunnel", ("barrier", "resonant", "packet"), 8.0, True

    def form(self, kind):
        if kind == "barrier":
            self.pair("t_pair_b", ("V0", 1.0), ("a", 0.5))
            self.field("E", "t_E", 0.5)
        elif kind == "resonant":
            self.pair("t_pair_d", ("V0", 0.3), ("a", 2.0), ("w", 5.0))
            self.field("E", "t_E", 0.05)
        else:
            self.pair("t_pair_p", ("E", 0.5), ("sigma", 3.0))
            self.pair("t_pair_b", ("V0", 0.6), ("a", 0.5))
        self.field("m", "b_m", 0.067 if kind == "resonant" else 1.0)

    def uses_seed(self) -> bool:
        return False

    def start(self):
        if self.kind != "packet":
            return super().start()
        self.u = 0.0
        self.playing = self.running = True
        try:
            self.compute()
        except Exception:
            self.playing = self.running = False
            raise
        self.app.say(self.t("running"))

    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend = [], [], []
        self.ready, self.res, self.at = False, None, -1
        m = self.num("m", "b_m", 1e-3, 1e5)
        if self.kind == "barrier":
            v0, a = self.num("V0", "t_V0", 1e-4, 100), self.num("a", "t_a", 1e-3, 100)
            e = self.num("E", "t_E", 1e-5, 1000)
            self.par = dict(V0=v0, a=a, E=e, m=m)
            self.res = barrier_result(v0, a, e, m)
            self.done_()
        elif self.kind == "resonant":
            v0, a, w = self.num("V0", "t_V0", 1e-4, 100), self.num("a", "t_a", 1e-3, 100), self.num("w", "t_w", 1e-3, 200)
            e = self.num("E", "t_E", 1e-5, 1000)
            self.par = dict(V0=v0, a=a, w=w, E=e, m=m)
            self.res = double_result(v0, a, w, e, m)
            self.done_()
        else:
            e0, sig = self.num("E", "t_E0", 1e-3, 100), self.num("sigma", "t_sigma", 0.2, 100)
            v0, a = self.num("V0", "t_V0", 0.0, 100), self.num("a", "t_a", 1e-3, 100)
            self.par = dict(E0=e0, sigma=sig, V0=v0, a=a, m=m)
            plan = S.packet_plan(e0, sig, v0, a, m)
            if plan["steps"] * plan["points"] > 4e8:
                raise ValueError(self.t("t_too_long"))
            if plan["kh"] > 0.6:
                raise ValueError(self.t("t_too_coarse"))

            def run(put, stopped):
                try:
                    r = S.packet(e0, sig, v0, a, m, stopped=stopped)
                except ValueError as err:
                    put("fail", str(err))
                    return
                if not stopped():
                    put("packet", r)
            self.app.work(self, run)
            self.app.say(self.t("computing"))

    def message(self, kind, data):
        if kind == "packet":
            self.res = data
            self.done_()
        elif kind == "fail":
            self.halt()
            self.app.say(self.t("t_too_long" if "long" in data else "t_too_coarse"), error=True)

    def done_(self):
        self.ready = True
        self.show()
        self.app.view.draw()

    # ------------------------------------------------------------------------------------------------ pictures
    def wave_picture(self, tnow):
        r, p = self.res, self.par
        bounds, pots = r["bounds"], r["pots"]
        width = bounds[-1] - bounds[0]
        k = math.sqrt(p["E"] * p["m"] / S.C0)
        lam = 2 * math.pi / k
        lo, hi = bounds[0] - max(2.5 * lam, 1.2 * width), bounds[-1] + max(2.5 * lam, 1.2 * width)
        xs = np.linspace(lo, hi, 900)
        psi = S.wave_on(xs, p["E"], bounds, pots, p["m"])
        top = max(p["V0"], p["E"]) * 1.6
        sc = Scene((lo, hi), (-0.08 * top, top))
        edge = np.concatenate([[lo], np.repeat(bounds, 2), [hi]])
        vv = np.repeat(pots, 2)
        sc.potential(edge, vv)
        amp = 0.32 * top / max(float(np.abs(psi).max()), 1e-30)
        sc.level(p["E"], lo, hi, (148, 163, 184), "E")
        sc.curve(xs, p["E"] + amp * np.abs(psi), ENV, width=1)
        sc.curve(xs, p["E"] - amp * np.abs(psi), ENV, width=1)
        sc.curve(xs, p["E"] + amp * np.real(psi * np.exp(-1j * p["E"] / S.HBAR_EV_FS * tnow)), WAVE, width=2)
        return sc.img

    def packet_picture(self, i):
        r, p = self.res, self.par
        x, dens = r["x"], r["frames"][i]
        top = max(p["V0"], p["E0"]) * 1.6
        sc = Scene((x[0], x[-1]), (-0.08 * top, top))
        sc.potential(x, r["v"])
        sc.level(p["E0"], x[0], x[-1], (148, 163, 184), "E₀")
        peak = float(r["frames"][0].max())
        sc.curve(x, 0.85 * top * dens / peak, DENS, width=2, base=0.0, alpha=0.35)
        return sc.img

    # ------------------------------------------------------------------------------------------------ results
    def show(self):
        if not self.ready or self.res is None:
            return
        t, v, p, r = self.t, self.app.view, self.par, self.res
        if self.kind == "packet":
            i = min(int(self.u * (len(r["t"]) - 1) + 0.5), len(r["t"]) - 1)
            v.show_image(self.packet_picture(i))
            v.caption = [t("cap_packet"), t("cap_time", t=float(r["t"][i])), t("cap_lr", l=float(r["left"][i]), r=float(r["right"][i]))]
        else:
            period = S.H_EV_FS / p["E"]
            v.show_image(self.wave_picture(self.u * 4 * period))
            v.caption = [t("cap_" + self.kind), t("cap_T", T=r["Te"])]
        if self.at == "drawn":
            return
        self.at = "drawn"
        getattr(self, "s_" + self.kind)()

    def s_barrier(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        g = r["grid"]
        pl[0].show(t("p_TE"), [("line", g, r["T"], C1, t("l_tm")), ("points", g[::60], r["exact"][::60], C4, t("l_exact"))], "E (eV)", "T",
                   ylim=(0, 1.05), marks=[(p["V0"], "#888888", "V₀"), (p["E"], C2, "E")])
        series = [("line", r["widths"], r["Tw"], C1, t("l_tm"))]
        if "Tw_thick" in r:
            series.append(("line", r["widths"], r["Tw_thick"], C3, t("l_thick")))
        pl[1].show(t("p_Ta"), series, "a (nm)", "T", logy="Tw_thick" in r, marks=[(p["a"], C2, "a")])
        k = math.sqrt(p["E"] * p["m"] / S.C0)
        xs = np.linspace(-3 * 2 * math.pi / k, p["a"] + 3 * 2 * math.pi / k, 700)
        d = np.abs(S.wave_on(xs, p["E"], r["bounds"], r["pots"], p["m"])) ** 2
        pl[2].show(t("p_dens"), [("line", xs, d, C1, "|ψ|²")], "x (nm)", "|ψ|²", marks=[(0.0, "#888888", ""), (p["a"], "#888888", "")])
        lines = [t("i_note_barrier"), t("i_T", T=r["Te"], x=r["Te_exact"], d=abs(r["Te"] - r["Te_exact"])), t("i_RT", r=r["R"], s=r["R"] + r["Te"] - 1)]
        if "kappa" in r:
            lines.append(t("i_kappa", k=r["kappa"], d=1 / r["kappa"], x=2 * r["kappa"] * p["a"]))
        else:
            lines.append(t("i_above", n=math.sqrt((p["E"] - p["V0"]) * p["m"] / S.C0) * p["a"] / math.pi))
        lines.append(t("i_unit_E", e=p["E"], l=2 * math.pi / k))
        self.lines_ = lines
        self.info(lines)
        self.rows = (["E_eV", "T_transfer_matrix", "T_exact"], np.column_stack([g, r["T"], r["exact"]]).tolist(),
                     f"Rectangular barrier V0 = {p['V0']} eV, a = {p['a']} nm, m = {p['m']} m_e: transmission by transfer matrices and the closed formula")

    def s_resonant(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        g = r["grid"]
        marks = [(e, C4, "") for e, _ in r["peaks"][:4]] + [(p["V0"], "#888888", "V₀")]
        pl[0].show(t("p_TE"), [("line", g, r["T"], C1, t("l_tm"))], "E (eV)", "T", logy=True, ylim=log_limits(1e-12, r["T"]), marks=marks)
        lines = [t("i_note_double")]
        if "gamma" in r:
            er = r["peaks"][0][0]
            pl[1].show(t("p_zoom"), [("line", r["zoom"], r["Tz"], C1, t("l_tm")), ("points", r["zoom"][::16], r["bw"][::16], C4, t("l_bw"))],
                       "E (eV)", "T", ylim=(0, 1.05))
            pl[2].show(t("p_dens2"), [("line", r["xs"], r["dens_res"], C4, t("l_atres")), ("line", r["xs"], r["dens_e"], C1, t("l_atE"))],
                       "x (nm)", "|ψ|²", logy=True, ylim=log_limits(1e-9, r["dens_res"], r["dens_e"]), marks=[(b, "#888888", "") for b in r["bounds"]])
            lines.append(t("i_res", e=", ".join(f"{e:.5g}" for e, _ in r["peaks"][:4]), t=r["peaks"][0][1]))
            well = r["well"][np.isfinite(r["well"])]
            lines.append(t("i_well", e=", ".join(f"{e:.5g}" for e in well[:3]) if len(well) else "—"))
            lines.append(t("i_gamma", g=r["gamma"] * 1e3, tau=S.HBAR_EV_FS / r["gamma"], b=float(np.max(np.abs(r["Tz"] - r["bw"])))))
        else:
            pl[1].show(t("p_zoom"), [], "E (eV)", "T")
            pl[2].show(t("p_dens2"), [], "x (nm)", "|ψ|²")
            lines.append(t("i_nores"))
        lines.append(t("i_TE", e=p["E"], T=r["Te"]))
        self.lines_ = lines
        self.info(lines)
        self.rows = (["E_eV", "T_transfer_matrix"], np.column_stack([g, r["T"]]).tolist(),
                     f"Double barrier V0 = {p['V0']} eV, barriers a = {p['a']} nm, well w = {p['w']} nm, m = {p['m']} m_e: transfer matrices")

    def s_packet(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        tt = r["t"]
        pl[0].show(t("p_lr"), [("line", tt, r["left"], C1, t("l_left")), ("line", tt, r["right"], C4, t("l_right")),
                               ("line", [tt[0], tt[-1]], [r["expected"]] * 2, C3, t("l_expected"))], "t (fs)", "P", ylim=(0, 1.05))
        pl[1].show(t("p_spec"), [("line", r["e_k"], r["w_k"], C1, t("l_weight")), ("line", r["e_k"], r["T_k"], C4, "T(E)")], "E (eV)", "",
                   ylim=(0, 1.05), marks=[(p["V0"], "#888888", "V₀")])
        pl[2].show(t("p_final"), [("line", r["x"], r["frames"][-1], C1, "|ψ|²")], "x (nm)", "|ψ|² (nm⁻¹)",
                   marks=[(b, "#888888", "") for b in r["bounds"]])
        lines = [t("i_note_packet"), t("i_trans", c=float(r["right"][-1]), e=r["expected"], d=float(r["right"][-1]) - r["expected"]),
                 t("i_norm", n=abs(r["norm"] - 1)), t("i_vg", v=r["vg"], s=r["steps"], dt=r["dt"], g=len(r["x"]), h=float(r["x"][1] - r["x"][0]))]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["t_fs", "P_left", "P_right"], np.column_stack([tt, r["left"], r["right"]]).tolist(),
                     f"Gaussian packet E0 = {p['E0']} eV, sigma = {p['sigma']} nm, barrier V0 = {p['V0']} eV, a = {p['a']} nm, m = {p['m']} m_e (Crank–Nicolson)")

    def table(self):
        return self.rows if self.ready and self.res is not None else None
