"""Tab 5: the ideal gas and beyond. A gas of hard disks moved by exact event-driven molecular dynamics (the pressure from the
walls and from the collisions against the ideal gas law and the equation of state of hard disks, the speeds relaxing to the
Maxwell distribution), and the cycles of an ideal gas (Carnot, Otto, Diesel, Stirling) with their work, heat and efficiency."""
from __future__ import annotations

import math

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from stat_lab import ideal as I

SIZE = 480
BG, WALL, PISTON, INK = (250, 250, 247), (90, 90, 90), (120, 120, 120), (60, 60, 60)
LEG_COLOURS = (C1, C2, C3, C4)


def tk_error():
    import tkinter as tk
    return tk.TclError


def _speed_colour(v, vmax):
    """Slow disks blue, fast ones red (a picture)."""
    x = min(max(v / vmax, 0.0), 1.0)
    return (int(37 + 183 * x), int(99 - 61 * x), int(235 - 197 * x))


def disks_image(pos, vel_speed, sigma, vmax):
    """The disks in their box, coloured by speed (a picture; the box side is the unit of length)."""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (SIZE, SIZE), BG)
    dr = ImageDraw.Draw(img)
    pad = 20
    side = SIZE - 2 * pad
    dr.rectangle((pad - 2, pad - 2, pad + side + 2, pad + side + 2), outline=WALL, width=3)
    r = max(sigma / 2 * side, 1.5)
    for (x, y), v in zip(pos, vel_speed):
        cx, cy = pad + x * side, pad + (1 - y) * side
        dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=_speed_colour(v, vmax))
    return img


def piston_image(v_frac, t_frac):
    """A cylinder with a piston: the gas fills the fraction v_frac of the stroke; its colour goes from blue (cold) to red
    (hot) with t_frac (a picture)."""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (SIZE, SIZE), BG)
    dr = ImageDraw.Draw(img)
    x0, x1, y0, y1 = 90, SIZE - 90, 70, SIZE - 70
    top = y0 + (1 - v_frac) * (y1 - y0 - 40)
    gas = _speed_colour(t_frac, 1.0)
    dr.rectangle((x0, top + 14, x1, y1), fill=tuple(int(0.35 * c + 0.65 * 250) for c in gas))
    dr.line((x0, y0, x0, y1), fill=WALL, width=5)
    dr.line((x1, y0, x1, y1), fill=WALL, width=5)
    dr.line((x0, y1, x1, y1), fill=WALL, width=5)
    dr.rectangle((x0 + 3, top, x1 - 3, top + 14), fill=PISTON)
    dr.rectangle(((x0 + x1) / 2 - 8, 20, (x0 + x1) / 2 + 8, top), fill=PISTON)
    return img


