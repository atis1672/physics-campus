"""The linac page: acceleration in nine-cell 1.3 GHz superconducting cavities (electrons tracked through the standing-wave
field), a magnetic chicane that compresses the bunch (exact path length of every electron), and the wavelength of an infrared
free-electron laser (undulator resonance). Numbers come from particle_lab.linac; the 3D picture is an illustration."""
from __future__ import annotations

import math

import numpy as np

from lab_common.kinds import KindPage, box
from lab_common.page import C1, C2, C3, C4
from particle_lab import linac as L

CELL_COL, MODULE, BEAM, HOT, COLD, GLOW = (120, 160, 220), (90, 110, 150), (130, 220, 255), (255, 110, 90), (90, 150, 255), (255, 235, 120)
NORTH, SOUTH, DIPOLE = (230, 80, 80), (80, 130, 240), (90, 150, 255)
HC_MEV_UM = 1.23984198                       # hc = 1.23984198 eV·µm: photon energy in meV = 1000·hc / λ[µm]

# what the TARLA button writes into the form of each experiment (published figures; the rest are examples, see the texts)
TARLA_FIELDS = {
    "rf": {"w_inj": 0.25, "n_cav": 4, "e_acc": 10, "phase": 0, "sigma_ps": 2, "spread_kev": 10, "count": 1000},
    "chicane": {"w_mev": 30, "v_mev": 20.8, "phase": -10, "sigma_ps": 2, "spread_kev": 20, "q_pc": 77, "theta": 10, "lb": 0.2, "d1": 1, "d2": 0.5},
    "irfel": {"w_mev": 30, "und": "U90", "period": 90, "k": 1.5, "periods": 40},
}


