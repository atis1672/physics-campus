"""Quantum Physics Laboratory: bound states and tunnelling against independent calculations, research mode, the guided
experiments, the catalogue, the commands and the window.

Independent checks used here: ħ²/(2mₑ) from the CODATA constants; the closed energies of the infinite well, the oscillator,
the Morse oscillator, the linear wall (Airy zeros) and the finite well (its transcendental equation, solved again here by a
plain bisection); the double well, which has no closed form, by a shooting method (scipy solve_ivp from both ends, matched
in the middle, Brent on the mismatch); orthonormality of the wave functions; the oscillation of ⟨x⟩ of a superposition by
Crank–Nicolson and its amplitude √(ħ/2mω) in the oscillator; the transmission of a barrier from the closed formula, R + T = 1,
T = 1 above the barrier at k′a = nπ; a forward recursion on a discrete lattice (a different method) that converges to the
transfer matrix as h²; T = 1 at the resonance of a symmetric double barrier; the wave packet against the exact time evolution of
the same grid (scipy expm_multiply), against T(E) averaged over the packet's Fourier transform (numpy FFT), with no barrier,
and its norm."""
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

from quantum_lab import schro as S  # noqa: E402
from quantum_lab.commands import parse  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


# ---------------------------------------------------------------- constants
c0 = (1.054571817e-34) ** 2 / (2 * 9.1093837015e-31) / 1.602176634e-19 * 1e18
check(f"ħ²/(2mₑ) = {S.C0:.10f} eV·nm² from the CODATA 2018 constants", abs(S.C0 / c0 - 1) < 1e-9 and abs(S.HBAR_EV_FS - K.hbar / K.e * 1e15) < 1e-15)

# ---------------------------------------------------------------- bound states against closed forms
CASES = [("infinite", {"L": 1.0}), ("infinite", {"L": 3.7, "m": 0.067}), ("harmonic", {"hw": 0.5}), ("harmonic", {"hw": 0.02, "m": 0.2}),
         ("morse", {"D": 4.7446, "alpha": 19.449, "m": 918.58}), ("morse", {"D": 1.0, "alpha": 4.0}), ("linear", {"F": 1.0}),
         ("linear", {"F": 0.05, "m": 0.067}), ("finite", {"a": 1.0, "V0": 2.0}), ("finite", {"a": 5.0, "V0": 0.3, "m": 0.067})]
for kind, p in CASES:
    x, v, e, psi = S.levels(kind, p, 6, points=4000)
    ex = S.exact_levels(kind, p, 6)
    ok = np.isfinite(ex)
    err = float(np.max(np.abs(e[ok] / ex[ok] - 1)))
    check(f"{kind} {p}: {int(ok.sum())} levels against the exact energies to 1e-7 ({err:.1e})", ok.sum() >= 1 and err < 1e-7, (e, ex))


def bisect(f, a, b, n=200):
    fa = f(a)
    for _ in range(n):
        mid = 0.5 * (a + b)
        fm = f(mid)
        if fa * fm <= 0:
            b = mid
        else:
            a, fa = mid, fm
    return 0.5 * (a + b)


z0 = 0.5 * math.sqrt(2.0 / S.C0)
z = bisect(lambda q: q * math.tan(q) - math.sqrt(z0 * z0 - q * q), 1e-9, math.pi / 2 - 1e-9)
check("finite well a = 1 nm, V0 = 2 eV: the ground level by a plain bisection agrees with Brent's", abs(S.C0 * (2 * z) ** 2 - S.finite_well_levels(1.0, 2.0, 1.0, 1)[0]) < 1e-12)
for v0 in (0.05, 0.5, 1.0, 2.0, 5.0, 20.0):
    zz = 0.5 * math.sqrt(v0 / S.C0)
    n = int(sum(1 for q in S.finite_well_levels(1.0, v0, 1.0, 40) if q == q))
    check(f"finite well V0 = {v0}: {n} bound levels = ⌈2z₀/π⌉", n == math.ceil(2 * zz / math.pi), (n, zz))
