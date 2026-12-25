"""The scattering page: elastic electron scattering on nuclei (Mott cross section, form factors of the charge, the size of
nuclei). Numbers come from particle_lab.scatter; the 3D picture (electrons bent by a nucleus drawn as a cloud of charge) is
an illustration."""
from __future__ import annotations

import math

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from particle_lab import scatter as S

ELECTRON, NUCLEUS = (110, 180, 255), (240, 120, 90)
MODEL_COL = {"sphere": C2, "fermi": C1, "ho": C3, "point": "#94a3b8"}


class ScatterPage(KindPage):
    key, kinds, seconds, kind_label = "scatter", ("mott", "sizes"), 6.0, "sc_kind"

    def uses_seed(self):
        return False

    def form(self, kind):
        f, p, t = self.field, self.pair, self.t
        if kind == "mott":
            f("target", "sc_target", "C-12", {k: k for k in S.NUCLEI})
            f("e_mev", "sc_energy", 420)
            f("model", "sc_model", "auto", {"auto": t("sc_auto"), "sphere": t("sc_sphere"), "fermi": t("sc_fermi"), "ho": t("sc_ho")})
            p("sc_angles", ("th_lo", 20), ("th_hi", 120))
        else:
            f("fit_set", "sc_fit_set", "all", {"all": t("sc_all"), "heavy": t("sc_heavy")})

    def table(self):
        return self.rows if self.ready else None

    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend, v.labels = [], [], [], []
        getattr(self, "do_" + self.kind)()
        self.ready = True
        self.scene_pts()
        self.show()
        self.info(self.lines_)

    def model_of(self, z):
        m = self.get("model")
        if m == "ho" and z > 8:
            raise ValueError(self.t("sc_ho_light"))
        return ("ho" if z <= 8 else "fermi") if m == "auto" else m

    def do_mott(self):
        t, n, pl = self.t, self.num, self.app.plots
        name = self.get("target")
        z, a, m_u, rms, err = S.NUCLEI[name]
        mass = m_u * S.AMU
        e = n("e_mev", "sc_energy", 10, 5000)
        lo, hi = n("th_lo", "sc_angles", 1, 179), n("th_hi", "sc_angles", 2, 179.5)
        if hi <= lo:
            raise ValueError(t("bad", f=t("sc_angles")))
        model = self.model_of(z)
        th = np.radians(np.linspace(lo, hi, 400))
        mott = S.mott(e, th, z, mass)
        ff = S.form_factor(model, z, rms, S.q_transfer(e, th, mass))
        sig = mott * ff ** 2
        deg = np.degrees(th)
        pl[0].show(t("sc_p_sigma", n=name, e=f"{e:g}"), [("line", deg, S.rutherford(e, th, z), "#94a3b8", t("sc_ruth")), ("line", deg, mott, C2, t("sc_mott")),
                                                          ("line", deg, np.maximum(sig, 1e-30), C1, t("sc_mott_f"))], "θ (°)", "mb/sr", logy=True,
                   ylim=(max(float(sig.min()), float(mott.max()) * 1e-14), float(S.rutherford(e, th, z).max()) * 2))
        qmax = max(float(S.q_transfer(e, math.radians(hi), mass)) * 1.25, 1.0)
        qs = np.linspace(0.005, qmax, 500)
        models = ("sphere", "fermi", "ho") if z <= 8 else ("sphere", "fermi")
        qa, qb = float(S.q_transfer(e, math.radians(lo), mass)), float(S.q_transfer(e, math.radians(hi), mass))
        pl[1].show(t("sc_p_ff"), [("line", qs, np.maximum(S.form_factor(mm, z, rms, qs) ** 2, 1e-12), MODEL_COL[mm], t("sc_" + mm)) for mm in models],
                   "q (fm⁻¹)", "|F|²", logy=True, ylim=(1e-8, 1.5), marks=[(qa, "#94a3b8", ""), (qb, "#94a3b8", "")])
        r = np.linspace(0, max(2.2 * rms, 6.0), 400)
        pl[2].show(t("sc_p_rho"), [("line", r, S.density(mm, z, rms, r), MODEL_COL[mm], t("sc_" + mm)) for mm in models], "r (fm)", "e/fm³")
        lines = [t("sc_head", n=name, z=z, e=f"{e:g}", m=t("sc_" + model)),
                 t("sc_rms", r=rms, d=err),
                 t("sc_q", a=qa, b=qb),
                 t("sc_recoil", f=float(S.recoil(e, math.pi / 2, mass)))]
        q0 = S.first_zero(model, z, rms)
        if q0 is not None:
            s = q0 * S.HBARC / (2 * e)
            if s < 1:
                th0 = math.degrees(2 * math.asin(s / math.sqrt(S.recoil(e, 2 * math.asin(s), mass))))
                lines.append(t("sc_zero", q=q0, t=th0))
            else:
                lines.append(t("sc_zero_out", q=q0))
        if model == "fermi":
            lines.append(t("sc_fermi_par", c=S.fermi_c(rms), a=S.A_FERMI))
        elif model == "sphere":
            lines.append(t("sc_sphere_par", r=S.sphere_radius(rms)))
        else:
            lines.append(t("sc_ho_par", a=S.ho_a(z, rms), al=(z - 2) / 3))
        th60 = math.radians(60)
        if lo <= 60 <= hi:
            lines.append(t("sc_ratio60", r=float(S.cross_section(model, name, e, th60) / S.mott(e, th60, z, mass))))
        if z >= 20:
            lines.append(t("sc_distortion"))
        lines.append(t("sc_note"))
        self.lines_ = lines
        self.rows = (["theta_deg", "q_fm-1", "rutherford_mb_sr", "mott_mb_sr", "with_F_mb_sr"],
                     np.column_stack([deg, S.q_transfer(e, th, mass), S.rutherford(e, th, z), mott, sig]).tolist(),
                     f"electrons {e:g} MeV on {name}, model {model}, rms {rms} fm")
        self.nuc = (z, rms, model)
        self.angles = (math.radians(lo), math.radians(hi), e, mass, model, name)

    def do_sizes(self):
        t, pl = self.t, self.app.plots
        names = tuple(S.NUCLEI) if self.get("fit_set") == "all" else tuple(k for k in S.NUCLEI if S.NUCLEI[k][1] >= 40)
        r0, dr0 = S.r0_fit(names)
        x = np.array([S.NUCLEI[k][1] ** (1 / 3) for k in S.NUCLEI])
        y = np.array([S.sphere_radius(S.NUCLEI[k][3]) for k in S.NUCLEI])
        xs = np.array([0.0, x.max() * 1.05])
        pl[0].show(t("sc_p_r"), [("points", x, y, C1, t("sc_meas"), [0.0] * len(x)), ("line", xs, r0 * xs, C4, t("sc_fit", r=r0))], "A^(1/3)", "R (fm)")
        a = np.array([S.NUCLEI[k][1] for k in S.NUCLEI], float)
        rms = np.array([S.NUCLEI[k][3] for k in S.NUCLEI])
        pl[1].show(t("sc_p_rms"), [("points", a, rms, C1, t("sc_meas"), [S.NUCLEI[k][4] for k in S.NUCLEI])], "A", "r_rms (fm)")
        r = np.linspace(0, 10, 400)
        series = []
        cols = (C3, "#0891b2", C1, "#7c3aed", C2, "#db2777", C4)
        for k, col in zip(S.NUCLEI, cols):
            zz, aa, _m, rr, _e = S.NUCLEI[k]
            series.append(("line", r, S.density("fermi", zz, rr, r) * aa / zz, col, k))       # nucleons per fm³ if neutrons follow protons
        pl[2].show(t("sc_p_dens"), series, "r (fm)", "fm⁻³")
        pb = S.NUCLEI["Pb-208"]
        lines = [t("sc_sizes_head", n=len(names)), t("sc_r0", r=r0, d=dr0), t("sc_r0_book"),
                 t("sc_central", d=float(S.density("fermi", pb[0], pb[3], 0.0) * pb[1] / pb[0])), t("sc_note_sizes")]
        self.lines_ = lines
        self.rows = (["nucleus", "A", "rms_fm", "rms_err_fm", "R_equivalent_fm"],
                     [[k, S.NUCLEI[k][1], S.NUCLEI[k][3], S.NUCLEI[k][4], S.sphere_radius(S.NUCLEI[k][3])] for k in S.NUCLEI],
                     f"r0 = {r0:.4f} +- {dr0:.4f} fm from {len(names)} nuclei")
        self.nuc = (82, pb[3], "fermi")
        self.angles = None

    # ------------------------------------------------------------------------------------------------ picture (illustration)
    def scene_pts(self):
        v = self.app.view
        v.look(-0.5, 0.3, (0, 0, 0), 2.0)
        z, rms, model = self.nuc
        rng = np.random.default_rng(5)
        r = np.linspace(0, 3 * rms, 600)
        rho = S.density(model if model != "point" else "sphere", z, rms, r) * r ** 2
        cdf = np.cumsum(rho)
        cdf /= cdf[-1]
        k = 500
        rr = np.interp(rng.random(k), cdf, r) / (2.5 * rms) * 0.8           # drawn to its own scale: 2.5 rms is 0.8
        d = rng.normal(size=(k, 3))
        self.cloud = d / np.linalg.norm(d, axis=1)[:, None] * rr[:, None]
        self.paths = None
        if self.angles is not None:
            lo, hi, e, mass, model, name = self.angles
            th = np.linspace(lo, hi, 300)
            w = S.cross_section(model, name, e, th) * np.sin(th)
            w = np.maximum(w, 0)
            w /= w.sum()
            n_e = 60
            ang = rng.choice(th, n_e, p=w)
            phi = rng.uniform(0, 2 * np.pi, n_e)
            self.paths = (ang, phi, rng.random(n_e), rng.normal(scale=0.08, size=(n_e, 2)))
        v.legend = [(NUCLEUS, self.t("sc_l_charge")), (ELECTRON, self.t("sc_l_e"))]

    def show(self):
        v = self.app.view
        pts, col, size = [self.cloud], [np.tile(NUCLEUS, (len(self.cloud), 1))], [np.full(len(self.cloud), 2.0)]
        if self.paths is not None:
            ang, phi, born, off = self.paths
            s = (self.u * 1.5 - born * 0.5) * 3.2 - 1.6                  # path parameter: comes in along +x, turns at 0
            on = (s > -1.6) & (s < 1.6)
            before = s < 0
            dirn = np.column_stack([np.cos(ang), np.sin(ang) * np.cos(phi), np.sin(ang) * np.sin(phi)])
            p = np.where(before[:, None], np.column_stack([s, off[:, 0], off[:, 1]]), dirn * s[:, None] + np.column_stack([np.zeros_like(s), off[:, 0], off[:, 1]]))
            pts.append(p[on])
            col.append(np.tile(ELECTRON, (int(on.sum()), 1)))
            size.append(np.full(int(on.sum()), 3.0))
        v.dots = (np.concatenate(pts), np.concatenate(col).astype(float), np.concatenate(size), None)
        v.caption = [self.t("sc_cap" if self.kind == "mott" else "sc_cap_sizes")]
