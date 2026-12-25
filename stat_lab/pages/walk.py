"""Tab 2: random walk and diffusion. Walkers on a lattice or with Gaussian steps (mean square displacement, D, the shape of
the spread), return to the origin in 1, 2 and 3 dimensions (Pólya), and the diffusion equation solved on a grid next to its
exact solution."""
from __future__ import annotations

import numpy as np

from lab_common.kinds import KindPage, shade
from lab_common.page import C1, C2, C3, C4
from stat_lab import walk as W

PATH_COLOURS = [(37, 99, 235), (217, 119, 6), (22, 163, 74), (220, 38, 38), (124, 58, 237), (8, 145, 178), (190, 24, 93), (77, 124, 15)]
BG, INK, CLOUD = (250, 250, 247), (60, 60, 60), (150, 160, 175)
SIZE = 480


def paths_image(paths, k, d, ends=None, extent=None):
    """The paths of a few walkers up to sample k (d = 1: x against time; d = 2: the plane; d = 3: its x–y projection), with
    the end points of all walkers as a grey cloud once the walk is over."""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (SIZE, SIZE), BG)
    dr = ImageDraw.Draw(img)
    pad = 16
    if d == 1:
        n = paths.shape[0] - 1
        span = extent or max(1.0, float(np.abs(paths[..., 0]).max()))

        def P(i, x):
            return pad + (SIZE - 2 * pad) * i / max(n, 1), SIZE / 2 - (SIZE / 2 - pad) * x / span
        dr.line([P(0, 0), P(n, 0)], fill=(205, 205, 200))
        for j in range(paths.shape[1]):
            pts = [P(i, paths[i, j, 0]) for i in range(k + 1)]
            if len(pts) > 1:
                dr.line(pts, fill=PATH_COLOURS[j % len(PATH_COLOURS)], width=2)
        return img
    xy = paths[..., :2]
    span = extent or max(1.0, float(np.abs(xy).max()) * 1.05)
    if ends is not None:
        span = max(span, float(np.percentile(np.abs(ends[:, :2]), 99.5)) * 1.05)

    def Q(p):
        return SIZE / 2 + (SIZE / 2 - pad) * p[0] / span, SIZE / 2 - (SIZE / 2 - pad) * p[1] / span
    if ends is not None:
        for p in ends[:, :2]:
            x, y = Q(p)
            dr.rectangle((x - 1, y - 1, x + 1, y + 1), fill=CLOUD)
    for j in range(xy.shape[1]):
        pts = [Q(xy[i, j]) for i in range(k + 1)]
        if len(pts) > 1:
            dr.line(pts, fill=PATH_COLOURS[j % len(PATH_COLOURS)], width=2)
    c = SIZE / 2
    dr.ellipse((c - 4, c - 4, c + 4, c + 4), outline=INK, width=2)
    return img


def field_image(u, k, top):
    """u(x, t) as a picture: x across, time down; rows after frame k left blank."""
    a = np.array(u, float)
    a[k + 1:] = 0
    return shade(a, (37, 99, 235), top=top).resize((SIZE, SIZE), 0)