lam = math.sqrt(4.7446 * 918.58 / S.C0) / 19.449
check("Morse H₂: 17 bound levels (n < λ − ½), the molecule has 15", int(np.isfinite(S.exact_levels("morse", {"D": 4.7446, "alpha": 19.449, "m": 918.58}, 40)).sum()) == math.ceil(lam - 0.5) == 17)
check("Morse H₂: ħω from α is the measured 4401.21 cm⁻¹ to 1e-4", abs(19.449 * math.sqrt(4 * 4.7446 * S.C0 / 918.58) / 1.239841984e-4 / 4401.21 - 1) < 1e-4)


def shoot(v_of, x0, x1, m, e, xm):
    """ψ″ = (V − E)ψ m/C0 from both ends (ψ = 0, ψ′ = 1), the log-derivative mismatch at xm."""
    from scipy.integrate import solve_ivp

    def f(x, y):
        return [y[1], (v_of(np.array([x]))[0] - e) * m / S.C0 * y[0]]
    a = solve_ivp(f, (x0, xm), [0.0, 1e-6], rtol=1e-12, atol=1e-20, method="DOP853").y[:, -1]
    b = solve_ivp(f, (x1, xm), [0.0, -1e-6], rtol=1e-12, atol=1e-20, method="DOP853").y[:, -1]
    return a[1] / a[0] - b[1] / b[0] if abs(a[0]) > 1e-300 and abs(b[0]) > 1e-300 else math.nan


from scipy.optimize import brentq  # noqa: E402

p = {"V0": 0.3, "b": 1.0}
v_of, (x0, x1), _w = S.potential("double", p)
x, v, e, psi = S.levels("double", p, 4, points=4000)
x0, x1 = x[0] - (x[1] - x[0]), x[-1] + (x[1] - x[0])         # the window the levels were found in (widened until ψ died away)
# ψ₀ is even and ψ₁ odd: match at a point off the middle, so neither has a node there
xm = 0.37
sh = []
for k in range(2):
    lo, hi = e[k] - 2e-3, e[k] + 2e-3
    sh.append(brentq(lambda q: shoot(v_of, x0, x1, 1.0, q, xm), lo, hi, xtol=1e-13))
check(f"double well: E0, E1 by finite differences against shooting to 1e-8 ({abs(e[0] - sh[0]):.1e}, {abs(e[1] - sh[1]):.1e})",
      abs(e[0] - sh[0]) < 1e-8 and abs(e[1] - sh[1]) < 1e-8, (e[:2], sh))
h = x[1] - x[0]
gram = psi @ psi.T * h
check("double well: the wave functions are orthonormal to 1e-9", np.max(np.abs(gram - np.eye(len(gram)))) < 1e-9, gram)
check("double well: ψ₀ even, ψ₁ odd", np.max(np.abs(psi[0] - psi[0][::-1])) < 1e-6 and np.max(np.abs(psi[1] + psi[1][::-1])) < 1e-6)

# ---------------------------------------------------------------- superposition in time
for kind, p in (("harmonic", {"hw": 0.5}), ("double", {"V0": 0.3, "b": 1.0}), ("morse", {"D": 4.7446, "alpha": 19.449, "m": 918.58})):
    x, v, e, psi = S.levels(kind, p, 2, points=3000)
    per = S.H_EV_FS / (e[1] - e[0])
    tt = np.linspace(0, per, 21)
    cx, cn = S.evolve_cn(x, v, (psi[0] + psi[1]) / math.sqrt(2), p.get("m", 1.0), tt, sub=200)
    form = S.superposition_x(x, psi, e, tt)
    amp = float(np.ptp(form)) / 2
    check(f"{kind}: ⟨x⟩(t) by Crank–Nicolson against the closed form to 3e-3 of its amplitude, norm to 1e-10",
          np.max(np.abs(cx - form)) < 3e-3 * amp and np.max(np.abs(cn - 1)) < 1e-10, (np.max(np.abs(cx - form)), amp))
    if kind == "harmonic":
        check("oscillator: the amplitude of ⟨x⟩ is √(ħ/2mω) (to 3e-4: the wave functions of the grid carry its h² error)", abs(amp / math.sqrt(S.C0 / 0.5) - 1) < 3e-4, amp)

