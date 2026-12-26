"""Research mode of the Quantum Physics Lab (lab_common.research): what each experiment offers, without the window, so that a
study runs the same from the window and from the command line (launch_quantum_lab.py --research input.json).

Bound states: E₀, E₁ and E₁ − E₀ over a sweep of a parameter; analyse() fits ln E₀ against ln of the swept field (for example
E₀ ∝ a⁻² in the infinite well, E₀ ∝ F^(2/3) on the linear wall). Barrier: T over a sweep; with a swept below the top, the slope of
ln T against a gives 2κ, compared with √(2m(V₀ − E))/ħ. Double barrier: the first resonance and its width. Wave packet: the
transmitted part next to T(E) averaged over the packet. Everything is deterministic: repeats only cost time."""
from __future__ import annotations

import math

import numpy as np

from lab_common.research import COLOURS, Study, svg_chart
from quantum_lab import schro as S
from quantum_lab.pages.bound import MASS, PARAMS, parameters

BOUND_KINDS = ("infinite", "finite", "harmonic", "double", "morse", "linear")
FIELDS_BOUND = {k: {**{n: f"{v:g}" for n, _l, v, _a, _b in PARAMS[k]}, "m": f"{MASS.get(k, 1.0):g}"} for k in BOUND_KINDS}
FIELDS_BARRIER = {"V0": "1", "a": "0.5", "E": "0.5", "m": "1"}
FIELDS_RESONANT = {"V0": "0.3", "a": "2", "w": "5", "E": "0.05", "m": "0.067"}
FIELDS_PACKET = {"E": "0.5", "sigma": "3", "V0": "0.6", "a": "0.5", "m": "1"}


def _num(f):
    def get(name, _label, lo, hi):
        v = float(f[name])
        if not lo <= v <= hi:
            raise ValueError(f"{name} = {v:g} out of range [{lo:g}, {hi:g}]")
        return v
    return get


def _bound_measure(kind):
    def measure(f, seed, stopped):
        p = parameters(kind, _num({**FIELDS_BOUND[kind], **f}))
        x, v, e, psi = S.levels(kind, p, 3, points=4000)
        top = S.bound_below(kind, p)
        e = [q for q in e if q < top]
        if len(e) < 2:
            return {"e0": (float(e[0]), 0.0), "e1": (math.nan, 0.0), "de": (math.nan, 0.0)}
        return {"e0": (float(e[0]), 0.0), "e1": (float(e[1]), 0.0), "de": (float(e[1] - e[0]), 0.0)}
    return measure


def _bound_exact(kind):
    def exact(f, key):
        p = parameters(kind, _num({**FIELDS_BOUND[kind], **f}))
        ex = S.exact_levels(kind, p, 2)
        if ex is None:
            return None
        return {"e0": float(ex[0]), "e1": float(ex[1]), "de": float(ex[1] - ex[0])}.get(key)
    return exact


def _slope(xs, ys):
    x, y = np.log(xs), np.log(ys)
    k, c = np.polyfit(x, y, 1)
    r = y - (k * x + c)
    err = math.sqrt(float((r ** 2).sum()) / max(len(x) - 2, 1) / float(((x - x.mean()) ** 2).sum())) if len(x) > 2 else math.nan
    return float(k), err


EXPECTED_POWER = {("infinite", "a"): -2.0, ("harmonic", "hw"): 1.0, ("linear", "F"): 2 / 3, ("infinite", "m"): -1.0, ("linear", "m"): -1 / 3,
                  ("harmonic", "m"): 0.0}


def _bound_analyse(kind):
    def analyse(spec, rows, lang):
        tr = lang == "tr"
        field = (spec.get("sweep") or {}).get("field")
        sub = [r for r in rows if r["x"] > 0 and r["e0"] > 0]
        if len(sub) < 3:
            return [], []
        xs = np.array([r["x"] for r in sub])
        ys = np.array([r["e0"] for r in sub])
        k, err = _slope(xs, ys)
        want = EXPECTED_POWER.get((kind, field))
        lines = [(f"ln E₀ ile ln {field} eğimi = {k:.6f} ± {err:.1e}" if tr else f"slope of ln E₀ against ln {field} = {k:.6f} ± {err:.1e}")
                 + ("" if want is None else (f"; kesin üs {want:.6g}" if tr else f"; exact power {want:.6g}"))]
        chart = svg_chart("ln E₀", f"ln {field}", "ln E₀", [("E₀", list(np.log(xs)), list(np.log(ys)), None, COLOURS[0], False)])
        return lines, [("analysis_power.svg", chart)]
    return analyse


