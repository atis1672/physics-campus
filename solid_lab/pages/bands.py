"""Tab 2: electron bands. The Kronig–Penney chain (plane-wave expansion against the exact condition), graphene by tight binding
(the Dirac cone, the Fermi velocity, the density of states near zero) and the chain with two alternating hoppings (edge states
of an open chain)."""
from __future__ import annotations

import math

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from lab_common.scene import Scene, _font
from solid_lab import bands as B

COLS = [(96, 165, 250), (251, 191, 36), (74, 222, 128), (248, 113, 113)]
BG, INK, LINE = (14, 17, 26), (205, 210, 220), (110, 118, 138)


def bloch(k, a, b, v0, m, ng, band, xs):
    """|ψ_k(x)|² of one band from the eigenvector of the plane-wave matrix, normalised to 1 per cell."""
    c = B.C0 / m
    g = 2 * math.pi / a * np.arange(-ng, ng + 1)
    dg = g[:, None] - g[None, :]
    h = v0 * b / a * np.sinc(dg * b / 2 / math.pi) + np.diag(c * (k + g) ** 2)
    w, vec = np.linalg.eigh(h)
    cg = vec[:, band]
    psi = np.exp(1j * np.outer(xs, k + g)) @ cg
    d = np.abs(psi) ** 2
    return d / (d.mean() * a), w[band]


def graphene_image(t, a_cc):
    """The hexagonal Brillouin zone in the colour of the upper band E₊(k), with the path Γ–M–K–Γ."""
    from PIL import Image, ImageDraw
    S = 480
    kmax = 4 * math.pi / (3 * math.sqrt(3) * a_cc) * 1.25
    lin = np.linspace(-kmax, kmax, S)
    KX, KY = np.meshgrid(lin, -lin)
    e = B.graphene_exact(np.column_stack([KX.ravel(), KY.ravel()]), t, a_cc)[:, 1].reshape(S, S) / (3 * t)
    r = (np.clip(e, 0, 1) ** 0.7)
    rgb = np.stack([20 + 200 * r, 30 + 120 * r ** 1.5, 60 + 190 * (1 - r) * r * 2], axis=-1).clip(0, 255).astype(np.uint8)
    img = Image.fromarray(rgb)
    d = ImageDraw.Draw(img)

    def P(kx, ky):
        return ((kx + kmax) / (2 * kmax) * S, (kmax - ky) / (2 * kmax) * S)
    kk = 4 * math.pi / (3 * math.sqrt(3) * a_cc)                # distance Γ–K
    corners = [P(2 * math.pi / (3 * a_cc), 2 * math.pi / (3 * math.sqrt(3) * a_cc))]
    ang0 = math.atan2(2 * math.pi / (3 * math.sqrt(3) * a_cc), 2 * math.pi / (3 * a_cc))
    corners = [P(kk * math.cos(ang0 + q * math.pi / 3), kk * math.sin(ang0 + q * math.pi / 3)) for q in range(6)]
    d.line(corners + [corners[0]], fill=(235, 238, 246), width=2)
    G, M, K = P(0, 0), P(2 * math.pi / (3 * a_cc), 0), corners[0]
    d.line([G, M, K, G], fill=(253, 224, 71), width=3)
    f = _font(18)
    for pt, s in ((G, "Γ"), (M, "M"), (K, "K")):
        d.ellipse((pt[0] - 5, pt[1] - 5, pt[0] + 5, pt[1] + 5), fill=(253, 224, 71))
        d.text((pt[0] + 8, pt[1] - 8), s, fill=(255, 255, 255), font=f, anchor="lb")
    return img


def ssh_image(t1, t2, amp):
    """The open chain: bonds as thick as their hopping, each site in the shade of its weight in the state nearest E = 0."""
    from PIL import Image, ImageDraw
    W_, H_ = 640, 300
    img = Image.new("RGB", (W_, H_), BG)
    d = ImageDraw.Draw(img)
    n = len(amp)
    step = (W_ - 60) / (n - 1)
    y = H_ / 2
    xs = [30 + i * step for i in range(n)]
    tmax = max(t1, t2)
    for i in range(n - 1):
        tt = t1 if i % 2 == 0 else t2
        d.line((xs[i], y, xs[i + 1], y), fill=LINE, width=max(1, int(8 * tt / tmax)))
    top = max(float(amp.max()), 1e-30)
    for x, a_ in zip(xs, amp):
        f = (a_ / top) ** 0.5
        col = tuple(int(40 + (c - 40) * f) for c in (253, 224, 71))
        r = 4 + 8 * f
        d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline=(150, 160, 182))
    return img


