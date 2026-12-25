"""Research mode of the Statistical Physics Lab (lab_common.research): what each experiment offers, without the window, so
that a study runs the same from the window and from the command line (launch_stat_lab.py --research input.json).

Ising, lattice at one temperature: <e>, <|m|>, c, chi and the Binder cumulant U4 over a sweep of T (or H, L, sweeps), with L
as a series for finite-size scaling. analyse() then finds where the U4 curves of successive L cross (an estimate of T_c,
K. Binder, Z. Phys. B 43, 119 (1981)) and fits <|m|> and chi at the exact T_c against L (m ∝ L^(−β/ν), chi ∝ L^(γ/ν); exact
2D Ising values β/ν = 1/8, γ/ν = 7/4)."""
from __future__ import annotations

import math

import numpy as np

from lab_common.research import COLOURS, Study, svg_chart
from stat_lab import ising as I

FIELDS_LATTICE = {"L": "32", "T": "2.269", "H": "0", "algo": "sw", "sweeps": "4000"}


def _measure_lattice(f, seed, stopped):
    L, T, h = int(float(f["L"])), float(f["T"]), float(f.get("H", 0) or 0)
    sweeps, algo = int(float(f["sweeps"])), f.get("algo", "metropolis")
    if not 2 <= L <= 256 or T <= 0 or sweeps < 20:
        raise ValueError(f"L = {L}, T = {T}, sweeps = {sweeps} out of range")
    if algo == "wolff" and h != 0:
        raise ValueError("the Wolff cluster algorithm works only at H = 0")
    r = I.run(L, T, sweeps, h=h, algorithm=algo, seed=seed, stopped=stopped)[0].results()
    return {k: r[k] for k in ("e", "m", "c", "chi", "u4")}


def _exact_lattice(f, key):
    if float(f.get("H", 0) or 0) != 0:
        return None
    T = float(f["T"])
    return {"e": lambda: float(I.onsager_energy(T)), "m": lambda: float(I.yang_magnetisation(T)), "c": lambda: float(I.onsager_heat(T))}.get(key, lambda: None)()


def crossings(rows):
    """Where the U4 curves of successive L cross: [(L1, L2, T*, error)]. At the first change of sign of the difference
    d(T) = U4(L1) − U4(L2), a weighted straight line through d at the two bracketing temperatures and one more on each side
    (where the sweep has them) gives T* as its zero; the error from the line's covariance, widened by the scatter about the
    line when that is larger. With more than two points one unlucky point (or a finely spaced pair, as with the extra point
    at T_c) cannot move the crossing far, and its error is not made small by it."""
    by = {}
    for r in rows:
        by.setdefault(r["series"], []).append(r)
    ls = sorted(k for k in by if k is not None)
    out = []
    for a, b in zip(ls, ls[1:]):
        A = {r["x"]: r for r in by[a]}
        B = {r["x"]: r for r in by[b]}
        xs = sorted(set(A) & set(B))
        d = [(x, A[x]["u4"] - B[x]["u4"], math.hypot(A[x]["u4_err"], B[x]["u4_err"])) for x in xs]
        d = [p for p in d if math.isfinite(p[1])]
        for i in range(len(d) - 1):
            d0, d1 = d[i][1], d[i + 1][1]
            if not (d0 == 0 or d0 * d1 < 0) or d0 == d1:
                continue
            win = d[max(0, i - 1):min(len(d), i + 3)]
            x = np.array([p[0] for p in win])
            y = np.array([p[1] for p in win])
            e = np.array([p[2] if math.isfinite(p[2]) and p[2] > 0 else 1.0 for p in win])
            w = 1 / e ** 2
            xm = float((w * x).sum() / w.sum())
            u = x - xm
            sa = float(w.sum())
            suu = float((w * u * u).sum())
            if suu <= 0:
                continue
            c0 = float((w * y).sum() / sa)              # value at xm
            c1 = float((w * u * y).sum() / suu)         # slope
            if c1 == 0:
                continue
            va, vb = 1 / sa, 1 / suu
            if len(win) > 2:
                chi2 = float((w * (y - c0 - c1 * u) ** 2).sum()) / (len(win) - 2)
                va, vb = va * max(chi2, 1.0), vb * max(chi2, 1.0)
            t = xm - c0 / c1
            err = math.sqrt(va / c1 ** 2 + (c0 / c1 ** 2) ** 2 * vb)
            out.append((a, b, t, err))
            break
    return out


