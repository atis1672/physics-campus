"""Tab 1: a charged particle in given fields, pushed with the relativistic Boris scheme. Gyration in a uniform field (against the
exact helix, with the scheme's second-order error), the E×B drift, the grad-B drift and the magnetic bottle (bounce, loss cone,
the magnetic moment kept)."""
from __future__ import annotations

import math

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from plasma_lab import orbits as O

BG, INK, FIELD, TRAIL = (14, 17, 26), (205, 210, 220), (70, 84, 110), (96, 165, 250)
HEAD, EFIELD, COIL = (253, 224, 71), (248, 113, 113), (180, 120, 255)


class OrbitPage(KindPage):
    key, kinds, seconds, repeats = "orbit", ("gyro", "exb", "gradb", "mirror"), 8.0, True

    def form(self, kind):
        sp = {s: self.t("sp_" + s) for s in O.SPECIES}
        if kind == "gyro":
            self.field("species", "o_species", "electron", sp)
            self.pair("o_pair_wb", ("W", 1000.0), ("B", 0.01))
            self.pair("o_pair_as", ("pitch", 30.0), ("spp", 64))
        elif kind == "exb":
            self.field("species", "o_species", "proton", sp)
            self.pair("o_pair_wb", ("W", 100.0), ("B", 0.1))
            self.field("E", "o_E", 10000.0)
        elif kind == "gradb":
            self.field("species", "o_species", "proton", sp)
            self.pair("o_pair_wb", ("W", 1000.0), ("B", 0.1))
            self.field("Lg", "o_Lg", 1.0)
        else:
            self.field("species", "o_species", "proton", sp)
            self.pair("o_pair_wb", ("W", 1000.0), ("B", 1.0))
            self.pair("o_pair_lr", ("L", 0.5), ("Rm", 4.0))
            self.field("pitch", "o_pitch", 60.0)

    def uses_seed(self) -> bool:
        return False

    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend = [], [], []
        self.ready, self.res, self.at = False, None, -1
        sp = self.get("species")
        if sp not in O.SPECIES:
            raise ValueError(self.t("o_species"))
        W_ = self.num("W", "o_W", 1e-3, 1e8)
        B = self.num("B", "o_B", 1e-6, 100)
        q, m = O.SPECIES[sp]
        self.par = dict(species=sp, W=W_, B=B, q=q, m=m)
        if self.kind == "gyro":
            pitch = self.num("pitch", "o_pitch", 0.0, 90.0)
            spp = int(self.num("spp", "o_spp", 8, 2000, True))
            self.par.update(pitch=pitch, spp=spp)
            r = O.run_gyro(sp, W_, B, pitch, periods=3.0, steps_per=spp)
            conv = []
            for n in (16, 32, 64, 128, 256):
                c = O.run_gyro(sp, W_, B, pitch, periods=3.0, steps_per=n)
                conv.append((n, float(np.max(np.linalg.norm(c["x"] - c["exact"], axis=1)) / c["rl"])))
            r["conv"] = conv
        elif self.kind == "exb":
            E = self.num("E", "o_E", 0.0, 1e9)
            if E >= O.C * B:
                raise ValueError(self.t("o_e_cb"))
            self.par.update(E=E)
            r = O.run_exb(sp, W_, B, E, periods=6.0)
            r["vd"] = O.mean_drift(r["t"], r["x"], r["period"])[0]
            r["troch"] = O.exb_exact(r["t"], q, m, r["speed"] if W_ > 0 else 0.0, B, E) if r["gamma"] < 1.001 else None
            sweep = []
            for f in (0.25, 0.5, 1.0, 1.5, 2.0):
                e2 = E * f if E > 0 else 1e3 * f
                if e2 < 0.5 * O.C * B:
                    rr = O.run_exb(sp, W_, B, e2, periods=6.0)
                    sweep.append((e2, O.mean_drift(rr["t"], rr["x"], rr["period"])[0]))
            r["sweep"] = sweep
        elif self.kind == "gradb":
            Lg = self.num("Lg", "o_Lg", 1e-6, 1e6)
            gy = O.gyro(q, m, W_, B)
            if gy["rl"] / Lg > 0.2:
                raise ValueError(self.t("o_rl_big", r=gy["rl"] / Lg))
            self.par.update(Lg=Lg)
            r = O.run_gradb(sp, W_, B, Lg, periods=12.0)
            r["vd"] = O.mean_drift(r["t"], r["x"], r["period"])[0]
            sweep = []
            for f in (0.05, 0.1, 0.2, 0.5, 1.0):
                L2 = gy["rl"] / (0.2 * f)
                rr = O.run_gradb(sp, W_, B, L2, periods=12.0)
                sweep.append((gy["rl"] / L2, O.mean_drift(rr["t"], rr["x"], rr["period"])[0] / rr["drift"]))
            r["sweep"] = sweep
        else:
            L = self.num("L", "o_L", 1e-4, 1e4)
            Rm = self.num("Rm", "o_Rm", 1.05, 1e4)
            pitch = self.num("pitch", "o_pitch", 1.0, 90.0)
            gy = O.gyro(q, m, W_, B)
            if gy["rl"] / L > 0.2:
                raise ValueError(self.t("o_rl_big", r=gy["rl"] / L))
            self.par.update(L=L, Rm=Rm, pitch=pitch)
            r = O.run_mirror(sp, W_, B, L, Rm, pitch, bounces=2.0)
            r["tb_num"], r["zt_num"] = O.bounce(r["t"], r["x"][:, 2]) if not r["escaped"] else (float("nan"), float("nan"))
            angles = [a for a in (20, 30, 40, 50, 60, 70, 80) if math.sin(math.radians(a)) ** 2 > 1 / Rm * 1.02]
            sweep = []
            for a in angles:
                rr = O.run_mirror(sp, W_, B, L, Rm, a, bounces=1.0)
                sweep.append((a, O.bounce(rr["t"], rr["x"][:, 2])[1]))
            r["sweep"] = sweep
        self.res = r
        self.ready = True
        self.show()

    # ------------------------------------------------------------------------------------------------ picture
    def orbit_scene(self):
        """The path and its surroundings in the page's own coordinates: (path n x 3, extra lines [(points, colour)], arrows
        [(from, to, colour, text)], note or ""). The radius of a bottle and the length of a long helix are rescaled so that
        the turns show; the caption says so."""
        p, r = self.par, self.res
        x = r["x"]
        if self.kind == "mirror":
            L, zmax = p["L"], r["zmax"]
            zz = np.linspace(-zmax, zmax, 80)
            rr = r["rl"] * 2.5 / np.sqrt(1 + zz ** 2 / L ** 2)          # field lines: r²B constant (flux kept)
            extra = []
            for ph in np.linspace(0, 2 * math.pi, 8, endpoint=False):
                extra.append((np.column_stack([rr * math.cos(ph), rr * math.sin(ph), zz]), FIELD))
            f = np.linspace(0, 2 * math.pi, 40)
            for z0 in (-zmax, zmax):
                rc = r["rl"] * 3.0 / math.sqrt(p["Rm"])
                extra.append((np.column_stack([rc * np.cos(f), rc * np.sin(f), np.full_like(f, z0)]), COIL))
            sc = np.array([0.18 * zmax / r["rl"], 0.18 * zmax / r["rl"], 1.0])   # the radius is magnified so that the gyration shows
            b0 = np.array([0.0, 0.0, -zmax * 1.05])
            arrows = [(b0 * sc, (b0 + np.array([0, 0, 0.35 * zmax])) * sc, (148, 163, 184), "B")]
            return x * sc, [(e * sc, col) for e, col in extra], arrows, self.t("cap_mag")
        if self.kind == "gyro":
            rp = r["rl"] * math.sin(math.radians(p["pitch"])) or r["rl"]
            zspan = float(np.ptp(x[:, 2]))
            fz = min(1.0, 8 * rp / zspan) if zspan > 0 else 1.0           # a long helix is squeezed along B so that its turns show
            sc = np.array([1.0, 1.0, fz])
            b0 = np.array([-2.2 * rp, 0.0, float(x[0, 2]) * fz])
            arrows = [(b0, b0 + np.array([0, 0, max(zspan * fz, 2 * rp) * 0.6]), (148, 163, 184), "B")]
            return x * sc, [], arrows, self.t("cap_squeeze") if fz < 1 else ""
        lo = x.min(axis=0)
        ext = float(max(np.ptp(x[:, 0]), np.ptp(x[:, 1]))) or r["rl"]
        b0 = np.array([lo[0], lo[1] - 0.25 * ext, 0.0])
        col, txt = (EFIELD, "E") if self.kind == "exb" else ((74, 222, 128), "∇B")
        arrows = [(b0, b0 + np.array([0, 0.25 * ext, 0]), col, txt), (b0, b0 + np.array([0, 0, 0.25 * ext]), (148, 163, 184), "B")]
        return x, [], arrows, ""

    def stage(self):
        """Puts the scene into the rotatable 3D view once per run: the whole path faintly, the path so far brightly (drawn in
        the order of time), the fields, arrows with their names; the animation only moves the particle along."""
        v = self.app.view
        pts, extra, arrows, note = self.orbit_scene()
        allp = np.vstack([pts] + [e for e, _c in extra] + [np.array([a, b]) for a, b, _c, _t in arrows])
        mid = 0.5 * (allp.min(axis=0) + allp.max(axis=0))
        k = 2.0 / max(float(np.max(np.ptp(allp, axis=0))), 1e-300)

        def N(q):
            return (np.asarray(q, float) - mid) * k
        self.pts = N(pts)
        v.image = None
        v.faces = []
        v.frames = [(self.pts, (44, 58, 86), 1, False)] + [(N(e), col, 1, False) for e, col in extra]
        v.labels = []
        for a, b, col, txt in arrows:
            a, b = N(a), N(b)
            d = b - a
            ln = float(np.linalg.norm(d)) or 1.0
            u = d / ln
            side = np.cross(u, [0.0, 0.0, 1.0]) if abs(u[2]) < 0.9 else np.cross(u, [1.0, 0.0, 0.0])
            side /= np.linalg.norm(side)
            tip = 0.12 * ln
            v.frames.append((np.array([a, b]), col, 3, False))
            v.frames.append((np.array([b - tip * u + 0.5 * tip * side, b, b - tip * u - 0.5 * tip * side]), col, 3, False))
            v.labels.append((b, txt))
        n = len(self.pts)
        v.set_lines(self.pts[:-1], self.pts[1:], np.tile(TRAIL, (max(n - 1, 0), 1)), 2)
        v.soft = 1.0 if n < 3000 else 0.35                 # a crowded path (many turns in a bottle) glows less
        view = {"gyro": (-0.6, 0.3), "mirror": (-0.6, 0.15), "exb": (-0.35, 0.95), "gradb": (-0.35, 0.95)}[self.kind]
        v.look(view[0], view[1], (0, 0, 0), 1.3, fit_frames=True)
        self.note = note

    def show(self):
        if not self.ready or self.res is None:
            return
        t, v, p, r = self.t, self.app.view, self.par, self.res
        if self.at != "drawn":
            self.stage()
        n = len(self.pts)
        upto = int(self.u * (n - 1))
        v.shown = upto
        v.dots = (self.pts[upto:upto + 1], np.array([HEAD]), 6.0, None)
        i = int(self.u * (len(r["t"]) - 1))
        v.caption = [t("cap_" + self.kind, s=t("sp_" + p["species"])), t("cap_t", t=float(r["t"][i]) / r["period"])] + ([self.note] if self.note else [])
        if self.at == "drawn":
            return
        self.at = "drawn"
        getattr(self, "s_" + self.kind)()

    def s_gyro(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        T, rl = r["period"], r["rl"]
        tt = r["t"] / T
        ex = r["exact"]
        k = max(1, len(tt) // 60)
        pl[0].show(t("p_xt"), [("line", tt, ex[:, 0] / rl, C3, t("l_exact")), ("points", tt[::k], r["x"][::k, 0] / rl, C1, "Boris")], "t / T_c", "x ω_c / v")
        dev = np.linalg.norm(r["x"] - ex, axis=1) / rl
        pl[1].show(t("p_dev"), [("line", tt, dev, C1, "Boris")], "t / T_c", "|Δr| ω_c / v")
        ns = np.array([c[0] for c in r["conv"]], float)
        es = np.array([c[1] for c in r["conv"]])
        ref = es[2] * (ns / ns[2]) ** -2
        pl[2].show(t("p_conv"), [("line", ns, ref, C4, "∝ N⁻²"), ("points", ns, es, C1, "Boris")], t("l_spp"), "max |Δr| ω_c / v", logx=True, logy=True)
        wdt = r["omega"] * r["dt"]
        lines = [t("i_note_gyro"), t("i_gyro", f=r["omega"] / (2 * math.pi), T=T, r=rl * math.sin(math.radians(p["pitch"])), g=r["gamma"]),
                 t("i_dev", d=float(dev.max()), n=p["spp"]), t("i_phase", e=2 * math.atan(wdt / 2) / wdt - 1),
                 t("i_conv", s=float(np.polyfit(np.log(ns), np.log(es), 1)[0]))]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["t_over_T", "x_m", "y_m", "z_m", "x_exact_m", "y_exact_m", "z_exact_m"],
                     [[float(a)] + [float(q) for q in b] + [float(q) for q in c] for a, b, c in zip(tt, r["x"], ex)],
                     f"{p['species']}, {p['W']} eV, B = {p['B']} T, pitch {p['pitch']} deg: Boris push against the exact helix")

    def _drift_plots(self, xlabel_sweep, sweep_pts, sweep_ref, ref_label):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        rl = r["rl"]
        x = r["x"]
        k = max(1, len(x) // 400)
        series = [("line", x[::k, 0] / rl, x[::k, 1] / rl, C1, "Boris")]
        if self.kind == "exb" and r.get("troch") is not None:
            series.insert(0, ("line", r["troch"][::k, 0] / rl, r["troch"][::k, 1] / rl, C3, t("l_exact")))
        pl[0].show(t("p_path"), series, "x / r_L", "y / r_L")
        tt = r["t"] / r["period"]
        w = max(2, int(round(r["period"] / (r["t"][1] - r["t"][0]))))
        ker = np.ones(w) / w
        gx = np.convolve(x[:, 0], ker, mode="valid")
        gt = np.convolve(tt, ker, mode="valid")
        pl[1].show(t("p_gc"), [("line", gt, gx[0] / rl + r["drift"] * (gt - gt[0]) * r["period"] / rl, C3, ref_label),
                               ("points", gt[:: max(1, len(gt) // 40)], gx[:: max(1, len(gt) // 40)] / rl, C1, t("l_gc"))], "t / T_c", "x_gc / r_L")
        pl[2].show(t("p_sweep_" + self.kind), [sweep_ref, ("points", [s[0] for s in sweep_pts], [s[1] for s in sweep_pts], C1, "Boris")], xlabel_sweep,
                   t("l_vd") if self.kind == "exb" else t("l_ratio"))

    def s_exb(self):
        t, p, r = self.t, self.par, self.res
        es = [s[0] for s in r["sweep"]]
        lo, hi = (min(es), max(es)) if es else (0, 1)
        ref = ("line", [0, hi * 1.1], [0, hi * 1.1 / p["B"]], C3, "E/B")
        self._drift_plots("E (V/m)", r["sweep"], ref, "E/B")
        rel = r["vd"] / r["drift"] - 1 if r["drift"] else float("nan")
        lines = [t("i_note_exb"), t("i_gyro", f=r["omega"] / (2 * math.pi), T=r["period"], r=r["rl"], g=r["gamma"]),
                 t("i_exb", v=r["drift"], m=r["vd"], e=rel)]
        if r.get("troch") is not None:
            lines.append(t("i_troch", d=float(np.max(np.linalg.norm(r["x"] - r["troch"], axis=1)) / r["rl"])))
        self.lines_ = lines
        self.info(lines)
        self.rows = (["t_s", "x_m", "y_m"], [[float(a), float(b[0]), float(b[1])] for a, b in zip(r["t"], r["x"])],
                     f"{p['species']}, {p['W']} eV, B = {p['B']} T, E = {p['E']} V/m: E×B drift")

    def s_gradb(self):
        t, p, r = self.t, self.par, self.res
        ref = ("line", [0, 0.21], [1, 1], C3, t("l_first"))
        self._drift_plots("r_L / L", r["sweep"], ref, t("l_first"))
        lines = [t("i_note_gradb"), t("i_gyro", f=r["omega"] / (2 * math.pi), T=r["period"], r=r["rl"], g=r["gamma"]),
                 t("i_gradb", v=r["drift"], m=r["vd"], q=r["rl"] / p["Lg"], e=r["vd"] / r["drift"] - 1), t("i_gradb_dir")]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["t_s", "x_m", "y_m"], [[float(a), float(b[0]), float(b[1])] for a, b in zip(r["t"], r["x"])],
                     f"{p['species']}, {p['W']} eV, B = {p['B']} T (1 + y/{p['Lg']} m): grad-B drift")

    def s_mirror(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        tt = r["t"] / r["period"]
        z = r["x"][:, 2]
        series = [("line", tt, z, C1, "Boris"), ("line", [tt[0], tt[-1]], [r["zmax"]] * 2, C4, t("l_coil")), ("line", [tt[0], tt[-1]], [-r["zmax"]] * 2, C4, "")]
        if math.isfinite(r["zturn"]) and r["zturn"] < r["zmax"]:
            series += [("line", [tt[0], tt[-1]], [r["zturn"]] * 2, C3, "L cot α"), ("line", [tt[0], tt[-1]], [-r["zturn"]] * 2, C3, "")]
        pl[0].show(t("p_zt"), series, "t / T_c", "z (m)")
        pl[1].show(t("p_mu"), [("line", tt, r["mu"] / r["mu"][0], C1, "μ / μ₀")], "t / T_c", "μ / μ₀")
        aa = np.linspace(max(1.0, r["loss_cone"]), 89.5, 120)
        pl[2].show(t("p_turn"), [("line", aa, p["L"] / np.tan(np.radians(aa)), C3, "L cot α"), ("line", [0, 90], [r["zmax"]] * 2, C4, t("l_coil")),
                                 ("points", [s[0] for s in r["sweep"]], [s[1] for s in r["sweep"]], C1, "Boris")], "α (°)", "z_turn (m)", xlim=(0, 90))
        lines = [t("i_note_mirror"), t("i_gyro", f=r["omega"] / (2 * math.pi), T=r["period"], r=r["rl"] * math.sin(math.radians(p["pitch"])), g=r["gamma"]),
                 t("i_cone", a=r["loss_cone"], s=t("i_trapped") if r["trapped_exact"] else t("i_lost"), n=t("i_lost") if r["escaped"] else t("i_trapped"))]
        if not r["escaped"]:
            lines += [t("i_bounce", n=r["tb_num"], e=r["tb"], z=r["zt_num"], w=r["zturn"]), t("i_mu", d=float(np.max(np.abs(r["mu"] / r["mu"][0] - 1))))]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["t_s", "x_m", "y_m", "z_m", "mu_over_mu0"], [[float(a), *map(float, b), float(c / r["mu"][0])] for a, b, c in zip(r["t"], r["x"], r["mu"])],
                     f"{p['species']}, {p['W']} eV, magnetic bottle B0 = {p['B']} T, L = {p['L']} m, R_m = {p['Rm']}, pitch {p['pitch']} deg")

    def table(self):
        return self.rows if self.ready and self.res is not None else None
