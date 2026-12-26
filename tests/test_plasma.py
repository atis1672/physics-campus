"""Plasma Physics Laboratory: orbits and collective effects against independent calculations, research mode, the guided
experiments, the catalogue, the commands and the window.

Independent checks used here: SciPy's solve_ivp (DOP853) on the relativistic Lorentz force for the helix, the E×B trochoid, the
grad-B drift and the magnetic bottle (a different integrator from the Boris push); the closed forms (helix, trochoid, E/B, the
first-order grad-B drift, the guiding-centre bounce, the loss cone); Gouy–Chapman and Grahame for the shielded plate, and the
second-order convergence of the finite differences; Appleton–Hartree and the Booker quadratic for the cold plasma, and the
special cases R, L (θ = 0), P and RL/S (θ = 90°); the closed growth rate of the two-stream instability against NumPy's roots of
the quartic, and against the PIC code."""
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
from scipy import constants as K  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402

from plasma_lab import orbits as O  # noqa: E402
from plasma_lab import pic as PIC  # noqa: E402
from plasma_lab import waves as WV  # noqa: E402
from plasma_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


def lorentz(q, m, field3):
    """Right-hand side of the relativistic equations for (x, u = γv) for solve_ivp; field3(x) gives E and B as arrays."""
    c2 = K.c ** 2

    def f(t, y):
        x, u = y[:3], y[3:]
        g = math.sqrt(1 + u @ u / c2)
        E, B = field3(x)
        v = u / g
        return np.concatenate([v, q / m * (E + np.cross(v, B))])
    return f


def ivp(q, m, field3, x0, v0, t_end, ts):
    g = 1 / math.sqrt(1 - np.dot(v0, v0) / K.c ** 2)
    sol = solve_ivp(lorentz(q, m, field3), (0, t_end), np.concatenate([x0, g * np.asarray(v0)]), method="DOP853", rtol=1e-11, atol=1e-14, t_eval=ts)
    return sol.y[:3].T


# ---------------------------------------------------------------- species and constants
check("constants from SciPy's CODATA table: e, mₑ, m_p, m_α", O.SPECIES["electron"] == (-K.e, K.m_e) and O.SPECIES["proton"] == (K.e, K.m_p)
      and O.SPECIES["alpha"][1] == K.physical_constants["alpha particle mass"][0])
g = O.gyro(*O.SPECIES["electron"], 1000, 0.01)
check(f"1 keV electron in 0.01 T: f_c = eB/(2πγmₑ) ({g['omega'] / 2 / math.pi:.6g} Hz)", abs(g["omega"] - K.e * 0.01 / (g["gamma"] * K.m_e)) < 1e-6 * g["omega"]
      and abs(g["gamma"] - (1 + 1000 * K.e / (K.m_e * K.c ** 2))) < 1e-15)

# ---------------------------------------------------------------- gyration
r = O.run_gyro("electron", 1000, 0.01, 30, periods=3.0, steps_per=128)
check("gyration: Boris against the exact helix to 2e-3 v/ω_c (128 steps per turn)", np.max(np.linalg.norm(r["x"] - r["exact"], axis=1)) / r["rl"] < 2e-3)
q, m = O.SPECIES["electron"]
v_start = r["speed"] * np.array([math.sin(math.radians(30)), 0.0, math.cos(math.radians(30))])
iv = ivp(q, m, lambda x: (np.zeros(3), np.array([0, 0, 0.01])), np.zeros(3), v_start, r["t"][-1], r["t"])
check("gyration: solve_ivp (DOP853) gives the exact helix to 1e-7 v/ω_c", np.max(np.linalg.norm(iv - r["exact"], axis=1)) / r["rl"] < 1e-7)
errs = []
for n in (32, 64, 128, 256):
    c = O.run_gyro("electron", 1000, 0.01, 30, periods=3.0, steps_per=n)
    errs.append(float(np.max(np.linalg.norm(c["x"] - c["exact"], axis=1)) / c["rl"]))