def at_tc(rows, key, how=None):
    """<key> of each L at the exact T_c: [(L, value, error)]. A point measured at T_c itself (within 1e-6) is taken as it is;
    otherwise a quadratic through the three grid temperatures nearest to T_c (Lagrange), since chi and <|m|> are strongly
    curved there and a straight line between two points is biased (for L = 32 by several standard errors at a step of 0.02);
    a straight line only where the sweep has two points. The error is carried through the interpolation weights. how, a
    list, gets one entry per L: "direct", "quadratic" or "linear"."""
    by = {}
    for r in rows:
        by.setdefault(r["series"], []).append(r)
    out = []
    for L, g in sorted((k, v) for k, v in by.items() if k is not None):
        g = [r for r in sorted(g, key=lambda r: r["x"]) if math.isfinite(r[key])]
        if len(g) < 2 or not g[0]["x"] <= I.TC <= g[-1]["x"]:
            continue
        hit = [r for r in g if abs(r["x"] - I.TC) <= 1e-6]
        if hit:
            out.append((float(L), hit[0][key], hit[0][key + "_err"]))
            if how is not None:
                how.append("direct")
            continue
        near = sorted(g, key=lambda r: abs(r["x"] - I.TC))[:3]
        near = sorted(near, key=lambda r: r["x"])
        if len(near) == 3 and not near[0]["x"] <= I.TC <= near[-1]["x"]:
            near = near[:2] if near[1]["x"] >= I.TC else near[1:]
        xs = [r["x"] for r in near]
        w = []
        for i, xi in enumerate(xs):
            c = 1.0
            for j, xj in enumerate(xs):
                if j != i:
                    c *= (I.TC - xj) / (xi - xj)
            w.append(c)
        val = sum(wi * r[key] for wi, r in zip(w, near))
        err = math.sqrt(sum((wi * r[key + "_err"]) ** 2 for wi, r in zip(w, near)))
        out.append((float(L), val, err))
        if how is not None:
            how.append("quadratic" if len(near) == 3 else "linear")
    return out


def power_fit(pts):
    """Weighted straight line through (ln L, ln y): slope and its error."""
    if len(pts) < 2:
        return math.nan, math.nan
    x = np.log([p[0] for p in pts])
    y = np.log([p[1] for p in pts])
    s = np.array([max(p[2] / p[1], 1e-6) for p in pts])
    w = 1 / s ** 2
    W, X, Y = w.sum(), (w * x).sum(), (w * y).sum()
    XX, XY = (w * x * x).sum(), (w * x * y).sum()
    den = W * XX - X * X
    if den <= 0:
        return math.nan, math.nan
    slope = (W * XY - X * Y) / den
    err = math.sqrt(W / den)
    if len(pts) > 2:                                  # widen by the scatter of the points about the line when it is larger
        r = y - (slope * x + (Y - slope * X) / W)
        chi2 = float((w * r * r).sum()) / (len(pts) - 2)
        err *= math.sqrt(max(chi2, 1.0))
    return float(slope), float(err)


