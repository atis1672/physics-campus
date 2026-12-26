"""Research mode of the Solid State Physics Lab (lab_common.research): what each experiment offers, without the window, so that a
study runs the same from the window and from the command line (launch_solid_lab.py --research input.json).

Monatomic chain: the highest frequency and the speed of sound (analyse() fits ln ν_max against ln of the swept field: M^(−1/2),
K^(1/2)). Diatomic chain: both edges of the gap and the optical frequency at k = 0. Kronig–Penney: the first band and the first two
gaps next to the nearly free estimate. Graphene: the Fermi velocity from the slope at K and the bandwidth. SSH: the gap and the
energy of the state nearest zero in the open chain (it falls as (t₁/t₂)^N in the topological phase). Everything is deterministic."""
from __future__ import annotations

import math

import numpy as np

from lab_common.research import COLOURS, Study, svg_chart
from solid_lab import bands as B
from solid_lab import phonon as P

FIELDS_MONO = {"K": "10", "M": "40", "a": "0.5", "kf": "0.3"}
FIELDS_DIATOMIC = {"M": "22.99", "M2": "35.45", "K": "15", "a": "0.564", "kf": "0.3", "branch": "acoustic"}
FIELDS_FINITE = {"K": "10", "M": "40", "n": "24", "j": "3"}
FIELDS_KP = {"a": "1", "b": "0.2", "V0": "2", "m": "1", "kf": "0.5"}
FIELDS_GRAPHENE = {"t": "2.8", "acc": "0.142"}
FIELDS_SSH = {"t1": "0.5", "t2": "1", "cells": "20"}


def _f(f, base, *names):
    q = {**base, **f}
    return [float(q[n]) for n in names]


def _slope(xs, ys):
    x, y = np.log(xs), np.log(ys)
    k, c = np.polyfit(x, y, 1)
    return float(k), float(c)


def _measure_mono(f, seed, stopped):
    K, M, a = _f(f, FIELDS_MONO, "K", "M", "a")
    ks = np.linspace(0, math.pi / a, 201)
    return {"numax": (float(P.dispersion(ks, a, K, [M]).max()) / (2 * math.pi), 0.0), "v": (P.sound_speed(a, K, M), 0.0)}


def _exact_mono(f, key):
    K, M, a = _f(f, FIELDS_MONO, "K", "M", "a")
    return {"numax": 2 * P.omega_scale(K, M) / (2 * math.pi), "v": P.sound_speed(a, K, M)}.get(key)


def _analyse_mono(spec, rows, lang):
    tr = lang == "tr"
    field = (spec.get("sweep") or {}).get("field")
    sub = [r for r in rows if r["x"] > 0 and r["numax"] > 0]
    if len(sub) < 3 or field not in ("K", "M"):
        return [], []
    k, _c = _slope([r["x"] for r in sub], [r["numax"] for r in sub])
    want = 0.5 if field == "K" else -0.5
    lines = [(f"ln ν_max ile ln {field} eğimi = {k:.6f}; kesin {want:+.1f}" if tr else f"slope of ln ν_max against ln {field} = {k:.6f}; exact {want:+.1f}")]
    x = [math.log(r["x"]) for r in sub]
    return lines, [("analysis_power.svg", svg_chart("ln ν_max", f"ln {field}", "ln ν_max", [("ν_max", x, [math.log(r["numax"]) for r in sub], None, COLOURS[0], False)]))]


def _measure_diatomic(f, seed, stopped):
    M1, M2, K, a = _f(f, FIELDS_DIATOMIC, "M", "M2", "K", "a")
    d = P.dispersion([math.pi / a, 0.0], a, K, [M1, M2]) / (2 * math.pi)
    return {"ac": (float(d[0, 0]), 0.0), "op": (float(d[0, 1]), 0.0), "gap": (float(d[0, 1] - d[0, 0]), 0.0), "op0": (float(d[1, 1]), 0.0)}


def _exact_diatomic(f, key):
    M1, M2, K, a = _f(f, FIELDS_DIATOMIC, "M", "M2", "K", "a")
    g = (lambda x: math.sqrt(x) * 1e-12 / (2 * math.pi))  # noqa: E731
    ac, op = g(2 * K / (max(M1, M2) * P.U)), g(2 * K / (min(M1, M2) * P.U))
    return {"ac": ac, "op": op, "gap": op - ac, "op0": g(2 * K * (1 / (M1 * P.U) + 1 / (M2 * P.U)))}.get(key)


