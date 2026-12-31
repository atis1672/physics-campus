"""Tab 1: lattice vibrations. The monatomic and the diatomic chain (dispersion from the dynamical matrix against the closed
formulas, density of states, heat capacity against Debye's model) and the normal modes of a finite chain with fixed ends."""
from __future__ import annotations

import math

import numpy as np

from lab_common.kinds import KindPage
from lab_common.page import C1, C2, C3, C4
from solid_lab import phonon as P

W, H = 640, 300
BG, INK, SPRING = (14, 17, 26), (205, 210, 220), (110, 118, 138)
ATOM1, ATOM2 = (96, 165, 250), (251, 146, 60)


def chain_image(u, colours, fixed=False, label=""):
    """Atoms on a line, each moved along the line by u (in units of the spacing, already scaled), springs between them."""
    from PIL import Image

    from lab_common.decimals import pen
    from lab_common.scene import _font
    img = Image.new("RGB", (W, H), BG)
    d = pen(img)
    n = len(u)
    left, right = 40, W - 40
    step = (right - left) / (n + 1 if fixed else n)
    x0 = left + (step if fixed else step / 2)
    xs = [x0 + i * step + u[i] * step for i in range(n)]
    y = H / 2
    pts = ([left] if fixed else []) + xs + ([right] if fixed else [])
    for xa, xb in zip(pts, pts[1:]):
        turns = 6
        zz = [(xa + (xb - xa) * j / (2 * turns), y + (8 if j % 2 else -8) * (0 < j < 2 * turns)) for j in range(2 * turns + 1)]
        d.line(zz, fill=SPRING, width=2)
    if fixed:
        for xw in (left, right):
            d.rectangle((xw - 6, y - 40, xw, y + 40) if xw == left else (xw, y - 40, xw + 6, y + 40), fill=SPRING)
    r = max(4, min(16, step * 0.3))
    for x, col in zip(xs, colours):
        d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    if label:
        d.text((W / 2, H - 24), label, fill=INK, font=_font(15), anchor="mm")
    return img