def _analyse_lattice(spec, rows, lang):
    tr = lang == "tr"
    sw, se = spec["sweep"]["field"], (spec.get("series") or {}).get("field")
    if sw != "T" or se != "L":
        return [], []
    lines, charts = [], []
    cr = crossings(rows)
    for a, b, t, e in cr:
        lines.append((f"U₄ eğrileri L = {a:g} ve {b:g} için T* = {t:.4f} ± {e:.4f}'te kesişir ({(t - I.TC) / e if e > 0 else 0:+.1f} σ, T_c = {I.TC:.4f})" if tr else
                      f"The U₄ curves of L = {a:g} and {b:g} cross at T* = {t:.4f} ± {e:.4f} ({(t - I.TC) / e if e > 0 else 0:+.1f} σ from T_c = {I.TC:.4f})"))
    if not cr:
        lines.append("U₄ eğrileri taranan aralıkta kesişmiyor; aralığı T_c çevresine alın." if tr else
                     "The U₄ curves do not cross in the swept range; put the range around T_c.")
    how = []
    for key, name, exact in (("m", "β/ν", 0.125), ("chi", "γ/ν", 1.75)):
        pts = at_tc(rows, key, how)
        k, e = power_fit(pts)
        if math.isfinite(k):
            val = -k if key == "m" else k
            lines.append((f"{name} = {val:.4f} ± {e:.4f} (T_c'de {len(pts)} L ile kuvvet yasası uydurması; kesin {exact:g}, {(val - exact) / e if e > 0 else 0:+.1f} σ)" if tr else
                          f"{name} = {val:.4f} ± {e:.4f} (power law fitted at T_c over {len(pts)} sizes; exact {exact:g}, {(val - exact) / e if e > 0 else 0:+.1f} σ)"))
    if how:
        if all(h == "direct" for h in how):
            lines.append("⟨|m|⟩ ve χ doğrudan T_c'de ölçüldü." if tr else "⟨|m|⟩ and χ were measured at T_c itself.")
        else:
            kind = ("en yakın üç sıcaklıktan geçen ikinci dereceden eğriyle" if "quadratic" in how else "en yakın iki sıcaklık arasında doğruyla") if tr else \
                   ("by a quadratic through the three nearest temperatures" if "quadratic" in how else "by a straight line between the two nearest temperatures")
            lines.append((f"⟨|m|⟩ ve χ'nin T_c'deki değeri ara değerle bulundu ({kind}); χ T_c'de çok eğri olduğundan bu küçük bir kayma bırakabilir. "
                          f"Kaymasız değer için taramaya T = {I.TC:.6f} ekleyin (taranan değerler listesiyle)." if tr else
                          f"⟨|m|⟩ and χ at T_c are interpolated ({kind}); χ is strongly curved at T_c, so this can leave a small bias. "
                          f"For an unbiased value add T = {I.TC:.6f} to the sweep (with a list of values)."))
    # U4 against T with the crossings, and ln <|m|>(T_c) against ln L
    series = sorted({r["series"] for r in rows if r["series"] is not None})
    ln = []
    for j, L in enumerate(series):
        g = sorted((r for r in rows if r["series"] == L), key=lambda r: r["x"])
        ln.append((f"L = {L:g}", [r["x"] for r in g], [r["u4"] for r in g], [r["u4_err"] for r in g], COLOURS[j % len(COLOURS)], False))
    if ln:
        xs = [r["x"] for r in rows]
        ln.append(("T_c", [I.TC, I.TC], [min(r["u4"] for r in rows), max(r["u4"] for r in rows)], None, "#111827", True))
        charts.append(("analysis_binder_crossing.svg", svg_chart("Binder U₄", "T", "U₄", ln)))
        del xs
    pts = at_tc(rows, "m")
    if len(pts) >= 2:
        k, _e = power_fit(pts)
        lx = [math.log(p[0]) for p in pts]
        ly = [math.log(p[1]) for p in pts]
        ey = [p[2] / p[1] for p in pts]
        b0 = float(np.mean(ly) - k * np.mean(lx))
        charts.append(("analysis_magnetisation_at_tc.svg",
                       svg_chart("ln⟨|m|⟩ (T_c)", "ln L", "ln⟨|m|⟩", [("Monte Carlo", lx, ly, ey, COLOURS[0], False),
                                                                     (f"−β/ν = {k:.3f}", lx, [b0 + k * v for v in lx], None, COLOURS[3], True),
                                                                     ("−1/8", lx, [b0 + k * np.mean(lx) - 0.125 * (v - np.mean(lx)) for v in lx], None, "#111827", True)])))
    return lines, charts


ALGORITHMS = {
    "metropolis": (("Metropolis Monte Carlo (dama tahtası güncellemesi; tek L'de birbirine komşu olmayan güncelleme sınıfları)",
                    "Metropolis Monte Carlo (checkerboard update; for odd L update classes with no neighbours inside a class)"),
                   "N. Metropolis, A.W. Rosenbluth, M.N. Rosenbluth, A.H. Teller, E. Teller, J. Chem. Phys. 21, 1087 (1953)"),
    "wolff": (("Wolff tek küme Monte Carlo", "Wolff single-cluster Monte Carlo"), "U. Wolff, Phys. Rev. Lett. 62, 361 (1989)"),
    "sw": (("Swendsen–Wang küme Monte Carlo", "Swendsen–Wang cluster Monte Carlo"),
           "R.H. Swendsen, J.-S. Wang, Phys. Rev. Lett. 58, 86 (1987)"),
}