# ---------------------------------------------------------------- barrier
e = np.linspace(0.001, 3.0, 3000)
b, pots = S.regions_barrier(1.0, 0.5)
T, amp = S.transmission(e, b, pots)
R = np.abs(amp[:, 0, 1]) ** 2
check("barrier: transfer matrix against the closed formula to 1e-8 (at E = V0 the limit is taken at kL = 1e-4)", np.max(np.abs(T - S.barrier_exact(e, 1.0, 0.5))) < 1e-8)
check("barrier: R + T = 1 to 1e-12", np.max(np.abs(R + T - 1)) < 1e-12)
check("barrier: at E = V0, T = 1/(1 + mV₀a²/(2ħ²))", abs(S.transmission([1.0], b, pots)[0][0] - 1 / (1 + 0.25 / (4 * S.C0))) < 1e-7)
for n in (1, 2, 3):
    en = 1.0 + S.C0 * (n * math.pi / 0.5) ** 2
    check(f"barrier: T = 1 above the top where k′a = {n}π", abs(S.transmission([en], b, pots)[0][0] - 1) < 1e-12)


def lattice_T(e, pot_of, x0, x1, m, h):
    """Transmission on a lattice of step h by forward recursion of the discrete equation from the right (an outgoing wave)."""
    c = S.C0 / m
    q = math.acos(1 - e * h * h / (2 * c)) / h
    n0, n1 = int(math.floor(x0 / h)) - 3, int(math.ceil(x1 / h)) + 3
    idx = np.arange(n0, n1 + 1)
    V = pot_of(idx * h)
    psi = np.zeros(len(idx), complex)
    psi[-1] = np.exp(1j * q * idx[-1] * h)
    psi[-2] = np.exp(1j * q * idx[-2] * h)
    for i in range(len(idx) - 2, 0, -1):
        psi[i - 1] = (2 + h * h * (V[i] - e) / c) * psi[i] - psi[i + 1]
    M = np.array([[np.exp(1j * q * idx[0] * h), np.exp(-1j * q * idx[0] * h)], [np.exp(1j * q * idx[1] * h), np.exp(-1j * q * idx[1] * h)]])
    A, _B = np.linalg.solve(M, psi[:2])
    return 1 / abs(A) ** 2


def pot_barrier(x, v0=1.0, a=0.5):
    out = np.where((x > 0) & (x < a), v0, 0.0)
    return np.where(np.isclose(x, 0) | np.isclose(x, a), v0 / 2, out)


errs = [abs(lattice_T(0.5, pot_barrier, 0, 0.5, 1.0, h) - S.transmission([0.5], b, pots)[0][0]) for h in (0.01, 0.005, 0.0025)]
check(f"barrier: a lattice recursion converges to the transfer matrix as h² ({errs[0]:.1e}, {errs[1]:.1e}, {errs[2]:.1e})",
      errs[2] < 1e-5 and 3 < errs[0] / errs[1] < 5 and 3 < errs[1] / errs[2] < 5, errs)

# ---------------------------------------------------------------- double barrier
bd, pd = S.regions_double(0.3, 2.0, 5.0)
g = np.linspace(1e-4, 0.45, 9000)
Td = S.transmission(g, bd, pd, 0.067)[0]
res = S.resonances(g, Td, 0.5)
from quantum_lab.pages.tunnel import double_result  # noqa: E402

r = double_result(0.3, 2.0, 5.0, 0.05, 0.067)
check(f"double barrier: T = 1 at each resonance of the symmetric structure ({[round(t, 9) for _e, t in r['peaks']]})",
      r["peaks"] and all(abs(t - 1) < 1e-8 for _e, t in r["peaks"]))
check("double barrier: the first resonance lies just below the level of the well with thick walls",
      r["peaks"][0][0] < S.finite_well_levels(5.0, 0.3, 0.067, 1)[0] and r["peaks"][0][0] > 0.9 * S.finite_well_levels(5.0, 0.3, 0.067, 1)[0], r["peaks"])


def pot_double(x, v0=0.3, a=2.0, w=5.0):
    return pot_barrier(x, v0, a) + pot_barrier(x - a - w, v0, a)