sl = np.polyfit(np.log([32, 64, 128, 256]), np.log(errs), 1)[0]
check(f"gyration: the Boris error falls as N⁻² (slope {sl:.3f})", abs(sl + 2) < 0.05, errs)
check("gyration: the speed is kept (|v| from the averaged half steps within (ωΔt)²/8)", np.max(np.abs(np.linalg.norm(r["v"], axis=1) / r["speed"] - 1)) < (2 * math.pi / 128) ** 2 / 8 * 1.01)
rp = O.run_gyro("proton", 5e5, 2.0, 70, periods=2.0, steps_per=128)
check("gyration: a 500 keV proton in 2 T, Boris against the exact helix (γ = 1.0005)", np.max(np.linalg.norm(rp["x"] - rp["exact"], axis=1)) / rp["rl"] < 3e-3 and rp["gamma"] > 1.0005)
rr = O.run_gyro("electron", 2e6, 1.0, 45, periods=2.0, steps_per=256)
check(f"gyration: a 2 MeV electron (γ = {rr['gamma']:.3f}) still follows the relativistic helix", np.max(np.linalg.norm(rr["x"] - rr["exact"], axis=1)) / rr["rl"] < 1e-3)

# ---------------------------------------------------------------- E×B
re_ = O.run_exb("proton", 100, 0.1, 1e4, periods=6.0, steps_per=256)
qp, mp = O.SPECIES["proton"]
vd = O.mean_drift(re_["t"], re_["x"], re_["period"])[0]
check(f"E×B: the guiding centre drifts at E/B ({vd:.6g} m/s)", abs(vd / 1e5 - 1) < 1e-4)
tro = O.exb_exact(re_["t"], qp, mp, re_["speed"], 0.1, 1e4)
check("E×B: Boris against the exact trochoid to 2e-3 r_L (non-relativistic, γ − 1 = 1e-7)", np.max(np.linalg.norm(re_["x"] - tro, axis=1)) / re_["rl"] < 2e-3)
iv = ivp(qp, mp, lambda x: (np.array([0, 1e4, 0]), np.array([0, 0, 0.1])), np.zeros(3), np.array([re_["speed"], 0, 0]), re_["t"][-1], re_["t"])
check("E×B: solve_ivp against the trochoid (relativistic correction only)", np.max(np.linalg.norm(iv - tro, axis=1)) / re_["rl"] < 1e-5)
ee = O.run_exb("electron", 100, 0.1, 1e4, periods=6.0)
check("E×B: an electron drifts the same way at the same speed (independent of charge)", abs(O.mean_drift(ee["t"], ee["x"], ee["period"])[0] / 1e5 - 1) < 1e-3)
fast = O.run_exb("proton", 100, 0.01, 1.5e6, periods=60.0, steps_per=128)
vfast = np.polyfit(fast["t"], fast["x"][:, 0], 1)[0]
check(f"E×B: a relativistic drift E/B = c/2 is kept on average over 60 turns ({vfast / 1.5e8:.5f})", abs(vfast / 1.5e8 - 1) < 1e-3)
try:
    O.run_exb("proton", 100, 0.01, 4e6)
    check("E×B: E ≥ cB is refused", False)
except ValueError:
    check("E×B: E ≥ cB is refused", True)

# ---------------------------------------------------------------- grad-B
ratios = []
for L in (0.3, 1.0, 3.0, 10.0):
    rg = O.run_gradb("proton", 1000, 0.1, L, periods=12.0, steps_per=128)
    ratios.append((rg["rl"] / L, O.mean_drift(rg["t"], rg["x"], rg["period"])[0] / rg["drift"]))
check(f"grad-B: the drift tends to the first-order theory as r_L/L → 0 ({ratios[-1][1]:.5f} at r_L/L = {ratios[-1][0]:.4f})",
      abs(ratios[-1][1] - 1) < 1e-3 and abs(ratios[0][1] - 1) > abs(ratios[-1][1] - 1), ratios)
rg = O.run_gradb("proton", 1000, 0.1, 1.0, periods=6.0, steps_per=128)
iv = ivp(qp, mp, lambda x: (np.zeros(3), np.array([0, 0, 0.1 * (1 + x[1] / 1.0)])), rg["x"][0], np.array([rg["speed"], 0, 0]), rg["t"][-1], rg["t"])
vb, vi = O.mean_drift(rg["t"], rg["x"], rg["period"])[0], O.mean_drift(rg["t"], iv, rg["period"])[0]
check(f"grad-B: Boris and solve_ivp give the same drift ({vb:.6g} and {vi:.6g} m/s)", abs(vb / vi - 1) < 1e-3)
re2 = O.run_gradb("electron", 1000, 0.01, 0.5, periods=12.0)
check("grad-B: electrons drift the other way", np.sign(O.mean_drift(re2["t"], re2["x"], re2["period"])[0]) == -np.sign(vb) and re2["drift"] * rg["drift"] < 0)