def _barrier_measure(f, seed, stopped):
    q = {**FIELDS_BARRIER, **f}
    v0, a, e, m = float(q["V0"]), float(q["a"]), float(q["E"]), float(q["m"])
    if not (v0 > 0 and a > 0 and e > 0 and m > 0):
        raise ValueError("V0, a, E and m must be positive")
    T, amp = S.transmission([e], *S.regions_barrier(v0, a), m)
    return {"T": (float(T[0]), 0.0), "R": (float(abs(amp[0, 0, 1]) ** 2), 0.0)}


def _barrier_exact(f, key):
    q = {**FIELDS_BARRIER, **f}
    v0, a, e, m = float(q["V0"]), float(q["a"]), float(q["E"]), float(q["m"])
    t = float(S.barrier_exact([e], v0, a, m)[0])
    return {"T": t, "R": 1 - t}.get(key)


def _barrier_analyse(spec, rows, lang):
    tr = lang == "tr"
    if (spec.get("sweep") or {}).get("field") != "a":
        return [], []
    q = {**FIELDS_BARRIER, **(spec.get("fields") or {})}
    v0, e, m = float(q["V0"]), float(q["E"]), float(q["m"])
    if e >= v0:
        return [], []
    sub = sorted((r for r in rows if r["T"] > 0), key=lambda r: r["x"])
    thick = [r for r in sub if r["x"] * math.sqrt((v0 - e) * m / S.C0) > 1.5]
    if len(thick) < 3:
        return [("Eğim için 2κa > 3 olan en az 3 nokta gerekir." if tr else "The slope needs at least 3 points with 2κa > 3."),], []
    x = np.array([r["x"] for r in thick])
    y = np.log([r["T"] for r in thick])
    k, c = np.polyfit(x, y, 1)
    kap = math.sqrt((v0 - e) * m / S.C0)
    lines = [(f"ln T ile a'nın eğimi = {k:.5f} nm⁻¹; −2κ = {-2 * kap:.5f} nm⁻¹ (κ = √(2m(V₀ − E))/ħ)" if tr else
              f"slope of ln T against a = {k:.5f} nm⁻¹; −2κ = {-2 * kap:.5f} nm⁻¹ (κ = √(2m(V₀ − E))/ħ)")]
    chart = svg_chart("ln T", "a (nm)", "ln T", [("T", [r["x"] for r in sub], [math.log(r["T"]) for r in sub], None, COLOURS[0], False),
                                                 ("−2κa", list(x), list(c + k * x), None, "#111827", True)])
    return lines, [("analysis_decay.svg", chart)]


def _resonant_measure(f, seed, stopped):
    from quantum_lab.pages.tunnel import double_result
    q = {**FIELDS_RESONANT, **f}
    r = double_result(float(q["V0"]), float(q["a"]), float(q["w"]), float(q["E"]), float(q["m"]))
    if not r["peaks"]:
        return {"er": (math.nan, 0.0), "gamma": (math.nan, 0.0), "tmax": (math.nan, 0.0)}
    return {"er": (r["peaks"][0][0], 0.0), "gamma": (r["gamma"] * 1e3, 0.0), "tmax": (r["peaks"][0][1], 0.0)}


def _resonant_exact(f, key):
    return 1.0 if key == "tmax" else None


def _packet_measure(f, seed, stopped):
    q = {**FIELDS_PACKET, **f}
    r = S.packet(float(q["E"]), float(q["sigma"]), float(q["V0"]), float(q["a"]), float(q["m"]), frames=4, stopped=stopped)
    return {"ptrans": (float(r["right"][-1]), 0.0), "expected": (r["expected"], 0.0), "norm": (abs(r["norm"] - 1), 0.0)}