lt = lattice_T(0.05, pot_double, 0, 9.0, 0.067, 0.0025)
check(f"double barrier: the lattice recursion gives the same T at 0.05 eV ({lt:.6f})", abs(lt - S.transmission([0.05], bd, pd, 0.067)[0][0]) < 2e-4)
dep = []
for a_ in (2.0, 4.0, 6.0):
    q = double_result(0.3, a_, 5.0, 0.05, 0.067)
    dep.append((q["gamma"], float(np.max(np.abs(q["Tz"] - q["bw"])))))
check(f"double barrier: the departure from Breit–Wigner shrinks with Γ (barriers 2, 4, 6 nm: {[f'{d:.1e}' for _g, d in dep]})",
      dep[2][1] < 2e-3 and dep[1][1] < 0.2 * dep[0][1] and dep[2][0] < dep[1][0] / 5 < dep[0][0] / 25, dep)
asym = S.transmission(np.linspace(0.07, 0.1, 20001), np.array([0.0, 2.0, 7.0, 10.0]), np.array([0.0, 0.3, 0.0, 0.3, 0.0]), 0.067)[0]
check("double barrier: unequal barriers (2 and 3 nm) never reach T = 1", asym.max() < 0.9, asym.max())

# ---------------------------------------------------------------- wave packet
pk = S.packet(0.5, 3.0, 0.6, 0.5)
check(f"packet: the norm is kept to 1e-10 ({abs(pk['norm'] - 1):.1e})", abs(pk["norm"] - 1) < 1e-10)
from scipy.sparse import diags  # noqa: E402
from scipy.sparse.linalg import expm_multiply  # noqa: E402

xg, hg = pk["x"], pk["x"][1] - pk["x"][0]
k0 = math.sqrt(0.5 / S.C0)
psi0 = np.exp(-(xg + 30) ** 2 / (4 * 9.0) + 1j * k0 * xg)
psi0 /= math.sqrt((np.abs(psi0) ** 2).sum() * hg)
H = diags([np.full(len(xg) - 1, -S.C0 / hg ** 2), 2 * S.C0 / hg ** 2 + pk["v"], np.full(len(xg) - 1, -S.C0 / hg ** 2)], [-1, 0, 1])
ex = expm_multiply(-1j * H * pk["t"][-1] / S.HBAR_EV_FS, psi0)
pex = float((np.abs(ex[xg > 0.5]) ** 2).sum() * hg)
check(f"packet: Crank–Nicolson against the exact evolution of the same grid (expm_multiply) to 1e-6 ({abs(pex - pk['right'][-1]):.1e})",
      abs(pex - pk["right"][-1]) < 1e-6)
xx = np.linspace(-300, 300, 2 ** 16)
ps = np.exp(-(xx + 30) ** 2 / (4 * 9.0) + 1j * k0 * xx)
ph = np.fft.fftshift(np.fft.fft(ps))
kk = np.fft.fftshift(np.fft.fftfreq(len(xx), xx[1] - xx[0])) * 2 * math.pi
wk = np.abs(ph) ** 2
wk /= wk.sum()
pos = kk > 0
fft_expected = float((S.barrier_exact(S.C0 * kk[pos] ** 2, 0.6, 0.5) * wk[pos]).sum())
check(f"packet: T(E) averaged over the packet agrees with an FFT of the packet to 1e-8 ({pk['expected']:.8f}, {fft_expected:.8f})",
      abs(pk["expected"] - fft_expected) < 1e-8)