def _extra_lattice(spec):
    """The exact T_c as an extra point when T is swept across it with L as a series, so that <|m|> and chi at T_c are measured
    there and not interpolated."""
    if spec["sweep"].get("field") != "T" or (spec.get("series") or {}).get("field") != "L":
        return []
    sw = {k: v for k, v in spec["sweep"].items() if k != "extra"}
    from lab_common.research import grid
    vals = grid({"sweep": sw})
    return [float(I.TC)] if vals[0] < I.TC < vals[-1] and all(abs(v - I.TC) > 1e-6 for v in vals) else []


def _algorithm(fields):
    a = str(fields.get("algo", "metropolis") or "metropolis")
    return ALGORITHMS.get(a, ALGORITHMS["metropolis"])


def _method_lattice(fields):
    (tr, en), _ref = _algorithm(fields)
    return ("Kare örgüde en yakın komşu Ising modeli (J = 1, k_B = 1), kenarları dolanan L×L örgü. Her noktada önce ölçülen taramaların "
            f"beşte biri kadar denge taraması, sonra {tr} ile ölçüm. ⟨e⟩, ⟨|m|⟩, c = N var(e)/T², χ = N var(|m|)/T ve "
            "U₄ = 1 − ⟨m⁴⟩/(3⟨m²⟩²) bütün seriden; hataları seriyi 20 bloğa bölen jackknife ile, ortalamalarınki en az √(2τ var/n) "
            "(τ: Sokal penceresiyle ölçülen bütünleşik özilinti süresi).",
            "Nearest-neighbour Ising model on a square lattice (J = 1, k_B = 1), periodic L×L lattice. At each point first a fifth of the "
            f"measured sweeps to equilibrate, then measurement with {en}. ⟨e⟩, ⟨|m|⟩, c = N var(e)/T², χ = N var(|m|)/T and "
            "U₄ = 1 − ⟨m⁴⟩/(3⟨m²⟩²) from the whole series; their errors by a jackknife over 20 blocks of the series, those of the means "
            "at least √(2τ var/n) (τ: integrated autocorrelation time with Sokal's window).")


def _sources_lattice(fields):
    _names, ref = _algorithm(fields)
    return ("L. Onsager, Phys. Rev. 65, 117 (1944)", "C.N. Yang, Phys. Rev. 85, 808 (1952)", ref,
            "A.D. Sokal, Monte Carlo methods in statistical mechanics: foundations and new algorithms, Cargèse lectures (1996), in Functional Integration, Plenum (1997): integrated autocorrelation time",
            "K. Binder, Z. Phys. B 43, 119 (1981)", "G. Kamieniarz, H.W.J. Blöte, J. Phys. A 26, 201 (1993): U₄* ≈ 0.611")


STUDIES = {
    ("ising", "lattice"): Study(
        quantities=(("e", ("Enerji/spin ⟨e⟩", "Energy per spin ⟨e⟩"), "J"), ("m", ("Mıknatıslanma/spin ⟨|m|⟩", "Magnetisation per spin ⟨|m|⟩"), ""),
                    ("c", ("Isı sığası/spin c", "Heat capacity per spin c"), "k_B"), ("chi", ("Alınganlık/spin χ", "Susceptibility per spin χ"), "1/J"),
                    ("u4", ("Binder kümülantı U₄", "Binder cumulant U₄"), "")),
        measure=_measure_lattice,
        method=_method_lattice,
        sources=_sources_lattice,
        exact=_exact_lattice, analyse=_analyse_lattice, extra=_extra_lattice, numeric=("T", "H", "L", "sweeps"),
        labels={"T": ("T", "T"), "H": ("H", "H"), "L": ("L", "L"), "sweeps": ("tarama", "sweeps")},
        defaults={"field": "T", "start": 2.15, "stop": 2.4, "step": 0.025, "series": "L", "values": "8, 16, 32", "repeats": 4,
                  "fields": {"algo": "sw", "sweeps": "4000"}}),
}
DEFAULT_FIELDS = {("ising", "lattice"): FIELDS_LATTICE}