def _packet_exact(f, key):
    if key != "ptrans":
        return None
    q = {**FIELDS_PACKET, **f}
    return float(S.barrier_exact([float(q["E"])], float(q["V0"]), float(q["a"]), float(q["m"]))[0])


_LBL = {"a": ("a (nm)", "a (nm)"), "V0": ("V₀ (eV)", "V₀ (eV)"), "m": ("m (mₑ)", "m (mₑ)"), "hw": ("ħω (eV)", "ħω (eV)"), "b": ("b (nm)", "b (nm)"),
        "alpha": ("α (1/nm)", "α (1/nm)"), "F": ("F (eV/nm)", "F (eV/nm)"), "E": ("E (eV)", "E (eV)"), "w": ("w (nm)", "w (nm)"), "sigma": ("σ (nm)", "σ (nm)")}
_BOUND_Q = (("e0", ("Taban düzeyi E₀", "Ground level E₀"), "eV"), ("e1", ("İlk uyarılmış düzey E₁", "First excited level E₁"), "eV"),
            ("de", ("E₁ − E₀", "E₁ − E₀"), "eV"))
_BOUND_METHOD = ("−(ħ²/2m)ψ″ + Vψ = Eψ, üç noktalı sonlu farklarla 4000 ve 8001 iç noktalı iki ızgarada (uçlarda ψ = 0), en düşük "
                 "özdeğerler SciPy'nin eigh_tridiagonal'ı ile; iki ızgaranın sonuçları Richardson ile birleştirilir (hata h⁴). Her noktanın "
                 "potansiyeli hücresinin ortalamasıdır. Sonuç kesindir (rastgele sayı yok); hata sütunu sıfırdır.",
                 "−(ħ²/2m)ψ″ + Vψ = Eψ with three-point finite differences on two grids of 4000 and 8001 inner points (ψ = 0 at the ends), the "
                 "lowest eigenvalues by SciPy's eigh_tridiagonal; the two grids are combined by Richardson extrapolation (error h⁴). The "
                 "potential of each point is the average over its cell. The result is deterministic (no random numbers); the error column is zero.")
_BOUND_SOURCES = ("D.J. Griffiths, D.F. Schroeter, Introduction to Quantum Mechanics, 3rd ed. (2018), ch. 2",
                  "L.F. Richardson, Phil. Trans. R. Soc. A 226, 299 (1927)", "CODATA 2018 (SciPy): ħ²/(2mₑ)")
_BOUND_DEFAULTS = {"infinite": {"field": "a", "start": 0.5, "stop": 5.0, "step": 0.5}, "finite": {"field": "V0", "start": 0.5, "stop": 5.0, "step": 0.5},
                   "harmonic": {"field": "hw", "start": 0.1, "stop": 1.0, "step": 0.1}, "double": {"field": "V0", "start": 0.1, "stop": 0.6, "step": 0.05},
                   "morse": {"field": "alpha", "start": 10.0, "stop": 30.0, "step": 2.0}, "linear": {"field": "F", "start": 0.2, "stop": 2.0, "step": 0.2}}

STUDIES = {("bound", k): Study(quantities=_BOUND_Q, measure=_bound_measure(k), method=_BOUND_METHOD, sources=_BOUND_SOURCES,
                               exact=_bound_exact(k), analyse=_bound_analyse(k), numeric=tuple(n for n, *_r in PARAMS[k]) + ("m",),
                               labels={n: _LBL[n] for n in tuple(n for n, *_r in PARAMS[k]) + ("m",)},
                               defaults={**_BOUND_DEFAULTS[k], "repeats": 1})
           for k in BOUND_KINDS}