class WalkPage(KindPage):
    key, kinds, seconds, repeats = "walk", ("walk", "return", "diffusion"), 6.0, False

    def form(self, kind):
        dims = {"1": self.t("w_d1"), "2": self.t("w_d2"), "3": self.t("w_d3")}
        if kind == "walk":
            self.field("dim", "w_dim", "2", dims)
            self.field("step", "w_step", "lattice", {"lattice": self.t("w_lattice"), "gauss": self.t("w_gauss")})
            self.field("steps", "w_steps", 1000)
            self.field("walkers", "w_walkers", 2000)
        elif kind == "return":
            self.field("dim", "w_dim", "3", dims)
            self.field("steps", "w_steps", 1000)
            self.field("walkers", "w_walkers", 20000)
        else:
            self.field("bc", "w_bc", "absorbing", {"absorbing": self.t("w_absorbing"), "reflecting": self.t("w_reflecting")})
            self.field("start", "w_start", "peak", {"peak": self.t("w_peak"), "step": self.t("w_stepfn")})
            self.field("D", "w_D", 1)
            self.field("length", "w_length", 10)
            self.field("points", "w_points", 201)
            self.field("tend", "w_tend", 2)
            self.field("dt", "w_dt", 0.025)

    def uses_seed(self) -> bool:
        return self.kind != "diffusion"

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

    def _dim(self):
        d = str(self.get("dim"))
        return int(d) if d in ("1", "2", "3") else 2

    # ----------------------------------------------------------------------------------------------------- start
    def c_walk(self):
        d, kind = self._dim(), ("gauss" if self.get("step") == "gauss" else "lattice")
        n = int(self.num("steps", "w_steps", 1, 200000, True))
        walkers = int(self.num("walkers", "w_walkers", 2, 1000000, True))
        if walkers * n * d > W.MAX_WORK:
            raise ValueError(self.t("w_long", n=W.MAX_WORK))
        seed = self.app.take_seed()
        self.par = dict(d=d, kind=kind, n=n, walkers=walkers, seed=seed)

        def run(put, stopped):
            try:
                put("walk", W.walk(d, walkers, n, kind, seed=seed, stopped=stopped))
            except InterruptedError:
                return
        self.app.work(self, run)
        self.app.say(self.t("computing"))

    def c_return(self):
        d = self._dim()
        n = int(self.num("steps", "w_steps", 2, 20000, True))
        walkers = int(self.num("walkers", "w_walkers", 1, 2000000, True))
        if walkers * n * d > 4 * W.MAX_WORK:
            raise ValueError(self.t("w_long", n=4 * W.MAX_WORK))
        seed = self.app.take_seed()
        self.par = dict(d=d, n=n, walkers=walkers, seed=seed)

        def run(put, stopped):
            try:
                first = W.returns(d, walkers, n, seed=seed, stopped=stopped)
                sample = W.walk(d, 8, n, "lattice", seed=seed + 1, keep=8, samples=min(n, 400))
            except InterruptedError:
                return
            put("return", (first, sample))
        self.app.work(self, run)
        self.app.say(self.t("computing"))

    def c_diffusion(self):
        bc = "reflecting" if self.get("bc") == "reflecting" else "absorbing"
        start = "step" if self.get("start") == "step" else "peak"
        D = self.num("D", "w_D", 1e-6, 1e6)
        length = self.num("length", "w_length", 1e-6, 1e6)
        points = int(self.num("points", "w_points", 5, 20001, True))
        tend = self.num("tend", "w_tend", 1e-9, 1e9)
        dt = self.num("dt", "w_dt", 1e-12, 1e9)
        if tend / dt > 2e6:
            raise ValueError(self.t("w_many_steps"))
        self.par = dict(bc=bc, start=start, D=D, length=length, points=points, tend=tend, dt=dt)

        def run(put, stopped):
            try:
                put("diffusion", W.diffuse(length, D, bc, start, points, tend, dt, stopped=stopped))
            except InterruptedError:
                return
        self.app.work(self, run)
        self.app.say(self.t("computing"))

    def message(self, kind, data):
        if kind in ("walk", "return", "diffusion"):
            self.res = data
            self.done_()

    # ----------------------------------------------------------------------------------------------------- results
    def show(self):
        if not self.ready or self.res is None:
            return
        getattr(self, "s_" + self.kind)()

    def s_walk(self):
        t, pl, v, p, w = self.t, self.app.plots, self.app.view, self.par, self.res
        k = max(1, min(int(self.u * (len(w["t"]) - 1)), len(w["t"]) - 1))
        last = k == len(w["t"]) - 1
        v.show_image(paths_image(w["paths"], k, p["d"], ends=w["end"] if last and p["d"] > 1 else None))
        v.caption = [t("cap_walk", d=p["d"], a=t("a_" + p["kind"])), t("cap_walkers", m=p["walkers"]), t("cap_step", k=int(w["t"][k]), n=p["n"])]
        if self.at == "drawn":
            return
        self.at = "drawn"
        tt = w["t"].astype(float)
        D0 = W.diffusion_constant(p["d"], p["kind"])
        pl[0].show(t("p_msd"), [("line", tt, W.msd_exact(tt, p["d"], p["kind"]), C1, t("l_exact_msd")),
                                ("dots", tt[1::max(1, len(tt) // 25)], w["msd"][1::max(1, len(tt) // 25)], C4, t("l_walkers"),
                                 w["msd_err"][1::max(1, len(tt) // 25)])], t("step_ax"), "⟨r²⟩", xlim=(0, 1.05 * tt[-1]))
        x = w["end"][:, 0]
        var = float(W.msd_exact(p["n"], p["d"], p["kind"])) / p["d"]
        if p["kind"] == "lattice" and p["d"] == 1:
            lo, hi = int(x.min()) - 2, int(x.max()) + 2
            lo -= (lo + p["n"]) % 2
            edges = np.arange(lo - 1, hi + 2, 2)                     # only every other site can be reached
            hist, _ = np.histogram(x, bins=edges)
            centres = 0.5 * (edges[1:] + edges[:-1])
            exact = W.binomial_end(centres, p["n"])
            curve = [("line", centres, exact, C1, t("l_binomial"))]
            y = hist / len(x)
        else:
            hist, edges = np.histogram(x, bins=41)
            centres = 0.5 * (edges[1:] + edges[:-1])
            y = hist / len(x) / (edges[1] - edges[0])
            g = np.linspace(edges[0], edges[-1], 300)
            curve = [("line", g, np.exp(-g ** 2 / (2 * var)) / np.sqrt(2 * np.pi * var), C1, t("l_gauss"))]
        pl[1].show(t("p_end"), [("bars", edges, y, C3, t("l_walkers"))] + curve, "x", "")
        pl[2].show(t("p_kurt"), [("line", tt[1:], W.kurtosis_exact(tt[1:], p["d"], p["kind"]), C1, t("l_kesin")),
                                 ("dots", tt[1::max(1, len(tt) // 25)], w["kurt"][1::max(1, len(tt) // 25)], C4, t("l_walkers"),
                                  w["kurt_err"][1::max(1, len(tt) // 25)])], t("step_ax"), "⟨x⁴⟩/⟨x²⟩²", ylim=(1.0, 4.0), xlim=(0, 1.05 * tt[-1]))
        r = W.results(w)
        z = (r["D"][0] - D0) / r["D"][1] if r["D"][1] > 0 else 0.0
        lines = [t("i_note_walk"),
                 t("i_msd", n=p["n"], v=r["msd"][0], dv=r["msd"][1], x=float(W.msd_exact(p["n"], p["d"], p["kind"]))),
                 t("i_D", v=r["D"][0], dv=r["D"][1], x=D0, z=z),
                 t("i_kurt", v=r["kurt"][0], dv=r["kurt"][1], x=float(W.kurtosis_exact(p["n"], p["d"], p["kind"])))]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["step", "msd", "msd_err", "msd_exact", "kurtosis", "kurtosis_err", "kurtosis_exact"],
                     np.column_stack([tt, w["msd"], w["msd_err"], W.msd_exact(tt, p["d"], p["kind"]), w["kurt"], w["kurt_err"],
                                      np.nan_to_num(W.kurtosis_exact(tt, p["d"], p["kind"]), nan=0.0)]).tolist(),
                     f"Random walk, d = {p['d']}, {p['kind']} steps, {p['walkers']} walkers, {p['n']} steps, seed {p['seed']}")

    def s_return(self):
        t, pl, v, p = self.t, self.app.plots, self.app.view, self.par
        first, sample = self.res
        k = max(1, min(int(self.u * (len(sample["t"]) - 1)), len(sample["t"]) - 1))
        v.show_image(paths_image(sample["paths"], k, p["d"]))
        v.caption = [t("cap_return", d=p["d"], m=p["walkers"]), t("cap_step", k=int(sample["t"][k]), n=p["n"])]
        if self.at == "drawn":
            return
        self.at = "drawn"
        n, d = p["n"], p["d"]
        steps = np.arange(2, n + 1, 2)
        exact = {dd: W.returned_by(steps, dd) for dd in (1, 2, 3)}
        hit = np.sort(first[first > 0])
        mc = np.searchsorted(hit, steps, side="right") / len(first)
        sel = np.unique(np.round(np.geomspace(1, len(steps), 30)).astype(int) - 1)
        err = np.sqrt(np.maximum(mc[sel] * (1 - mc[sel]), 1.0 / len(first)) / len(first))
        pl[0].show(t("p_ret"), [("line", steps, exact[dd], col, t("l_dexact", d=dd)) for dd, col in ((1, C1), (2, C2), (3, C3))]
                   + [("dots", steps[sel], mc[sel], C4, t("l_walkers_d", d=d), err)], t("step_ax"), "F(n)", logx=True, ylim=(0, 1.02),
                   xlim=(1.5, n * 1.6))
        f = W.first_return(n // 2, d)[1:]
        # walkers in bins of the first-return step that widen geometrically, as the probability per (even) step of each bin,
        # so that steps nobody returned at do not drop out and lift the points above the exact curve
        counts = np.bincount(first[first > 0] // 2, minlength=n // 2 + 1)[1:]
        edges = np.unique(np.round(np.geomspace(1, n // 2 + 1, 26)).astype(int))
        cen, val, err = [], [], []
        for lo, hi in zip(edges[:-1], edges[1:]):
            width = hi - lo
            c = counts[lo - 1:hi - 1].sum()
            cen.append(2 * np.sqrt(lo * (hi - 1)) if hi - 1 > lo else 2.0 * lo)
            val.append(c / len(first) / width)
            err.append(np.sqrt(max(c, 1)) / len(first) / width)
        cen, val, err = np.array(cen), np.array(val), np.array(err)
        ok = val > 0
        pl[1].show(t("p_first"), [("line", steps, np.maximum(f, 1e-12), C1, t("l_kesin")),
                                  ("dots", cen[ok], val[ok], C4, t("l_walkers_bins"), err[ok])], t("step_ax"), t("p_first_y"), logx=True, logy=True,
                   xlim=(1.5, n * 1.6))
        big = np.unique(np.round(np.geomspace(2, 2e5, 200) / 2).astype(int) * 2)
        lim = [("line", big, W.returned_by(big, dd), col, t("l_dexact", d=dd)) for dd, col in ((2, C2), (3, C3))]
        pl[2].show(t("p_polya"), lim, t("step_ax"), "F(n)", logx=True, ylim=(0, 1.02), xlim=(1.5, 4e5))
        F, e = float(mc[-1]), float(np.sqrt(max(mc[-1] * (1 - mc[-1]), 1.0 / len(first)) / len(first)))
        x = float(exact[d][-1])
        lines = [t("i_note_return"), t("i_ret", n=n, v=F, dv=e, x=x, z=(F - x) / e if e > 0 else 0.0),
                 t("i_ret_limit", d=d, x=W.RETURN_LIMIT[d]), t("i_polya")]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["steps", "returned_walkers", "returned_exact_1d", "returned_exact_2d", "returned_exact_3d"],
                     np.column_stack([steps, mc, exact[1], exact[2], exact[3]]).tolist(),
                     f"Return to the origin, d = {d}, {p['walkers']} walkers, {n} steps, seed {p['seed']}")

    def s_diffusion(self):
        t, pl, v, p, s = self.t, self.app.plots, self.app.view, self.par, self.res
        nf = len(s["t"])
        k = min(int(self.u * (nf - 1)), nf - 1)
        top = float(np.max(s["u"])) or 1.0
        v.show_image(field_image(s["u"], k, top))
        v.caption = [t("cap_diff", b=t("b_" + p["bc"])) + ", " + t("s_" + p["start"]), t("cap_diff2", D=p["D"], L=p["length"]),
                     t("cap_time", t=float(s["t"][k]))]
        x = s["x"]
        ex_k = W.exact_profile(x, float(s["t"][k]), p["length"], p["D"], p["bc"], p["start"])
        pl[0].show(t("p_profile"), [("line", x, ex_k, C1, t("l_kesin")), ("line", x, s["u"][k], C4, t("l_cn"))]
                   + [("line", x, s["u"][0], C3, t("l_start")) for _j in (0,) if k > 0], "x", "u", xlim=(0, p["length"]), ylim=(0, 1.05 * top))
        if self.at == "drawn":
            return
        self.at = "drawn"
        errs = np.array([np.sqrt(s["h"] * np.sum((u - W.exact_profile(x, tt, p["length"], p["D"], p["bc"], p["start"])) ** 2))
                         for tt, u in zip(s["t"], s["u"])])
        pl[1].show(t("p_err"), [("line", s["t"][1:], np.maximum(errs[1:], 1e-16), C4, t("l_l2"))], t("time_ax"), t("p_err_y"), logy=True)
        em = W.exact_mass(s["t"], p["length"], p["D"], p["bc"], p["start"])
        pl[2].show(t("p_mass"), [("line", s["t"], em, C1, t("l_kesin")), ("dots", s["t"][::3], s["mass"][::3], C4, t("l_cn"))], t("time_ax"),
                   t("p_mass_y"), ylim=(0, 1.08 * max(float(em.max()), float(s["mass"].max()))))
        lines = [t("i_note_diff"), t("i_grid", h=s["h"], dt=s["dt"], r=p["D"] * s["dt"] / s["h"] ** 2),
                 t("i_err", e=float(errs[-1]), m=float(errs[1:].max()) if nf > 1 else 0.0),
                 t("i_mass", v=float(s["mass"][-1]), x=float(em[-1])), t("i_spread", s=float(np.sqrt(2 * p["D"] * p["tend"])))]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["x", "u_numeric_end", "u_exact_end"], np.column_stack([x, s["u"][-1], W.exact_profile(x, p["tend"], p["length"], p["D"], p["bc"], p["start"])]).tolist(),
                     f"Diffusion equation, {p['bc']} ends, {p['start']} start, D = {p['D']:g}, length {p['length']:g}, {p['points']} points, "
                     f"dt = {s['dt']:g}, t = {p['tend']:g} (Crank-Nicolson)")

    def table(self):
        return self.rows if self.ready and self.res is not None else None