class PhononPage(KindPage):
    key, kinds, seconds, repeats = "phonon", ("mono", "diatomic", "finite"), 6.0, True

    def form(self, kind):
        if kind == "mono":
            self.pair("p_pair_km", ("K", 10.0), ("M", 40.0))
            self.field("a", "p_a", 0.5)
            self.field("kf", "p_kf", 0.3)
        elif kind == "diatomic":
            self.pair("p_pair_mm", ("M", 22.99), ("M2", 35.45))
            self.pair("p_pair_ka", ("K", 15.0), ("a", 0.564))
            self.field("kf", "p_kf", 0.3)
            self.field("branch", "p_branch", "acoustic", {"acoustic": self.t("p_acoustic"), "optical": self.t("p_optical")})
        else:
            self.pair("p_pair_km", ("K", 10.0), ("M", 40.0))
            self.pair("p_pair_nj", ("n", 24), ("j", 3))

    def uses_seed(self) -> bool:
        return False

    def compute(self):
        v = self.app.view
        v.clear()
        v.faces, v.frames, v.legend = [], [], []
        self.ready, self.res, self.at = False, None, -1
        K, M = self.num("K", "p_K", 0.01, 1e4), self.num("M", "p_M", 0.5, 1000)
        if self.kind == "finite":
            n = int(self.num("n", "p_n", 2, 400, True))
            j = int(self.num("j", "p_j", 1, n, True))
            w, vec = P.finite_modes(n, K, M)
            self.par = dict(K=K, M=M, n=n, j=j)
            self.res = {"w": w, "vec": vec, "exact": P.finite_exact(n, K, M)}
        else:
            a = self.num("a", "p_a", 0.05, 10)
            kf = self.num("kf", "p_kf", 0.0, 1.0)
            masses = [M] if self.kind == "mono" else [M, self.num("M2", "p_M2", 0.5, 1000)]
            ks = np.linspace(-math.pi / a, math.pi / a, 241)
            disp = P.dispersion(ks, a, K, masses)
            exact = (P.mono_exact(ks, a, K, M)[:, None] if self.kind == "mono" else np.column_stack(P.diatomic_exact(ks, a, K, *masses)))
            nu, g = P.dos(a, K, masses, bins=160, nk=8000)
            wmax = float(disp.max())
            theta = P.HBAR * wmax * 1e12 / P.KB                       # ħω_max/k_B
            temps = np.geomspace(theta / 200, theta * 3, 40)
            branch = self.get("branch") if self.kind == "diatomic" else "acoustic"
            self.par = dict(K=K, M=M, a=a, kf=kf, masses=masses, branch=branch)
            self.res = {"ks": ks, "disp": disp, "exact": exact, "nu": nu, "g": g, "theta": theta, "T": temps,
                        "C": P.heat_capacity(temps, a, K, masses, nk=2000) / len(masses)}
        self.ready = True
        self.show()

    # ------------------------------------------------------------------------------------------------ picture
    def picture(self):
        p, r = self.par, self.res
        if self.kind == "finite":
            n, j = p["n"], p["j"]
            phase = math.cos(2 * math.pi * self.u * 2)
            u = 0.35 * r["vec"][j - 1] / max(np.abs(r["vec"][j - 1]).max(), 1e-30) * phase
            return chain_image(u, [ATOM1] * n, fixed=True)
        a, kf = p["a"], p["kf"]
        k = kf * math.pi / a
        masses = p["masses"]
        D = P.dynamical(k, a, p["K"], masses)
        w2, vec = np.linalg.eigh(D)
        bi = 0 if (len(masses) == 1 or p["branch"] == "acoustic") else 1
        e = vec[:, bi] / np.sqrt(np.asarray(masses, float))          # displacements from the eigenvector of the mass-weighted matrix
        e = e / max(np.abs(e).max(), 1e-30)
        cells = 24 // len(masses)
        t = self.u * 2 * 2 * math.pi
        u, cols = [], []
        for nn in range(cells):
            for s in range(len(masses)):
                u.append(0.3 * float(np.real(e[s] * np.exp(1j * (k * a * nn - t)))))
                cols.append(ATOM1 if s == 0 else ATOM2)
        return chain_image(u, cols)

    def show(self):
        if not self.ready or self.res is None:
            return
        t, v, p = self.t, self.app.view, self.par
        v.show_image(self.picture())
        if self.kind == "finite":
            v.caption = [t("cap_finite", n=p["n"], j=p["j"]), t("cap_nu", f=float(self.res["w"][p["j"] - 1]) / (2 * math.pi))]
        else:
            v.caption = [t("cap_" + self.kind), t("cap_k", k=p["kf"])]
        if self.at == "drawn":
            return
        self.at = "drawn"
        getattr(self, "s_" + ("finite" if self.kind == "finite" else "chain"))()

    def s_chain(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        ks, disp, ex = r["ks"], r["disp"], r["exact"]
        x = ks * p["a"] / math.pi
        series = []
        for b in range(ex.shape[1]):
            series.append(("line", x, ex[:, b] / (2 * math.pi), C3, t("l_exact") if b == 0 else ""))
        series.append(("points", np.tile(x[::8], ex.shape[1]), disp[::8].T.ravel() / (2 * math.pi), C1, t("l_dynmat")))
        pl[0].show(t("p_disp"), series, "k (π/a)", "ν (THz)", marks=[(p["kf"], C2, "k")])
        gs = [("line", r["nu"], r["g"], C1, t("l_hist"))]
        if self.kind == "mono":
            gs.append(("line", r["nu"], P.mono_dos_exact(r["nu"], p["K"], p["M"]), C4, t("l_exact")))
        pl[1].show(t("p_dos"), gs, "ν (THz)", "g (1/THz)", ylim=(0, float(np.nanpercentile(r["g"], 97)) * 1.6))
        th_d = r["theta"] * math.pi / 2 if self.kind == "mono" else None
        cs = [("line", r["T"], r["C"], C1, t("l_chain")), ("line", r["T"], np.ones_like(r["T"]), "#888888", t("l_classical"))]
        if th_d:
            cs.append(("line", r["T"], P.debye_1d(r["T"], th_d), C4, t("l_debye")))
        pl[2].show(t("p_cv"), cs, "T (K)", "C/Nk_B", logx=True, ylim=(0, 1.1))
        err = float(np.max(np.abs(disp - ex)) / np.max(ex))
        k = p["kf"] * math.pi / p["a"]
        if self.kind == "mono":
            vg = P.sound_speed(p["a"], p["K"], p["M"]) * abs(math.cos(k * p["a"] / 2))    # dω/dk of the closed formula
            lines = [t("i_note_mono"), t("i_disp", e=err, w=float(ex.max()) / (2 * math.pi)),
                     t("i_sound", v=P.sound_speed(p["a"], p["K"], p["M"]), g=vg),
                     t("i_debye1d", t=th_d, c=float(r["C"][0]), d=float(P.debye_1d(r["T"][:1], th_d)[0]))]
        else:
            m1, m2 = p["masses"]
            lo_top = math.sqrt(2 * p["K"] / (max(m1, m2) * P.U)) * 1e-12 / (2 * math.pi)
            hi_bot = math.sqrt(2 * p["K"] / (min(m1, m2) * P.U)) * 1e-12 / (2 * math.pi)
            lines = [t("i_note_diatomic"), t("i_disp", e=err, w=float(ex.max()) / (2 * math.pi)), t("i_gap", a=lo_top, o=hi_bot, d=hi_bot - lo_top),
                     t("i_optic0", f=math.sqrt(2 * p["K"] * (1 / (m1 * P.U) + 1 / (m2 * P.U))) * 1e-12 / (2 * math.pi))]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["k_over_pi_a"] + [f"nu_branch{b}_THz" for b in range(disp.shape[1])],
                     [[float(xx)] + [float(q) / (2 * math.pi) for q in row] for xx, row in zip(x, disp)],
                     f"Chain, K = {p['K']} N/m, masses {p['masses']} u, a = {p['a']} nm: dispersion from the dynamical matrix")

    def s_finite(self):
        t, pl, p, r = self.t, self.app.plots, self.par, self.res
        n, j = p["n"], p["j"]
        idx = np.arange(1, n + 1)
        pl[0].show(t("p_modes"), [("line", idx, r["exact"] / (2 * math.pi), C3, t("l_exact")), ("points", idx, r["w"] / (2 * math.pi), C1, t("l_eig"))],
                   "j", "ν (THz)", marks=[(j, C2, "j")])
        shape = r["vec"][j - 1]
        ex = np.sin(j * math.pi * idx / (n + 1))
        ex = ex / np.linalg.norm(ex) * np.sign(shape @ ex if shape @ ex != 0 else 1)
        pl[1].show(t("p_shape"), [("line", idx, ex, C3, "sin(jπl/(n+1))"), ("points", idx, shape, C1, t("l_eig"))], "l", "u_l")
        kk = np.linspace(0, 1, 200)
        pl[2].show(t("p_fill"), [("line", kk, 2 * P.omega_scale(p["K"], p["M"]) * np.sin(kk * math.pi / 2) / (2 * math.pi), C3, t("l_infinite")),
                                 ("points", idx / (n + 1), r["w"] / (2 * math.pi), C1, t("l_eig"))], "k (π/a)", "ν (THz)")
        err = float(np.max(np.abs(r["w"] - r["exact"])) / np.max(r["exact"]))
        lines = [t("i_note_finite"), t("i_modes", e=err, n=n, l=float(r["w"][0]) / (2 * math.pi), h=float(r["w"][-1]) / (2 * math.pi)),
                 t("i_mode_j", j=j, f=float(r["w"][j - 1]) / (2 * math.pi), k=j / (n + 1)), t("i_shape", d=float(np.max(np.abs(shape - ex))))]
        self.lines_ = lines
        self.info(lines)
        self.rows = (["j", "nu_eigen_THz", "nu_exact_THz"], [[int(q), float(a) / (2 * math.pi), float(b) / (2 * math.pi)] for q, a, b in zip(idx, r["w"], r["exact"])],
                     f"{n} masses of {p['M']} u between fixed walls, springs K = {p['K']} N/m: normal modes")

    def table(self):
        return self.rows if self.ready and self.res is not None else None