# ---------------------------------------------------------------- magnetic mirror
for B in (1.0, 3.0):
    rm = O.run_mirror("proton", 1000, B, 0.5, 4.0, 60.0, bounces=3.0)
    tb, zt = O.bounce(rm["t"], rm["x"][:, 2])
    check(f"mirror at B₀ = {B} T (r_L/L = {rm['rl'] / 0.5:.4f}): bounce period 2πL/v⊥₀ and turning point L cot α to 1e-3",
          abs(tb / rm["tb"] - 1) < 1e-3 and abs(zt / rm["zturn"] - 1) < 1e-3, (tb / rm["tb"], zt / rm["zturn"]))
    check(f"mirror at B₀ = {B} T: μ = γmv⊥²/2B kept to 1 %", np.max(np.abs(rm["mu"] / rm["mu"][0] - 1)) < 0.01 and not rm["escaped"])
cone = math.degrees(math.asin(math.sqrt(1 / 4)))
inside = O.run_mirror("proton", 1000, 3.0, 0.5, 4.0, cone - 2, bounces=2.0)
outside = O.run_mirror("proton", 1000, 3.0, 0.5, 4.0, cone + 2, bounces=2.0)
check("mirror: 2° inside the loss cone escapes, 2° outside stays", inside["escaped"] and not outside["escaped"] and not inside["trapped_exact"] and outside["trapped_exact"])
rm = O.run_mirror("proton", 1000, 3.0, 0.5, 4.0, 50.0, bounces=1.0)
f3 = O.bottle(3.0, 0.5)
iv = ivp(qp, mp, lambda x: (np.zeros(3), np.array(f3(*x)[3:])), rm["x"][0], rm["speed"] * np.array([math.sin(math.radians(50)), 0, math.cos(math.radians(50))]),
         rm["t"][-1], rm["t"])
check("mirror: solve_ivp follows the same bounce (z to 1e-3 of L)", np.max(np.abs(iv[:, 2] - rm["x"][:, 2])) < 1e-3 * 0.5)
pts = np.array([[0.01, -0.02, 0.3], [0.03, 0.01, -0.2]])
h = 1e-6
div = []
for p0 in pts:
    d = 0.0
    for i in range(3):
        e = np.zeros(3)
        e[i] = h
        d += (f3(*(p0 + e))[3 + i] - f3(*(p0 - e))[3 + i]) / (2 * h)
    div.append(d)
check("mirror: the bottle's field has no divergence", max(abs(x) for x in div) < 1e-6)

# ---------------------------------------------------------------- Debye shielding
for p0 in (0.01, 1.0, 5.0, 10.0, -5.0):
    x, psi, it = WV.solve_pb(p0)
    check(f"Debye ψ₀ = {p0}: finite differences against Gouy–Chapman to 1e-6 ψ₀, shielding charge against Grahame to 1e-4",
          np.max(np.abs(psi - WV.gouy_chapman(x, p0))) < 1e-6 * max(1, abs(p0)) and abs(WV.shielding_charge(x, psi) / WV.grahame(p0) - 1) < 1e-4,
          (np.max(np.abs(psi - WV.gouy_chapman(x, p0))), WV.shielding_charge(x, psi) / WV.grahame(p0)))
e_n = [float(np.max(np.abs(WV.solve_pb(5.0, n=n)[1] - WV.gouy_chapman(WV.solve_pb(5.0, n=n)[0], 5.0)))) for n in (500, 1000, 2000)]
check(f"Debye: second-order convergence ({e_n[0] / e_n[1]:.2f}, {e_n[1] / e_n[2]:.2f}; 4 expected)", all(3.6 < a / b < 4.4 for a, b in zip(e_n, e_n[1:])), e_n)
x, psi, _ = WV.solve_pb(1e-3)
check("Debye: a small potential follows the linear law ψ₀e^(−x/λ_D)", np.max(np.abs(psi - 1e-3 * np.exp(-x))) < 1e-8)
lam = WV.debye_length(1e16, 2.0)
check(f"Debye: λ_D = √(ε₀kT/(2n₀e²)) = {lam * 1e6:.4f} μm, λ_De = √2 λ_D", abs(lam - math.sqrt(K.epsilon_0 * 2.0 * K.e / (2 * 1e16 * K.e ** 2))) < 1e-15
      and abs(WV.debye_length(1e16, 2.0, 1) / lam - math.sqrt(2)) < 1e-12)