check(f"packet: the transmitted part agrees with that average to 3e-4 ({pk['right'][-1]:.5f})", abs(pk["right"][-1] - pk["expected"]) < 3e-4)
fine = S.packet(0.5, 3.0, 0.6, 0.5, points=12000)
check("packet: a finer grid comes closer to the average", abs(fine["right"][-1] - fine["expected"]) < abs(pk["right"][-1] - pk["expected"]))
dt = S.packet(0.5, 3.0, 0.6, 0.5, dt_scale=0.1)
check("packet: a smaller time step does not change the result (the error is in the grid)", abs(dt["right"][-1] - pk["right"][-1]) < 1e-6)
free = S.packet(0.5, 3.0, 0.0, 0.5)
check("packet: with no barrier all of it passes", abs(free["right"][-1] - 1) < 1e-8 and abs(free["expected"] - 1) < 1e-12)
check("packet: wider packets come closer to T(E₀)", abs(S.packet(0.5, 10.0, 0.6, 0.5)["expected"] - S.barrier_exact([0.5], 0.6, 0.5)[0])
      < abs(pk["expected"] - S.barrier_exact([0.5], 0.6, 0.5)[0]))
try:
    S.packet(1e-3, 50.0, 0.6, 0.5)
    check("packet: a run that would take too long is refused", False)
except ValueError as exc:
    check("packet: a run that would take too long is refused", "long" in str(exc) or "coarse" in str(exc), exc)

# ---------------------------------------------------------------- commands
check("commands: 'sonlu kuyu derinlik 2 genişlik 1,5'", parse("sonlu kuyu derinlik 2 genişlik 1,5") == [("kind", "finite"), ("a", 1.5), ("V0", 2.0)])
check("commands: 'çift engel', 'double barrier start'", parse("çift engel") == [("kind", "resonant")] and parse("double barrier start") == [("kind", "resonant"), ("run", None)])
check("commands: 'dalga paketi sigma 5', 'ħω 0,3', 'kütle 0,067'", parse("dalga paketi sigma 5") == [("kind", "packet"), ("sigma", 5.0)]
      and parse("ħω 0,3") == [("hw", 0.3)] and parse("kütle 0,067") == [("m", 0.067)])
check("commands: 'tünelleme', 'bağlı durumlar'", parse("tünelleme") == [("page", "tunnel")] and parse("bağlı durumlar") == [("page", "bound")])

# ---------------------------------------------------------------- research mode
from lab_common import research as RS  # noqa: E402
from quantum_lab.studies import DEFAULT_FIELDS, STUDIES  # noqa: E402

for (pg, exp), want in ((("bound", "infinite"), -2.0), (("bound", "linear"), 2 / 3), (("bound", "harmonic"), 1.0)):
    st = STUDIES[(pg, exp)]
    sw = {k: v for k, v in st.defaults.items() if k in ("field", "start", "stop", "step")}
    spec = RS.complete({"lab": "quantum", "page": pg, "experiment": exp, "sweep": sw}, st)
    rows = RS.combine(RS.run(spec, st, dict(DEFAULT_FIELDS[(pg, exp)])), st)
    lines, charts = st.analyse(spec, rows, "en")
    k = float(lines[0].split("= ")[1].split(" ±")[0])
    check(f"research {exp}: the slope of ln E₀ is the exact power {want:.4f} ({k:.6f})", abs(k - want) < 1e-6 and charts)
st = STUDIES[("tunnel", "barrier")]
spec = {"lab": "quantum", "page": "tunnel", "experiment": "barrier", "sweep": {"field": "a", "start": 0.6, "stop": 2.0, "step": 0.2}}
rows = RS.combine(RS.run(spec, st, dict(DEFAULT_FIELDS[("tunnel", "barrier")])), st)
lines, charts = st.analyse(spec, rows, "en")
slope = float(lines[0].split("= ")[1].split(" nm")[0])
kap = math.sqrt(0.5 / S.C0)
check(f"research barrier: the slope of ln T against a is −2κ for thick barriers ({slope:.4f}, {-2 * kap:.4f})", abs(slope / (-2 * kap) - 1) < 5e-3 and charts, lines)
check("research barrier: the exact column is the closed formula", abs(st.exact({"a": "1"}, "T") - float(S.barrier_exact([0.5], 1.0, 1.0)[0])) < 1e-15)
st = STUDIES[("tunnel", "resonant")]
rr = st.measure(dict(DEFAULT_FIELDS[("tunnel", "resonant")]), 1, lambda: False)
check("research double barrier: first resonance, its width and T = 1", abs(rr["tmax"][0] - 1) < 1e-8 and abs(rr["er"][0] - r["peaks"][0][0]) < 1e-12 and rr["gamma"][0] > 0, rr)
st = STUDIES[("tunnel", "packet")]
rp = st.measure(dict(DEFAULT_FIELDS[("tunnel", "packet")]), 1, lambda: False)
check("research packet: the transmitted part and its expected value", abs(rp["ptrans"][0] - pk["right"][-1]) < 1e-9 and abs(rp["expected"][0] - pk["expected"]) < 1e-12)
TMP = Path(tempfile.mkdtemp())
f = TMP / "in.json"
import json  # noqa: E402
import subprocess  # noqa: E402