class IdealPage(KindPage):
    key, kinds, seconds, repeats = "ideal", ("disks", "cycle"), 8.0, False

    def form(self, kind):
        t = self.t
        if kind == "disks":
            self.field("n", "g_n", 200)
            self.field("eta", "g_eta", 0.2)
            self.field("per", "g_per", 100)
            self.field("init", "g_init", "equal", {"equal": t("g_equal"), "maxwell": t("g_maxwell")})
        else:
            self.field("cyc", "g_cyc", "otto", {c: t("cy_" + c) for c in I.CYCLES})
            self.vars["cyc"].trace_add("write", lambda *_a: self.fit_ratio())
            self.field("gas", "g_gas", "di", {"mono": t("g_mono"), "di": t("g_di")})
            self.field("tc", "g_tc", 300)
            self.field("th", "g_th", 1500)
            self.field("ratio", "g_ratio", 8)

    def fit_ratio(self):
        """Choosing Carnot: if the volume ratio is too small for its two adiabats, offer twice the smallest one."""
        if self.get("cyc") != "carnot" or "ratio" not in self.vars:
            return
        try:
            gas = "mono" if self.get("gas") == "mono" else "di"
            low = I.carnot_min_ratio(gas, float(str(self.get("tc")).replace(",", ".")), float(str(self.get("th")).replace(",", ".")))
            if float(str(self.get("ratio")).replace(",", ".")) <= low * 1.0001:
                self.put("ratio", f"{math.ceil(2 * low):g}")
        except (ValueError, ZeroDivisionError, tk_error()):
            pass

    def uses_seed(self) -> bool:
        return self.kind == "disks"

    def start(self):
        """The cycle finishes at once and still plays its animation; the disks run in the background."""
        if self.kind == "disks":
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
        getattr(self, "c_" + self.kind)()

    def done_(self):
        self.ready = True
        if not self.playing:
            self.u = 1.0
        self.show()
        self.app.view.draw()

    # ----------------------------------------------------------------------------------------------------- start
    def c_disks(self):
        n = int(self.num("n", "g_n", 2, I.MAX_DISKS, True))
        eta = self.num("eta", "g_eta", 0.001, 0.55)
        per = self.num("per", "g_per", 5, 2000)
        if n * per > 400_000:
            raise ValueError(self.t("g_long", n=400_000))
        init = "maxwell" if self.get("init") == "maxwell" else "equal"
        k = math.ceil(math.sqrt(n))
        if 1.0 / k <= I.sigma_of(eta, n) * 1.0001:
            raise ValueError(self.t("g_dense"))
        seed = self.app.take_seed()
        self.par = dict(n=n, eta=eta, per=per, init=init, seed=seed)

        def run(put, stopped):
            try:
                put("disks", I.disks(n, eta, per_disk=per, start=init, seed=seed, stopped=stopped))
            except InterruptedError:
                return
        self.app.work(self, run)
        self.app.say(self.t("computing"))

    def c_cycle(self):
        cyc = self.get("cyc") if self.get("cyc") in I.CYCLES else "otto"
        gas = "mono" if self.get("gas") == "mono" else "di"
        tc = self.num("tc", "g_tc", 1, 1e5)
        th = self.num("th", "g_th", 1, 1e5)
        ratio = self.num("ratio", "g_ratio", 1.0001, 1e4)
        if th <= tc:
            raise ValueError(self.t("g_err_t"))
        try:
            res = I.cycle(cyc, gas, tc, th, ratio)
        except ValueError as exc:
            msg = str(exc)
            if "adiabats alone" in msg:
                a = I.carnot_min_ratio(gas, tc, th)
                raise ValueError(self.t("g_err_carnot", a=a)) from None
            if "temperature after compression" in msg:
                raise ValueError(self.t("g_err_hot", t2=tc * ratio ** (I.GAMMA[gas] - 1))) from None
            if "would pass V_max" in msg:
                raise ValueError(self.t("g_err_cutoff")) from None
            raise
        self.par = dict(cyc=cyc, gas=gas, tc=tc, th=th, ratio=ratio)
        self.res = res
        self.done_()

    def message(self, kind, data):
        if kind == "disks":
            self.res = data
            self.done_()

    # ----------------------------------------------------------------------------------------------------- results
    def show(self):
        if not self.ready or self.res is None:
            return
        getattr(self, "s_" + self.kind)()

    def s_disks(self):
        t, pl, v, p, r = self.t, self.app.plots, self.app.view, self.par, self.res
        nf = len(r["pic_t"])
        k = min(int(self.u * (nf - 1)), nf - 1)
        # speeds at the frame: the nearest speed sample in time
        j = int(np.argmin(np.abs(r["speed_t"] - r["pic_t"][k])))
        vmax = 3 * math.sqrt(2 * r["kT"])
        v.show_image(disks_image(r["pics"][k], r["speeds"][j], r["sigma"], vmax))
        v.caption = [t("cap_disks", n=r["n"], e=r["eta"]), t("cap_coll", c=float(r["speed_c"][j]))]
        if self.at == "drawn":
            return
        self.at = "drawn"
        half = r["speeds"][len(r["speeds"]) // 2:].ravel()
        top = 4 * math.sqrt(r["kT"])
        hist, edges = np.histogram(half, bins=30, range=(0, top), density=True)
        g = np.linspace(0, top, 300)
        pl[0].show(t("p_speed"), [("bars", edges, hist, C3, t("l_md")), ("line", g, I.maxwell_2d(g, r["kT"]), C1, t("l_maxwell"))],
                   "v", "f(v)")
        kr = I.kurtosis_ratio(r["speeds"])
        pl[1].show(t("p_kurt4"), [("line", [0, r["speed_c"][-1]], [2, 2], C1, t("l_mb2")), ("line", [0, r["speed_c"][-1]], [1, 1], "#888888", t("l_equal")),
                                  ("dots", r["speed_c"], kr, C4, t("l_md"))], t("q_coll_ax"), "⟨v⁴⟩/⟨v²⟩²", ylim=(0.8, 2.8))
        e = np.linspace(0.0, 0.6, 200)
        zw, zv = r["z_wall"], r["z_vir"]
        pl[2].show(t("p_eos"), [("line", e, I.z_henderson(e), C1, t("l_henderson")), ("line", e, I.z_virial(e), C2, t("l_virial")),
                                ("line", [0, 0.6], [1, 1], "#888888", t("l_idealgas")),
                                ("dots", [r["eta"]], [zw[0]], C4, t("l_zwall"), [zw[1]]), ("dots", [r["eta"]], [zv[0]], C3, t("l_zvir"), [zv[1]])],
                   "η", "Z = PA/NkT", ylim=(0.8, max(4.0, 1.15 * max(zw[0], zv[0]))))
        pooled = float(np.mean(half ** 4) / np.mean(half ** 2) ** 2)
        lines = [t("i_note_disks"),
                 t("i_disks_run", n=r["n"], e=r["eta"], s=r["sigma"], c=r["pairs"], w=r["walls"], tt=r["time"]),
                 t("i_disks_z", zw=zw[0], dzw=zw[1], zv=zv[0], dzv=zv[1], zh=float(I.z_henderson(r["eta"])), zs=float(I.z_virial(r["eta"]))),
                 t("i_disks_nu", nu=r["nu"], ne=r["nu_enskog"]),
                 t("i_disks_kurt", k=pooled, k0=float(kr[0]))]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["collisions_per_disk", "kurtosis_ratio", "H"], [[float(c), float(x), I.h_function(s, r["kT"])] for c, x, s in zip(r["speed_c"], kr, r["speeds"])],
                     f"Hard disks: N = {r['n']}, area fraction {r['eta']:g}, {r['per_disk']:g} collisions per disk, start {r['start']}, seed {r['seed']}; "
                     f"Z wall = {zw[0]:.5g} +- {zw[1]:.2g}, Z virial = {zv[0]:.5g} +- {zv[1]:.2g}, Henderson {float(I.z_henderson(r['eta'])):.5g}")

    def s_cycle(self):
        t, pl, v, p, r = self.t, self.app.plots, self.app.view, self.par, self.res
        legs = r["legs"]
        n_pts = sum(len(lg["V"]) for lg in legs)
        k = min(int(self.u * (n_pts - 1)), n_pts - 1)
        for li, lg in enumerate(legs):                                  # the state at this moment of the animation
            if k < len(lg["V"]):
                break
            k -= len(lg["V"])
        vmin, vmax = min(float(lg["V"].min()) for lg in legs), max(float(lg["V"].max()) for lg in legs)
        V, T = float(lg["V"][k]), float(lg["T"][k])
        v.show_image(piston_image((V - vmin) / (vmax - vmin) * 0.9 + 0.08, (T - p["tc"]) / (p["th"] - p["tc"])))
        v.caption = [t("cy_" + p["cyc"]) + ", " + t("leg_" + lg["kind"]), t("cap_state", T=T, V=V * 1e3)]
        P = float(lg["P"][k])
        pv = [("line", lg_["V"] * 1e3, lg_["P"] / 1e3, LEG_COLOURS[i], f"{i + 1}→{(i + 1) % 4 + 1} " + t("leg_" + lg_["kind"])) for i, lg_ in enumerate(legs)]
        pv.append(("dots", [V * 1e3], [P / 1e3], "#888888", t("l_now")))
        pl[0].show(t("p_pv"), pv, "V (L)", "P (kPa)", logx=True, logy=True)
        s0, ts = 0.0, []
        for i, lg_ in enumerate(legs):
            ts.append(("line", s0 + lg_["S_rel"], lg_["T"], LEG_COLOURS[i], f"{i + 1}→{(i + 1) % 4 + 1}"))
            s0 = s0 + float(lg_["S_rel"][-1])
        pl[1].show(t("p_ts"), ts, "S − S₁ (J/K)", "T (K)")
        if self.at == "drawn":
            return
        self.at = "drawn"
        g = r["gamma"]
        rr = np.geomspace(1.2, max(40.0, 2 * p["ratio"]), 200)
        otto = np.where(p["tc"] * rr ** (g - 1) < p["th"], I.otto_efficiency(rr, g), np.nan)   # Otto needs T after compression below T_hot
        eff = [("line", rr, np.full(len(rr), r["carnot"]), "#888888", t("l_carnot_bound")), ("line", rr, otto, C1, t("cy_otto"))]
        dies = []
        for x in rr:
            t2 = p["tc"] * x ** (g - 1)
            rc = p["th"] / t2
            dies.append(float(I.diesel_efficiency(x, rc, g)) if t2 < p["th"] and rc < x else np.nan)
        eff.append(("line", rr, np.array(dies), C2, t("cy_diesel")))
        eff.append(("dots", [p["ratio"]], [r["eff"]], C4, t("l_this_cycle")))
        pl[2].show(t("p_eff"), eff, t("q_ratio_ax"), "η", logx=True, ylim=(0, 1))
        st = r["states"]
        lines = [t("i_note_cycle"),
                 t("i_cyc_states", s=", ".join(f"{i + 1}: {s_[2]:.0f} K, {s_[1] * 1e3:.3g} L, {s_[0] / 1e3:.4g} kPa" for i, s_ in enumerate(st))),
                 t("i_cyc_work", w=r["W"], q=r["Q_in"], e=r["eff"], x=r["eff_exact"], c=r["carnot"])]
        if p["cyc"] == "stirling":
            lines.append(t("i_cyc_regen", e=r["eff_regen"], c=r["carnot"]))
        lines.append(t("i_cyc_entropy", s=r["dS"], c=r["clausius"]))
        self.lines_ = lines
        self.info(lines)
        rows = []
        for i, lg_ in enumerate(legs):
            for V_, P_, T_ in zip(lg_["V"][::25], lg_["P"][::25], lg_["T"][::25]):
                rows.append([i + 1, float(V_), float(P_), float(T_)])
        self.rows = (["leg", "V_m3", "P_Pa", "T_K"], rows,
                     f"{p['cyc']} cycle, {'monatomic' if p['gas'] == 'mono' else 'diatomic'} ideal gas, 1 mol, T {p['tc']:g}–{p['th']:g} K, volume ratio {p['ratio']:g}: "
                     f"W = {r['W']:.6g} J, Q_in = {r['Q_in']:.6g} J, efficiency {r['eff']:.6f} (formula {r['eff_exact']:.6f})")

    def table(self):
        return self.rows if self.ready and self.res is not None else None
