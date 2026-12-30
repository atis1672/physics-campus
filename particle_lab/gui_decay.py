"""The decays page: a simulated beta spectrum with its Kurie plot, end point, f and log ft; your own measured spectrum from a
file; gamma transitions against the Weisskopf estimate; gamma spectra in NaI and HPGe and your own gamma spectrum
(particle_lab.gui_gamma). Numbers come from particle_lab.decay; the 3D picture is an
illustration."""
from __future__ import annotations

import math
from pathlib import Path
from tkinter import filedialog

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from particle_lab import decay as D
from particle_lab import gui_gamma as GG
from particle_lab import nuclear as N

ELECTRON, NEUTRINO, NUCLEUS, PHOTON, CONV = (110, 180, 255), (170, 170, 185), (240, 120, 90), (255, 225, 110), (130, 220, 255)
CRYSTAL = (150, 200, 230)
PUBLISHED_LOGFT = {"H-3": 3.05, "C-14": 9.04, "P-32": 7.90}           # ENSDF via NNDC, ground state to ground state
CASES = {"Ba-137m": D.MEASURED[0], "Fe-57": D.MEASURED[1], "Sm-152": D.MEASURED[2]}
MULTS = ("E1", "E2", "E3", "E4", "M1", "M2", "M3", "M4")


def fmt_t(s: float) -> str:
    for lim, u in ((365.25 * 86400, "y"), (86400, "d"), (3600, "h"), (60, "min"), (1, "s"), (1e-3, "ms"), (1e-6, "µs"), (1e-9, "ns"), (1e-12, "ps")):
        if s >= lim:
            return f"{s / lim:.4g} {u}"
    return f"{s / 1e-15:.3g} fs"


