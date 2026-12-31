"""Statistical Physics and Thermodynamics Laboratory, quantum distributions tab: the Fermi–Dirac and Bose–Einstein integrals
and the ideal gases against independent calculations and known limits, the canonical sums of N bosons in a trap against a
direct count, Planck's law against its closed forms, research mode for the three experiments, the commands, and the window.

Independent checks used here: the Fermi–Dirac integrals by direct numerical integration without any substitution and by the
alternating series for η < 0; the Bose–Einstein integrals by summing the power series to many terms; (1 − 2^(1−s)) ζ(s) for
f_s(0); thermodynamic consistency (C = dE/dT, P V = (2/3) E) by finite differences; the canonical partition function of N
bosons in a trap from the product of the levels' generating functions (no recursion), with N₀ from the probability of each
ground-state occupation; Planck's law integrated over frequency as well as wavelength."""
import math
import os
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

import numpy as np  # noqa: E402
from scipy.integrate import quad  # noqa: E402
from scipy.special import gamma, zeta  # noqa: E402

from lab_common.decimals import shown  # noqa: E402
from stat_lab import qstat as Q  # noqa: E402
from stat_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{info}]"), flush=True)


# ---------------------------------------------------------------------------------------------- the integrals
def fd_direct(s, eta):
    """f_s(η) = (1/Γ(s+1)) ∫ x^s/(e^(x−η)+1) dx, the derivative form, which has no singular point at x = 0 for s > −1:
    integrating by parts gives the usual (1/Γ(s)) ∫ x^(s−1)/(e^(x−η)+1) dx used by the program."""
    f = lambda x: x ** s * math.exp(x - eta) / (math.exp(x - eta) + 1) ** 2 if x - eta < 700 else 0.0
    top = max(eta, 0) + 60
    kw = {"limit": 400, "epsabs": 0, "epsrel": 1e-12}
    v = quad(f, 0, max(eta, 0), **kw)[0] + quad(f, max(eta, 0), top, **kw)[0] if eta > 0 else quad(f, 0, top, **kw)[0]
    return v / gamma(s + 1)


worst = 0.0
for s in (0.5, 1.5, 2.5):
    for eta in (-20, -3, -0.5, 0.0, 0.7, 4, 25, 80):
        a, b = Q.fd_int(s, eta), fd_direct(s, eta)
        worst = max(worst, abs(a / b - 1))
check(f"Fermi–Dirac integrals f_1/2, f_3/2, f_5/2 for η from −20 to 80 against integration by parts (worst {worst:.1e})", worst < 1e-9, worst)
alt = [sum((-1) ** (k + 1) * math.exp(k * -2.0) / k ** s for k in range(1, 200)) for s in (0.5, 1.5, 2.5)]
check("Fermi–Dirac integrals at η = −2 against the alternating series", np.allclose([Q.fd_int(s, -2.0) for s in (0.5, 1.5, 2.5)], alt, rtol=1e-12, atol=0))
check("f_s(0) = (1 − 2^(1−s)) ζ(s) for s = 1/2, 3/2, 5/2",
      all(abs(Q.fd_int(s, 0.0) - (1 - 2 ** (1 - s)) * zeta(s)) < 1e-11 for s in (0.5, 1.5, 2.5)), [Q.fd_int(s, 0.0) for s in (0.5, 1.5, 2.5)])
big = Q.fd_int(1.5, 200.0)
somm = 200 ** 1.5 / gamma(2.5) * (1 + math.pi ** 2 / 6 * 1.5 * 0.5 / 200 ** 2)
check("f_3/2(200) against the Sommerfeld expansion to 1e−9", abs(big / somm - 1) < 1e-9, (big, somm))

def be_quad(s, eta):
    """g_s(η) = (1/Γ(s)) ∫ x^(s−1)/(e^(x−η) − 1) dx by direct integration in u = √x (no series)."""
    a = -eta
    return quad(lambda u: 2 * u ** (2 * s - 1) / math.expm1(u * u + a), 0, math.sqrt(a + 60), points=[math.sqrt(a)], limit=400,
                epsabs=0, epsrel=1e-13)[0] / gamma(s)


