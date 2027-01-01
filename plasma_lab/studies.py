"""Research mode of the Plasma Physics Lab (lab_common.research): what each experiment offers, without the window, so that a study
runs the same from the window and from the command line (launch_plasma_lab.py --research input.json).

Gyration: the cyclotron frequency and Larmor radius against their formulas, and the distance from the exact helix (analyse() fits
its power of the steps per turn: −2 for the Boris scheme). E×B: the drift speed against E/B (analyse() fits the slope against E:
1/B). Grad-B: the drift speed and its ratio to the first-order theory. Magnetic mirror: the bounce period, the turning point and
the change of μ. Debye: λ_D and the shielding charge against Grahame (analyse() fits ln λ_D against ln n₀: −1/2). Cold plasma: both
n² at the chosen frequency against Appleton–Hartree. Two-stream: the growth rate of the PIC run against linear theory. All are
deterministic (the PIC code starts from a quiet lattice)."""
from __future__ import annotations

import math

import numpy as np
from scipy import constants as K

from lab_common.research import COLOURS, Study, svg_chart
from plasma_lab import orbits as O
from plasma_lab import pic as PIC
from plasma_lab import waves as WV

FIELDS_GYRO = {"species": "electron", "W": "1000", "B": "0.01", "pitch": "30", "spp": "64"}
FIELDS_EXB = {"species": "proton", "W": "100", "B": "0.1", "E": "10000"}
FIELDS_GRADB = {"species": "proton", "W": "1000", "B": "0.1", "Lg": "1"}
FIELDS_MIRROR = {"species": "proton", "W": "1000", "B": "1", "L": "0.5", "Rm": "4", "pitch": "60"}
FIELDS_DEBYE = {"n0": "1e16", "T": "2", "phi0": "10"}
FIELDS_COLD = {"ne": "1e18", "B": "0.2", "theta": "60", "wf": "1.5"}
FIELDS_TWO = {"kappa": "0.6124", "np": "10000", "ng": "64", "tend": "50"}


def _q(f, base):
    return {**base, **f}


def _measure_gyro(f, seed, stopped):
    q = _q(f, FIELDS_GYRO)
    r = O.run_gyro(q["species"], float(q["W"]), float(q["B"]), float(q["pitch"]), periods=3.0, steps_per=int(float(q["spp"])))
    return {"fc": (r["omega"] / (2 * math.pi), 0.0), "rl": (r["rl"], 0.0),
            "dev": (float(np.max(np.linalg.norm(r["x"] - r["exact"], axis=1)) / r["rl"]), 0.0)}


def _exact_gyro(f, key):
    q = _q(f, FIELDS_GYRO)
    c, m = O.SPECIES[q["species"]]
    g = O.gyro(c, m, float(q["W"]), float(q["B"]))
    return {"fc": g["omega"] / (2 * math.pi), "rl": g["rl"]}.get(key)


def _fit_power(rows, key):
    sub = [r for r in rows if r["x"] > 0 and r[key] > 0]
    if len(sub) < 3:
        return None
    return float(np.polyfit(np.log([r["x"] for r in sub]), np.log([r[key] for r in sub]), 1)[0]), sub


def _analyse_gyro(spec, rows, lang):
    tr = lang == "tr"
    if (spec.get("sweep") or {}).get("field") != "spp":
        return [], []
    got = _fit_power(rows, "dev")
    if got is None:
        return [], []
    k, sub = got
    lines = [(f"ln(sapma) ile ln(adım/tur) eğimi = {k:.4f}; Boris ikinci mertebe: −2" if tr else f"slope of ln(deviation) against ln(steps per turn) = {k:.4f}; Boris is second order: −2")]
    x = [math.log(r["x"]) for r in sub]
    return lines, [("analysis_order.svg", svg_chart("ln |Δr|/r_L", "ln N", "ln |Δr|/r_L", [("Boris", x, [math.log(r["dev"]) for r in sub], None, COLOURS[0], False)]))]


def _measure_exb(f, seed, stopped):
    q = _q(f, FIELDS_EXB)
    r = O.run_exb(q["species"], float(q["W"]), float(q["B"]), float(q["E"]), periods=6.0)
    return {"vd": (float(O.mean_drift(r["t"], r["x"], r["period"])[0]), 0.0)}


def _exact_exb(f, key):
    q = _q(f, FIELDS_EXB)
    return float(q["E"]) / float(q["B"]) if key == "vd" else None


def _analyse_exb(spec, rows, lang):
    tr = lang == "tr"
    if (spec.get("sweep") or {}).get("field") != "E" or len(rows) < 3:
        return [], []
    q = _q(spec.get("fields") or {}, FIELDS_EXB)
    k = float(np.polyfit([r["x"] for r in rows], [r["vd"] for r in rows], 1)[0])
    lines = [(f"v_d ile E eğimi = {k:.6g} s·V⁻¹·m⁻¹·m/s; 1/B = {1 / float(q['B']):.6g}" if tr else f"slope of v_d against E = {k:.6g}; 1/B = {1 / float(q['B']):.6g}")]
    return lines, []