def _measure_finite(f, seed, stopped):
    K, M, n, j = _f(f, FIELDS_FINITE, "K", "M", "n", "j")
    w, _v = P.finite_modes(int(n), K, M)
    return {"nuj": (float(w[int(j) - 1]) / (2 * math.pi), 0.0), "nu1": (float(w[0]) / (2 * math.pi), 0.0)}


def _exact_finite(f, key):
    K, M, n, j = _f(f, FIELDS_FINITE, "K", "M", "n", "j")
    ex = P.finite_exact(int(n), K, M) / (2 * math.pi)
    return {"nuj": float(ex[int(j) - 1]), "nu1": float(ex[0])}.get(key)


def _measure_kp(f, seed, stopped):
    a, b, v0, m = _f(f, FIELDS_KP, "a", "b", "V0", "m")
    if b >= a:
        raise ValueError("b must be smaller than a")
    pw = B.kp_plane_waves([0.0, math.pi / a], a, b, v0, m, ng=80, nb=3)
    return {"e1": (float(pw[0, 0]), 0.0), "g1": (float(pw[1, 1] - pw[1, 0]), 0.0), "g2": (float(pw[0, 2] - pw[0, 1]), 0.0)}


def _exact_kp(f, key):
    a, b, v0, m = _f(f, FIELDS_KP, "a", "b", "V0", "m")
    e = B.kp_edges(a, b, v0, m)
    return {"e1": e[0][0], "g1": e[1][0] - e[0][1], "g2": e[2][0] - e[1][1]}.get(key)


def _analyse_kp(spec, rows, lang):
    tr = lang == "tr"
    if (spec.get("sweep") or {}).get("field") != "V0":
        return [], []
    q = {**FIELDS_KP, **(spec.get("fields") or {})}
    a, b = float(q["a"]), float(q["b"])
    sub = sorted((r for r in rows if r["x"] > 0), key=lambda r: r["x"])
    if len(sub) < 2:
        return [], []
    lo = sub[0]
    ratio = lo["g1"] / float(B.nfe_gap(1, a, b, lo["x"]))
    lines = [(f"En küçük V₀ = {lo['x']:g} eV'ta ilk aralık / 2|V_G| = {ratio:.4f}: zayıf potansiyelde 1'e yaklaşır" if tr else
              f"At the smallest V₀ = {lo['x']:g} eV, first gap / 2|V_G| = {ratio:.4f}: it tends to 1 for a weak potential")]
    x = [r["x"] for r in sub]
    chart = svg_chart("E_g", "V₀ (eV)", "E_g (eV)", [("E_g", x, [r["g1"] for r in sub], None, COLOURS[0], False),
                                                    ("2|V_G|", x, [float(B.nfe_gap(1, a, b, v)) for v in x], None, "#111827", True)])
    return lines, [("analysis_gap.svg", chart)]


def _measure_graphene(f, seed, stopped):
    t, acc = _f(f, FIELDS_GRAPHENE, "t", "acc")
    _k, _d, _ticks, Kp = B.graphene_path(acc, 10)
    q = 1e-4
    e = B.graphene_bands((Kp + np.array([q, 0]))[None, :], t, acc)[0, 1]
    return {"vf": (float(e / q * B.K.e * 1e-9 / B.K.hbar), 0.0), "w": (float(B.graphene_bands(np.zeros((1, 2)), t, acc)[0, 1] * 2), 0.0)}


def _exact_graphene(f, key):
    t, acc = _f(f, FIELDS_GRAPHENE, "t", "acc")
    return {"vf": B.fermi_velocity(t, acc), "w": 6 * t}.get(key)


def _measure_ssh(f, seed, stopped):
    t1, t2, n = _f(f, FIELDS_SSH, "t1", "t2", "cells")
    w, _v = B.ssh_finite(int(n), t1, t2)
    return {"gap": (2 * abs(t1 - t2), 0.0), "e0": (float(np.min(np.abs(w))), 0.0)}