worst = 0.0
for s in (0.5, 1.5, 2.5, 2.0, 3.0, 4.0):
    for eta in (-1e-6, -0.01, -0.5, -1.5, -1.99, -2.01, -4.0, -15.0):
        worst = max(worst, abs(Q.be_int(s, eta) / be_quad(s, eta) - 1))
check(f"Bose–Einstein integrals g_s for half-integer and integer s, η from −1e−6 to −15, against direct integration (worst {worst:.1e})", worst < 1e-12, worst)
check("g_s(0) = ζ(s); g_1/2(0) is infinite", all(abs(Q.be_int(s, 0.0) - zeta(s)) < 1e-14 for s in (1.5, 2.5, 3.0)) and math.isinf(Q.be_int(0.5, 0.0)))
check("occupancies: Fermi–Dirac 1/2 at μ, Bose–Einstein 1/(e−1) at x = 1, Maxwell–Boltzmann e^(−x)",
      Q.occupancy(0.0, "fd") == 0.5 and abs(Q.occupancy(1.0, "be") - 1 / (math.e - 1)) < 1e-15 and Q.occupancy(2.0, "mb") == math.exp(-2.0))

# ---------------------------------------------------------------------------------------------- the gases
g = Q.gas("fd", 0.02)
check("Fermi gas at T = 0.02 T_F: μ against Sommerfeld to 1e−8", abs(g["mu"] - float(Q.sommerfeld_mu(0.02))) < 1e-8, (g["mu"], Q.sommerfeld_mu(0.02)))
ct = math.pi ** 2 / 2 * 0.02 * (1 - 3 * math.pi ** 2 / 10 * 0.02 ** 2)
check("Fermi gas at T = 0.02 T_F: C/Nk against (π²t/2)(1 − 3π²t²/10) to 1e−5", abs(g["c"] - ct) < 1e-5, (g["c"], ct))
g = Q.gas("fd", 0.005)
check("Fermi gas near T = 0: E/N → 3E_F/5 and P/n → 2E_F/5", abs(g["e"] - 0.6) < 1e-4 and abs(g["p"] * 0.005 - 0.4) < 1e-4, (g["e"], g["p"] * 0.005))
ok = True
for stat in Q.STATS:
    for t in (0.1, 0.4, 1.3, 4.0):
        q = Q.gas(stat, t)
        ok = ok and abs(q["p"] - 2 / 3 * q["ekt"]) < 1e-12
check("all gases: P V = (2/3) E (P/nkT = (2/3) E/NkT) at every temperature", ok)
ok, worst = True, 0.0
for stat, ts in (("fd", (0.05, 0.3, 1.0, 3.0)), ("be", (0.5, 0.9, 1.2, 2.0, 5.0)), ("mb", (0.3, 2.0))):
    for t in ts:
        h = 1e-5 * t
        num = (Q.gas(stat, t + h)["e"] - Q.gas(stat, t - h)["e"]) / (2 * h)
        worst = max(worst, abs(num - Q.gas(stat, t)["c"]))
check(f"all gases: C/Nk = d(E/N)/dT by finite differences (worst {worst:.1e})", worst < 1e-6, worst)
lo, hi = Q.gas("be", 1 - 1e-7), Q.gas("be", 1 + 1e-7)
check(f"Bose gas: C/Nk is continuous at T_c ({lo['c']:.6f}, {hi['c']:.6f}) and equals 15ζ(5/2)/(4ζ(3/2)) = 1.925671", abs(lo["c"] - hi["c"]) < 1e-4
      and abs(Q.C_TC - 15 * zeta(2.5) / (4 * zeta(1.5))) < 1e-5 and abs(hi["c"] - 1.925671) < 1e-4, (lo["c"], hi["c"]))
check("Bose gas: μ = 0 and N₀/N = 1 − t^(3/2) below T_c, μ < 0 and N₀ = 0 above", Q.gas("be", 0.5)["mu"] == 0 and abs(Q.gas("be", 0.5)["n0"] - (1 - 0.5 ** 1.5)) < 1e-15
      and Q.gas("be", 1.01)["mu"] < 0 and Q.gas("be", 1.01)["n0"] == 0)
check("hot gases come close to the classical one: at T = 20 T_F, C/Nk within 0.3 % of 3/2 and μ within 0.1 kT of Maxwell–Boltzmann",
      all(abs(Q.gas_tf(s, 20.0)["c"] / 1.5 - 1) < 3e-3 and abs(Q.gas_tf(s, 20.0)["eta"] - Q.gas("mb", 20.0)["eta"]) < 0.1 for s in ("fd", "be")))