def runs(ok):
    """(start, stop) of every run of True in a boolean array, for curves with gaps."""
    out, start = [], None
    for i, v in enumerate(list(ok) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if i - start > 1:
                out.append((start, i))
            start = None
    return out


class LinacPage(KindPage):
    key, kinds, seconds, kind_label = "linac", ("rf", "chicane", "irfel"), 7.0, "la_kind"
    advanced = ("sigma_ps", "spread_kev", "count", "lb", "d1", "d2")

    def uses_seed(self):
        return self.kind != "irfel"

    def form(self, kind):
        f, p, t = self.field, self.pair, self.t
        d = TARLA_FIELDS[kind]
        if kind == "rf":
            f("w_inj", "la_w_inj", d["w_inj"])
            p("la_cav3", ("n_cav", d["n_cav"]), ("e_acc", d["e_acc"]), ("phase", d["phase"]))
            p("la_bunch2", ("sigma_ps", d["sigma_ps"]), ("spread_kev", d["spread_kev"]))
            f("count", "la_count", d["count"])
        elif kind == "chicane":
            p("la_energy3", ("w_mev", d["w_mev"]), ("v_mev", d["v_mev"]), ("phase", d["phase"]))
            p("la_bunch2", ("sigma_ps", d["sigma_ps"]), ("spread_kev", d["spread_kev"]))
            f("q_pc", "la_q", d["q_pc"])
            p("la_geom4", ("theta", d["theta"]), ("lb", d["lb"]), ("d1", d["d1"]), ("d2", d["d2"]))
        else:
            f("w_mev", "la_e", d["w_mev"])
            w = f("und", "la_und", d["und"], {"U25": "U25 (TARLA)", "U90": "U90 (TARLA)", "own": t("la_own")})
            w.bind("<<ComboboxSelected>>", lambda _e: self.undulator_chosen())
            p("la_und2", ("period", d["period"]), ("k", d["k"]))
            f("periods", "la_periods", d["periods"])
        self.button("la_tarla", self.tarla)

    def undulator_chosen(self):
        u = self.get("und")
        if u in L.UNDULATORS:
            per, n, (k0, k1) = L.UNDULATORS[u]
            self.put("period", per)
            self.put("periods", n)
            try:
                k = float(self.get("k"))
            except ValueError:
                k = k1
            self.put("k", round(min(max(k, k0), k1), 3))
        self.opened()

    def tarla(self):
        for name, value in TARLA_FIELDS[self.kind].items():
            if name in self.vars:
                self.put(name, value)
        self.opened()
        self.app.say(self.t("la_tarla_set"))

    def table(self):
        return self.rows if self.ready else None

    def apply(self, act, val):
        if act == "energy":
            for name in ("w_inj", "w_mev"):
                if name in self.vars:
                    self.put(name, round(float(val), 6))
                    return True
        return super().apply(act, val)

    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend, v.labels = [], [], [], []
        getattr(self, "do_" + self.kind)()
        self.ready = True
        self.show()
        self.info(self.lines_)

    # ------------------------------------------------------------ RF cavities
    def do_rf(self):
        t, n, pl = self.t, self.num, self.app.plots
        w0 = n("w_inj", "la_w_inj", 0.05, 1000)
        nc, e = n("n_cav", "la_cav3", 1, 16, True), n("e_acc", "la_cav3", 0.1, 40)
        ph = n("phase", "la_cav3", -90, 90)
        sig, spr = n("sigma_ps", "la_bunch2", 0, 20), n("spread_kev", "la_bunch2", 0, 2000)
        cnt = n("count", "la_count", 50, 20000, True)
        seed = self.app.take_seed()
        try:
            r = L.linac(w0, nc, e, ph, sig, spr, n=cnt, seed=seed)
        except ValueError:
            raise ValueError(t("la_rf_alllost")) from None
        if r["ref_lost"]:
            raise ValueError(t("la_rf_reflost"))
        self.res = r
        # gain in the first cavity against the phase, for this energy in and for beta = 1
        grid = np.radians(np.linspace(-180, 180, 145))
        out, _t, low = L.through_cavity(np.full(grid.size, w0), np.zeros(grid.size), e, grid, lowest=True)
        gain = np.where(low < L.STOPPED, np.nan, out - w0)                   # stopped electrons are not followed: no curve there
        crest = float(r["phases"][0]) - math.radians(ph)
        deg = np.degrees(grid)
        fast_gain = e * L.ACTIVE * np.cos(grid)
        ser = [("line", deg[a:b], gain[a:b], C1, t("la_l_slow") if i == 0 else "") for i, (a, b) in enumerate(runs(np.isfinite(gain)))]
        top = float(np.nanmax(np.concatenate([gain[np.isfinite(gain)], fast_gain])))
        low_ = float(np.nanmin(np.concatenate([gain[np.isfinite(gain)], fast_gain])))
        pl[0].show(t("la_p_phase"), ser + [("line", deg, fast_gain, C2, t("la_l_fast"))], t("la_x_phase"), "MeV",
                   xlim=(-180, 180), ylim=(low_ - 0.05 * (top - low_), top + 0.05 * (top - low_)),
                   marks=[(math.degrees(crest), C4, ""), (math.degrees(float(r["phases"][0])), "#94a3b8", "")])
        z = np.arange(nc + 1) * L.ACTIVE
        fast = w0 + np.arange(nc + 1) * e * L.ACTIVE * math.cos(math.radians(ph))
        pl[1].show(t("la_p_along"), [("line", z, fast, C2, t("la_l_fast")), ("points", z, r["ref_w"], C1, t("la_l_ref"))], t("la_x_cav"), "MeV")
        dt, w = r["end"]
        k = np.random.default_rng(2).permutation(len(dt))[:600]
        ref = float(r["ref_w"][-1])
        tt = np.linspace(float(dt.min()), float(dt.max()), 100) if len(dt) else np.zeros(2)
        v_tot = nc * e * L.ACTIVE
        om = 2 * math.pi * L.F_RF
        expect = 1000 * v_tot * (np.cos(math.radians(ph) + om * tt) - math.cos(math.radians(ph)))
        pl[2].show(t("la_p_long"), [("scatter", 1e12 * dt[k], 1000 * (w[k] - ref), C1, t("la_l_bunch")), ("line", 1e12 * tt, expect, C2, t("la_l_fast"))], "Δt (ps)", "ΔE (keV)")
        g_rel = L.gain_relativistic(nc, e, ph)
        m_rel, s_rel = L.spread_relativistic(nc, e, ph, sig, spr)
        self.lines_ = [t("la_note_rf"), t("la_rf_out_tarla" if ref > 40.0 else "la_rf_out", w=ref, g=w0 + g_rel), t("la_rf_spread", s=1000 * r["w_rms"], r=1000 * s_rel),
                       t("la_rf_len", a=1e12 * float(np.std(r["start"][0])), b=1e12 * r["t_rms"]), t("la_rf_slip", p=math.degrees(crest), b=float(L.beta_of(w0))),
                       t("la_rf_power", p=e * L.ACTIVE * math.cos(math.radians(ph)))]
        if r["lost"]:
            self.lines_.append(t("la_rf_lost", n=r["lost"]))
        self.rows = ["dt_ps", "energy_MeV"], np.column_stack([1e12 * dt, w]).tolist(), f"linac {nc} cavities {e:g} MV/m, phase {ph:g} deg, in {w0:g} MeV, seed {seed}"
        v = self.app.view
        v.look(-0.5, 0.35, (0, 0, 0), 1.7)
        span = 3.2 / nc
        size = min(1.0, 5.0 / nc)
        xs = np.linspace(0, 1, 9 * 16 + 1)
        r_ = size * (0.07 + 0.13 * np.abs(np.sin(math.pi * xs * 9)) ** 0.8)    # iris and equator of the nine cells
        ring = np.linspace(0, 2 * math.pi, 33)
        for i in range(nc):
            x0 = -1.6 + i * span
            x = x0 + 0.1 * span + 0.8 * span * xs
            for s_ in (1, -1):
                v.frames.append((np.column_stack([x, s_ * r_, 0 * x]), CELL_COL, 1, False))
                v.frames.append((np.column_stack([x, 0 * x, s_ * r_]), CELL_COL, 1, False))
            for j in range(9):
                xe = x0 + 0.1 * span + 0.8 * span * (j + 0.5) / 9
                v.frames.append((np.column_stack([0 * ring + xe, 0.2 * size * np.cos(ring), 0.2 * size * np.sin(ring)]), CELL_COL, 1, True))
            v.frames += [(q, MODULE, 1, True) for q in box(x0 + 0.04 * span, x0 + 0.96 * span, 0.3 * size, 0.3 * size)]
        v.legend = [(CELL_COL, t("la_l_cell")), (BEAM, t("la_l_bunch")), (HOT, "+ΔE"), (COLD, "−ΔE")]
        g = np.random.default_rng(3)
        self.pick_ = np.random.default_rng(4).permutation(len(dt))[:260]
        self.side = g.normal(0, 0.02, (len(self.pick_), 2))
        self.span_t = float(max(np.std(dt[self.pick_]), np.std(r["start"][0][self.pick_]), 1e-14))

    def show_rf(self, v):
        r, t = self.res, self.t
        nc = r["n_cav"]
        go = -1.75 + 3.5 * self.u
        frac = float(np.clip((go + 1.6) / 3.2, 0, 1))
        k = self.pick_
        dt = (1 - frac) * r["start"][0][k] + frac * r["end"][0][k]
        w_ref = float(np.interp(frac * nc, np.arange(nc + 1), r["ref_w"]))
        dw = (1 - frac) * (r["start"][1][k] - r["ref_w"][0]) + frac * (r["end"][1][k] - r["ref_w"][-1])
        x = go - 0.12 * dt / self.span_t
        q = np.clip(dw / (3 * max(float(np.std(dw)), 1e-9)), -1, 1)[:, None]
        white = np.array([[200, 210, 225.0]])
        col = np.where(q > 0, white * (1 - q) + np.array([HOT]) * q, white * (1 + q) - np.array([COLD]) * q)
        v.dots = (np.column_stack([x, self.side]), col, 2.2, None)
        v.caption = [t("la_cap_rf", w=w_ref, b=float(L.beta_of(w_ref))), t("la_cap_rf2")]

    # ------------------------------------------------------------- chicane
    def do_chicane(self):
        t, n, pl = self.t, self.num, self.app.plots
        w, vv = n("w_mev", "la_energy3", 1, 20000), n("v_mev", "la_energy3", 0, 20000)
        if vv > w:
            raise ValueError(t("bad", f=t("la_energy3")))
        ph = n("phase", "la_energy3", -90, 90)
        sig, spr = n("sigma_ps", "la_bunch2", 0.01, 50), n("spread_kev", "la_bunch2", 0, 5000)
        q = n("q_pc", "la_q", 0, 10000)
        th = n("theta", "la_geom4", 0, 30)
        if th < 0.1:
            raise ValueError(t("la_ch_bad"))
        lb, d1, d2 = n("lb", "la_geom4", 0.01, 5), n("d1", "la_geom4", 0, 50), n("d2", "la_geom4", 0, 50)
        seed = self.app.take_seed()
        c = L.compress(w, vv, ph, sig, spr, q, th, lb, d1, d2, n=20000, seed=seed)
        self.res, self.geo = c, (th, lb, d1, d2)
        k = np.random.default_rng(2).permutation(len(c["z0"]))[:500]
        pl[0].show(t("la_p_zd"), [("scatter", 1e3 * c["z0"][k], 100 * c["d0"][k], C2, t("la_l_before")), ("scatter", 1e3 * c["z1"][k], 100 * c["d0"][k], C1, t("la_l_after"))],
                   "z (mm)", "δ (%)")
        h0, e0 = np.histogram(c["z0"], bins=80)
        cur = lambda h, e_: h / len(c["z0"]) * q * 1e-12 * L.C / (e_[1] - e_[0])  # noqa: E731
        mid = lambda e_: 0.5 * (e_[1:] + e_[:-1])  # noqa: E731
        pl[1].show(t("la_p_cur"), [("line", 1e3 * mid(e0), cur(h0, e0), C2, t("la_l_before")), ("line", 1e3 * mid(c["edges"]), cur(c["hist"], c["edges"]), C1, t("la_l_after"))], "z (mm)", "A")
        # length against R56: the bend angle swept, the same electrons tracked with the exact path, and the linear formula
        thetas = np.linspace(0.2, min(30.0, max(th * 2.0, self.full_angle(c, lb, d1, d2) * 1.6, 1.0)), 40)
        sub = np.random.default_rng(5).permutation(len(c["z0"]))[:4000]
        z0, d0 = c["z0"][sub], c["d0"][sub]
        r56s, exact, lin = [], [], []
        sd = spr * 1e-3 / (w + L.ME)
        for a in thetas:
            r56 = L.chicane_r56(a, lb, d1, d2)[0]
            zf = z0 - (L.chicane_path(d0, a, lb, d1, d2) - float(L.chicane_path(0.0, a, lb, d1, d2)))
            r56s.append(1e3 * r56)
            exact.append(1e12 * float(np.std(zf)) / L.C)
            lin.append(1e12 * math.sqrt((1 + c["h"] * r56) ** 2 * c["sigma0"] ** 2 + (r56 * sd) ** 2) / L.C)
        pl[2].show(t("la_p_scan"), [("points", r56s, exact, C1, t("la_l_exact")), ("line", r56s, lin, C2, t("la_l_lin"))], "R56 (mm)", "σt (ps)",
                   marks=[(1e3 * c["r56"], C4, "")])
        ps = 1e12 / L.C
        self.lines_ = [t("la_note_ch"), t("la_ch_r56", r=1e3 * c["r56"], s=1e3 * L.r56_small_angle(th, lb, d1)), t("la_ch_t566", t=1e3 * c["t566"])]
        self.lines_ += [t("la_ch_chirp", h=c["h"], f=1e3 * c["full"])] if c["h"] < 0 else [t("la_ch_wrong")]
        self.lines_ += [t("la_ch_len", a=c["sigma0"] * ps, b=c["sigma1"] * ps, c=c["sigma_linear"] * ps), t("la_ch_peak", a=c["i0"], b=c["i1"])]
        if c["h"] < 0 and c["r56"] > c["full"]:
            self.lines_.append(t("la_ch_over"))
        self.lines_.append(t("la_ch_example"))
        self.rows = ["z_before_mm", "delta", "z_after_mm"], np.column_stack([1e3 * c["z0"], c["d0"], 1e3 * c["z1"]])[::10].tolist(), \
            f"chicane {th:g} deg, dipoles {lb:g} m, drifts {d1:g}/{d2:g} m, R56 {1e3 * c['r56']:.4g} mm, seed {seed}"
        self.path_scene(th, lb, d1, d2)

    @staticmethod
    def full_angle(c, lb, d1, d2):
        """The bend angle (degrees) at which R56 = −1/h (full compression), by bisection on the exact R56; 0 without one."""
        if c["h"] >= 0:
            return 0.0
        want, lo, hi = c["full"], 0.01, 30.0
        if L.chicane_r56(hi, lb, d1, d2)[0] < want:
            return hi
        for _ in range(50):
            m = 0.5 * (lo + hi)
            lo, hi = (m, hi) if L.chicane_r56(m, lb, d1, d2)[0] < want else (lo, m)
        return 0.5 * (lo + hi)

    def path_scene(self, th, lb, d1, d2):
        """The reference path of the chicane in the x-y plane, drawn to fit −1.6 … 1.6 (the offset enlarged), and its dipoles."""
        v, t = self.app.view, self.t
        v.look(-0.4, 0.55, (0, -0.15, 0), 1.7)
        a = math.radians(th)
        lead = 0.25 * (4 * lb + 2 * d1 + d2)
        edges = np.cumsum([0, lead, lb, d1, lb, d2, lb, d1, lb, lead])        # along the axis
        xs = np.unique(np.concatenate([np.linspace(edges[i], edges[i + 1], 30) for i in range(len(edges) - 1)]))
        sin_a = np.zeros_like(xs)
        for i, (s0, s1) in enumerate(((0, 0), (0, -1), (-1, -1), (-1, 0), (0, 0), (0, 1), (1, 1), (1, 0), (0, 0))):
            k = (xs >= edges[i]) & (xs <= edges[i + 1])
            frac = (xs[k] - edges[i]) / max(edges[i + 1] - edges[i], 1e-12)
            sin_a[k] = math.sin(a) * (s0 + (s1 - s0) * frac) if (s0 != s1) else math.sin(a) * s0
        slope = np.tan(np.arcsin(np.clip(sin_a, -0.999999, 0.999999)))
        ys = np.concatenate([[0.0], np.cumsum(0.5 * (slope[1:] + slope[:-1]) * np.diff(xs))])
        pts = np.column_stack([xs, ys])
        dips = [(edges[i], edges[i + 1]) for i in (1, 3, 5, 7)]
        p = np.array(pts)
        sx = 3.2 / p[-1, 0]
        depth = max(abs(p[:, 1].min()), 1e-9)
        sy = 0.45 / depth
        self.ref_path = np.column_stack([-1.6 + p[:, 0] * sx, p[:, 1] * sy])
        self.dips_x = [(-1.6 + a0 * sx, -1.6 + a1 * sx) for a0, a1 in dips]
        self.depth_scale = sy
        v.frames.append((np.column_stack([self.ref_path, np.zeros(len(p))]), (110, 130, 170), 1, False))
        for x0, x1 in self.dips_x:
            yc = float(np.interp(0.5 * (x0 + x1), self.ref_path[:, 0], self.ref_path[:, 1]))
            for face in box(x0, x1, 0.16, 0.06):
                v.faces.append((np.array([(qx, qy + yc, qz) for qx, qy, qz in face]), DIPOLE, 0.25))
        v.legend = [(DIPOLE, t("la_l_dip")), (HOT, "+δ"), (COLD, "−δ")]
        g = np.random.default_rng(6)
        c = self.res
        self.pick_ = g.permutation(len(c["z0"]))[:300]
        self.side = g.normal(0, 0.015, len(self.pick_))
        self.zscale = 0.18 / max(c["sigma0"], 1e-12)

    def show_chicane(self, v):
        c, t = self.res, self.t
        k = self.pick_
        go = -1.75 + 3.5 * self.u
        a0, a1 = self.dips_x[0][0], self.dips_x[-1][1]
        frac = float(np.clip((go - a0) / (a1 - a0), 0, 1))
        z = (1 - frac) * c["z0"][k] + frac * c["z1"][k]
        x = go + z * self.zscale
        d = c["d0"][k]
        sd = max(float(np.std(d)), 1e-12)
        y = np.interp(x, self.ref_path[:, 0], self.ref_path[:, 1]) * (1 - 0.25 * d / sd / 3)
        q = np.clip(d / (2.5 * sd), -1, 1)[:, None]
        white = np.array([[200, 210, 225.0]])
        col = np.where(q > 0, white * (1 - q) + np.array([HOT]) * q, white * (1 + q) - np.array([COLD]) * q)
        v.dots = (np.column_stack([x, y, self.side]), col, 2.2, None)
        v.caption = [t("la_cap_ch"), t("la_cap_ch2")]

    # ---------------------------------------------------------- infrared FEL
    def do_irfel(self):
        t, n, pl = self.t, self.num, self.app.plots
        e = n("w_mev", "la_e", 1, 2000)
        per, k = n("period", "la_und2", 5, 500), n("k", "la_und2", 0.01, 20)
        np_ = n("periods", "la_periods", 2, 5000, True)
        und = self.get("und")
        lam = float(L.fel_wavelength(e, per, k))
        es = np.linspace(10, 45, 120)
        ser = []
        for name, col in (("U25", C1), ("U90", C3)):
            p_, _n, (k0, k1) = L.UNDULATORS[name]
            ser += [("line", es, 1e6 * L.fel_wavelength(es, p_, k1), col, f"{name} K={k1:g}"), ("line", es, 1e6 * L.fel_wavelength(es, p_, k0), col, f"{name} K={k0:g}")]
        ser.append(("points", [e], [1e6 * lam], C4, t("la_l_now")))
        pl[0].show(t("la_p_band"), ser, "E (MeV)", "λ (µm)", logy=True, ylim=(0.5, 2000))
        ks = np.linspace(0.05, max(3.5, 1.1 * k), 120)
        pl[1].show(t("la_p_k"), [("line", ks, 1e6 * L.fel_wavelength(e, per, ks), C1, f"{per:g} mm, {e:g} MeV")], "K", "λ (µm)", marks=[(k, C4, "")])
        x = np.linspace(-4, 4, 401) / np_
        lam_axis = 1e6 * lam / (1 + x)
        pl[2].show(t("la_p_line"), [("line", lam_axis, L.spectrum(x, np_), C3, f"N = {np_}")], "λ (µm)", "", xlim=(float(lam_axis.min()), float(lam_axis.max())))
        g = float(L.gamma_of(e))
        b = k / (0.93372 * per / 10)
        self.lines_ = [t("la_note_fel"), t("la_fel_lam", l=1e6 * lam, e=1000 * HC_MEV_UM / (1e6 * lam), f=L.C / lam / 1e12), t("la_fel_gamma", g=g, b=b),
                       t("la_fel_wiggle", a=1e6 * L.wiggle_amplitude(e, per, k)), t("la_fel_width", w=100 / np_)]
        if und in L.UNDULATORS:
            p_, _n, (k0, k1) = L.UNDULATORS[und]
            self.lines_.append(t("la_fel_range", u=und, a=1e6 * float(L.fel_wavelength(e, p_, k0)), b=1e6 * float(L.fel_wavelength(e, p_, k1))))
            if not k0 <= k <= k1:
                self.lines_.append(t("la_fel_krange", u=und, a=k0, b=k1))
        self.lines_.append(t("la_fel_in") if 5 <= 1e6 * lam <= 350 else t("la_fel_out"))
        self.lines_.append(t("la_fel_note"))
        self.rows = ["electron_MeV", "U25_Kmax_um", "U90_Kmax_um", "U25_Kmin_um", "U90_Kmin_um"], np.column_stack(
            [es] + [1e6 * L.fel_wavelength(es, L.UNDULATORS[u][0], L.UNDULATORS[u][2][j]) for j in (1, 0) for u in ("U25", "U90")]).tolist(), \
            f"undulator {per:g} mm, K {k:g}, {np_} periods, {e:g} MeV: lambda {1e6 * lam:.5g} um"
        self.lam = lam
        v = self.app.view
        v.look(-0.55, 0.32, (0, 0, 0), 1.5)
        m = 8
        for i in range(2 * m):
            x0 = -1.5 + 2.4 * i / (2 * m)
            for z in (0.2, -0.34):
                col = NORTH if (i % 2 == 0) == (z > 0) else SOUTH
                c = [(q[0], q[1], q[2] + z + 0.07) for face in box(x0, x0 + 2.4 / (2 * m) * 0.94, 0.22, 0.07) for q in face]
                v.faces += [(np.array(c[j:j + 4]), col, 0.16) for j in range(0, 24, 4)]
        s = np.linspace(-1.5, 0.9, 200)
        amp = 0.04 + 0.08 * min(k / 3.0, 1.0)
        self.amp = amp
        v.frames.append((np.column_stack([s, amp * np.sin(2 * np.pi * (s + 1.5) / 2.4 * m), 0 * s]), (90, 120, 160), 1, False))
        v.legend = [(NORTH, "N"), (SOUTH, "S"), (BEAM, t("la_l_bunch")), (GLOW, t("la_l_light"))]

    def show_irfel(self, v):
        m = 8
        go = -1.5 + 3.2 * self.u
        rng = np.random.default_rng(4)
        q = rng.normal(0, 1, (30, 3)) * [0.02, 0.012, 0.012]
        x = go + q[:, 0]
        inside = np.clip(x, -1.5, 0.9)
        el = np.column_stack([x, q[:, 1] + self.amp * np.sin(2 * np.pi * (inside + 1.5) / 2.4 * m), q[:, 2]])
        done = float(np.clip((go + 1.5) / 2.4 * m, 0, m))
        f = np.linspace(0, 2 * np.pi, 40, endpoint=False)
        rings, col = [], []
        for i in range(int(done)):
            ahead = 0.05 * (done - i) + 0.06
            r = 0.04 + 0.05 * (done - i) / m
            rings.append(np.column_stack([0 * f + go + ahead, r * np.cos(f), r * np.sin(f)]))
            col.append(np.tile(np.array(GLOW) * (0.35 + 0.65 * i / m), (40, 1)))
        v.dots = (np.concatenate([el] + rings), np.concatenate([np.tile(BEAM, (30, 1))] + col), 2.0, None)
        v.caption = [self.t("la_cap_fel"), self.t("la_cap_fel2", l=1e6 * self.lam)]

    def show(self):
        getattr(self, "show_" + self.kind)(self.app.view)
