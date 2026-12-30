"""The detector design page: TURNA, a reference design of a collider detector made for teaching, and what follows from it
(track resolution, material, shower containment, time of flight). Numbers come from particle_lab.design; the 3D picture
(the layers of TURNA and a few tracks bent in its field) is an illustration."""
from __future__ import annotations

import math

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from lab_common.view3d import circle
from particle_lab import design as D
from particle_lab import readout as RO
from particle_lab.events import Detector as _Det

SYS_RGB = {"pipe": (150, 150, 160), "pixel": (90, 150, 255), "strip": (70, 120, 220), "tof": (200, 160, 255), "ecal": (90, 200, 140),
           "coil": (200, 200, 210), "hcal": (230, 150, 70), "yoke": (150, 95, 80), "muon": (240, 90, 110)}
GREY = "#94a3b8"
MASSES = {"e": 0.000511, "mu": 0.105658, "pi": 0.13957, "K": 0.493677, "p": 0.938272}


def fmt_p(p: float) -> str:
    return f"{p:.3g}"


class DesignPage(KindPage):
    key, kinds, seconds, kind_label = "design", ("tracking", "calorimetry", "timing"), 6.0, "dz_kind"
    advanced = ("x_layer", "n_strip", "r_out")

    def uses_seed(self):
        return False

    def form(self, kind):
        f, p, t = self.field, self.pair, self.t
        if kind == "tracking":
            f("b_t", "dz_b", D.B_FIELD)
            p("dz_sigma", ("sig_pix", 10), ("sig_strip", 25))
            f("x_layer", "dz_x_layer", 1.0)
            p("dz_strips", ("n_strip", 6), ("r_out", 1.0))
            f("eta", "dz_eta", 0)
        elif kind == "calorimetry":
            f("particle", "dz_particle", "e", {"e": t("dz_pe"), "gamma": t("dz_pg"), "pi": t("dz_ppi")})
            f("e_gev", "dz_energy", 50)
            p("dz_depths", ("ecal_x0", 25.8), ("hcal_lam", 7.26))
            f("eta", "dz_eta", 0)
        else:
            f("sigma_ps", "dz_sigma_t", D.SIGMA_T_PS)
            f("r_tof", "dz_r_tof", D.R_TOF)
            f("b_t", "dz_b", D.B_FIELD)
            f("eta", "dz_eta", 0)

    def table(self):
        return self.rows if self.ready else None

    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend, v.labels = [], [], [], []
        self.layers = D.turna()
        self.shower = None
        getattr(self, "do_" + self.kind)()
        self.ready = True
        self.scene_pts()
        self.show()
        self.info(self.lines_)

    # ------------------------------------------------------------------------------------------------ tracking
    def do_tracking(self):
        t, n, pl = self.t, self.num, self.app.plots
        b = n("b_t", "dz_b", 0.1, 6)
        sp, ss = n("sig_pix", "dz_sigma", 1, 500), n("sig_strip", "dz_sigma", 1, 500)
        xl = n("x_layer", "dz_x_layer", 0.05, 10) / 100
        ns, ro = n("n_strip", "dz_strips", 1, 12, True), n("r_out", "dz_strips", 0.3, 2.5)
        eta = n("eta", "dz_eta", 0, D.ETA_MAX)
        L = D.turna(b, sp, ss, xl, ro, ns)
        self.layers = L
        pts = np.geomspace(0.3, 1000, 90)
        res = np.array([D.track_fit(L, q, eta, b)[0] for q in pts])
        res15 = np.array([D.track_fit(L, q, 1.5, b)[0] for q in pts])
        ev = np.hypot(RO_A * pts * 2.0 / b, RO_B * 2.0 / b)                        # what the Events tab assumes (readout model)
        a, bb = D.resolution_terms(L, b, eta)
        ser = [("line", pts, 100 * res, C1, t("dz_turna_eta", e=f"{eta:g}"))]
        if abs(eta - 1.5) > 1e-6:
            ser.append(("line", pts, 100 * res15, C3, t("dz_turna_eta", e="1.5")))
        ser.append(("line", pts, 100 * ev, GREY, t("dz_events_model")))
        pl[0].show(t("dz_p_res", b=f"{b:g}"), ser, "pT (GeV/c)", "σ(pT)/pT (%)", logx=True, logy=True)
        d0 = np.array([D.track_fit(L, q, eta, b)[1] for q in pts])
        pl[1].show(t("dz_p_d0"), [("line", pts, d0, C1, "")], "pT (GeV/c)", "σ(d₀) (µm)", logx=True, logy=True)
        etas = np.linspace(0, D.ETA_MAX, 60)
        inner = D.budget(L, etas, ("pipe", "pixel"))
        trk = D.budget(L, etas, ("pipe", "pixel", "strip"))
        allf = D.budget(L, etas)
        pl[2].show(t("dz_p_x0"), [("line", etas, 100 * inner, C2, t("dz_s_pixel")), ("line", etas, 100 * trk, C1, t("dz_s_tracker")),
                                   ("line", etas, 100 * allf, C4, t("dz_s_front"))], "η", "X/X₀ (%)", ylim=(0, 100 * float(allf.max()) * 1.15),
                   marks=[(eta, GREY, f"η = {eta:g}")] if 0 < eta < D.ETA_MAX else ())
        n_hits = sum(1 for l in L if l.sigma_um > 0)
        res100, d0_100 = D.track_fit(L, 100.0, eta, b)[:2]
        res1 = D.track_fit(L, 1.0, eta, b)[0]
        self.lines_ = [t("dz_track_head", n=n_hits, b=b, r=ro, eta=eta),
                       t("dz_ab", a=a, b=100 * bb, ea=RO_A * 2 / b, eb=100 * RO_B * 2 / b),
                       t("dz_res_at", r1=100 * res1, r100=100 * res100, d=d0_100),
                       t("dz_budget", f=100 * float(D.budget(L, eta)), t=100 * float(D.budget(L, eta, ("pipe", "pixel", "strip")))),
                       t("dz_glu", g=D.gluckstern(n_hits, ro - 0.03, ss * 1e-6) / (D.KAPPA * b)),
                       t("dz_curl", p=D.KAPPA * b * D.R_TOF / 2, r=D.R_TOF),
                       t("dz_note_track")]
        self.rows = (["pT_GeV", "sigma_pT_over_pT", "sigma_d0_um"], np.column_stack([pts, res, d0]).tolist(),
                     f"TURNA, B = {b:g} T, eta = {eta:g}, pixel {sp:g} um, strip {ss:g} um, {100 * xl:g} % X0 per layer, {ns} strip layers to {ro:g} m")

    # ------------------------------------------------------------------------------------------------ calorimetry
    def do_calorimetry(self):
        t, n, pl = self.t, self.num, self.app.plots
        part = self.get("particle")
        e = n("e_gev", "dz_energy", 1, 5000)
        ex, hl = n("ecal_x0", "dz_depths", 5, 40), n("hcal_lam", "dz_depths", 1, 15)
        eta = n("eta", "dz_eta", 0, D.ETA_MAX)
        L = D.turna(ecal_x0=ex, hcal_lam=hl)
        self.layers = L
        ch = math.cosh(eta)
        ec = D.MATERIALS["pbwo4"][3]
        rm = D.MATERIALS["pbwo4"][4]
        ecal = next(l for l in L if l.system == "ecal")
        lam_e = ecal.lam * ch
        lam_all = float(D.lambda_to(L, eta))
        es = np.geomspace(1, 2000, 80)
        if part in ("e", "gamma"):
            ph = part == "gamma"
            tt = np.linspace(0, max(ex * ch * 1.3, 30), 300)
            pl[0].show(t("dz_p_em", p=t("dz_pe" if not ph else "dz_pg"), e=f"{e:g}"), [("line", tt, D.em_profile(tt, e, ec, ph), C2, "")],
                       "t (X₀)", "dE/dt (GeV/X₀)", marks=[(ex * ch, GREY, t("dz_m_ecal"))])
            tm = D.em_tmax(e, ec, ph)
            leak = 1 - float(D.em_contained(ex * ch, e, ec, ph))
            head = [t("dz_em_head", p=t("dz_pe" if not ph else "dz_pg"), e=e, x=ex * ch, eta=eta),
                    t("dz_em_tmax", t=tm, c=ec, d95=D.depth_for(0.95, e, True, ec, ph), d98=D.depth_for(0.98, e, True, ec, ph)),
                    t("dz_em_leak", l=100 * leak),
                    t("dz_rm", r=rm, c=rm * 1.1)]
            self.shower = ("em", e, tm)
        else:
            tt = np.linspace(0, max(lam_all * 1.3, 12), 300)
            pl[0].show(t("dz_p_had", e=f"{e:g}"), [("line", tt, D.had_profile(tt, e), C2, "")], "t (λ)", "dE/dt (GeV/λ)",
                       marks=[(lam_e, GREY, t("dz_m_ecal")), (lam_all, C4, t("dz_m_hcal"))])
            leak = 1 - float(D.had_contained(lam_all, e))
            head = [t("dz_had_head", e=e, l=lam_all, eta=eta),
                    t("dz_had_tmax", t=D.had_tmax(e), l95=D.had_l95(e)),
                    t("dz_had_leak", l=100 * leak),
                    t("dz_tile", m=float(D.tile_98(e, "mean")), p=float(D.tile_98(e, "peak")), d=lam_all),
                    t("dz_model_short" if e <= D.TILE_MAX_GEV else "dz_model_high", d=D.depth_for(0.98, e, em=False))]
            self.shower = ("had", e, D.had_tmax(e))
        em_leak = 1 - D.em_contained(ex * ch, es, ec)
        had_leak = 1 - D.had_contained(lam_all, es)
        cut = lambda y: np.where(y >= 1e-3, y, np.nan)  # noqa: E731  (below the axis: not drawn)
        pl[1].show(t("dz_p_leak"), [("line", es, cut(100 * em_leak), C1, t("dz_s_em_leak")),
                                    ("line", es, cut(100 * had_leak), C2, t("dz_s_had_leak"))],
                   "E (GeV)", t("dz_u_leak"), logx=True, logy=True, ylim=(1e-3, 100))
        trk = np.array([D.track_fit(L, q, eta)[0] for q in es])
        pl[2].show(t("dz_p_eres"), [("line", es, 100 * D.resolution(es, D.ECAL_STOCH, D.ECAL_CONST), C1, t("dz_s_ecal")),
                                    ("line", es, 100 * D.resolution(es, D.HCAL_STOCH, D.HCAL_CONST), C2, t("dz_s_hcal")),
                                    ("line", es, 100 * trk, C3, t("dz_s_trk"))], "E, p (GeV)", "σ/E (%)", logx=True, logy=True)
        cross = es[np.argmax(D.resolution(es, D.ECAL_STOCH, D.ECAL_CONST) < trk)] if (D.resolution(es, D.ECAL_STOCH, D.ECAL_CONST) < trk).any() else None
        tail = [t("dz_lam_all", l=float(D.lambda_to(L, 0.0)), e=float(ecal.lam)),
                t("dz_cross", p=cross) if cross is not None else t("dz_cross_none"),
                t("dz_mu_reach", m1=D.muon_reach(L, eta, "M1"), m3=D.muon_reach(L, eta, "M3"), s=RO.MU_STOP),
                t("dz_note_calo")]
        self.lines_ = head + tail
        self.rows = (["E_GeV", "em_leak_in_ECAL", "hadron_leak_to_HCAL_end", "sigma_E_ECAL", "sigma_E_HCAL", "sigma_p_tracker"],
                     np.column_stack([es, em_leak, had_leak, D.resolution(es, D.ECAL_STOCH, D.ECAL_CONST), D.resolution(es, D.HCAL_STOCH, D.HCAL_CONST), trk]).tolist(),
                     f"TURNA, ECAL {ex:g} X0 PbWO4, HCAL {hl:g} lambda, eta = {eta:g}")

    # ------------------------------------------------------------------------------------------------ time of flight
    def do_timing(self):
        t, n, pl = self.t, self.num, self.app.plots
        sig = n("sigma_ps", "dz_sigma_t", 5, 1000)
        r = n("r_tof", "dz_r_tof", 0.2, 3)
        b = n("b_t", "dz_b", 0.1, 6)
        eta = n("eta", "dz_eta", 0, D.ETA_MAX)
        ps = np.geomspace(0.1, 10, 160)
        pairs = (("e", "pi", C3), ("pi", "K", C1), ("K", "p", C2))
        ser, limits = [], {}
        for a_, b_, col in pairs:
            s = np.array([D.tof_separation(q, MASSES[a_], MASSES[b_], r, sig, eta, b) or np.nan for q in ps])
            ser.append(("line", ps, np.where(s >= 0.1, s, np.nan), col, f"{NAME[a_]}/{NAME[b_]}"))
            lim = self._limit(MASSES[a_], MASSES[b_], r, sig, eta, b)
            limits[(a_, b_)] = None if np.isnan(lim) else float(lim)
        ser.append(("line", ps, np.full_like(ps, 3.0), GREY, "3σ"))
        pl[0].show(t("dz_p_sep", s=f"{sig:g}"), ser, "p (GeV/c)", "Δt/σ_t", logx=True, logy=True, ylim=(0.1, 1000))
        bser = [("line", ps, ps / np.hypot(ps, MASSES[k]), col, NAME[k]) for k, col in (("pi", C1), ("K", C2), ("p", C3))]
        pl[1].show(t("dz_p_beta"), bser, "p (GeV/c)", "β", logx=True, ylim=(0, 1.05))
        sts = np.geomspace(10, 300, 60)                                  # how good the clock must be: the 3 sigma limits against sigma_t
        lim_ser = []
        for a_, b_, col in pairs:
            lim_ser.append(("line", sts, [self._limit(MASSES[a_], MASSES[b_], r, st, eta, b) for st in sts], col, f"{NAME[a_]}/{NAME[b_]}"))
        pl[2].show(t("dz_p_need"), lim_ser, "σ_t (ps)", "p (GeV/c)", logx=True, logy=True, ylim=(0.1, 30), marks=[(sig, GREY, f"{sig:g} ps")])
        self.lines_ = [t("dz_tof_head", s=sig, r=r, b=b, eta=eta)]
        for (a_, b_), lim in limits.items():
            ref = RO.tof_limit(MASSES[a_], MASSES[b_], 3.0, r * math.cosh(eta), sig / 1000)
            self.lines_.append(t("dz_tof_lim", a=NAME[a_], b=NAME[b_], p=lim if lim is not None else 0.0, f=ref) if lim is not None else
                               t("dz_tof_none", a=NAME[a_], b=NAME[b_]))
        self.lines_ += [t("dz_tof_curl", p=D.KAPPA * b * r / 2), t("dz_tof_events", s=RO.SIGMA_T * 1000, r=RO.R_TOF), t("dz_note_tof")]
        rows = [[q] + [D.tof_separation(q, MASSES[a_], MASSES[b_], r, sig, eta, b) for a_, b_, _c in pairs] for q in ps]
        self.rows = (["p_GeV", "e_pi_sigmas", "pi_K_sigmas", "K_p_sigmas"], rows, f"time of flight {sig:g} ps at R = {r:g} m, B = {b:g} T, eta = {eta:g}")

    @staticmethod
    def _limit(m1, m2, r, sig, eta, b):
        """Highest momentum (GeV/c) at which the two masses are 3 sigma apart (bisection on log p), nan if never."""
        f = lambda p: (D.tof_separation(p, m1, m2, r, sig, eta, b) or 0.0) - 3.0  # noqa: E731
        lo, hi = D.KAPPA * b * r / 2 * math.cosh(eta) * 1.0001, 50.0          # the slowest track that still reaches the layer
        if f(lo) < 0:
            return np.nan
        if f(hi) >= 0:
            return hi
        for _ in range(50):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if f(mid) >= 0 else (lo, mid)
        return lo

    # ------------------------------------------------------------------------------------------------ picture (illustration)
    def scene_pts(self):
        v = self.app.view
        v.look(-0.6, 0.35, (0, 0, 0), 3.0, fit_frames=True)                    # the camera moves back until every layer drawn is in view
        frames, half = [], lambda r: min(r * math.sinh(D.ETA_MAX), 5.5)
        shown = ("pipe", "pixel", "strip", "tof", "ecal", "coil", "hcal") if self.kind == "calorimetry" else tuple(SYS_RGB)   # showers: the muon system left out, so the calorimeters are drawn larger
        focus = {"tracking": ("pixel", "strip", "pipe"), "calorimetry": ("ecal", "hcal", "coil"), "timing": ("tof", "pixel", "strip")}[self.kind]
        for l in self.layers:
            if l.system not in shown:
                continue
            col = SYS_RGB[l.system]
            col = col if l.system in focus else tuple(int(c * 0.45) for c in col)
            for r in ((l.r,) if l.dr < 0.06 else (l.r, l.r + l.dr)):
                hz = half(r)
                for z in ((-hz, 0.0, hz) if l.dr >= 0.06 or l.system in ("tof", "muon") else (-hz, hz)):
                    frames.append((circle(r, z, n=64, axis="x"), col, 1, True))
                if l.dr >= 0.06:
                    for f in np.linspace(0, 2 * np.pi, 6, endpoint=False):
                        frames.append((np.array([[-hz, r * math.cos(f), r * math.sin(f)], [hz, r * math.cos(f), r * math.sin(f)]]), tuple(int(c * 0.6) for c in col), 1, False))
        zb = max(half(l.r + l.dr) for l in self.layers if l.system in shown)
        frames.append((np.array([[-zb, 0, 0], [zb, 0, 0]], float), (110, 115, 130), 1, False))
        v.frames = frames
        rng = np.random.default_rng(16)
        self.tracks = []
        b = self.num("b_t", "dz_b", 0.1, 6) if "b_t" in self.vars else D.B_FIELD
        r_coil = next(l.r for l in self.layers if l.system == "coil")
        r_ecal = next(l.r for l in self.layers if l.system == "ecal")
        r_m3 = max(l.r + (l.dr if l.dr >= 0.06 else 0) for l in self.layers if l.system in shown)     # the muon goes as far out as the layers drawn
        for i in range(9):
            pt = float(rng.uniform(0.6, 6.0))
            q = 1 if rng.random() < 0.5 else -1
            phi0, eta = float(rng.uniform(0, 2 * np.pi)), float(rng.uniform(-1.2, 1.2))
            muon = i == 0
            r_end = r_m3 if muon else r_ecal
            self.tracks.append((pt, q, phi0, eta, r_end, min(r_coil, r_end), b, (255, 230, 120) if muon else (235, 240, 250)))
        v.legend = [(SYS_RGB[k], self.t("dz_l_" + k)) for k in ("pixel", "tof", "ecal", "hcal", "muon") if k in shown]

    def _helix(self, pt, q, phi0, eta, r_end, r_field, b, n=90):
        """Points of a track: a helix inside the solenoid, then straight on (the return field of the yoke is left out)."""
        rad = pt / (D.KAPPA * b)
        s_field = 2 * rad * math.asin(min(r_field / (2 * rad), 1.0))
        s = np.linspace(0, s_field, n)
        x = q * rad * (np.sin(phi0 + q * s / rad) - math.sin(phi0))
        y = -q * rad * (np.cos(phi0 + q * s / rad) - math.cos(phi0))
        z = s * math.sinh(eta)
        pts = np.column_stack([z, x, y])
        if r_end > r_field + 1e-6 and len(pts) > 1:
            d = pts[-1] - pts[-2]
            d_xy = math.hypot(d[1], d[2])
            k = (r_end - r_field) / max(d_xy, 1e-9)
            more = pts[-1] + np.outer(np.linspace(0, 1, n // 2)[1:], d * k)
            pts = np.concatenate([pts, more])
        return pts

    def show(self):
        v = self.app.view
        pts, col, size = [], [], []
        for pt, q, phi0, eta, r_end, r_field, b, c in self.tracks:
            h = self._helix(pt, q, phi0, eta, r_end, r_field, b)
            k = max(2, int(len(h) * min(self.u * 1.4, 1.0)))
            pts.append(h[:k])
            col.append(np.tile(c, (k, 1)))
            size.append(np.full(k, 1.8))
        if self.shower is not None and self.u > 0.45:
            kind, e, tm = self.shower
            rng = np.random.default_rng(3)
            ecal = next(l for l in self.layers if l.system == "ecal")
            hcal = next(l for l in self.layers if l.system == "hcal")
            m = 300
            if kind == "em":
                depth = rng.gamma(D.B_EM * max(tm, 0) + 1, 1 / D.B_EM, m) * D.MATERIALS["pbwo4"][1] / 100
                r0, spread = ecal.r, D.MATERIALS["pbwo4"][4] / 100
            else:
                a, bb = D._had_shape(e)
                depth = rng.gamma(a, 1 / bb, m) * 0.20
                r0, spread = ecal.r, 0.12
            depth = depth[depth < (hcal.r + hcal.dr - r0)]
            pt, q, phi0, eta, _re, r_field, b, _c = self.tracks[1]                  # the shower starts where the second track meets the ECAL
            h = self._helix(pt, q, phi0, eta, r0, min(r_field, r0), b)
            start, axis = h[-1], h[-1] - h[-2]
            axis = axis / np.linalg.norm(axis)
            side = np.cross(axis, [1.0, 0, 0])
            side = side / max(np.linalg.norm(side), 1e-9)
            up = np.cross(axis, side)
            lat = rng.normal(scale=spread, size=(len(depth), 2)) * (0.6 + depth[:, None] / max(depth.max(), 1e-9))
            p = start + np.outer(depth, axis) + np.outer(lat[:, 0], side) + np.outer(lat[:, 1], up)
            grow = min((self.u - 0.45) / 0.4, 1.0)
            keep = depth <= grow * depth.max()
            pts.append(p[keep])
            col.append(np.tile((255, 170, 90) if kind == "had" else (120, 255, 170), (int(keep.sum()), 1)))
            size.append(np.full(int(keep.sum()), 2.4))
        v.dots = (np.concatenate(pts), np.concatenate(col).astype(float), np.concatenate(size), None)
        v.caption = [self.t("dz_cap_" + self.kind)]


RO_A, RO_B = _Det().res_a, _Det().res_b            # the readout model of the Events tab at 2 T (particle_lab.events.Detector)
NAME = {"e": "e", "mu": "μ", "pi": "π", "K": "K", "p": "p"}