tc = 4 * math.pi / (6 * math.pi ** 2 * zeta(1.5)) ** (2 / 3)
check(f"T_c/T_F of spinless bosons and fermions at one density = 4π/(6π²ζ(3/2))^(2/3) = {tc:.6f}", abs(Q.TC_OVER_TF - tc) < 1e-12)
q = Q.gas_tf("be", 0.3)
check("one density: the Bose gas at 0.3 T_F is the Bose gas at 0.3/0.4361 T_c, μ and E/N in units of kT_F",
      abs(q["n0"] - (1 - (0.3 / tc) ** 1.5)) < 1e-12 and abs(q["e"] - Q.gas("be", 0.3 / tc)["ekt"] * 0.3) < 1e-12)


# ---------------------------------------------------------------------------------------------- the trap
def trap_count(n, beta, levels=60):
    """Z_N and ⟨N₀⟩ of N bosons from the product of the generating functions Π_ε (1 − x e^(−βε))^(−g_ε), cut at x^N:
    Z_N is the coefficient of x^N; the probability of n₀ atoms in the ground level is that of x^(N−n₀) without the ground level."""
    rest = np.zeros(n + 1)
    rest[0] = 1.0
    for e in range(1, levels):
        gdeg = (e + 1) * (e + 2) // 2
        y = math.exp(-beta * e)
        # (1 − x y)^(−g) = Σ_k C(g+k−1, k) y^k x^k
        coef = np.array([math.comb(gdeg + k - 1, k) * y ** k for k in range(n + 1)])
        rest = np.convolve(rest, coef)[:n + 1]
    z = rest.sum()                                              # the ground level adds x^n₀ with weight 1 for every n₀
    n0 = sum(k * rest[n - k] for k in range(n + 1)) / z
    return z, n0


worst = 0.0
for n in (3, 7, 12):
    for t in (0.3, 0.8, 1.5):
        kt = t * Q.trap_tc(n)
        z, n0 = trap_count(n, 1 / kt, levels=int(40 * kt + 40))
        worst = max(worst, abs(Q.ln_z(n, 1 / kt)[n] - math.log(z)), abs(Q.trap_canonical(n, t)["n0"] - n0 / n))
check(f"trap, canonical: ln Z_N and N₀/N for N = 3, 7, 12 against the product of generating functions (worst {worst:.1e})", worst < 1e-9, worst)
c, gc = Q.trap_canonical(2000, 0.5), Q.trap_grand(2000, 0.5)
check(f"trap: canonical and grand canonical N₀/N agree away from T_c (N = 2000, T = 0.5: {c['n0']:.5f}, {gc['n0']:.5f})", abs(c["n0"] - gc["n0"]) < 2e-3)
n0s = [Q.trap_canonical(n, 0.5)["n0"] for n in (125, 1000, 8000)]
gaps = [1 - 0.5 ** 3 - v for v in n0s]
k = math.log(gaps[2] / gaps[0]) / math.log(64)
check(f"trap: 1 − t³ − N₀/N falls as N^k with k = {k:.3f} ≈ −1/3 (N = 125 to 8000)", abs(k + 1 / 3) < 0.03, gaps)
check("trap: the finite-N coefficient 3ζ(2)/(2ζ(3)^(2/3)) = 2.1825", abs(Q.TRAP_SHIFT - 3 * zeta(2) / (2 * zeta(3) ** (2 / 3))) < 1e-12 and abs(Q.TRAP_SHIFT - 2.1825) < 1e-4)
lim = Q.trap_limit_c(np.array([0.5, 1.0, 1.0 + 1e-6, 30.0]))
check("trap, limit: C/Nk = 12ζ(4)/ζ(3) t³ below T_c, drops by 9ζ(3)/ζ(2) at T_c and goes to 3 when hot",
      abs(lim[0] - 12 * zeta(4) / zeta(3) / 8) < 1e-12 and abs(lim[1] - lim[2] - 9 * zeta(3) / zeta(2)) < 1e-3 and abs(lim[3] - 3) < 1e-3, lim)