def _analyse_ssh(spec, rows, lang):
    tr = lang == "tr"
    if (spec.get("sweep") or {}).get("field") != "cells":
        return [], []
    q = {**FIELDS_SSH, **(spec.get("fields") or {})}
    t1, t2 = float(q["t1"]), float(q["t2"])
    sub = [r for r in rows if r["e0"] > 1e-14]
    if len(sub) < 3 or t1 >= t2:
        return [], []
    x = np.array([r["x"] for r in sub])
    y = np.log([r["e0"] for r in sub])
    k, _c = np.polyfit(x, y, 1)
    lines = [(f"ln|E₀| ile N'nin eğimi = {k:.5f}; ln(t₁/t₂) = {math.log(t1 / t2):.5f}" if tr else f"slope of ln|E₀| against N = {k:.5f}; ln(t₁/t₂) = {math.log(t1 / t2):.5f}")]
    return lines, [("analysis_edge.svg", svg_chart("ln|E₀|", "N", "ln|E₀|", [("|E₀|", list(x), list(y), None, COLOURS[0], False)]))]


_DET = (" Sonuç kesindir (rastgele sayı yok); hata sütunu sıfırdır.", " The result is deterministic (no random numbers); the error column is zero.")


def _m(tr, en):
    return (tr + _DET[0], en + _DET[1])


