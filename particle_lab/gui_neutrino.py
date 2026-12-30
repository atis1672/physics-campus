"""The neutrino page: oscillation probabilities of two or three flavours in vacuum or in matter of constant density, with
the baselines and energies of real experiments. Numbers come from particle_lab.neutrino; the 3D picture (a neutrino whose
colour is its mix of flavours on its way to the detector) is an illustration."""
from __future__ import annotations

import math

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from particle_lab import neutrino as NU

FLAV_RGB = {"e": np.array((70, 130, 255.0)), "mu": np.array((255, 150, 40.0)), "tau": np.array((60, 200, 110.0))}
COLS = (C1, C2, C3)
SOURCE, DETECTOR, EARTH = (240, 120, 90), (150, 200, 230), (90, 100, 120)
LENGTH = 4.0                                  # length of the drawn baseline


def fmt_e(gev: float) -> str:
    return f"{gev * 1000:.4g} MeV" if gev < 0.1 else f"{gev:.4g} GeV"


class NeutrinoPage(KindPage):
    key, kinds, seconds, kind_label = "neutrino", ("three", "two"), 7.0, "nu_kind"
    advanced = ("rho", "width")

    def form(self, kind):
        f, p, t = self.field, self.pair, self.t
        if kind == "three":
            w = f("preset", "nu_preset", "dune", {**{k: d["name"] for k, d in NU.EXPERIMENTS.items()}, "own": t("nu_own")})
            w.bind("<<ComboboxSelected>>", lambda _e: self.fill_preset())
            f("initial", "nu_initial", "mu", {"e": t("nu_fe"), "mu": t("nu_fmu")})
            f("anti", "nu_anti", "nu", {"nu": t("nu_nu"), "anti": t("nu_anu")})
            w = f("ordering", "nu_ordering", "normal", {"normal": t("nu_normal"), "inverted": t("nu_inverted")})
            w.bind("<<ComboboxSelected>>", lambda _e: self.put("delta", NU.NUFIT[self.get("ordering")][3]))
            f("delta", "nu_delta", NU.NUFIT["normal"][3])
            p("nu_le", ("l_km", 1300), ("e_gev", 2.5))
            f("rho", "nu_rho", 2.848)
            f("width", "nu_width", 0)
        else:
            f("s22", "nu_s22", 0.99)
            f("dm2", "nu_dm2", 2.5e-3)
            p("nu_le", ("l_km", 295), ("e_gev", 0.6))
            f("rho", "nu_rho", 0)

    def fill_preset(self):
        k = self.get("preset")
        if k in NU.EXPERIMENTS:
            d = NU.EXPERIMENTS[k]
            for name, v in (("l_km", d["l_km"]), ("e_gev", d["e_gev"]), ("initial", d["initial"]), ("anti", "anti" if d["anti"] else "nu"), ("rho", d["rho"])):
                self.put(name, v)

    def table(self):
        return self.rows if self.ready else None

    # ------------------------------------------------------------------------------------------------ compute
    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend, v.labels = [], [], [], []
        getattr(self, "do_" + self.kind)()
        self.ready = True
        self.scene_pts()
        self.show()
        self.info(self.lines_)

    def do_three(self):
        t, n, pl = self.t, self.num, self.app.plots
        mix = NU.Mixing.ordering(self.get("ordering"))
        mix.delta_deg = n("delta", "nu_delta", -360, 360)
        l_km, e = n("l_km", "nu_le", 0.001, 13000), n("e_gev", "nu_le", 1e-4, 1000)
        rho, width = n("rho", "nu_rho", 0, 20), n("width", "nu_width", 0, 50) / 100
        init, anti = self.get("initial"), self.get("anti") == "anti"
        # "anti-" rather than a combining bar over ν: Tk draws the bar over the next letter on some systems
        nu, nubar = ("anti-ν" if anti else "ν"), ("ν" if anti else "anti-ν")
        p0 = NU.averaged(mix, init, l_km, e, rho, anti, width)[0]
        names = [f"{nu}{t('nu_s_' + f)}" for f in NU.FLAVOURS]
        mev = e < 0.1
        scale, unit = (1000.0, "E (MeV)") if mev else (1.0, "E (GeV)")
        es = np.geomspace(e / 4, e * 8, 400)
        pe = NU.averaged(mix, init, l_km, es, rho, anti, width)
        pl[0].show(t("nu_p_e", l=f"{l_km:g}"), [("line", es * scale, pe[:, k], COLS[k], names[k]) for k in range(3)], unit, "P", logx=True, ylim=(0, 1.05),
                   marks=[(e * scale, "#94a3b8", fmt_e(e))])
        ls = np.linspace(0, 2.5 * l_km, 400)
        pls = np.array([NU.averaged(mix, init, x, e, rho, anti, width)[0] for x in ls])
        self.path = (ls, pls, l_km)
        pl[1].show(t("nu_p_l", e=fmt_e(e)), [("line", ls, pls[:, k], COLS[k], names[k]) for k in range(3)], "L (km)", "P", ylim=(0, 1.05),
                   marks=[(l_km, "#94a3b8", f"{l_km:g} km")])
        flav = NU.FLAVOURS.index(init)
        if init == "mu":                                                           # appearance of nu_e: neutrinos against antineutrinos
            a = NU.averaged(mix, "mu", l_km, es, rho, False, width)[:, 0]
            b = NU.averaged(mix, "mu", l_km, es, rho, True, width)[:, 0]
            vac = NU.averaged(mix, "mu", l_km, es, 0.0, False, width)[:, 0]
            pl[2].show(t("nu_p_cp"), [("line", es * scale, a, C1, "νμ→νe"), ("line", es * scale, b, C2, "anti-νμ→νe"), ("line", es * scale, vac, "#94a3b8", t("nu_vac"))],
                       unit, "P", logx=True, marks=[(e * scale, "#94a3b8", "")])
        else:                                                                      # survival in both orderings (what JUNO measures)
            other = NU.Mixing.ordering("inverted" if self.get("ordering") == "normal" else "normal")
            other.delta_deg = mix.delta_deg
            a = NU.averaged(mix, init, l_km, es, rho, anti, width)[:, flav]
            b = NU.averaged(other, init, l_km, es, rho, anti, width)[:, flav]
            pl[2].show(t("nu_p_order"), [("line", es * scale, a, C1, t("nu_" + self.get("ordering"))),
                                         ("line", es * scale, b, C4, t("nu_" + ("inverted" if self.get("ordering") == "normal" else "normal")))],
                       unit, "P", logx=True, marks=[(e * scale, "#94a3b8", "")])
        lines = [t("nu_head3", f=f"{nu}{t('nu_s_' + init)}", l=f"{l_km:g}", e=fmt_e(e), r=t("nu_r", r=rho) if rho else t("nu_vac")),
                 "  ".join(f"P({nu}{t('nu_s_' + init)}→{nm}) = {p0[k]:.4f}" for k, nm in enumerate(names)),
                 t("nu_le_line", x=l_km / e)]
        dm31 = abs(mix.dm31)
        e1 = NU.K * dm31 * l_km / (math.pi / 2)                                   # first maximum of the dm31 term
        lines.append(t("nu_first", e=fmt_e(e1), m=f"{dm31 * 1e3:.4g}"))
        if rho:
            c2 = math.cos(2 * math.asin(math.sqrt(mix.s13)))
            lines.append(t("nu_res", e=fmt_e(NU.resonance_gev(dm31, c2, rho)), r=rho,
                           w=t("nu_res_nu") if (mix.dm31 > 0) != anti else t("nu_res_anu")))
        if init != "tau":
            q = NU.averaged(mix, init, l_km, e, rho, not anti, width)[0]
            target = 0 if init == "mu" else 1
            lines.append(t("nu_asym", a=f"{nu}", b=f"{nubar}", p=p0[target], q=q[target], d=p0[target] - q[target]))
        if width:
            lines.append(t("nu_width_line", w=100 * width))
        s = NU.NUFIT[self.get("ordering")]
        lines.append(t("nu_params", a=s[0], b=s[1], c=s[2], d=mix.delta_deg, e=s[4] * 1e5, f=mix.dm31 * 1e3))
        lines.append(t("nu_note3"))
        self.lines_ = lines
        self.mix_now = p0
        self.rows = (["E_GeV", "P_e", "P_mu", "P_tau"], np.column_stack([es, pe]).tolist(),
                     f"{nu}_{init}, L = {l_km:g} km, rho = {rho:g} g/cm3, {self.get('ordering')} ordering, delta = {mix.delta_deg:g} deg")
        self.colours_from = init

    def do_two(self):
        t, n, pl = self.t, self.num, self.app.plots
        s22, dm2 = n("s22", "nu_s22", 0, 1), n("dm2", "nu_dm2", 1e-7, 10)
        l_km, e = n("l_km", "nu_le", 0.001, 13000), n("e_gev", "nu_le", 1e-4, 1000)
        rho = n("rho", "nu_rho", 0, 20)
        mev = e < 0.1
        scale, unit = (1000.0, "E (MeV)") if mev else (1.0, "E (GeV)")
        es = np.geomspace(e / 4, e * 8, 400)
        p_e = NU.two_flavour(s22, dm2, l_km, es, rho)
        pl[0].show(t("nu_p_e", l=f"{l_km:g}"), [("line", es * scale, p_e, C2, t("nu_app")), ("line", es * scale, 1 - p_e, C1, t("nu_surv"))], unit, "P",
                   logx=True, ylim=(0, 1.05), marks=[(e * scale, "#94a3b8", fmt_e(e))])
        ls = np.linspace(0, 2.5 * l_km, 400)
        p_l = NU.two_flavour(s22, dm2, ls, e, rho)
        self.path = (ls, np.column_stack([1 - p_l, p_l, np.zeros_like(p_l)]), l_km)
        pl[1].show(t("nu_p_l", e=fmt_e(e)), [("line", ls, p_l, C2, t("nu_app")), ("line", ls, 1 - p_l, C1, t("nu_surv"))], "L (km)", "P", ylim=(0, 1.05),
                   marks=[(l_km, "#94a3b8", f"{l_km:g} km")])
        p_vac = NU.two_flavour(s22, dm2, l_km, es, 0.0)
        pl[2].show(t("nu_p_matter"), [("line", es * scale, p_vac, "#94a3b8", t("nu_vac")), ("line", es * scale, p_e, C2, t("nu_r", r=rho) if rho else t("nu_vac")),
                                       ("line", es * scale, NU.two_flavour(s22, dm2, l_km, es, rho, anti=True), C4, t("nu_anu_short"))],
                   unit, "P", logx=True, marks=[(e * scale, "#94a3b8", "")])
        p0 = float(NU.two_flavour(s22, dm2, l_km, e, rho))
        losc = math.pi * e / (NU.K * dm2)                                         # oscillation length, km
        lines = [t("nu_head2", s=s22, m=dm2, l=f"{l_km:g}", e=fmt_e(e), r=t("nu_r", r=rho) if rho else t("nu_vac")),
                 t("nu_p2", p=p0, q=1 - p0), t("nu_losc", l=losc), t("nu_le_line", x=l_km / e)]
        if rho and s22 < 1:
            lines.append(t("nu_res2", e=fmt_e(NU.resonance_gev(dm2, math.sqrt(1 - s22), rho))))
        lines.append(t("nu_note2"))
        self.lines_ = lines
        self.mix_now = np.array([1 - p0, p0, 0.0])
        self.rows = (["E_GeV", "P_appearance", "P_survival"], np.column_stack([es, p_e, 1 - p_e]).tolist(),
                     f"two flavours, sin2(2theta) = {s22:g}, dm2 = {dm2:g} eV2, L = {l_km:g} km, rho = {rho:g} g/cm3")
        self.colours_from = "e"

    # ------------------------------------------------------------------------------------------------ picture (illustration)
    def scene_pts(self):
        v = self.app.view
        v.look(-0.35, 0.3, (LENGTH / 2, 0, 0), LENGTH * 0.62, fit_frames=True)
        ground = [np.array([[-0.2, -0.6, -0.55], [LENGTH + 0.2, -0.6, -0.55], [LENGTH + 0.2, 0.6, -0.55], [-0.2, 0.6, -0.55]])]
        v.frames = [(g, EARTH, 1, True) for g in ground]
        v.legend = [(tuple(FLAV_RGB["e"].astype(int)), self.t("nu_s_e_long")), (tuple(FLAV_RGB["mu"].astype(int)), self.t("nu_s_mu_long")),
                    (tuple(FLAV_RGB["tau"].astype(int)), self.t("nu_s_tau_long"))]

    def show(self):
        v = self.app.view
        ls, p, l_km = self.path
        k = np.linspace(0, len(ls) - 1, 120).astype(int)
        upto = ls[k] <= l_km
        x = ls[k][upto] / l_km * LENGTH
        rgb = p[k][upto] @ np.array([FLAV_RGB["e"], FLAV_RGB["mu"], FLAV_RGB["tau"]])
        ribbon = np.column_stack([x, np.zeros_like(x), np.zeros_like(x)])
        at = min(self.u, 1.0) * LENGTH
        j = min(int(np.searchsorted(x, at)), len(x) - 1)
        packet = np.array([[at, 0.0, 0.0]])
        src, det = np.array([[0.0, 0.0, 0.0]]), np.array([[LENGTH, 0.0, 0.0]])
        pts = np.concatenate([src, det, ribbon, packet])
        col = np.concatenate([[SOURCE], [DETECTOR], rgb * 0.55, [rgb[j]]]).astype(float)
        size = np.concatenate([[9.0], [12.0], np.full(len(x), 2.2), [8.0]])
        v.dots = (pts, col, size, None)
        v.labels = [((0.0, 0.0, 0.25), self.t("nu_source")), ((LENGTH, 0.0, 0.3), self.t("nu_detector")), ((LENGTH / 2, 0.0, -0.4), f"{l_km:g} km")]
        v.caption = [self.t("nu_cap")]

    def apply(self, act, val):
        if act == "nuexp" and val in NU.EXPERIMENTS:
            if self.kind != "three":
                self.set_kind("three")
            self.put("preset", val)
            self.fill_preset()
            return True
        if act == "energy" and "e_gev" in self.vars:              # commands give energies in MeV
            self.put("e_gev", f"{val / 1000:g}")
            return True
        return super().apply(act, val)