def _measure_gradb(f, seed, stopped):
    q = _q(f, FIELDS_GRADB)
    r = O.run_gradb(q["species"], float(q["W"]), float(q["B"]), float(q["Lg"]), periods=12.0)
    vd = float(O.mean_drift(r["t"], r["x"], r["period"])[0])
    return {"vd": (vd, 0.0), "ratio": (vd / r["drift"], 0.0), "rlL": (r["rl"] / float(q["Lg"]), 0.0)}


def _exact_gradb(f, key):
    q = _q(f, FIELDS_GRADB)
    c, m = O.SPECIES[q["species"]]
    return {"vd": O.gradb_drift(c, m, float(q["W"]), float(q["B"]), float(q["Lg"])), "ratio": 1.0}.get(key)


def _measure_mirror(f, seed, stopped):
    q = _q(f, FIELDS_MIRROR)
    r = O.run_mirror(q["species"], float(q["W"]), float(q["B"]), float(q["L"]), float(q["Rm"]), float(q["pitch"]), bounces=2.0)
    if r["escaped"]:
        return {"tb": (float("nan"), 0.0), "zt": (float("nan"), 0.0), "dmu": (float("nan"), 0.0), "trapped": (0.0, 0.0)}
    tb, zt = O.bounce(r["t"], r["x"][:, 2])
    return {"tb": (tb, 0.0), "zt": (zt, 0.0), "dmu": (float(np.max(np.abs(r["mu"] / r["mu"][0] - 1))), 0.0), "trapped": (1.0, 0.0)}


def _exact_mirror(f, key):
    q = _q(f, FIELDS_MIRROR)
    c, m = O.SPECIES[q["species"]]
    g = O.gyro(c, m, float(q["W"]), float(q["B"]))
    a = math.radians(float(q["pitch"]))
    L, Rm = float(q["L"]), float(q["Rm"])
    trapped = math.sin(a) ** 2 > 1 / Rm
    return {"tb": 2 * math.pi * L / (g["speed"] * math.sin(a)) if trapped else None, "zt": L / math.tan(a) if trapped else None,
            "trapped": 1.0 if trapped else 0.0}.get(key)


def _measure_debye(f, seed, stopped):
    q = _q(f, FIELDS_DEBYE)
    n0, T, phi0 = float(q["n0"]), float(q["T"]), float(q["phi0"])
    x, psi, _it = WV.solve_pb(phi0 / T)
    return {"lam": (WV.debye_length(n0, T) * 1e6, 0.0), "sigma": (WV.shielding_charge(x, psi), 0.0)}


def _exact_debye(f, key):
    q = _q(f, FIELDS_DEBYE)
    n0, T, phi0 = float(q["n0"]), float(q["T"]), float(q["phi0"])
    return {"lam": WV.debye_length(n0, T) * 1e6, "sigma": WV.grahame(phi0 / T)}.get(key)


def _analyse_debye(spec, rows, lang):
    tr = lang == "tr"
    field = (spec.get("sweep") or {}).get("field")
    if field not in ("n0", "T"):
        return [], []
    got = _fit_power(rows, "lam")
    if got is None:
        return [], []
    k, sub = got
    want = -0.5 if field == "n0" else 0.5
    lines = [(f"ln λ_D ile ln {field} eğimi = {k:.6f}; kesin {want:+.1f}" if tr else f"slope of ln λ_D against ln {field} = {k:.6f}; exact {want:+.1f}")]
    return lines, [("analysis_debye.svg", svg_chart("ln λ_D", f"ln {field}", "ln λ_D", [("λ_D", [math.log(r["x"]) for r in sub], [math.log(r["lam"]) for r in sub], None, COLOURS[0], False)]))]


def _cold(q):
    ne, B, th, wf = float(q["ne"]), float(q["B"]), float(q["theta"]), float(q["wf"])
    wp = WV.plasma_frequency(ne)
    return wp, K.e * B / K.m_e, th, wf


def _measure_cold(f, seed, stopped):
    wp, wc, th, wf = _cold(_q(f, FIELDS_COLD))
    g = WV.n2_eigen(wf * wp, wp, wc, th)
    if len(g) != 2:
        return {"n2a": (float("nan"), 0.0), "n2b": (float("nan"), 0.0)}
    return {"n2a": (g[0][0], 0.0), "n2b": (g[1][0], 0.0)}


def _exact_cold(f, key):
    wp, wc, th, wf = _cold(_q(f, FIELDS_COLD))
    a = sorted(float(v) for v in WV.appleton_hartree(wf * wp, wp, wc, th))
    return {"n2a": a[0], "n2b": a[1]}.get(key)