STUDIES = {
    ("phonon", "mono"): Study(
        quantities=(("numax", ("En yüksek frekans ν_max", "Highest frequency ν_max"), "THz"), ("v", ("Ses hızı", "Speed of sound"), "m/s")),
        measure=_measure_mono,
        method=_m("Tek atomlu zincirin dinamik matrisinin özdeğerleri 0 ≤ k ≤ π/a arasında 201 noktada; ses hızı a√(K/M). Kesin değer 2√(K/M)/2π.",
                  "Eigenvalues of the dynamical matrix of the monatomic chain at 201 points for 0 ≤ k ≤ π/a; the speed of sound a√(K/M). The exact value 2√(K/M)/2π."),
        sources=("N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), ch. 22", "CODATA 2018 (SciPy): u"),
        exact=_exact_mono, analyse=_analyse_mono, numeric=("M", "K", "a"), labels={"M": ("M (u)", "M (u)"), "K": ("K (N/m)", "K (N/m)"), "a": ("a (nm)", "a (nm)")},
        defaults={"field": "M", "start": 10, "stop": 200, "step": 10, "repeats": 1}),
    ("phonon", "diatomic"): Study(
        quantities=(("ac", ("Akustik dalın tepesi", "Top of the acoustic branch"), "THz"), ("op", ("Optik dalın dibi", "Bottom of the optical branch"), "THz"),
                    ("gap", ("Aralık", "Gap"), "THz"), ("op0", ("Optik dal, k = 0", "Optical branch at k = 0"), "THz")),
        measure=_measure_diatomic,
        method=_m("İki atomlu zincirin 2×2 dinamik matrisinin özdeğerleri k = π/a ve k = 0'da; kesin değerler √(2K/M) ve √(2K(1/M₁ + 1/M₂)).",
                  "Eigenvalues of the 2×2 dynamical matrix of the diatomic chain at k = π/a and k = 0; the exact values √(2K/M) and √(2K(1/M₁ + 1/M₂))."),
        sources=("N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), ch. 22",),
        exact=_exact_diatomic, numeric=("M2", "M", "K"), labels={"M2": ("M₂ (u)", "M₂ (u)"), "M": ("M₁ (u)", "M₁ (u)"), "K": ("K (N/m)", "K (N/m)")},
        defaults={"field": "M2", "start": 25, "stop": 80, "step": 5, "repeats": 1}),
    ("phonon", "finite"): Study(
        quantities=(("nuj", ("Kip j'nin frekansı", "Frequency of mode j"), "THz"), ("nu1", ("En düşük kip", "Lowest mode"), "THz")),
        measure=_measure_finite,
        method=_m("Duvarlar arasında n kütlenin üç köşegenli matrisinin özdeğerleri; kesin 2√(K/M) sin(jπ/(2(n+1))).",
                  "Eigenvalues of the tridiagonal matrix of n masses between walls; exact 2√(K/M) sin(jπ/(2(n+1)))."),
        sources=("N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), ch. 22",),
        exact=_exact_finite, numeric=("n", "j"), labels={"n": ("n", "n"), "j": ("j", "j")},
        defaults={"field": "n", "start": 4, "stop": 64, "step": 4, "repeats": 1}),
    ("bands", "kp"): Study(
        quantities=(("e1", ("İlk bandın dibi", "Bottom of the first band"), "eV"), ("g1", ("İlk aralık", "First gap"), "eV"), ("g2", ("İkinci aralık", "Second gap"), "eV")),
        measure=_measure_kp,
        method=_m("Kronig–Penney zinciri 161 düzlem dalgayla, k = 0 ve π/a'da; kesin değerler cos(ka) = f(E) koşulunun kökleri (Brent).",
                  "The Kronig–Penney chain with 161 plane waves at k = 0 and π/a; the exact values are roots of cos(ka) = f(E) (Brent)."),
        sources=("R. de L. Kronig, W.G. Penney, Proc. R. Soc. A 130, 499 (1931)",),
        exact=_exact_kp, analyse=_analyse_kp, numeric=("V0", "b", "a", "m"), labels={"V0": ("V₀ (eV)", "V₀ (eV)"), "b": ("b (nm)", "b (nm)"), "a": ("a (nm)", "a (nm)"), "m": ("m (mₑ)", "m (mₑ)")},
        defaults={"field": "V0", "start": 0.25, "stop": 4.0, "step": 0.25, "repeats": 1}),
    ("bands", "graphene"): Study(
        quantities=(("vf", ("Fermi hızı v_F", "Fermi velocity v_F"), "m/s"), ("w", ("Bant genişliği", "Bandwidth"), "eV")),
        measure=_measure_graphene,
        method=_m("Grafenin 2×2 sıkı bağ Hamilton matrisi; v_F K'dan 10⁻⁴ nm⁻¹ uzaktaki enerjiden, bant genişliği Γ'daki ±3t'den. Kesin 3ta/(2ħ) ve 6t.",
                  "The 2×2 tight-binding Hamiltonian of graphene; v_F from the energy 10⁻⁴ nm⁻¹ from K, the bandwidth from ±3t at Γ. Exact 3ta/(2ħ) and 6t."),
        sources=("P.R. Wallace, Phys. Rev. 71, 622 (1947)", "A.H. Castro Neto et al., Rev. Mod. Phys. 81, 109 (2009)"),
        exact=_exact_graphene, numeric=("t", "acc"), labels={"t": ("t (eV)", "t (eV)"), "acc": ("a_CC (nm)", "a_CC (nm)")},
        defaults={"field": "t", "start": 2.0, "stop": 3.4, "step": 0.2, "repeats": 1}),
    ("bands", "ssh"): Study(
        quantities=(("gap", ("Aralık 2|t₁ − t₂|", "Gap 2|t₁ − t₂|"), ""), ("e0", ("Sıfıra en yakın durum |E|", "State nearest zero |E|"), "")),
        measure=_measure_ssh,
        method=_m("Açık SSH zincirinin üç köşegenli matrisinin özdeğerleri; sıfıra en yakın olanın mutlak değeri.",
                  "Eigenvalues of the tridiagonal matrix of the open SSH chain; the absolute value of the one nearest zero."),
        sources=("W.P. Su, J.R. Schrieffer, A.J. Heeger, Phys. Rev. Lett. 42, 1698 (1979)",),
        analyse=_analyse_ssh, numeric=("cells", "t1", "t2"), labels={"cells": ("N", "N"), "t1": ("t₁", "t₁"), "t2": ("t₂", "t₂")},
        defaults={"field": "cells", "start": 4, "stop": 30, "step": 2, "repeats": 1}),
}

DEFAULT_FIELDS = {("phonon", "mono"): FIELDS_MONO, ("phonon", "diatomic"): FIELDS_DIATOMIC, ("phonon", "finite"): FIELDS_FINITE,
                  ("bands", "kp"): FIELDS_KP, ("bands", "graphene"): FIELDS_GRAPHENE, ("bands", "ssh"): FIELDS_SSH}