STUDIES[("tunnel", "barrier")] = Study(
    quantities=(("T", ("Geçiş olasılığı T", "Transmission T"), ""), ("R", ("Yansıma olasılığı R", "Reflection R"), "")),
    measure=_barrier_measure,
    method=("Dikdörtgen engel için aktarım matrisi: her bölgede ψ = Ae^(ikx) + Be^(−ikx), sınırlarda ψ ve ψ′ sürekli; T = |t|², R = |r|². "
            "Kesin değer kapalı formülden. Sonuç kesindir; hata sütunu sıfırdır.",
            "Transfer matrices for a rectangular barrier: ψ = Ae^(ikx) + Be^(−ikx) in each region, ψ and ψ′ continuous at the boundaries; "
            "T = |t|², R = |r|². The exact value from the closed formula. The result is deterministic; the error column is zero."),
    sources=("E. Merzbacher, Quantum Mechanics, 3rd ed. (1998), ch. 6",),
    exact=_barrier_exact, analyse=_barrier_analyse, numeric=("a", "V0", "E", "m"), labels={k: _LBL[k] for k in ("a", "V0", "E", "m")},
    defaults={"field": "a", "start": 0.1, "stop": 1.5, "step": 0.1, "repeats": 1})
STUDIES[("tunnel", "resonant")] = Study(
    quantities=(("er", ("İlk rezonans E_r", "First resonance E_r"), "eV"), ("gamma", ("Rezonans genişliği Γ", "Width of the resonance Γ"), "meV"),
                ("tmax", ("Rezonansta T", "T at the resonance"), "")),
    measure=_resonant_measure,
    method=("Çift engelde aktarım matrisi; T(E) V₀'ın 1,5 katına kadar 8000 noktada taranır, tepe sınırlı en büyükleme ile bulunur, Γ "
            "tepenin yarı yüksekliğindeki genişliktir (Brent). Simetrik çift engelde rezonansta T = 1 olmalıdır.",
            "Transfer matrices for the double barrier; T(E) is scanned at 8000 points up to 1.5 V₀, the peak found by bounded maximisation, Γ "
            "is the full width at half the peak (Brent). At a resonance of a symmetric double barrier T should be 1."),
    sources=("R. Tsu, L. Esaki, Appl. Phys. Lett. 22, 562 (1973)", "G. Breit, E. Wigner, Phys. Rev. 49, 519 (1936)"),
    exact=_resonant_exact, numeric=("a", "w", "V0", "m"), labels={k: _LBL[k] for k in ("a", "w", "V0", "m")},
    defaults={"field": "a", "start": 1.0, "stop": 4.0, "step": 0.5, "repeats": 1})
STUDIES[("tunnel", "packet")] = Study(
    quantities=(("ptrans", ("Geçen olasılık", "Transmitted probability"), ""), ("expected", ("∫T(E)|φ(E)|²", "∫T(E)|φ(E)|²"), ""),
                ("norm", ("|∫|ψ|² − 1|", "|∫|ψ|² − 1|"), "")),
    measure=_packet_measure,
    method=("Gauss paketi Crank–Nicolson ile (birim dönüşümlü, Δt²) ilerletilir, ızgara adımı min(0,1/k₀, a/10, σ/10); geçen olasılık "
            "engelin sağındaki ∫|ψ|². Beklenen değer T(E)'nin paketin enerji dağılımıyla ortalaması; 'kesin' sütunu T(E₀)'dır.",
            "The Gaussian packet is moved by Crank–Nicolson (unitary, Δt²) on a grid step of min(0.1/k₀, a/10, σ/10); the transmitted "
            "probability is ∫|ψ|² right of the barrier. The expected value is T(E) averaged over the packet's energies; the 'exact' column is T(E₀)."),
    sources=("J. Crank, P. Nicolson, Proc. Camb. Phil. Soc. 43, 50 (1947)", "A. Goldberg, H.M. Schey, J.L. Schwartz, Am. J. Phys. 35, 177 (1967)"),
    exact=_packet_exact, numeric=("sigma", "E", "V0", "a", "m"), labels={k: _LBL[k] for k in ("sigma", "E", "V0", "a", "m")},
    defaults={"field": "sigma", "start": 2.0, "stop": 10.0, "step": 2.0, "repeats": 1})

DEFAULT_FIELDS = {**{("bound", k): FIELDS_BOUND[k] for k in BOUND_KINDS}, ("tunnel", "barrier"): FIELDS_BARRIER,
                  ("tunnel", "resonant"): FIELDS_RESONANT, ("tunnel", "packet"): FIELDS_PACKET}