class BandsPage(KindPage):
    key, kinds, seconds, repeats = "bands", ("kp", "graphene", "ssh"), 6.0, True

    def form(self, kind):
        if kind == "kp":
            self.pair("e_pair_ab", ("a", 1.0), ("b", 0.2))
            self.pair("e_pair_vm", ("V0", 2.0), ("m", 1.0))
            self.field("kf", "p_kf", 0.5)
        elif kind == "graphene":
            self.pair("e_pair_t", ("t", 2.8), ("acc", 0.142))
        else:
            self.pair("e_pair_ssh", ("t1", 0.5), ("t2", 1.0))
            self.field("cells", "e_cells", 20)

    def uses_seed(self) -> bool:
        return False

    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend = [], [], []
        self.ready, self.res, self.at = False, None, -1
        getattr(self, "c_" + self.kind)()
        self.ready = True
        self.show()

    def c_kp(self):
        a, b = self.num("a", "e_a", 0.05, 50), self.num("b", "e_b", 0.0, 50)
        v0, m = self.num("V0", "e_V0", 0.0, 100), self.num("m", "b_m", 1e-3, 100)
        kf = self.num("kf", "p_kf", 0.0, 1.0)
        if b >= a:
            raise ValueError(self.t("e_b_lt_a"))
        ks = np.linspace(-math.pi / a, math.pi / a, 81)
        pw = B.kp_plane_waves(ks, a, b, v0, m, ng=80, nb=4)
        ex = B.kp_exact_bands(ks, a, b, v0, m, nb=4)
        edges = B.kp_edges(a, b, v0, m)
        top = edges[min(4, len(edges)) - 1][1] * 1.08
        es = np.linspace(top / 2000, top, 2000)
        self.par = dict(a=a, b=b, V0=v0, m=m, kf=kf)
        self.res = {"ks": ks, "pw": pw, "ex": ex, "edges": edges, "es": es, "f": B.kp_rhs(es, a, b, v0, m)}

    def c_graphene(self):
        t, acc = self.num("t", "e_t", 0.01, 20), self.num("acc", "e_acc", 0.05, 1.0)
        k, d, ticks, Kp = B.graphene_path(acc, 120)
        num = B.graphene_bands(k, t, acc)
        ex = B.graphene_exact(k, t, acc)
        # density of states from a fine grid over the reciprocal cell (the parallelogram of b1, b2)
        nk = 600
        b1 = 2 * math.pi / (3 * acc) * np.array([1, math.sqrt(3)])
        b2 = 2 * math.pi / (3 * acc) * np.array([1, -math.sqrt(3)])
        f = (np.arange(nk) + 0.5) / nk
        F1, F2 = np.meshgrid(f, f)
        kk = F1.ravel()[:, None] * b1 + F2.ravel()[:, None] * b2
        e = B.graphene_exact(kk, t, acc).ravel()
        hist, edges = np.histogram(e, bins=240, range=(-3 * t, 3 * t))
        width = edges[1] - edges[0]
        g = hist / (nk * nk * width)                                # states per eV per cell (2 bands, no spin)
        cell = 1.5 * math.sqrt(3) * acc ** 2
        vf = B.fermi_velocity(t, acc)
        hv = B.K.hbar * vf / B.K.e * 1e9                           # ħv_F in eV·nm
        self.par = dict(t=t, acc=acc)
        self.res = {"d": d, "ticks": ticks, "num": num, "ex": ex, "Kp": Kp, "E": 0.5 * (edges[1:] + edges[:-1]), "g": g,
                    "g_lin": cell * np.abs(0.5 * (edges[1:] + edges[:-1])) / (math.pi * hv ** 2), "vf": vf, "hv": hv}

    def c_ssh(self):
        t1, t2 = self.num("t1", "e_t1", 0.0, 10), self.num("t2", "e_t2", 0.0, 10)
        n = int(self.num("cells", "e_cells", 2, 200, True))
        ks = np.linspace(-math.pi, math.pi, 121)
        w, vec = B.ssh_finite(n, t1, t2)
        i0 = int(np.argmin(np.abs(w)))
        self.par = dict(t1=t1, t2=t2, n=n)
        self.res = {"ks": ks, "num": B.ssh_bands(ks, t1, t2), "ex": B.ssh_exact(ks, t1, t2), "w": w, "vec": vec, "i0": i0}

    # ------------------------------------------------------------------------------------------------ pictures
    def show(self):
        if not self.ready or self.res is None:
            return
        t, v, p, r = self.t, self.app.view, self.par, self.res
        if self.kind == "kp":
            k = p["kf"] * math.pi / p["a"]
            xs = np.linspace(-1.5 * p["a"], 2.5 * p["a"], 800)
            top = r["edges"][min(2, len(r["edges"])) - 1][1] * 1.4
            sc = Scene((xs[0], xs[-1]), (-0.06 * max(top, p["V0"]), max(top, p["V0"] * 1.15)))
            vv = np.where(np.abs(((xs + p["a"] / 2) % p["a"]) - p["a"] / 2) <= p["b"] / 2, p["V0"], 0.0)
            sc.potential(xs, vv)
            phase = 2 * math.pi * self.u
            for band in range(2):
                d, e = bloch(k, p["a"], p["b"], p["V0"], p["m"], 40, band, xs)
                gap = (r["edges"][1][0] - r["edges"][0][1]) if len(r["edges"]) > 1 else e
                sc.level(e, xs[0], xs[-1], COLS[band], f"n={band + 1}")
                scale = 0.35 * max(gap, 0.2 * e) / max(float(d.max()), 1e-30)
                sc.curve(xs, e + scale * d * (0.85 + 0.15 * math.cos(phase)), COLS[band], width=2, base=e, alpha=0.3)
            v.show_image(sc.img)
            v.caption = [t("cap_kp"), t("cap_k", k=p["kf"])]
        elif self.kind == "graphene":
            v.show_image(graphene_image(p["t"], p["acc"]))
            v.caption = [t("cap_graphene"), t("cap_vf", v=r["vf"] / 1e6)]
        else:
            amp = r["vec"][r["i0"]] ** 2
            v.show_image(ssh_image(p["t1"], p["t2"], amp))
            v.caption = [t("cap_ssh"), t("cap_e0", e=float(r["w"][r["i0"]]))]
        if self.at == "drawn":
            return
        self.at = "drawn"
        getattr(self, "s_" + self.kind)()

    def s_kp(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        x = r["ks"] * p["a"] / math.pi
        series = []
        for bnd in range(r["ex"].shape[1]):
            series.append(("line", x, r["ex"][:, bnd], C3, t("l_exact") if bnd == 0 else ""))
        nb = r["pw"].shape[1]
        series.append(("points", np.tile(x[::4], nb), r["pw"][::4].T.ravel(), C1, t("l_pw")))
        pl[0].show(t("p_bands"), series, "k (π/a)", "E (eV)", marks=[(p["kf"], C2, "k")])
        pl[1].show(t("p_kpf"), [("line", r["es"], r["f"], C1, "f(E)"), ("line", [0, r["es"][-1]], [1, 1], "#888888", "±1"),
                                ("line", [0, r["es"][-1]], [-1, -1], "#888888", "")], "E (eV)", "cos(ka)", ylim=(-3, 3))
        gaps = [(r["edges"][i + 1][0] - r["edges"][i][1]) for i in range(min(4, len(r["edges"]) - 1))]
        nn = np.arange(1, len(gaps) + 1)
        pl[2].show(t("p_gaps"), [("points", nn, gaps, C1, t("l_exact")), ("points", nn, [B.nfe_gap(q, p["a"], p["b"], p["V0"]) for q in nn], C4, t("l_nfe"))],
                   "n", "E_g (eV)", xlim=(0.5, len(gaps) + 0.5))
        ok = np.isfinite(r["ex"])
        err = float(np.max(np.abs(r["pw"][ok] - r["ex"][ok])))
        lines = [t("i_note_kp"), t("i_kp_err", e=err, n=161),
                 t("i_kp_edges", v=", ".join(f"{lo:.4g}–{hi:.4g}" for lo, hi in r["edges"][:3])),
                 t("i_kp_gaps", v=", ".join(f"{g:.4g}" for g in gaps[:3]), w=", ".join(f"{B.nfe_gap(q, p['a'], p['b'], p['V0']):.4g}" for q in nn[:3])),
                 t("i_kp_free", e=B.C0 / p["m"] * (math.pi / p["a"]) ** 2)]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["k_over_pi_a"] + [f"E_band{b + 1}_eV" for b in range(r["ex"].shape[1])],
                     [[float(xx)] + [float(q) for q in row] for xx, row in zip(x, r["ex"])],
                     f"Kronig–Penney, a = {p['a']} nm, barriers b = {p['b']} nm, V0 = {p['V0']} eV, m = {p['m']} m_e: exact bands")

    def s_graphene(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        d = r["d"]
        series = [("line", d, r["ex"][:, 0], C3, t("l_exact")), ("line", d, r["ex"][:, 1], C3, ""),
                  ("points", np.tile(d[::10], 2), r["num"][::10].T.ravel(), C1, t("l_hmat"))]
        pl[0].show(t("p_gbands"), series, "Γ – M – K – Γ", "E (eV)", marks=[(q, "#888888", s) for q, s in zip(r["ticks"], ("Γ", "M", "K", "Γ"))])
        q = np.linspace(-0.6, 0.6, 121)
        kp = r["Kp"][None, :] + np.column_stack([q, np.zeros_like(q)])
        pl[1].show(t("p_cone"), [("line", q, B.graphene_exact(kp, p["t"], p["acc"])[:, 1], C1, t("l_tb")), ("line", q, r["hv"] * np.abs(q), C4, "ħv_F|q|")],
                   "q (1/nm)", "E (eV)")
        pl[2].show(t("p_gdos"), [("line", r["E"], r["g"], C1, t("l_hist")), ("line", r["E"], np.where(np.abs(r["E"]) < p["t"], r["g_lin"], np.nan), C4, t("l_linear"))],
                   "E (eV)", "g (1/eV)", ylim=(0, float(np.max(r["g"][np.isfinite(r["g"])])) * 0.6))
        err = float(np.max(np.abs(r["num"] - r["ex"])))
        lo = np.abs(r["E"]) < 0.15 * p["t"]
        ratio = float(np.sum(r["g"][lo]) / np.sum(r["g_lin"][lo]))
        lines = [t("i_note_graphene"), t("i_g_err", e=err), t("i_g_points", g=3 * p["t"], m=p["t"]), t("i_vf", v=r["vf"], h=r["hv"]),
                 t("i_gdos", r=ratio)]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["path_1_per_nm", "E_minus_eV", "E_plus_eV"], np.column_stack([d, r["ex"]]).tolist(),
                     f"Graphene, nearest-neighbour tight binding, t = {p['t']} eV, a_cc = {p['acc']} nm, along Γ–M–K–Γ")

    def s_ssh(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        x = r["ks"] / math.pi
        series = [("line", x, r["ex"][:, 0], C3, t("l_exact")), ("line", x, r["ex"][:, 1], C3, ""),
                  ("points", np.tile(x[::6], 2), r["num"][::6].T.ravel(), C1, t("l_hmat"))]
        pl[0].show(t("p_ssh"), series, "k (π/a)", "E")
        idx = np.arange(len(r["w"]))
        pl[1].show(t("p_open"), [("points", idx, r["w"], C1, t("l_open"))], t("l_index"), "E")
        amp = r["vec"][r["i0"]] ** 2
        pl[2].show(t("p_edge"), [("line", np.arange(len(amp)), np.maximum(amp, 1e-16), C4, "|ψ|²")], t("l_site"), "|ψ|²", logy=True)
        gap = 2 * abs(p["t1"] - p["t2"])
        lines = [t("i_note_ssh"), t("i_ssh_err", e=float(np.max(np.abs(r["num"] - r["ex"]))), g=gap),
                 t("i_ssh_zero", e=float(abs(r["w"][r["i0"]])), r=(p["t1"] / p["t2"]) ** p["n"] if p["t2"] > 0 else float("nan"))]
        lines.append(t("i_ssh_topo" if p["t1"] < p["t2"] else "i_ssh_trivial"))
        self.lines_ = lines
        self.info(lines)
        self.rows = (["index", "E"], [[int(i), float(e)] for i, e in zip(idx, r["w"])],
                     f"Open chain of {p['n']} cells with hoppings t1 = {p['t1']}, t2 = {p['t2']}: spectrum")

    def table(self):
        return self.rows if self.ready and self.res is not None else None