f.write_text(json.dumps({"lab": "quantum", "page": "bound", "experiment": "harmonic", "sweep": {"field": "hw", "values": [0.1, 0.2, 0.4]}}), encoding="utf-8")
out = subprocess.run([sys.executable, str(ROOT / "launch_quantum_lab.py"), "--research", str(f), "--out", str(TMP / "out"), "--lang", "tr"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
check("research from the command line writes the table, the methods and the charts", out.returncode == 0 and (TMP / "out" / "methods.md").exists()
      and any((TMP / "out").glob("*.csv")), out.stdout[-400:] + out.stderr[-400:])

# ---------------------------------------------------------------- guided experiments and catalogue
from quantum_lab.guided import GUIDED  # noqa: E402

check("guided: one experiment or more for each tab", {g.page for g in GUIDED} == {"bound", "tunnel"})
for g in GUIDED:
    rows_ = g.check()
    bad = [(w, got, want) for w, got, want, tol in rows_ if not (abs(got - want) <= tol * abs(want) if tol else got == want)]
    check(f"guided {g.key}: the numbers of its text agree with the program", not bad, bad)
from quantum_lab import catalog as CAT  # noqa: E402
from quantum_lab.texts import text as qtext  # noqa: E402

es = {e.key: e for e in CAT.entries(lambda k: qtext("tr", k), "tr")}
check("catalogue: every entry has a source and a use in one of the two tabs", all(e.source and e.use and e.use[0] in ("bound", "tunnel") for e in es.values()), list(es))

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
    from quantum_lab.gui import App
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
        for page in ("bound", "tunnel"):
            app.show_page(page)
            pump(0.6)
            pg = app.page
            for kind in pg.kinds:
                pg.set_kind(kind)
                pump(0.3)
                app.start()
                end = time.time() + 30
                while time.time() < end and not (pg.ready and app.worker is None):
                    pump(0.05)
                pump(0.4)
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
                for q in (0.0, 0.5, 0.999):
                    pg.seek(q)
                check(f"{lang}/{kind}: the slider moves through the run without an error", not errors and app.failed is None, errors)
        app.show_page("bound")
        pump(0.3)
        app.page.set_kind("finite")
        pump(0.3)
        app.page.put("V0", "0.01")
        app.page.put("a", "0.3")
        app.start()
        pump(0.6)
        check(f"{lang}: a well with one bound level says so, without an error", not errors and app.failed is None and app.page.ready
              and app.page.info_lines[-1] == qtext(lang, "i_one_level"), app.page.info_lines)
        app.command("çift kuyu derinlik 0,5" if lang == "tr" else "double well depth 0.5")
        pump(0.5)
        check(f"{lang}: a command chooses the experiment and sets its barrier", app.page.kind == "double" and app.page.get("V0") == "0.5", app.page.get("V0"))
        app.show_page("tunnel")
        pump(0.3)
        app.page.set_kind("packet")
        pump(0.3)
        app.page.put("E", "0.001")
        app.page.put("sigma", "60")
        app.start()
        end = time.time() + 10
        while time.time() < end and app.worker is not None:
            pump(0.05)
        pump(0.3)
        check(f"{lang}: a packet that would take too long gives a sentence, not an error", not errors and app.failed is None
              and app.status.cget("text") in (qtext(lang, "t_too_long"), qtext(lang, "t_too_coarse")), app.status.cget("text"))
        w = app.open_research()
        pump(0.3)
        check(f"{lang}: research mode offers the experiment of the tab", w.study is not None)
        w.close()
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

failed = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