check("Debye: ω_p = √(n e²/ε₀mₑ), f_p = 8.98 GHz at 10¹⁸ m⁻³", abs(WV.plasma_frequency(1e18) / (2 * math.pi) / 8.9787e9 - 1) < 1e-4)

# ---------------------------------------------------------------- cold plasma
wp = WV.plasma_frequency(1e18)
wc = K.e * 0.2 / K.m_e
worst = 0.0
for th in (0.0, 15.0, 45.0, 60.0, 89.0, 90.0):
    for w in np.linspace(0.05, 3.0, 157) * wp:
        e = [v for v, _v in WV.n2_eigen(w, wp, wc, th)]
        a = sorted(float(v) for v in WV.appleton_hartree(w, wp, wc, th))
        b = WV.booker(w, wp, wc, th)
        if len(e) == 2 and all(math.isfinite(v) for v in a) and len(b) == 2:
            worst = max(worst, max(abs(p - q_) for p, q_ in zip(e, a)) / max(1, *map(abs, a)), max(abs(p - q_) for p, q_ in zip(e, b)) / max(1, *map(abs, b)))
check(f"cold plasma: eigenvalues of the dielectric tensor, Appleton–Hartree and Booker agree at 6 angles × 157 frequencies ({worst:.1e})", worst < 1e-9)
w = 1.7 * wp
S, D, P, R, L = WV.stix(w, wp, wc)
e0 = sorted(v for v, _v in WV.n2_eigen(w, wp, wc, 0.0))
e90 = sorted(v for v, _v in WV.n2_eigen(w, wp, wc, 90.0))
check("cold plasma θ = 0: n² = R and L (circular waves)", np.allclose(e0, sorted([R, L]), atol=1e-12))
check("cold plasma θ = 90°: n² = P (O wave) and RL/S (X wave)", np.allclose(e90, sorted([P, R * L / S]), atol=1e-12))
_v, vec = WV.n2_eigen(w, wp, wc, 0.0)[0]
check("cold plasma θ = 0: the fields are circular (|E_x| = |E_y|, E_z = 0)", abs(abs(vec[0]) - abs(vec[1])) < 1e-10 * abs(vec[0]) and abs(vec[2]) < 1e-10)
c = WV.cutoffs(wp, wc)
check("cold plasma: R = 0 at ω_R, L = 0 at ω_L, S = 0 at ω_UH", abs(WV.stix(c["wR"], wp, wc)[3]) < 1e-12 and abs(WV.stix(c["wL"], wp, wc)[4]) < 1e-12
      and abs(WV.stix(c["wUH"], wp, wc)[0]) < 1e-12)
check("cold plasma: unmagnetised limit n² = 1 − ω_p²/ω²", abs(WV.n2_eigen(2 * wp, wp, 0.0, 40)[0][0] - 0.75) < 1e-12 and abs(WV.n2_eigen(2 * wp, wp, 0.0, 40)[1][0] - 0.75) < 1e-12)

# ---------------------------------------------------------------- two-stream
kk = np.linspace(0.05, 1.3, 26)
check("two-stream: the closed growth rate equals NumPy's roots of the quartic", max(abs(PIC.growth_exact(k) - PIC.growth_roots(k)) for k in kk) < 1e-12)
check("two-stream: largest growth 1/(2√2) at κ = √(3/8), stable above κ = 1", abs(PIC.growth_exact(math.sqrt(3 / 8)) - 1 / (2 * math.sqrt(2))) < 1e-15
      and abs(float(kk[np.argmax(PIC.growth_exact(kk))]) - math.sqrt(3 / 8)) < 0.05 and PIC.growth_exact(1.01) == 0)