class DecayPage(KindPage):
    key, kinds, seconds, kind_label = "decay", ("beta", "own", "gamma", "gspec", "gown"), 6.0, "dk_kind"
    advanced = ("events", "fwhm", "threshold", "lo", "hi", "fermi", "alpha", "gbranch", "cal_a", "cal_b")

    def uses_seed(self):
        return self.kind in ("beta", "gspec")

    def form(self, kind):
        f, p, t = self.field, self.pair, self.t
        if kind == "beta":
            f("parent", "dk_parent", "P-32")
            p("dk_level", ("level", 0), ("branch", 100))
            f("shape", "dk_shape", "allowed", {"allowed": t("dk_allowed"), "unique": t("dk_unique")})
            f("events", "dk_events", 200000)
            p("dk_res", ("fwhm", 0), ("threshold", 0))
            p("dk_fit", ("lo", ""), ("hi", ""))
            f("fermi", "dk_fermi", "rel", {"rel": t("dk_rel"), "nonrel": t("dk_nonrel")})
        elif kind == "gspec":
            GG.form_gspec(self)
        elif kind == "gown":
            GG.form_gown(self)
        elif kind == "own":
            self.wide("file", "dk_file", "")
            self.button("dk_pick", self.pick_file)
            p("dk_za", ("z", 16), ("a", 32))
            f("sign", "dk_sign", "minus", {"minus": t("dk_minus"), "plus": t("dk_plus")})
            f("shape", "dk_shape", "allowed", {"allowed": t("dk_allowed"), "unique": t("dk_unique")})
            p("dk_fit", ("lo", ""), ("hi", ""))
        else:
            f("case", "dk_case", "Sm-152", {**{k: k for k in CASES}, "own": t("dk_own_case")})
            self.vars["case"].trace_add("write", lambda *_a: self.fill_case())
            f("a", "dk_a", 152)
            f("egamma", "dk_egamma", 121.78)
            f("mult", "dk_mult", "E2", {m: m for m in MULTS})
            f("half", "dk_half", "1.403 ns")
            p("dk_alpha", ("alpha", 1.145), ("gbranch", 100))

    def fill_case(self):
        c = self.get("case")
        if c in CASES and "egamma" in self.vars:
            _n, a, e, kind, L, half, alpha, br = CASES[c]
            for k, v in (("a", a), ("egamma", f"{e * 1000:g}"), ("mult", f"{kind}{L}"), ("half", fmt_t(half)), ("alpha", f"{alpha:g}"), ("gbranch", f"{100 * br:g}")):
                self.put(k, v)

    def pick_file(self):
        path = filedialog.askopenfilename(parent=self.app.root, filetypes=[("CSV, TXT", "*.csv *.txt *.dat *.tsv"), ("*", "*.*")])
        if path:
            self.put("file", path)
            self.app.guard(self.compute)

    def opt(self, name):
        s = self.get(name).strip()
        if not s:
            return None
        return self.num(name, "dk_fit", 0, 1e7)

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

    def table(self):
        return self.rows if self.ready else None

    def do_gspec(self):
        GG.do_gspec(self)

    def do_gown(self):
        GG.do_gown(self)

    def do_beta(self):
        t, n, pl = self.t, self.num, self.app.plots
        nuc = N.find(self.get("parent"))
        if nuc is None or nuc.excess is None:
            raise ValueError(t("bad_nuc", t=self.get("parent")))
        qm, qp = N.q_decay(nuc, "B-"), N.q_decay(nuc, "B+")
        minus = qm is not None and qm > 0
        if minus:
            q, dz, sign = qm * 1000, 1, "β⁻"
        elif qp is not None and qp * 1000 > 2 * D.ME_KEV:
            q, dz, sign = qp * 1000 - 2 * D.ME_KEV, -1, "β⁺"
        else:
            raise ValueError(t("dk_no_beta", n=nuc.name))
        level, branch = n("level", "dk_level", 0, 1e5), n("branch", "dk_level", 1e-6, 100) / 100
        q -= level
        if q <= 1:
            raise ValueError(t("dk_no_q", q=q + level, l=level))
        daughter = N.get(nuc.a, nuc.z + dz)
        z, a = nuc.z + dz, nuc.a
        shape, rel = self.get("shape"), self.get("fermi") == "rel"
        events = n("events", "dk_events", 100, 5e6, True)
        fwhm, thr = n("fwhm", "dk_res", 0, 1e4), n("threshold", "dk_res", 0, 1e5)
        rng = np.random.default_rng(self.app.take_seed())
        x, counts = D.measured_spectrum(q, z, a, events, rng, minus, shape, fwhm, threshold_kev=thr)
        step = x[1] - x[0]
        theory = D.spectrum(x, q, z, a, minus, shape) * events * step
        lo, hi = self.opt("lo"), self.opt("hi")
        auto = lo is None and hi is None
        lo = 0.15 * q if lo is None else lo
        hi = 0.85 * q if hi is None else hi
        self.lines_ = [t("dk_head", p=nuc.name, d=daughter.name if daughter else f"Z={z}", s=sign, sh=t("dk_" + shape)),
                       t("dk_q", q=q, l=t("dk_q_level", l=level) if level else "")]
        try:
            r = D.kurie_fit(x, counts, z, a, minus, lo, hi, shape)
            self.lines_.append(t("dk_fitq", q=r["q"], s=r["sigma_q"], d=r["q"] - q, z=(r["q"] - q) / r["sigma_q"], c=r["chi2"], n=r["dof"]))
            self.lines_.append(t("dk_range", a=lo, b=hi, k=t("dk_range_auto") if auto else ""))
        except (ValueError, np.linalg.LinAlgError) as exc:
            r = None
            self.lines_.append(t("dk_fit_bad", e=exc))
        mean = D.mean_energy(q, z, a, minus, shape)
        self.lines_.append(t("dk_mean", m=mean, r=mean / q))
        if math.isfinite(nuc.half) and nuc.half > 0:
            f = D.f_value(q, z, a, minus, shape, rel)
            lf = math.log10(f * nuc.half / branch)
            self.lines_.append(t("dk_ft", f=f, t=fmt_t(nuc.half / branch), l=lf))
            if nuc.name in PUBLISHED_LOGFT and level == 0 and shape == "allowed":
                self.lines_.append(t("dk_ft_pub", l=PUBLISHED_LOGFT[nuc.name], d=lf - PUBLISHED_LOGFT[nuc.name]))
            cls = "super" if lf < 3.8 else "allowed" if lf < 6.0 else "first" if lf < 10 else "more"
            self.lines_.append(t("dk_ft_class", l=lf, c=t("dk_c_" + cls)))
        else:
            self.lines_.append(t("dk_ft_none"))
        self.lines_.append(t("dk_note_beta"))
        edges = np.concatenate([x - step / 2, [x[-1] + step / 2]])
        pl[0].show(t("dp_spec"), [("bars", edges, counts, C1, t("dp_meas")), ("line", x, theory, C4, t("dp_theory"))], "T (keV)", "")
        if r is not None:
            k_all, _den = D.kurie(x, counts, z, a, minus, shape, r["q"])
            keep = counts > 0
            xs = np.array([0, r["q"]])
            pl[1].show(t("dp_kurie"), [("points", x[keep], k_all[keep], C1, t("dp_meas"), 1 / (2 * np.sqrt(_den[keep]))),
                                        ("line", xs, r["a"] + r["b"] * xs, C3, t("dp_fit"))], "T (keV)", "K", marks=[(lo, "#94a3b8", ""), (hi, "#94a3b8", "")])
        else:
            pl[1].show(t("dp_kurie"))
        tt = np.linspace(max(q / 400, 0.05), q, 300)
        w = 1 + tt / D.ME_KEV
        pl[2].show(t("dp_fermi"), [("line", tt, D.fermi(z, w, a, minus), C1, t("dk_rel")), ("line", tt, D.fermi(z, w, a, minus, relativistic=False), C2, t("dk_nonrel"))],
                   "T (keV)", "", logy=True)
        self.rows = ["T_keV", "counts", "theory"], np.column_stack([x, counts, theory]).tolist(), f"{nuc.name} {sign}, Q = {q:.2f} keV, {events} events"
        self.sample = (rng.uniform(0.05, 0.95, 60), rng.normal(size=(60, 3)), rng.normal(size=(60, 3)))
        self.mode = "beta"

    def do_own(self):
        t, n, pl = self.t, self.num, self.app.plots
        path = self.get("file").strip()
        if not path:
            self.lines_ = [t("dk_own_none")]
            for g in pl:
                g.show("")
            self.rows, self.mode, self.sample = None, "beta", None
            return
        try:
            x, counts = D.read_spectrum(path)
        except (OSError, ValueError) as exc:
            raise ValueError(t("dk_own_bad", f=Path(path).name, e=exc)) from None
        z, a = n("z", "dk_za", 1, 120, True), n("a", "dk_za", 1, 300, True)
        minus = self.get("sign") == "minus"
        shape = self.get("shape")
        lo, hi = self.opt("lo"), self.opt("hi")
        top = float(x[counts > 0].max()) if np.any(counts > 0) else float(x.max())
        auto = lo is None and hi is None
        lo = 0.15 * top if lo is None else lo
        hi = 0.85 * top if hi is None else hi
        self.lines_ = [t("dk_own_read", f=Path(path).name, n=len(x), c=f"{counts.sum():.0f}", a=x.min(), b=x.max())]
        try:
            r = D.kurie_fit(x, counts, z, a, minus, lo, hi, shape)
            self.lines_.append(t("dk_fitq_own", q=r["q"], s=r["sigma_q"], c=r["chi2"], n=r["dof"]))
            self.lines_.append(t("dk_range", a=lo, b=hi, k=t("dk_range_top") if auto else ""))
            parent = N.get(a, z - 1) if minus else N.get(a, z + 1)
            if parent is not None and parent.excess is not None:
                qq = N.q_decay(parent, "B-" if minus else "B+")
                if qq is not None:
                    qq = qq * 1000 - (0 if minus else 2 * D.ME_KEV)
                    if qq > 0:
                        self.lines_.append(t("dk_own_cmp", d=f"{parent.name} → {N.get(a, z).name if N.get(a, z) else z}", q=qq, x=r["q"] - qq, z=(r["q"] - qq) / r["sigma_q"]))
        except (ValueError, np.linalg.LinAlgError) as exc:
            r = None
            self.lines_.append(t("dk_fit_bad", e=exc))
        self.lines_.append(t("dk_note_own"))
        step = float(np.median(np.diff(x))) if len(x) > 1 else 1.0
        edges = np.concatenate([x - step / 2, [x[-1] + step / 2]])
        pl[0].show(t("dp_spec_own"), [("bars", edges, counts, C1, t("dp_meas"))], "T (keV)", "")
        if r is not None:
            k_all, den = D.kurie(x, counts, z, a, minus, shape, r["q"])
            keep = counts > 0
            xs = np.array([0, r["q"]])
            pl[1].show(t("dp_kurie"), [("points", x[keep], k_all[keep], C1, t("dp_meas"), 1 / (2 * np.sqrt(den[keep]))), ("line", xs, r["a"] + r["b"] * xs, C3, t("dp_fit"))],
                       "T (keV)", "K", marks=[(lo, "#94a3b8", ""), (hi, "#94a3b8", "")])
        else:
            pl[1].show(t("dp_kurie"))
        tt = np.linspace(max(top / 400, 0.05), max(top, 1.0), 300)
        w = 1 + tt / D.ME_KEV
        pl[2].show(t("dp_fermi"), [("line", tt, D.fermi(z, w, a, minus), C1, t("dk_rel")), ("line", tt, D.fermi(z, w, a, minus, relativistic=False), C2, t("dk_nonrel"))],
                   "T (keV)", "", logy=True)
        self.rows = ["T_keV", "counts"], np.column_stack([x, counts]).tolist(), f"{Path(path).name}, Z = {z}, A = {a}"
        rng = np.random.default_rng(7)
        self.sample = (rng.uniform(0.05, 0.95, 60), rng.normal(size=(60, 3)), rng.normal(size=(60, 3)))
        self.mode = "beta"

    def do_gamma(self):
        t, n, pl = self.t, self.num, self.app.plots
        a = n("a", "dk_a", 1, 300, True)
        e = n("egamma", "dk_egamma", 0.01, 2e4) / 1000
        mult = self.get("mult")
        kind, L = mult[0], int(mult[1])
        lam = D.weisskopf(kind, L, a, e)
        tw = D.LN2 / lam
        self.lines_ = [t("dk_g_head", a=a, e=e * 1000, m=mult), t("dk_g_w", l=f"{lam:.3g}", t=fmt_t(tw))]
        meas = None
        hs = self.get("half").strip()
        if hs:
            half = D.parse_half(hs)
            if half is None:
                raise ValueError(t("dk_bad_half", v=hs))
            alpha, br = n("alpha", "dk_alpha", 0, 1e6), n("gbranch", "dk_alpha", 1e-6, 100) / 100
            g = D.gamma_partial_half(half, alpha, br)
            fac = g / tw
            word = "slow" if fac > 3 else "fast" if fac < 1 / 3 else "near"
            self.lines_ += [t("dk_g_meas", t=fmt_t(half), a=alpha, b=100 * br, g=fmt_t(g)), t("dk_g_f", f=fac, b=1 / fac, w=t("dk_g_" + word))]
            if self.get("case") == "Sm-152" and mult == "E2" and a == 152:
                self.lines_.append(t("dk_g_pub"))
            meas = g
        self.lines_.append(t("dk_g_table"))
        for pair in (("E1", "M1"), ("E2", "M2"), ("E3", "M3"), ("E4", "M4")):       # two to a line: the info box is narrow
            self.lines_.append("  " + "   ".join(f"{m}: {fmt_t(D.LN2 / D.weisskopf(m[0], int(m[1]), a, e))}" for m in pair))
        self.lines_.append(t("dk_note_gamma"))
        ee = np.geomspace(0.01, 5, 200)
        cols = (C1, C2, C3, C4)
        marks = [(e * 1000, "#94a3b8", "")]
        for k, plot, title in (("E", pl[0], t("dp_e")), ("M", pl[1], t("dp_m"))):
            series = [("line", ee * 1000, D.LN2 / np.array([D.weisskopf(k, L_, a, x_) for x_ in ee]), cols[L_ - 1], f"{k}{L_}") for L_ in (1, 2, 3, 4)]
            if meas is not None and k == kind:
                series.append(("points", [e * 1000], [meas], self.app.pal["ink"], t("dp_meas"), [0.0]))
            plot.show(f"{t('dp_tw')}: {title}, A = {a}", series, "keV", "s", logx=True, logy=True, marks=marks)
        names = list(CASES)
        wu = [1 / D.hindrance(*CASES[c][1:]) for c in names]
        pl[2].show(t("dp_wu"), [("points", list(range(len(names))), wu, C1, "B", [0.0] * len(names))], "", "W.u.", logy=True,
                   xticks=[(i, nm) for i, nm in enumerate(names)], xlim=(-0.5, len(names) - 0.5))
        self.rows = ["E_keV"] + [f"T_half_{m}_s" for m in MULTS], [[x_ * 1000] + [D.LN2 / D.weisskopf(m[0], int(m[1]), a, x_) for m in MULTS] for x_ in ee], f"Weisskopf, A = {a}"
        rng = np.random.default_rng(11)
        conv = n("alpha", "dk_alpha", 0, 1e6) if "alpha" in self.vars else 0.0
        self.sample = (rng.uniform(0.05, 0.95, 50), rng.normal(size=(50, 3)), rng.random(50) < conv / (1 + conv))
        self.mode = "gamma"

    # ------------------------------------------------------------------------------------------------ picture (illustration)
    def scene_pts(self):
        v = self.app.view
        v.look(-0.5, 0.35, (0, 0, 0), 3.2)
        rng = np.random.default_rng(1)
        k = rng.normal(size=(40, 3))
        self.core = 0.22 * k / np.maximum(np.linalg.norm(k, axis=1)[:, None], 1) ** 0.5
        if self.mode == "gspec":
            v.look(-0.9, 0.3, (0, 0, 0.4), 3.6)
            v.legend = [(NUCLEUS, self.t("dl_source")), (CRYSTAL, self.t("dl_crystal")), (PHOTON, self.t("dl_gamma"))]
        elif self.mode == "beta":
            v.legend = [(NUCLEUS, self.t("dl_nucleus")), (ELECTRON, self.t("dl_e")), (NEUTRINO, self.t("dl_nu"))]
        else:
            v.legend = [(NUCLEUS, self.t("dl_nucleus")), (PHOTON, self.t("dl_gamma")), (CONV, self.t("dl_ce"))]

    def show(self):
        v = self.app.view
        if self.mode == "gspec":
            self.show_gspec()
            return
        pts, col, size = [self.core], [np.tile(NUCLEUS, (len(self.core), 1))], [np.full(len(self.core), 5.0)]
        if getattr(self, "sample", None) is not None:
            born, d1, d2 = self.sample
            age = (self.u - born * 0.7) * 3.0
            on = (age > 0) & (age < 2.2)
            if self.mode == "beta":
                share = np.clip(born, 0.05, 0.95)                         # the electron's share of the energy: its speed
                u1 = d1 / np.linalg.norm(d1, axis=1)[:, None]
                u2 = d2 / np.linalg.norm(d2, axis=1)[:, None]
                pts += [(u1 * (age * (0.4 + share))[:, None])[on], (u2 * (age * 1.2)[:, None])[on]]
                col += [np.tile(ELECTRON, (int(on.sum()), 1)), np.tile(NEUTRINO, (int(on.sum()), 1))]
                size += [np.full(int(on.sum()), 3.0), np.full(int(on.sum()), 1.6)]
            else:
                ce = d2
                u1 = d1 / np.linalg.norm(d1, axis=1)[:, None]
                r = (age * 1.3)[:, None]
                pts.append((u1 * r)[on])
                col.append(np.where(ce[on][:, None], np.array(CONV)[None], np.array(PHOTON)[None]))
                size.append(np.where(ce[on], 3.0, 2.2))
        v.dots = (np.concatenate(pts), np.concatenate(col).astype(float), np.concatenate(size), None)
        v.caption = [self.t("dc_beta" if self.mode == "beta" else "dc_gamma")]

    def show_gspec(self):
        """Illustration: a point source, the crystal as a cylinder of dots, photons flying from the source into it."""
        v = self.app.view
        rng = np.random.default_rng(3)
        ph = rng.uniform(0, 2 * np.pi, 260)
        zc = rng.uniform(0.3, 1.1, 260)
        rr = 0.38 * np.sqrt(rng.random(260))
        cyl = np.column_stack([rr * np.cos(ph), rr * np.sin(ph), zc])
        k = rng.normal(size=(60, 3))
        u = k / np.linalg.norm(k, axis=1)[:, None]
        u[:, 2] = np.abs(u[:, 2]) + 1.5
        u /= np.linalg.norm(u, axis=1)[:, None]
        age = (self.u * 1.6 + rng.random(60)) % 1.0
        src = np.array([[0.0, 0.0, -0.6]])
        fly = src + u * (age * 1.9)[:, None]
        pts = np.concatenate([src, cyl, fly])
        col = np.concatenate([np.tile(NUCLEUS, (1, 1)), np.tile(CRYSTAL, (len(cyl), 1)), np.tile(PHOTON, (len(fly), 1))]).astype(float)
        size = np.concatenate([[7.0], np.full(len(cyl), 2.0), np.full(len(fly), 2.4)])
        v.dots = (pts, col, size, None)
        v.caption = [self.t("dc_gspec")]

    def reset(self):
        super().reset()
        self.mode = "gamma" if self.kind == "gamma" else "gspec" if self.kind in ("gspec", "gown") else "beta"
        self.sample = None