big = Q.trap_grand(20000, 1.3)["c"]
check(f"trap: the grand canonical C/Nk above T_c approaches the limit for large N (N = 20000, T = 1.3: {big:.4f} against {float(Q.trap_limit_c(1.3)):.4f})",
      abs(big - float(Q.trap_limit_c(1.3))) < 0.02)
hot = Q.trap_canonical(200, 3.0)["c"]
check(f"trap: hot atoms have C/Nk near the classical 3 ({hot:.3f} at 3 T_c)", abs(hot - 3) < 0.1, hot)

# ---------------------------------------------------------------------------------------------- the black body
T = 5772.0
m_nu = math.pi * quad(lambda nu: float(Q.planck_nu(nu, T)), 1e9, 2e16, limit=400, points=[Q.peak_nu(T)])[0]
check(f"black body: π∫B_ν dν = π∫B_λ dλ = σT⁴ (relative {m_nu / (Q.SIGMA * T ** 4) - 1:.1e}, {Q.exitance_numeric(T) / (Q.SIGMA * T ** 4) - 1:.1e})",
      abs(m_nu / (Q.SIGMA * T ** 4) - 1) < 1e-7 and abs(Q.exitance_numeric(T) / (Q.SIGMA * T ** 4) - 1) < 1e-9)
check("black body: σ = 2π⁵k⁴/(15h³c²) = 5.670374e−8 (CODATA)", abs(Q.SIGMA / 5.670374419e-8 - 1) < 1e-9, Q.SIGMA)
lam = np.linspace(0.9, 1.1, 20001) * Q.peak_lambda(T)
nu = np.linspace(0.9, 1.1, 20001) * Q.peak_nu(T)
check("black body: the λ and ν peaks (Lambert W) are the numerical maxima, b = 2.897772 mm·K, 58.789 GHz/K",
      abs(lam[np.argmax(Q.planck_lambda(lam, T))] / Q.peak_lambda(T) - 1) < 2e-5 and abs(nu[np.argmax(Q.planck_nu(nu, T))] / Q.peak_nu(T) - 1) < 2e-5
      and abs(Q.peak_lambda(1.0) - 2.897771955e-3) < 1e-11 and abs(Q.peak_nu(1.0) - 5.878925757e10) < 1e2)
check("black body: photon density 2ζ(3)/π² (kT/ħc)³ = 2.0287e7 m⁻³ at 1 K", abs(Q.photon_density(1.0) / 2.0287e7 - 1) < 1e-4, Q.photon_density(1.0))
r1500, r6500, r10000 = Q.colour(1500), Q.colour(6500), Q.colour(10000)
check("black body: colour red–orange at 1500 K, nearly white at 6500 K, bluish at 10 000 K",
      r1500[0] > r1500[1] > r1500[2] and min(r6500) > 225 and r10000[2] > r10000[0], (r1500, r6500, r10000))

# ---------------------------------------------------------------------------------------------- the pictures
from stat_lab.pages import qstat as P  # noqa: E402

