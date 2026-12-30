"""Tab 1: the Ising model. A lattice at one temperature (Monte Carlo), a temperature scan, the 4×4 lattice with every state
counted next to Monte Carlo, and the 1D chain from its transfer matrix."""
from __future__ import annotations

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from stat_lab import ising as I

UP, DOWN = (240, 196, 120), (38, 52, 84)            # colours of +1 and −1 spins
MAX_WORK = 1.2e8                                    # L² × sweeps × temperatures: about a minute of Metropolis on a laptop
SNAPS = 60                                          # pictures kept of one run


def spins_image(s, px: int = 480):
    """A PIL picture of a lattice of ±1, each spin a square (nearest neighbour, so that it stays sharp)."""
    from PIL import Image
    s = np.asarray(s)
    rgb = np.where(s[..., None] > 0, np.array(UP, np.uint8), np.array(DOWN, np.uint8)).astype(np.uint8)
    k = max(1, px // max(s.shape))
    return Image.fromarray(np.kron(rgb, np.ones((k, k, 1), np.uint8)) if k > 1 else rgb)


def chain_sample(t, h, n=200, rows=24, seed=1):
    """Rows of an infinite 1D Ising chain drawn exactly: the first spin from the stationary probability, the next ones from
    the transfer matrix (a Markov chain)."""
    rng = np.random.default_rng(seed)
    k, x = 1.0 / t, h / t
    tm = np.array([[np.exp(k + x), np.exp(-k)], [np.exp(-k), np.exp(k - x)]])     # states +1, −1
    w, v = np.linalg.eigh(tm)
    lam, vec = w[-1], np.abs(v[:, -1])
    p0 = vec ** 2 / (vec ** 2).sum()
    trans = tm * vec[None, :] / (lam * vec[:, None])                             # P(next | now)
    out = np.empty((rows, n), np.int8)
    for r in range(rows):
        st = 0 if rng.random() < p0[0] else 1
        u = rng.random(n)
        for i in range(n):
            out[r, i] = 1 - 2 * st
            st = 0 if u[i] < trans[st, 0] else 1
    return out


def peaked(x, y, col, label, top):
    """A curve that goes off the top of the graph at T_c, as two lines, so that the graph does not join them across the gap."""
    y = np.where(y > top, np.nan, y)
    return [("line", x[x < I.TC], y[x < I.TC], col, label), ("line", x[x > I.TC], y[x > I.TC], col, "")]


class IsingPage(KindPage):
    key, kinds, seconds, repeats = "ising", ("lattice", "scan", "exact", "chain"), 8.0, False
    advanced = ("steps", "algo")

    def form(self, kind):
        if kind == "lattice":
            self.field("L", "size_L", 48)
            self.field("T", "temp", 2.0)
            self.field("H", "field_h", 0)
            self.field("algo", "algo", "metropolis", {"metropolis": self.t("a_metropolis"), "wolff": self.t("a_wolff"), "sw": self.t("a_sw")})
            self.field("sweeps", "sweeps", 1000)
        elif kind == "scan":
            self.field("L", "size_L", 16)
            self.pair("t_from", ("t_lo", 1.5), ("t_hi", 3.5))
            self.field("steps", "t_steps", 17)
            self.field("algo", "algo", "metropolis", {"metropolis": self.t("a_metropolis"), "wolff": self.t("a_wolff"), "sw": self.t("a_sw")})
            self.field("sweeps", "sweeps", 1500)
        elif kind == "exact":
            self.field("T", "temp", 2.27)
            self.field("sweeps", "sweeps", 20000)
        else:
            self.field("T", "temp", 1.0)
            self.field("H", "field_h", 0)

    def uses_seed(self) -> bool:
        return self.kind != "chain"

    # --------------------------------------------------------------------------------------------------- start
    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend = [], [], []
        self.ready, self.snaps, self.rows, self.at = False, [], None, -1
        getattr(self, "c_" + self.kind)()

    def done_(self):
        self.ready = True
        if not self.playing:
            self.u = 1.0
        self.show()
        self.app.view.draw()

    def start(self):
        self.playing = True
        try:
            super().start()
        except ValueError:
            self.playing = self.running = False
            raise
        if self.kind == "chain":                          # a calculation without a run: nothing to play
            self.playing = self.running = False
            self.app.say(self.t("done"))

    def _algo(self):
        a = self.get("algo")
        return a if a in ("metropolis", "wolff", "sw") else "metropolis"

    def c_lattice(self):
        t = self.t
        L = int(self.num("L", "size_L", 4, 256, True))
        T = self.num("T", "temp", 0.05, 50)
        h = self.num("H", "field_h", -10, 10)
        sweeps = int(self.num("sweeps", "sweeps", 20, 200000, True))
        algo = self._algo()
        if algo in ("wolff", "sw") and h != 0:
            raise ValueError(t("i_wolff_field"))
        if algo == "wolff" and L > 96:
            raise ValueError(t("i_wolff_big"))
        if L * L * sweeps * 1.2 > MAX_WORK:
            raise ValueError(t("i_long", n=MAX_WORK))
        seed = self.app.take_seed()
        self.par = dict(L=L, T=T, h=h, sweeps=sweeps, algo=algo, seed=seed)
        every_k = max(1, sweeps // SNAPS)

        def run(put, stopped):
            def every(s, k, e, m):
                if k % every_k == 0 or k == sweeps - 1:
                    put("snap", (k + 1, s.copy(), e.copy(), m.copy()))
            series, s = I.run(L, T, sweeps, h=h, algorithm=algo, seed=seed, every=every, stopped=stopped)
            put("series", (series, s.copy()))
        self.app.work(self, run)
        self.app.say(t("computing"))

    def c_scan(self):
        t = self.t
        L = int(self.num("L", "size_L", 4, 128, True))
        lo, hi = self.num("t_lo", "t_from", 0.05, 50), self.num("t_hi", "t_from", 0.05, 50)
        n = int(self.num("steps", "t_steps", 2, 81, True))
        sweeps = int(self.num("sweeps", "sweeps", 20, 200000, True))
        algo = self._algo()
        if hi <= lo:
            raise ValueError(t("i_order"))
        if algo == "wolff" and L > 96:
            raise ValueError(t("i_wolff_big"))
        if L * L * sweeps * 1.2 * n > MAX_WORK:
            raise ValueError(t("i_long", n=MAX_WORK))
        seed = self.app.take_seed()
        temps = np.linspace(lo, hi, n)
        self.par = dict(L=L, temps=temps, sweeps=sweeps, algo=algo, seed=seed)
        self.points = []

        def run(put, stopped):
            s = None
            for i, T in enumerate(temps[::-1]):                    # from hot to cold, each run starting from the last lattice
                series, s = I.run(L, float(T), sweeps, algorithm=algo, seed=seed + i, s=s, stopped=stopped)
                if stopped():
                    return
                put("point", (float(T), series.results(), s.copy()))
        self.app.work(self, run)
        self.app.say(t("computing"))

    def c_exact(self):
        T = self.num("T", "temp", 0.1, 50)
        sweeps = int(self.num("sweeps", "sweeps", 100, 400000, True))
        seed = self.app.take_seed()
        self.par = dict(T=T, sweeps=sweeps, seed=seed)
        self.grid = np.linspace(0.5, 5.0, 181)
        self.exact = I.enumerate_lattice(4, self.grid)
        self.here = I.enumerate_lattice(4, [T])[0]

        def run(put, stopped):
            series, s = I.run(4, T, sweeps, seed=seed, stopped=stopped)
            put("series", (series, s.copy()))
        self.app.work(self, run)
        self.app.say(self.t("computing"))

    def c_chain(self):
        T = self.num("T", "temp", 0.05, 50)
        h = self.num("H", "field_h", -10, 10)
        self.par = dict(T=T, h=h)
        self.done_()

    # --------------------------------------------------------------------------------------------------- results
    def message(self, kind, data):
        if kind == "snap":
            self.snaps.append(data)
            k, s, _e, _m = data
            v = self.app.view
            v.show_image(spins_image(s))
            v.caption = [self.t("cap_lattice", L=self.par["L"], t=self.par["T"], h=self.par["h"]), self.t("i_running", k=k, n=self.par["sweeps"])]
            v.draw()
        elif kind == "series":
            self.series, self.last = data
            self.done_()
        elif kind == "point":
            self.points.append(data)
            if len(self.points) == len(self.par["temps"]):
                self.points.sort(key=lambda q: q[0])
                self.done_()
            else:
                self.plot_scan()
                v = self.app.view
                v.show_image(spins_image(data[2]))
                v.caption = [self.t("cap_lattice", L=self.par["L"], t=data[0], h=0),
                             self.t("i_point", t=data[0], k=len(self.points), n=len(self.par["temps"]))]
                v.draw()

    def show(self):
        if not self.ready:
            return
        getattr(self, "s_" + self.kind)()

    def s_lattice(self):
        t, pl, v, p = self.t, self.app.plots, self.app.view, self.par
        k = min(int(self.u * len(self.snaps)), len(self.snaps) - 1) if self.snaps else -1
        if k >= 0:
            sweep, s, _e, _m = self.snaps[k]
            v.show_image(spins_image(s))
            v.caption = [t("cap_lattice", L=p["L"], t=p["T"], h=p["h"]), t("cap_sweep", k=sweep)]
        if self.at == "drawn":
            return
        self.at = "drawn"
        ser = self.series
        x = np.arange(1, len(ser.e) + 1)
        pl[0].show(t("p_series"), [("line", x, ser.e, C1, t("l_e")), ("line", x, np.abs(ser.m), C2, t("l_m"))], t("sweep_ax"), "",
                   xlim=(0, 1.08 * len(x)))
        hist, edges = np.histogram(ser.m, bins=41, range=(-1.0, 1.0))
        pl[1].show(t("p_hist"), [("bars", edges, hist / max(hist.sum(), 1), C3, "")], "m", "")
        r = ser.results()
        grid = np.linspace(0.5, 4.5, 241)
        mark = [("dots", [p["T"]], [r["m"][0]], C4, t("l_mc"), [r["m"][1]])]
        curves = [("line", grid, I.yang_magnetisation(grid), C1, t("l_yang"))] if p["h"] == 0 else []
        pl[2].show(t("p_mt"), curves + mark, "T", "⟨|m|⟩", ylim=(0, 1.05), marks=[(I.TC, C2, "T_c")])
        lines = [t("i_note_mc", a=t("a_" + p["algo"]))] + [t("i_warn_" + w) for w in r["warn"]] + [t("i_tc", tc=I.TC, r=p["T"] / I.TC)]
        if p["h"] == 0:
            lines += [t("i_e", v=r["e"][0], d=r["e"][1], x=float(I.onsager_energy(p["T"]))),
                      t("i_m", v=r["m"][0], d=r["m"][1], x=float(I.yang_magnetisation(p["T"]))),
                      t("i_c", v=r["c"][0], d=r["c"][1], x=float(I.onsager_heat(p["T"])))]
        else:
            lines += [t("i_e_h", v=r["e"][0], d=r["e"][1]), t("i_m_h", v=r["m"][0], d=r["m"][1]), t("i_c_h", v=r["c"][0], d=r["c"][1])]
        lines += [t("i_chi", v=r["chi"][0], d=r["chi"][1], u=r["u4"][0], du=r["u4"][1]), t("i_tau", a=r["tau"][0], b=r["tau"][1], k=r["block"])]
        if abs(p["T"] / I.TC - 1) < 0.15:
            lines.append(t("i_finite", L=p["L"]))
        self.lines_ = lines
        self.info(lines)
        self.rows = (["sweep", "energy_per_spin", "magnetisation_per_spin"], np.column_stack([x, ser.e, ser.m]).tolist(),
                     f"Ising 2D, L = {p['L']}, T = {p['T']:g}, H = {p['h']:g}, {p['algo']}, seed {p['seed']}")

    def plot_scan(self):
        t, pl = self.t, self.app.plots
        pts = sorted(self.points, key=lambda q: q[0])
        if not pts:
            return
        T = np.array([q[0] for q in pts])
        val = {k: (np.array([q[1][k][0] for q in pts]), np.array([q[1][k][1] for q in pts])) for k in ("e", "m", "c", "chi")}
        lo, hi = self.par["temps"][0], self.par["temps"][-1]
        grid = np.linspace(lo, hi, 301)
        pl[0].show(t("p_mt"), [("line", grid, I.yang_magnetisation(grid), C1, t("l_yang")), ("dots", T, val["m"][0], C4, t("l_mc"), val["m"][1])],
                   "T", "⟨|m|⟩", ylim=(0, 1.05), marks=[(I.TC, C2, "T_c")] if lo < I.TC < hi else ())
        pl[1].show(t("p_et"), [("line", grid, I.onsager_energy(grid), C1, t("l_onsager")), ("dots", T, val["e"][0], C4, t("l_mc"), val["e"][1])],
                   "T", "⟨e⟩", marks=[(I.TC, C2, "T_c")] if lo < I.TC < hi else ())
        cg = I.onsager_heat(grid)
        top = max(float(np.nanmax(val["c"][0] + val["c"][1])) * 1.15, 1.0)
        pl[2].show(t("p_ct"), peaked(grid, cg, C1, t("l_onsager"), top) + [("dots", T, val["c"][0], C4, t("l_mc"), val["c"][1])],
                   "T", "c", ylim=(0, top), marks=[(I.TC, C2, "T_c")] if lo < I.TC < hi else ())
        return T, val

    def s_scan(self):
        t, v, p = self.t, self.app.view, self.par
        k = min(int(self.u * len(self.points)), len(self.points) - 1)
        T0, _r, s = self.points[k]
        v.show_image(spins_image(s))
        v.caption = [t("cap_lattice", L=p["L"], t=T0, h=0)]
        if self.at == "drawn":
            return
        self.at = "drawn"
        T, val = self.plot_scan()
        lines = [t("i_note_mc", a=t("a_" + p["algo"])), t("i_scan_n", n=len(T), L=p["L"], s=p["sweeps"], a=t("a_" + p["algo"])),
                 t("i_scan_peak", t=float(T[np.nanargmax(val["c"][0])]), u=float(T[np.nanargmax(val["chi"][0])]), tc=I.TC)]
        short = [(max(q[1]["tau"]), q[0]) for q in self.points if q[1]["warn"]]
        if short:
            tau, at = max(short)
            lines.insert(1, t("i_warn_scan", n=len(short), t=tau, T=at))
        self.lines_ = lines
        self.info(lines)
        self.rows = (["T", "e", "e_err", "abs_m", "abs_m_err", "c", "c_err", "chi", "chi_err", "e_onsager", "m_yang", "c_onsager"],
                     np.column_stack([T, val["e"][0], val["e"][1], val["m"][0], val["m"][1], val["c"][0], val["c"][1], val["chi"][0], val["chi"][1],
                                      I.onsager_energy(T), I.yang_magnetisation(T), I.onsager_heat(T)]).tolist(),
                     f"Ising 2D scan, L = {p['L']}, {p['sweeps']} sweeps per temperature, {p['algo']}, seed {p['seed']}")

    def s_exact(self):
        t, pl, v, p = self.t, self.app.plots, self.app.view, self.par
        v.show_image(spins_image(self.last))
        v.caption = [t("cap_lattice", L=4, t=p["T"], h=0)]
        if self.at == "drawn":
            return
        self.at = "drawn"
        r, g, ex = self.series.results(), self.grid, self.exact
        for i, (key, title, ylab) in enumerate((("e", "p_et", "⟨e⟩"), ("m", "p_mt", "⟨|m|⟩"), ("c", "p_ct", "c"))):
            col = {"e": 0, "m": 1, "c": 2}[key]
            lab = t("l_onsager") if key != "m" else t("l_yang")
            inf = (peaked(g, I.onsager_heat(g), C3, lab, 2.6) if key == "c" else
                   [("line", g, I.onsager_energy(g) if key == "e" else I.yang_magnetisation(g), C3, lab)])
            pl[i].show(t(title), [("line", g, ex[:, col], C1, t("l_exact"))] + inf + [("dots", [p["T"]], [r[key][0]], C4, t("l_mc"), [r[key][1]])], "T", ylab,
                       ylim=(0, 1.05) if key == "m" else (0, 2.6) if key == "c" else None)
        lines = [t("i_note_exact")] + [t("i_warn_" + w) for w in r["warn"]] + [t("i_tc", tc=I.TC, r=p["T"] / I.TC)]
        for key, col in (("e", 0), ("m", 1), ("c", 2)):
            x, (val, d) = float(self.here[col]), r[key]
            lines.append(t("i_exact_row", q=t("q_" + key), x=x, v=val, d=d, z=(val - x) / d if d > 0 else 0.0))
        lines += [t("i_tau", a=r["tau"][0], b=r["tau"][1], k=r["block"])]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["T", "e_exact_4x4", "abs_m_exact_4x4", "c_exact_4x4", "chi_exact_4x4"], np.column_stack([g, ex]).tolist(),
                     f"Ising 2D, 4x4 periodic lattice, every state counted; Monte Carlo at T = {p['T']:g}: e = {r['e'][0]:.6f} +- {r['e'][1]:.6f}")

    def s_chain(self):
        t, pl, v, p = self.t, self.app.plots, self.app.view, self.par
        T, h = p["T"], p["h"]
        v.show_image(spins_image(chain_sample(T, h), px=600).resize((600, 24 * 8), 0))
        v.caption = [t("cap_chain", t=T, h=h)]
        if self.at == "drawn":
            return
        self.at = "drawn"
        hs = np.linspace(-2, 2, 401)
        pl[0].show(t("p_mh"), [("line", hs, I.chain(T, hs)["m"], C1, t("l_this")), ("line", hs, I.chain(T / 2, hs)["m"], C2, t("l_half")),
                               ("line", hs, I.chain(2 * T, hs)["m"], C3, t("l_double"))], "H", "m", ylim=(-1.05, 1.05), marks=[(h, C4, "")])
        ts = np.linspace(0.1, 5, 300)
        pl[1].show(t("p_cchain"), [("line", ts, I.chain(ts, h)["c"], C1, "")], "T", "c", marks=[(T, C4, "")])
        tc = np.linspace(0.3, 5, 300)
        pl[2].show(t("p_chichain"), [("line", tc, np.exp(2 / tc) / tc, C1, "")], "T", "χ", logy=True, marks=[(T, C4, "")])
        r = I.chain(T, h)
        lines = [t("i_note_chain"), t("i_chain", t=T, h=h, m=float(r["m"]), u=float(r["u"]), c=float(r["c"]), x=float(r["chi"])),
                 t("i_xi", x=float(-1 / np.log(np.tanh(1 / T))))]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["H", "m"], np.column_stack([hs, I.chain(T, hs)["m"]]).tolist(), f"Ising 1D chain, T = {T:g} (transfer matrix, exact)")

    def table(self):
        return self.rows if self.ready else None