def _measure_two(f, seed, stopped):
    q = _q(f, FIELDS_TWO)
    r = PIC.two_stream(float(q["kappa"]), per_beam=int(float(q["np"])), cells=int(float(q["ng"])), t_end=float(q["tend"]), stopped=stopped)
    if r is None:
        return {"gamma": (float("nan"), 0.0)}
    return {"gamma": (PIC.fit_growth(r["t"], r["e1"])[0], 0.0)}


def _exact_two(f, key):
    q = _q(f, FIELDS_TWO)
    return float(PIC.growth_exact(float(q["kappa"]))) if key == "gamma" else None


_DET = (" Sonuç kesindir (rastgele sayı yok); hata sütunu sıfırdır.", " The result is deterministic (no random numbers); the error column is zero.")


def _m(tr, en):
    return (tr + _DET[0], en + _DET[1])


_ORB = ("F.F. Chen, Introduction to Plasma Physics and Controlled Fusion, 3rd ed. (2016), ch. 2", "C.K. Birdsall, A.B. Langdon, Plasma Physics via Computer Simulation (1991), ch. 4")
_SP = {"W": ("W (eV)", "W (eV)"), "B": ("B (T)", "B (T)")}

STUDIES = {
    ("orbit", "gyro"): Study(
        quantities=(("fc", ("Dönme frekansı f_c", "Cyclotron frequency f_c"), "Hz"), ("rl", ("Larmor yarıçapı", "Larmor radius"), "m"),
                    ("dev", ("Kesin sarmaldan uzaklık / r_L", "Distance from the exact helix / r_L"), "")),
        measure=_measure_gyro,
        method=_m("Göreli Boris itici, üç tur; sapma kesin sarmala göre. Kesin f_c = |q|B/(2πγm), r_L = γmv⊥/(|q|B).",
                  "Relativistic Boris push over three turns; the deviation from the exact helix. Exact f_c = |q|B/(2πγm), r_L = γmv⊥/(|q|B)."),
        sources=_ORB, exact=_exact_gyro, analyse=_analyse_gyro, numeric=("spp", "B", "W", "pitch"),
        labels={**_SP, "spp": ("adım/tur", "steps/turn"), "pitch": ("α (°)", "α (°)")},
        defaults={"field": "spp", "values": [16, 32, 64, 128, 256], "repeats": 1}),
    ("orbit", "exb"): Study(
        quantities=(("vd", ("Sürüklenme hızı", "Drift speed"), "m/s"),),
        measure=_measure_exb,
        method=_m("Göreli Boris itici, altı tur; kılavuz merkezin konumu bir tur üzerinden ortalanır, hızı uyarlanan doğrunun eğiminden. Kesin E/B.",
                  "Relativistic Boris push over six turns; the guiding centre averaged over one turn, its speed from a straight-line fit. Exact E/B."),
        sources=_ORB, exact=_exact_exb, analyse=_analyse_exb, numeric=("E", "B", "W"), labels={**_SP, "E": ("E (V/m)", "E (V/m)")},
        defaults={"field": "E", "start": 2000, "stop": 20000, "step": 2000, "repeats": 1}),
    ("orbit", "gradb"): Study(
        quantities=(("vd", ("Sürüklenme hızı", "Drift speed"), "m/s"), ("ratio", ("Ölçülen / kuram", "Measured / theory"), ""), ("rlL", ("r_L / L", "r_L / L"), "")),
        measure=_measure_gradb,
        method=_m("B = B₀(1 + y/L) içinde göreli Boris itici, on iki tur; birinci mertebe kuram v = γmv⊥²/(2qB₀L).",
                  "Relativistic Boris push in B = B₀(1 + y/L) over twelve turns; first-order theory v = γmv⊥²/(2qB₀L)."),
        sources=_ORB, exact=_exact_gradb, numeric=("Lg", "B", "W"), labels={**_SP, "Lg": ("L (m)", "L (m)")},
        defaults={"field": "Lg", "values": [0.25, 0.5, 1, 2, 4, 8], "repeats": 1}),
    ("orbit", "mirror"): Study(
        quantities=(("tb", ("Zıplama süresi", "Bounce period"), "s"), ("zt", ("Dönüş noktası", "Turning point"), "m"),
                    ("dmu", ("μ'nün en büyük bağıl değişimi", "Largest relative change of μ"), ""), ("trapped", ("Tutuldu mu (1/0)", "Trapped (1/0)"), "")),
        measure=_measure_mirror,
        method=_m("B_z = B₀(1 + z²/L²) şişesinde göreli Boris itici, iki zıplama; kılavuz merkez kuramı: 2πL/v⊥₀, L cot α, sin²α > 1/R_m.",
                  "Relativistic Boris push in the bottle B_z = B₀(1 + z²/L²) over two bounces; guiding-centre theory: 2πL/v⊥₀, L cot α, sin²α > 1/R_m."),
        sources=_ORB, exact=_exact_mirror, numeric=("pitch", "B", "L", "Rm", "W"),
        labels={**_SP, "pitch": ("α (°)", "α (°)"), "L": ("L (m)", "L (m)"), "Rm": ("R_m", "R_m")},
        defaults={"field": "pitch", "start": 20, "stop": 85, "step": 5, "repeats": 1}),
    ("waves", "debye"): Study(
        quantities=(("lam", ("Debye uzunluğu λ_D", "Debye length λ_D"), "μm"), ("sigma", ("Perdeleyen yük σ", "Shielding charge σ"), "ε₀kT/eλ_D")),
        measure=_measure_debye,
        method=_m("ψ'' = sinh ψ sonlu farklar (2000 nokta, plakada sık) ve Newton yöntemiyle; σ yük yoğunluğunun integrali. Kesin Grahame 2 sinh(ψ₀/2).",
                  "ψ'' = sinh ψ by finite differences (2000 points, dense at the plate) and Newton's method; σ as the integral of the charge. Exact Grahame 2 sinh(ψ₀/2)."),
        sources=("F.F. Chen (2016), ch. 1", "D.C. Grahame, Chem. Rev. 41, 441 (1947)"),
        exact=_exact_debye, analyse=_analyse_debye, numeric=("n0", "T", "phi0"),
        labels={"n0": ("n₀ (m⁻³)", "n₀ (m⁻³)"), "T": ("kT (eV)", "kT (eV)"), "phi0": ("φ₀ (V)", "φ₀ (V)")},
        defaults={"field": "n0", "values": [1e14, 1e15, 1e16, 1e17, 1e18, 1e19, 1e20], "repeats": 1}),
    ("waves", "cold"): Study(
        quantities=(("n2a", ("n² (küçük)", "n² (smaller)"), ""), ("n2b", ("n² (büyük)", "n² (larger)"), "")),
        measure=_measure_cold,
        method=_m("Soğuk elektron plazmasının dielektrik tensörü, genelleştirilmiş özdeğer problemi ε·E = n²(I − k̂k̂)·E (SciPy eig). Kesin Appleton–Hartree.",
                  "Dielectric tensor of a cold electron plasma, generalised eigenproblem ε·E = n²(I − k̂k̂)·E (SciPy eig). Exact Appleton–Hartree."),
        sources=("T.H. Stix, Waves in Plasmas (1992), ch. 1–2", "F.F. Chen (2016), ch. 4"),
        exact=_exact_cold, numeric=("wf", "theta", "B", "ne"),
        labels={"wf": ("ω/ω_p", "ω/ω_p"), "theta": ("θ (°)", "θ (°)"), "B": ("B (T)", "B (T)"), "ne": ("n_e (m⁻³)", "n_e (m⁻³)")},
        defaults={"field": "theta", "start": 0, "stop": 90, "step": 10, "repeats": 1}),
    ("waves", "twostream"): Study(
        quantities=(("gamma", ("Büyüme hızı γ", "Growth rate γ"), "ω_p"),),
        measure=_measure_two,
        method=_m("Bir boyutlu elektrostatik PIC (bulut-hücre, FFT, sıçramalı adım, Δt = 0,05/ω_p), sessiz başlangıç; γ birinci kipin ln|E₁| doğrusal "
                  "aşamasından. Kesin γ = √{[√(8κ² + 1) − 2κ² − 1]/2}.",
                  "One-dimensional electrostatic PIC (cloud in cell, FFT, leapfrog, Δt = 0.05/ω_p), quiet start; γ from the linear stage of "
                  "ln|E₁|. Exact γ = √{[√(8κ² + 1) − 2κ² − 1]/2}."),
        sources=("C.K. Birdsall, A.B. Langdon (1991), ch. 2–5", "F.F. Chen (2016), ch. 6"),
        exact=_exact_two, numeric=("kappa", "np", "ng"), labels={"kappa": ("kv₀/ω_p", "kv₀/ω_p"), "np": ("N/demet", "N/beam"), "ng": ("hücre", "cells")},
        defaults={"field": "kappa", "values": [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9], "repeats": 1}),
}

DEFAULT_FIELDS = {("orbit", "gyro"): FIELDS_GYRO, ("orbit", "exb"): FIELDS_EXB, ("orbit", "gradb"): FIELDS_GRADB, ("orbit", "mirror"): FIELDS_MIRROR,
                  ("waves", "debye"): FIELDS_DEBYE, ("waves", "cold"): FIELDS_COLD, ("waves", "twostream"): FIELDS_TWO}