for kap in (0.4, 0.6124, 0.8, 0.95):
    rr = PIC.two_stream(kap, per_beam=10000)
    gg = PIC.fit_growth(rr["t"], rr["e1"])[0]
    check(f"two-stream PIC at κ = {kap}: γ = {gg:.4f} against {rr['gamma_exact']:.4f} (1 %)", abs(gg / rr["gamma_exact"] - 1) < 0.01)
check("two-stream PIC: total energy kept to 1e-3 through saturation", abs((rr["ke"][-1] + rr["fe"][-1]) / (rr["ke"][0] + rr["fe"][0]) - 1) < 1e-3)
st = PIC.two_stream(1.2, per_beam=5000, t_end=30)
check("two-stream PIC at κ = 1.2: stable, the first mode does not grow", st["e1"].max() < 5 * st["e1"][0], (st["e1"].max(), st["e1"][0]))
r2 = PIC.two_stream(0.6124, per_beam=10000, cells=128)
check("two-stream PIC: 128 cells give the same growth rate (to 1 %)", abs(PIC.fit_growth(r2["t"], r2["e1"])[0] / r2["gamma_exact"] - 1) < 0.01)

# ---------------------------------------------------------------- commands
check("commands: 'manyetik ayna oran 4 açı 60 başlat'", parse("manyetik ayna oran 4 açı 60 başlat") == [("kind", "mirror"), ("pitch", 60.0), ("Rm", 4.0), ("run", None)])
check("commands: 'E×B elektrik 10000', 'proton enerji 1000 alan 0,1'", parse("E×B elektrik 10000") == [("kind", "exb"), ("E", 10000.0)]
      and parse("proton enerji 1000 alan 0,1") == [("species", "proton"), ("W", 1000.0), ("B", 0.1)])
check("commands: 'Debye yoğunluk 1e16 sıcaklık 2', 'iki akım kv 0,6', 'two-stream'", parse("Debye yoğunluk 1e16 sıcaklık 2") == [("kind", "debye"), ("n0", 1e16), ("T", 2.0)]
      and parse("iki akım kv 0,6") == [("kind", "twostream"), ("kappa", 0.6)] and parse("two-stream") == [("kind", "twostream")])
check("commands: 'soğuk plazma yoğunluk 1,5e18 açı 30', 'yörüngeler', 'dalgalar'", parse("soğuk plazma yoğunluk 1,5e18 açı 30") == [("kind", "cold"), ("ne", 1.5e18), ("theta", 30.0)]
      and parse("yörüngeler") == [("page", "orbit")] and parse("dalgalar") == [("page", "waves")])

# ---------------------------------------------------------------- research mode
from lab_common import research as RS  # noqa: E402
from plasma_lab.studies import DEFAULT_FIELDS, STUDIES  # noqa: E402

st = STUDIES[("orbit", "gyro")]
spec = {"lab": "plasma", "page": "orbit", "experiment": "gyro", "sweep": {"field": "spp", "values": [32, 64, 128, 256]}}
rows = RS.combine(RS.run(spec, st, dict(DEFAULT_FIELDS[("orbit", "gyro")])), st)
lines, charts = st.analyse(spec, rows, "en")
k_ = float(lines[0].split("= ")[1].split(";")[0])
check(f"research gyration: the error falls as N^{k_:.3f}", abs(k_ + 2) < 0.05 and charts)
st = STUDIES[("orbit", "exb")]
spec = {"lab": "plasma", "page": "orbit", "experiment": "exb", "sweep": {"field": "E", "values": [2000, 6000, 10000, 14000]}}
rows = RS.combine(RS.run(spec, st, dict(DEFAULT_FIELDS[("orbit", "exb")])), st)
check("research E×B: every drift equals E/B to 1e-4", all(abs(r_["vd"] / (r_["x"] / 0.1) - 1) < 1e-4 for r_ in rows), rows)
st = STUDIES[("waves", "debye")]
spec = {"lab": "plasma", "page": "waves", "experiment": "debye", "sweep": {"field": "n0", "values": [1e14, 1e16, 1e18, 1e20]}}
rows = RS.combine(RS.run(spec, st, dict(DEFAULT_FIELDS[("waves", "debye")])), st)
lines, _c = st.analyse(spec, rows, "en")
check(f"research Debye: λ_D ∝ n₀^(−1/2) ({lines[0]})", abs(float(lines[0].split("= ")[1].split(";")[0]) + 0.5) < 1e-9)
for key in (("orbit", "gradb"), ("orbit", "mirror"), ("waves", "cold")):
    st = STUDIES[key]
    r_ = st.measure(dict(DEFAULT_FIELDS[key]), 1, lambda: False)
    ok = all(abs(r_[q_][0] / st.exact(DEFAULT_FIELDS[key], q_) - 1) < 2e-3 for q_, _l, _u in st.quantities if st.exact(DEFAULT_FIELDS[key], q_) not in (None, 0.0))
    check(f"research {key[1]}: every quantity with an exact value agrees", ok, r_)