img = P.body_image(3000.0)
check("picture: the black-body disc is drawn in the colour the program computes (3000 K)", img.getpixel((P.SIZE // 2, P.SIZE // 2)) == tuple(Q.colour(3000.0)),
      (img.getpixel((P.SIZE // 2, P.SIZE // 2)), Q.colour(3000.0)))
mb = np.asarray(P.levels_image("mb", 0.2, Q.gas("mb", 0.2)["mu"]))
fd = np.asarray(P.levels_image("fd", 0.2, Q.gas("fd", 0.2)["mu"]))
dark = lambda a: (a.sum(axis=2) < 150).sum()                    # the dark pixels of the ⟨n⟩ numbers written after a full row
check("picture: a level fuller than its row writes its ⟨n⟩ (Maxwell–Boltzmann at 0.2 T_F), a Fermi level never does",
      dark(mb) > 50 and dark(fd) == 0, (dark(mb), dark(fd)))

# ---------------------------------------------------------------------------------------------- the guided experiments
from stat_lab.guided import GUIDED  # noqa: E402

for gd in GUIDED:
    if gd.page == "qstat":
        bad = [(n, got, want) for n, got, want, tol in gd.check() if abs(got - want) > tol * abs(want)]
        check(f"guided {gd.key}: the numbers in its texts are the program's", not bad, bad)
        ans = gd.answers(gd.variant(np.random.default_rng(3)))
        check(f"guided {gd.key}: a variant has finite answers", ans and all(math.isfinite(v) for _l, v, _u in ans), ans)

# ---------------------------------------------------------------------------------------------- commands
for text, want in (("kuantum gazı fermi başlat", [("kind", "gas"), ("qs", "fd"), ("run", None)]), ("Bose-Einstein", [("qs", "be")]),
                   ("bose yoğuşması atom 1000", [("kind", "trap"), ("N", 1000)]), ("kara cisim kelvin 3000", [("kind", "blackbody"), ("TK", 3000.0)]),
                   ("trap atoms 200 start", [("kind", "trap"), ("N", 200), ("run", None)]), ("classical", [("qs", "mb")]),
                   ("black body", [("kind", "blackbody")])):
    check(f"command: {text!r}", parse(text) == want, parse(text))

# ---------------------------------------------------------------------------------------------- research mode
from lab_common import research as R  # noqa: E402
from stat_lab.studies import DEFAULT_FIELDS, STUDIES  # noqa: E402

st = STUDIES[("qstat", "gas")]
spec = R.complete({"lab": "stat", "page": "qstat", "experiment": "gas", "fields": {"qs": "fd"}, "sweep": {"field": "T", "start": 0.02, "stop": 0.3, "step": 0.02}}, st)
rows = R.combine(R.run(spec, st, dict(DEFAULT_FIELDS[("qstat", "gas")])), st)
lines, _c = st.analyse(spec, rows, "en")
a = float(lines[0].split("a = ")[1].split(",")[0])
check(f"research, Fermi gas: the low-T slope of C is π²/2 to 1e−3 ({a:.5f})", abs(a / (math.pi ** 2 / 2) - 1) < 1e-3, lines)
spec = R.complete({"lab": "stat", "page": "qstat", "experiment": "gas", "fields": {"qs": "be"}, "sweep": {"field": "T", "start": 0.1, "stop": 0.8, "step": 0.1}}, st)
check("research, Bose gas: T_c is added to the sweep as an extra point", abs(spec["sweep"]["extra"][0] - Q.TC_OVER_TF) < 1e-9, spec["sweep"])
rows = R.combine(R.run(spec, st, dict(DEFAULT_FIELDS[("qstat", "gas")])), st)
lines, _c = st.analyse(spec, rows, "en")
check("research, Bose gas: C is largest at T_c and continuous there", any("largest at T = 0.43607" in x for x in lines) and "1.92567 (from the integrals)" in lines[0], lines)
st = STUDIES[("qstat", "trap")]
spec = {"lab": "stat", "page": "qstat", "experiment": "trap", "sweep": {"field": "N", "values": [100, 400, 1600]}, "fields": {"T": "0.5"}}
rows = R.combine(R.run(spec, st, dict(DEFAULT_FIELDS[("qstat", "trap")])), st)
lines, charts = st.analyse(spec, rows, "en")
k = float(lines[0].split("k = ")[1].split(" ±")[0])
check(f"research, trap: the finite-N exponent {k:.3f} is near −1/3, with a chart", abs(k + 1 / 3) < 0.03 and charts and charts[0][0] == "analysis_finite_n.svg", lines)
st = STUDIES[("qstat", "blackbody")]
spec = {"lab": "stat", "page": "qstat", "experiment": "blackbody", "sweep": {"field": "TK", "start": 500, "stop": 5000, "step": 500}}
rows = R.combine(R.run(spec, st, dict(DEFAULT_FIELDS[("qstat", "blackbody")])), st)
lines, charts = st.analyse(spec, rows, "en")
k = float(lines[0].split("= ")[1].split(" ±")[0])
check(f"research, black body: the Stefan–Boltzmann exponent {k:.6f} = 4 and λT = b", abs(k - 4) < 1e-5 and "2.89777" in lines[2], lines)
m = R.methods(spec, st, "en", R.meta_for("Physics Campus", "1.1.0", "Statistical Physics Lab", "Quantum distributions", "Black body", st, spec, "en",
                                         DEFAULT_FIELDS[("qstat", "blackbody")]), len(rows), lines)
check("research, black body: the methods text names Planck and CODATA", "Planck" in m and "CODATA" in m)

# ---------------------------------------------------------------------------------------------- the window
try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP window ({exc})")

if window:
    from lab_common.settings import write_settings
    from stat_lab.gui import App
    from stat_lab.texts import T as TEXTS
    check("texts: every key of the laboratory has Turkish and English", all(isinstance(v, tuple) and len(v) == 2 and all(v) for v in TEXTS.values()))
    for mode, lang in (("light", "tr"), ("dark", "en")):
        write_settings(theme=mode, language=lang)
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        errors = []
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        app = App(root, "qstat")
        app.set_language(lang)
        root.geometry("1320x774+0+0")

        def pump(s=0.2):
            end = time.time() + s
            while time.time() < end:
                root.update()
                time.sleep(0.01)

        def settle(limit=90):
            t0 = time.time()
            while time.time() - t0 < limit and (app.worker is not None or not app.page.ready) and not app.failed and not errors:
                pump(0.05)
            pump(0.2)
        pump(0.5)
        pg = app.page
        check(f"{lang}: the quantum distributions tab opens", pg.key == "qstat")
        small = {"gas": {"qs": "be", "T": "0.3"}, "trap": {"N": "300", "T": "0.6"}, "blackbody": {"TK": "3000"}}
        for kind in pg.kinds:
            pg.set_kind(kind)
            pump(0.1)
            for k_, v in small[kind].items():
                pg.put(k_, v)
            check(f"{lang}/{kind}: no seed row (nothing random)", not app.seed_row.winfo_ismapped())
            app.start()
            settle()
            head, rows_, note = pg.table()
            check(f"{lang}/{kind}: runs, lists results and gives a table", pg.ready and app.failed is None and not errors and len(pg.info_lines) >= 4
                  and rows_ and len(rows_[0]) == len(head) and note, (app.failed, errors, pg.info_lines))
            check(f"{lang}/{kind}: says what is calculated and what is a picture", pg.info_lines[0].startswith(("Hesap:", "Calculation:"))
                  and ("Gösterim:" in pg.info_lines[0] or "Picture:" in pg.info_lines[0]), pg.info_lines[0])
            check(f"{lang}/{kind}: the picture and the three graphs are drawn", app.view.image is not None and all(p.spec for p in app.plots))
            unnamed = [i for i, pl_ in enumerate(app.plots) for s_ in (pl_.spec["series"] if pl_.spec else []) if s_[0] in ("line", "dots") and not s_[4]]
            check(f"{lang}/{kind}: every line and set of points in a graph has a name in its legend", not unnamed, unnamed)
            check(f"{lang}/{kind}: the picture's caption is in short lines", app.view.caption and max(len(c_) for c_ in app.view.caption) <= 28, app.view.caption)
            for q in (0.0, 0.5, 0.999):
                pg.seek(q)
            check(f"{lang}/{kind}: the slider moves through the run without an error", not errors and app.failed is None, errors)
        pg.set_kind("trap")
        pg.put("N", "500")
        pg.put("T", "0.6")
        app.start()
        settle()
        gfine = pg.res[2]
        check(f"{lang}: the grand canonical curve of the trap is fine below T_c, where C peaks (steps of 0.01 from 0.7 to 1.08)",
              np.all(np.diff(gfine[(gfine >= 0.7) & (gfine <= 1.08)]) <= 0.0101) and np.sum((gfine >= 0.7) & (gfine <= 1.08)) >= 39, gfine)
        pg.set_kind("gas")
        pg.put("qs", "fd")
        pg.put("T", "0.02")
        app.start()
        settle()
        line = next(x for x in pg.info_lines if "Sommerfeld" in x)
        check(f"{lang}: the Fermi gas at 0.02 T_F lists the Sommerfeld values", shown("0.99967", lang) in line, line)
        app.command("tuzak atom 2000 başlat" if lang == "tr" else "trap atoms 2000 start")
        pump(0.1)
        check(f"{lang}: a command chooses the trap, sets N and starts it", pg.kind == "trap" and pg.get("N") == "2000" and app.worker is not None, (pg.kind, pg.get("N")))
        app.stop()
        pump(0.5)
        check(f"{lang}: Stop ends the run at once", (app.worker is None or not app.worker.is_alive()) and not errors and app.failed is None)
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