import json  # noqa: E402
import subprocess  # noqa: E402

TMP = Path(tempfile.mkdtemp())
fi = TMP / "in.json"
fi.write_text(json.dumps({"lab": "plasma", "page": "orbit", "experiment": "mirror", "sweep": {"field": "pitch", "values": [40, 60, 80]}}), encoding="utf-8")
out = subprocess.run([sys.executable, str(ROOT / "launch_plasma_lab.py"), "--research", str(fi), "--out", str(TMP / "out"), "--lang", "tr"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
check("research from the command line writes the table and the methods", out.returncode == 0 and (TMP / "out" / "methods.md").exists() and any((TMP / "out").glob("*.csv")),
      out.stdout[-400:] + out.stderr[-400:])

# ---------------------------------------------------------------- guided and catalogue
from plasma_lab.guided import GUIDED  # noqa: E402

check("guided: one experiment or more for each tab", {g_.page for g_ in GUIDED} == {"orbit", "waves"})
for g_ in GUIDED:
    bad = [(w_, got, want) for w_, got, want, tol in g_.check() if not (abs(got - want) <= tol * abs(want) if tol else got == want)]
    check(f"guided {g_.key}: the numbers of its text agree with the program", not bad, bad)
from plasma_lab import catalog as CAT  # noqa: E402
from plasma_lab.texts import text as ptext  # noqa: E402

es = {e.key: e for e in CAT.entries(lambda k: ptext("tr", k), "tr")}
check("catalogue: every entry has a source and a use in one of the two tabs", all(e.source and e.use and e.use[0] in ("orbit", "waves") for e in es.values()), list(es))

# ---------------------------------------------------------------- the window
try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP window ({exc})")

if window:
    from lab_common.settings import write_settings
    from plasma_lab.gui import App
    for mode, lang in (("light", "tr"), ("dark", "en")):
        write_settings(theme=mode, language=lang)
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        errors = []
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        app = App(root)
        app.set_language(lang)
        root.geometry("1320x774+0+0")

        def pump(s=0.2):
            end = time.time() + s
            while time.time() < end:
                root.update()
                time.sleep(0.01)

        def settle(limit=60):
            end = time.time() + limit
            while time.time() < end and not (app.page.ready and app.worker is None) and app.failed is None and not errors:
                root.update()
                time.sleep(0.01)
            pump(0.5)
        for page in ("orbit", "waves"):
            app.show_page(page)
            pump(0.6)
            settle()
            pg = app.page
            for kind in pg.kinds:
                pg.set_kind(kind)
                settle()
                app.start()
                settle()
                pump(0.5)
                head, rows_, note = pg.table()
                check(f"{lang}/{kind}: runs, lists results and gives a table", pg.ready and app.failed is None and not errors and len(pg.info_lines) >= 4
                      and rows_ and len(rows_[0]) == len(head) and note, (app.failed, errors, pg.info_lines))
                check(f"{lang}/{kind}: says what is calculated and what is a picture", pg.info_lines[0].startswith(("Hesap:", "Calculation:"))
                      and ("Gösterim:" in pg.info_lines[0] or "Picture:" in pg.info_lines[0]), pg.info_lines[0])
                check(f"{lang}/{kind}: the three graphs are drawn", all(p.spec for p in app.plots))
                check(f"{lang}/{kind} at 125 %: every line of the results is in sight", app.info_box.yview()[1] >= 0.999, app.info_box.yview())
                from tkinter import font as tkfont
                ls_ = tkfont.Font(font=app.info_box.cget("font")).metrics("linespace")
                need_ = int(app.info_box.count("1.0", "end", "displaylines")[0])
                room_ = app.info_box.winfo_height() // ls_
                check(f"{lang}/{kind} at 125 %: two lines to spare in the results box, for taller fonts such as Segoe UI ({need_} of {room_})",
                      need_ + 2 <= room_, (need_, room_))
                unnamed = [i for i, pl_ in enumerate(app.plots) for s_ in (pl_.spec["series"] if pl_.spec else []) if s_[0] == "points" and not s_[4]]
                check(f"{lang}/{kind}: every set of points has a name", not unnamed, unnamed)
                check(f"{lang}/{kind}: the picture's caption is short", app.view.caption and max(len(c_) for c_ in app.view.caption) <= 60, app.view.caption)
                for qq in (0.0, 0.5, 0.999):
                    pg.seek(qq)
                check(f"{lang}/{kind}: the slider moves through the run without an error", not errors and app.failed is None, errors)
                if pg.key == "orbit":                       # pls-33: the orbit is a rotatable 3D scene, drawn in the order of time
                    v_ = app.view
                    n_ = len(pg.pts)
                    pg.seek(0.5)
                    check(f"{lang}/{kind}: the orbit is a 3D scene (no flat picture), one line piece per step, B named",
                          v_.image is None and v_.lines is not None and len(v_.lines["a"]) == n_ - 1 and any(t_ == "B" for _p, t_ in v_.labels),
                          (v_.image is None, None if v_.lines is None else len(v_.lines["a"]), n_, [t_ for _p, t_ in v_.labels]))
                    check(f"{lang}/{kind}: half way through, half the path is bright and the particle sits at its end",
                          v_.shown == int(0.5 * (n_ - 1)) and np.allclose(v_.dots[0][0], pg.pts[v_.shown]), (v_.shown, n_))
                    yaw0 = v_.yaw
                    v_.turn_by(40)
                    pg.seek(0.6)
                    check(f"{lang}/{kind}: the view keeps its turn while the particle moves", abs(v_.yaw - yaw0 - math.radians(40)) < 1e-12)
        app.show_page("orbit")
        pump(0.3)
        app.page.set_kind("exb")
        settle()
        app.page.put("E", "1e9")
        app.start()
        pump(0.4)
        check(f"{lang}: E above cB gives a sentence, not an error", not errors and app.failed is None and app.status.cget("text") == ptext(lang, "e_cb" if False else "o_e_cb"),
              app.status.cget("text"))
        app.page.put("E", "10000")
        app.page.set_kind("gradb")
        settle()
        app.page.put("Lg", "0.01")
        app.start()
        pump(0.4)
        check(f"{lang}: r_L/L above 0.2 gives a sentence, not an error", not errors and app.failed is None and "r_L/L" in app.status.cget("text"), app.status.cget("text"))
        app.page.put("Lg", "1")
        app.command("dalgalar debye gerilim 100" if lang == "tr" else "waves debye potential 100")
        pump(0.5)
        check(f"{lang}: eφ₀/kT above 10 gives a sentence, not an error", not errors and app.failed is None and app.page.key == "waves" and "10" in app.status.cget("text"),
              app.status.cget("text"))
        app.command("manyetik ayna açı 45" if lang == "tr" else "magnetic mirror angle 45")
        pump(0.5)
        check(f"{lang}: a command chooses the experiment and the angle", app.page.key == "orbit" and app.page.kind == "mirror" and app.page.get("pitch") in ("45", "45.0"),
              (app.page.key, app.page.kind, app.page.get("pitch")))
        app.command("soğuk plazma" if lang == "tr" else "cold plasma")
        pump(0.5)
        app.command("yoğunluk 2e18 açı 30" if lang == "tr" else "density 2e18 angle 30")
        pump(0.5)
        check(f"{lang}: on the cold plasma, 'density' and 'angle' set n_e and θ", app.page.kind == "cold" and float(app.page.get("ne")) == 2e18 and float(app.page.get("theta")) == 30,
              (app.page.get("ne"), app.page.get("theta")))
        w = app.open_research()
        pump(0.3)
        check(f"{lang}: research mode offers the experiment of the tab", w.study is not None)
        w.close()
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

failed = [n_ for n_, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
