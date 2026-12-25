"""Research mode of the Statistical Physics Lab (lab_common.research): what each experiment offers, without the window, so
that a study runs the same from the window and from the command line (launch_stat_lab.py --research input.json).

Ising, lattice at one temperature: <e>, <|m|>, c, chi and the Binder cumulant U4 over a sweep of T (or H, L, sweeps), with L
as a series for finite-size scaling. analyse() then finds where the U4 curves of successive L cross (an estimate of T_c,
K. Binder, Z. Phys. B 43, 119 (1981)) and fits <|m|> and chi at the exact T_c against L (m ∝ L^(−β/ν), chi ∝ L^(γ/ν); exact
2D Ising values β/ν = 1/8, γ/ν = 7/4)."""
from __future__ import annotations

import math

import numpy as np

from lab_common.research import COLOURS, Study, grid, svg_chart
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


# ------------------------------------------------------------------------------------------------- random walk and diffusion
FIELDS_WALK = {"dim": "2", "step": "lattice", "steps": "1000", "walkers": "2000"}
FIELDS_RETURN = {"dim": "3", "steps": "1000", "walkers": "20000"}
FIELDS_DIFF = {"bc": "absorbing", "start": "peak", "D": "1", "length": "10", "points": "201", "tend": "2", "dt": "0.001"}


def _walk_par(f):
    d = int(float(f["dim"]))
    kind = "gauss" if f.get("step") == "gauss" else "lattice"
    return d, kind, int(float(f["steps"])), int(float(f["walkers"]))


def _measure_walk(f, seed, stopped):
    from stat_lab import walk as W
    d, kind, n, walkers = _walk_par(f)
    r = W.results(W.walk(d, walkers, n, kind, seed=seed, keep=1, samples=2, stopped=stopped))
    return {"msd": r["msd"], "D": r["D"], "kurt": r["kurt"]}


def _exact_walk(f, key):
    from stat_lab import walk as W
    d, kind, n, _w = _walk_par({**FIELDS_WALK, **f})
    return {"msd": lambda: float(W.msd_exact(n, d, kind)), "D": lambda: W.diffusion_constant(d, kind),
            "kurt": lambda: float(W.kurtosis_exact(n, d, kind))}.get(key, lambda: None)()


def _analyse_walk(spec, rows, lang):
    from stat_lab import walk as W
    tr = lang == "tr"
    if spec["sweep"].get("field") != "steps":
        return [], []
    fields = {**FIELDS_WALK, **{k: str(v) for k, v in spec.get("fields", {}).items()}}
    se = (spec.get("series") or {}).get("field")
    lines, ln = [], []
    groups = sorted({r["series"] for r in rows}, key=lambda v: (v is None, v))
    for j, g in enumerate(groups):
        sub = sorted((r for r in rows if r["series"] == g), key=lambda r: r["x"])
        f = dict(fields)
        if se:
            f[se] = _num_str(g)
        d, kind, _n, _w = _walk_par({**f, "steps": "1"})
        name = (f"{se} = {_num_str(g)}: " if se else "")
        pts = [(r["x"], r["msd"], r["msd_err"]) for r in sub if r["x"] > 0 and r["msd"] > 0]
        k, e = power_fit(pts)
        if math.isfinite(k):
            lines.append((f"{name}log ⟨r²⟩ ile log n'nin eğimi (difüzyon üssü) = {k:.4f} ± {e:.4f}; kesin 1 ({(k - 1) / e if e > 0 else 0:+.1f} σ)" if tr else
                          f"{name}slope of log ⟨r²⟩ against log n (diffusion exponent) = {k:.4f} ± {e:.4f}; exact 1 ({(k - 1) / e if e > 0 else 0:+.1f} σ)"))
        ds = [(r["D"], r["D_err"]) for r in sub if r["D_err"] > 0]
        if ds:
            w = np.array([1 / q[1] ** 2 for q in ds])
            mean = float((w * np.array([q[0] for q in ds])).sum() / w.sum())
            err = float(1 / math.sqrt(w.sum()))
            x = W.diffusion_constant(d, kind)
            lines.append((f"{name}D, noktaların ağırlıklı ortalaması = {mean:.5f} ± {err:.5f}; kesin {x:.5f} ({(mean - x) / err:+.1f} σ)" if tr else
                          f"{name}D, weighted mean over the points = {mean:.5f} ± {err:.5f}; exact {x:.5f} ({(mean - x) / err:+.1f} σ)"))
        if pts:
            lx = [math.log(p[0]) for p in pts]
            ly = [math.log(p[1]) for p in pts]
            ey = [p[2] / p[1] for p in pts]
            col = COLOURS[j % len(COLOURS)]
            ln.append((name.rstrip(": ") or "Monte Carlo", lx, ly, ey, col, False))
            ln.append(("", lx, [math.log(float(W.msd_exact(math.exp(v), d, kind))) for v in lx], None, col, True))
    charts = [("analysis_msd_loglog.svg", svg_chart("ln⟨r²⟩", "ln n", "ln⟨r²⟩", ln))] if ln else []
    return lines, charts


def _num_str(v):
    v = float(v)
    return str(int(v)) if v == int(v) else f"{v:g}"


def _measure_return(f, seed, stopped):
    from stat_lab import walk as W
    d, n, walkers = int(float(f["dim"])), int(float(f["steps"])), int(float(f["walkers"]))
    first = W.returns(d, walkers, n, seed=seed, stopped=stopped)
    p = float((first > 0).mean())
    return {"ret": (p, math.sqrt(max(p * (1 - p), 1.0 / walkers) / walkers))}


def _exact_return(f, key):
    from stat_lab import walk as W
    g = {**FIELDS_RETURN, **f}
    return float(W.returned_by(int(float(g["steps"])), int(float(g["dim"])))[0]) if key == "ret" else None


def _analyse_return(spec, rows, lang):
    tr = lang == "tr"
    fields = {**FIELDS_RETURN, **{k: str(v) for k, v in spec.get("fields", {}).items()}}
    sw, se = spec["sweep"].get("field"), (spec.get("series") or {}).get("field")
    lines = []
    for g in sorted({r["series"] for r in rows}, key=lambda v: (v is None, v)):
        pulls = []
        for r in rows:
            if r["series"] != g or not r["ret_err"] > 0:
                continue
            f = dict(fields)
            f[sw] = _num_str(r["x"])
            if se:
                f[se] = _num_str(g)
            x = _exact_return(f, "ret")
            pulls.append((r["ret"] - x) / r["ret_err"])
        if pulls:
            chi2 = float(sum(p * p for p in pulls))
            name = f"{se} = {_num_str(g)}: " if se else ""
            lines.append((f"{name}{len(pulls)} noktada kesin değerden sapma: χ² = {chi2:.1f} ({len(pulls)} serbestlik derecesi), en büyük {max(abs(p) for p in pulls):.1f} σ" if tr else
                          f"{name}deviation from the exact values at {len(pulls)} points: χ² = {chi2:.1f} ({len(pulls)} degrees of freedom), largest {max(abs(p) for p in pulls):.1f} σ"))
    return lines, []


def _slope_low(line: str) -> bool:
    """True when an analysis line of the convergence study gives a slope below 1.8 (the time error has taken over)."""
    try:
        return float(line.split("= ")[1].split(" ±")[0]) < 1.8
    except (IndexError, ValueError):
        return False


def _diff_par(f):
    g = {**FIELDS_DIFF, **f}
    return ("reflecting" if g["bc"] == "reflecting" else "absorbing", "step" if g["start"] == "step" else "peak",
            float(g["D"]), float(g["length"]), int(float(g["points"])), float(g["tend"]), float(g["dt"]))


def _measure_diff(f, seed, stopped):
    from stat_lab import walk as W
    bc, start, D, length, points, tend, dt = _diff_par(f)
    sol = W.diffuse(length, D, bc, start, points, tend, dt, frames=1, stopped=stopped)
    m = float(sol["mass"][-1])
    return {"err": (W.profile_error(sol, length, D, bc, start), 0.0), "mass": (m, 0.0), "h": (float(sol["h"]), 0.0)}


def _exact_diff(f, key):
    from stat_lab import walk as W
    if key != "mass":
        return None
    bc, start, D, length, _p, tend, _dt = _diff_par(f)
    return float(W.exact_mass(tend, length, D, bc, start)[0])


def _analyse_diff(spec, rows, lang):
    tr = lang == "tr"
    lines, ln = [], []
    for j, g in enumerate(sorted({r["series"] for r in rows}, key=lambda v: (v is None, v))):
        sub = sorted((r for r in rows if r["series"] == g and r["err"] > 0 and r["h"] > 0), key=lambda r: r["h"])
        if len(sub) < 2:
            continue
        pts = [(r["h"], r["err"], 0.0) for r in sub]
        k, e = power_fit(pts)
        se = (spec.get("series") or {}).get("field")
        name = f"{se} = {_num_str(g)}: " if se else ""
        if math.isfinite(k):
            lines.append((f"{name}hatanın ızgara aralığı h ile eğimi (yakınsama derecesi) = {k:.3f} ± {e:.3f}; Crank–Nicolson için 2" if tr else
                          f"{name}slope of the error against the grid spacing h (order of convergence) = {k:.3f} ± {e:.3f}; 2 for Crank–Nicolson"))
            lx = [math.log(r["h"]) for r in sub]
            ly = [math.log(r["err"]) for r in sub]
            col = COLOURS[j % len(COLOURS)]
            ln.append((name.rstrip(": ") or "Crank–Nicolson", lx, ly, None, col, False))
            ln.append(("h²" if j == 0 else "", lx, [ly[0] + 2 * (v - lx[0]) for v in lx], None, "#111827", True))
    if any("(" in ln_ and _slope_low(ln_) for ln_ in lines):
        lines.append(("Zaman adımı sabit tutulduğunda çok ince ızgarada zaman hatası öne geçer ve eğim düşer; Δt'yi küçük seçin." if tr else
                      "With a fixed time step the time error takes over on a very fine grid and the slope falls; choose a small Δt."))
    return lines, ([("analysis_convergence.svg", svg_chart("ln L2", "ln h", "ln L2", ln))] if ln else [])


# ------------------------------------------------------------------------------------------------- quantum distributions
FIELDS_GAS = {"qs": "fd", "T": "0.2"}
FIELDS_TRAP = {"N": "1000", "T": "0.5"}
FIELDS_BODY = {"TK": "5772"}


def _measure_gas(f, seed, stopped):
    from stat_lab import qstat as Q
    stat = f.get("qs") if f.get("qs") in Q.STATS else "fd"
    g = Q.gas_tf(stat, float(f["T"]))
    return {k: (float(g[k]), 0.0) for k in ("mu", "e", "p", "c", "n0")}


def _exact_gas(f, key):
    """The limits the numbers are compared with: Sommerfeld for fermions at low T, 1 − (T/T_c)^(3/2) for the condensate."""
    from stat_lab import qstat as Q
    g = {**FIELDS_GAS, **f}
    t = float(g["T"])
    if g["qs"] == "fd" and t <= 0.3:
        return {"mu": float(Q.sommerfeld_mu(t)), "c": float(Q.sommerfeld_c(t))}.get(key)
    if g["qs"] == "be" and key == "n0":
        return max(0.0, 1 - (t / Q.TC_OVER_TF) ** 1.5)
    if g["qs"] == "mb":
        return {"c": 1.5, "p": 1.0}.get(key)
    return None


def _extra_gas(spec):
    from stat_lab import qstat as Q
    sw = spec.get("sweep") or {}
    if sw.get("field") != "T":
        return []
    vals = grid(spec)
    return [round(Q.TC_OVER_TF, 10)] if vals and min(vals) < Q.TC_OVER_TF < max(vals) else []


def _series_value(spec, fields, name, g, x):
    """The value of one field in a summary row: the swept field takes x, the series field takes g, the rest come from fields."""
    if (spec.get("sweep") or {}).get("field") == name:
        return x
    if (spec.get("series") or {}).get("field") == name:
        return g
    return fields[name]


def _analyse_gas(spec, rows, lang):
    from stat_lab import qstat as Q
    tr = lang == "tr"
    fields = {**FIELDS_GAS, **{k: str(v) for k, v in spec.get("fields", {}).items()}}
    if (spec.get("sweep") or {}).get("field") != "T":
        return [], []
    se = (spec.get("series") or {}).get("field")
    lines = []
    for g in sorted({r["series"] for r in rows}, key=lambda v: (v is None, v)):
        sub = sorted((r for r in rows if r["series"] == g), key=lambda r: r["x"])
        stat = fields["qs"]
        name = f"{se} = {_num_str(g)}: " if se else ""
        if stat == "fd":
            low = [r for r in sub if 0 < r["x"] <= 0.1 + 1e-9]
            if len(low) >= 4:
                t = np.array([r["x"] for r in low])
                c = np.array([r["c"] for r in low])
                a, b, _c5 = np.linalg.lstsq(np.column_stack([t, t ** 3, t ** 5]), c, rcond=None)[0]
                lines.append((f"{name}T ≤ 0,1 T_F'de C/Nk = a t + b t³ + c t⁵ uydurması: a = {a:.5f}, Sommerfeld π²/2 = {math.pi ** 2 / 2:.5f} "
                              f"(bağıl fark {a / (math.pi ** 2 / 2) - 1:+.1e}); b = {b:.2f}, kesin −3π⁴/20 = {-3 * math.pi ** 4 / 20:.2f}" if tr else
                              f"{name}fit C/Nk = a t + b t³ + c t⁵ for T ≤ 0.1 T_F: a = {a:.5f}, Sommerfeld π²/2 = {math.pi ** 2 / 2:.5f} "
                              f"(relative difference {a / (math.pi ** 2 / 2) - 1:+.1e}); b = {b:.2f}, exact −3π⁴/20 = {-3 * math.pi ** 4 / 20:.2f}"))
            else:
                lines.append((f"{name}Sommerfeld eğimi için T ≤ 0,1 T_F'de en az 4 nokta gerekir." if tr else
                              f"{name}the Sommerfeld slope needs at least 4 points at T ≤ 0.1 T_F."))
        elif stat == "be":
            above = Q.gas_tf("be", Q.TC_OVER_TF * (1 + 1e-7))["c"]           # from the integrals, approaching T_c from above
            lines.append((f"{name}T_c = {Q.TC_OVER_TF:.5f} T_F'ye yukarıdan yaklaşırken C/Nk = {above:.5f} (integrallerden); T_c altındaki "
                          f"15ζ(5/2)/(4ζ(3/2)) (T/T_c)^(3/2) T_c'de {Q.C_TC:.5f}: C süreklidir, eğimi sıçrar" if tr else
                          f"{name}approaching T_c = {Q.TC_OVER_TF:.5f} T_F from above C/Nk = {above:.5f} (from the integrals); below T_c "
                          f"15ζ(5/2)/(4ζ(3/2)) (T/T_c)^(3/2) is {Q.C_TC:.5f} at T_c: C is continuous, its slope jumps"))
            if sub:
                top = max(sub, key=lambda r: r["c"])
                lines.append((f"{name}C'nin en büyük değeri T = {top['x']:.5f} T_F'de ({top['c']:.5f})" if tr else
                              f"{name}C is largest at T = {top['x']:.5f} T_F ({top['c']:.5f})"))
        else:
            dev = max((abs(r["c"] - 1.5) for r in sub), default=0.0)
            lines.append((f"{name}klasik gaz: C/Nk ile 3/2 arasındaki en büyük fark {dev:.1e}" if tr else
                          f"{name}classical gas: largest difference between C/Nk and 3/2: {dev:.1e}"))
    return lines, []


def _measure_trap(f, seed, stopped):
    from stat_lab import qstat as Q
    n, t = int(float(f["N"])), float(f["T"])
    c, g = Q.trap_canonical(n, t), Q.trap_grand(n, t)
    return {"n0": (float(c["n0"]), 0.0), "n0g": (float(g["n0"]), 0.0), "c": (float(c["c"]), 0.0), "cg": (float(g["c"]), 0.0)}


def _exact_trap(f, key):
    from stat_lab import qstat as Q
    g = {**FIELDS_TRAP, **f}
    t = float(g["T"])
    if key in ("n0", "n0g"):
        return float(Q.trap_limit(t))
    if key in ("c", "cg"):
        return float(Q.trap_limit_c(t))
    return None


def _analyse_trap(spec, rows, lang):
    """Finite size: at each T below T_c, 1 − t³ − N₀/N against N as a power law; the leading term is 2.18 t² N^(−1/3)."""
    from stat_lab import qstat as Q
    tr = lang == "tr"
    fields = {**FIELDS_TRAP, **{k: str(v) for k, v in spec.get("fields", {}).items()}}
    pts = {}
    for r in rows:
        n = float(_series_value(spec, fields, "N", r["series"], r["x"]))
        t = float(_series_value(spec, fields, "T", r["series"], r["x"]))
        if t < 1:
            pts.setdefault(round(t, 9), []).append((n, 1 - t ** 3 - r["n0"]))
    lines, ln = [], []
    for j, (t, p) in enumerate(sorted(pts.items())):
        p = sorted(q for q in p if q[1] > 0)
        if len(p) < 3:
            continue
        k, e = power_fit([(n, d, 0.0) for n, d in p])
        x = np.log([q[0] for q in p])
        y = np.log([q[1] for q in p])
        coef = float(np.exp(np.mean(y + x / 3))) / t ** 2
        lines.append((f"T = {t:g} T_c: 1 − t³ − N₀/N ∝ N^k, k = {k:.3f} ± {e:.3f} (öncü terim −1/3); katsayı/t² = {coef:.3f} "
                      f"(öncü terim {Q.TRAP_SHIFT:.4f}; küçük N'de sonraki terimler katsayıyı büyütür)" if tr else
                      f"T = {t:g} T_c: 1 − t³ − N₀/N ∝ N^k, k = {k:.3f} ± {e:.3f} (leading term −1/3); coefficient/t² = {coef:.3f} "
                      f"(leading term {Q.TRAP_SHIFT:.4f}; at small N the next terms make the coefficient larger)"))
        col = COLOURS[j % len(COLOURS)]
        ln.append((f"T = {t:g} T_c", list(x), list(y), None, col, False))
        ln.append(("", list(x), [math.log(Q.TRAP_SHIFT * t ** 2) - v / 3 for v in x], None, col, True))
    if not lines:
        lines.append(("Sonlu N uydurması için T_c altında aynı sıcaklıkta en az 3 farklı N gerekir (N'yi tarayın ya da seri yapın)." if tr else
                      "The finite-N fit needs at least 3 different N at one temperature below T_c (sweep N or make it the series)."))
    return lines, ([("analysis_finite_n.svg", svg_chart("ln(1 − t³ − N₀/N)", "ln N", "ln(1 − t³ − N₀/N)", ln))] if ln else [])


def _measure_body(f, seed, stopped):
    from scipy.optimize import minimize_scalar

    from stat_lab import qstat as Q
    T = float(f["TK"])
    lam0 = Q.peak_lambda(T)
    lam = minimize_scalar(lambda x: -Q.planck_lambda(x * lam0, T), bounds=(0.5, 2.0), method="bounded", options={"xatol": 1e-12}).x * lam0
    return {"M": (Q.exitance_numeric(T), 0.0), "lam": (float(lam) * 1e9, 0.0), "n": (Q.photon_density(T), 0.0)}


def _exact_body(f, key):
    from stat_lab import qstat as Q
    T = float({**FIELDS_BODY, **f}["TK"])
    return {"M": Q.SIGMA * T ** 4, "lam": Q.peak_lambda(T) * 1e9}.get(key)


def _analyse_body(spec, rows, lang):
    from stat_lab import qstat as Q
    tr = lang == "tr"
    if (spec.get("sweep") or {}).get("field") != "TK":
        return [], []
    sub = sorted((r for r in rows if r["x"] > 0 and r["M"] > 0), key=lambda r: r["x"])
    if len(sub) < 2:
        return [], []
    k, e = power_fit([(r["x"], r["M"], 0.0) for r in sub])
    sig = float(np.mean([r["M"] / r["x"] ** 4 for r in sub]))
    b = float(np.mean([r["lam"] * r["x"] for r in sub])) * 1e-6
    lines = [(f"log M ile log T'nin eğimi = {k:.6f} ± {e:.1e}; Stefan–Boltzmann 4" if tr else f"slope of log M against log T = {k:.6f} ± {e:.1e}; Stefan–Boltzmann 4"),
             (f"M/T⁴ ortalaması = {sig:.6e} W m⁻² K⁻⁴; σ = {Q.SIGMA:.6e} (bağıl fark {sig / Q.SIGMA - 1:+.1e})" if tr else
              f"mean of M/T⁴ = {sig:.6e} W m⁻² K⁻⁴; σ = {Q.SIGMA:.6e} (relative difference {sig / Q.SIGMA - 1:+.1e})"),
             (f"λ_max·T ortalaması = {b:.7f} mm·K; Wien sabiti b = {Q.peak_lambda(1.0) * 1e3:.7f} mm·K" if tr else
              f"mean of λ_max·T = {b:.7f} mm·K; Wien's constant b = {Q.peak_lambda(1.0) * 1e3:.7f} mm·K")]
    x = [math.log(r["x"]) for r in sub]
    chart = svg_chart("ln M", "ln T", "ln M", [("M", x, [math.log(r["M"]) for r in sub], None, COLOURS[0], False),
                                              ("σT⁴", x, [math.log(Q.SIGMA) + 4 * v for v in x], None, "#111827", True)])
    return lines, [("analysis_stefan_boltzmann.svg", chart)]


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
    ("walk", "walk"): Study(
        quantities=(("msd", ("Ortalama kare yer değiştirme ⟨r²⟩", "Mean square displacement ⟨r²⟩"), ""), ("D", ("Difüzyon katsayısı D", "Diffusion coefficient D"), ""),
                    ("kurt", ("⟨x⁴⟩/⟨x²⟩², bir koordinat", "⟨x⁴⟩/⟨x²⟩², one coordinate"), "")),
        measure=_measure_walk,
        method=("Örgüde birim adımlı (her adım 2d komşudan biri) ya da bileşenleri birim varyanslı Gauss adımlı bağımsız yürüyücüler, "
                "adım başına birim zaman, NumPy ile. ⟨r²⟩ son adımda bütün yürüyücülerden, hatası r²'nin yayılımı / √N (yürüyücüler bağımsız); "
                "D = ⟨r²⟩/(2dn); ⟨x⁴⟩/⟨x²⟩² bir koordinatın, hatası 100 grupla jackknife.",
                "Independent walkers with unit steps on a lattice (each step one of the 2d neighbours) or Gaussian steps whose components have "
                "unit variance, one step per unit time, with NumPy. ⟨r²⟩ at the last step over all walkers, its error the spread of r² / √N "
                "(the walkers are independent); D = ⟨r²⟩/(2dn); ⟨x⁴⟩/⟨x²⟩² of one coordinate, its error a jackknife over 100 groups."),
        sources=("A. Einstein, Ann. Phys. 17, 549 (1905)", "W. Feller, An Introduction to Probability Theory and Its Applications, vol. 1, 3rd ed. (1968)"),
        exact=_exact_walk, analyse=_analyse_walk, numeric=("steps", "walkers", "dim"),
        labels={"steps": ("adım n", "steps n"), "walkers": ("yürüyücü", "walkers"), "dim": ("d", "d")},
        defaults={"field": "steps", "start": 200, "stop": 2000, "step": 200, "series": "dim", "values": "1, 2, 3", "repeats": 3,
                  "fields": {"walkers": "2000"}}),
    ("walk", "return"): Study(
        quantities=(("ret", ("n adım içinde dönenlerin oranı", "Fraction returned within n steps"), ""),),
        measure=_measure_return,
        method=("Basit kübik örgüde (d = 1, 2, 3) en yakın komşu adımlı bağımsız yürüyücüler; n adım içinde başlangıca en az bir kez "
                "dönenlerin oranı, hatası ikiterimli √(F(1−F)/N). Kesin değerler u_2m'den yenileme denklemiyle.",
                "Independent walkers with nearest-neighbour steps on the simple cubic lattice (d = 1, 2, 3); the fraction that came back to "
                "the origin at least once within n steps, its error binomial √(F(1−F)/N). Exact values from u_2m through the renewal equation."),
        sources=("G. Pólya, Math. Ann. 84, 149 (1921)", "G.N. Watson, Q. J. Math. 10, 266 (1939)",
                 "W. Feller, An Introduction to Probability Theory and Its Applications, vol. 1, 3rd ed. (1968), ch. XIII"),
        exact=_exact_return, analyse=_analyse_return, numeric=("steps", "walkers", "dim"),
        labels={"steps": ("adım n", "steps n"), "walkers": ("yürüyücü", "walkers"), "dim": ("d", "d")},
        defaults={"field": "steps", "start": 200, "stop": 2000, "step": 200, "series": "dim", "values": "1, 2, 3", "repeats": 2,
                  "fields": {"walkers": "5000"}}),
    ("walk", "diffusion"): Study(
        quantities=(("err", ("Kesin çözümden L2 sapma, son anda", "L2 deviation from the exact solution at the end"), ""),
                    ("mass", ("∫u dx, son anda", "∫u dx at the end"), ""), ("h", ("Izgara aralığı h", "Grid spacing h"), "")),
        measure=_measure_diff,
        method=("∂u/∂t = D ∂²u/∂x², [0, L] üzerinde düzgün ızgarada Crank–Nicolson; ilk adım dört örtük Euler çeyrek adımı (Rannacher). "
                "Soğuran uçlarda u = 0, yansıtan uçlarda hayalet noktayla ∂u/∂x = 0. Kesin çözüm görüntüler yöntemiyle; sapma son anda "
                "√(Σ h (u − u_kesin)²). Hesap belirlenimcidir: tekrarlar aynı sonucu verir.",
                "∂u/∂t = D ∂²u/∂x² on a uniform grid over [0, L] by Crank–Nicolson; the first step four implicit Euler quarter steps "
                "(Rannacher). Absorbing ends u = 0, reflecting ends ∂u/∂x = 0 with a ghost point. The exact solution by the method of "
                "images; the deviation at the end √(Σ h (u − u_exact)²). The calculation is deterministic: repeats give the same result."),
        sources=("J. Crank, P. Nicolson, Proc. Camb. Phil. Soc. 43, 50 (1947)", "R. Rannacher, Numer. Math. 43, 309 (1984)",
                 "J. Crank, The Mathematics of Diffusion, 2nd ed. (1975)"),
        exact=_exact_diff, analyse=_analyse_diff, numeric=("points", "dt", "tend", "D", "length"),
        labels={"points": ("ızgara noktası", "grid points"), "dt": ("Δt", "Δt"), "tend": ("t", "t"), "D": ("D", "D"), "length": ("L", "L")},
        defaults={"field": "points", "start": 26, "stop": 426, "step": 100, "series": None, "values": "", "repeats": 1,
                  "fields": {"dt": "0.001"}}),
    ("qstat", "gas"): Study(
        quantities=(("mu", ("Kimyasal potansiyel μ/kT_F", "Chemical potential μ/kT_F"), ""), ("e", ("Enerji E/NkT_F", "Energy E/NkT_F"), ""),
                    ("p", ("Basınç P/nkT", "Pressure P/nkT"), ""), ("c", ("Isı sığası C/Nk", "Heat capacity C/Nk"), ""),
                    ("n0", ("Yoğuşan oran N₀/N", "Condensed fraction N₀/N"), "")),
        measure=_measure_gas,
        method=("3B kutuda spinsiz ideal gaz; üç istatistik aynı yoğunlukta, sıcaklık ve enerji o yoğunluktaki fermiyonların T_F'si biriminde. "
                "μ, n λ³ = f_{3/2}(η) (Fermi–Dirac) ya da g_{3/2}(η) (Bose–Einstein) denkleminin Brent yöntemiyle çözümünden; F–D integralleri "
                "SciPy quad ile, B–E integralleri η yakınında Robinson serisiyle, uzakta kuvvet serisiyle. E, P ve C aynı integrallerden "
                "kapalı biçimde. Hesap belirlenimcidir: hata sütunları sıfırdır.",
                "Spinless ideal gas in a 3D box; the three statistics at one density, temperature and energy in units of T_F of fermions at that "
                "density. μ from solving n λ³ = f_{3/2}(η) (Fermi–Dirac) or g_{3/2}(η) (Bose–Einstein) with Brent's method; the F–D integrals "
                "with SciPy quad, the B–E integrals near η = 0 with Robinson's series and further away with the power series. E, P and C in "
                "closed form from the same integrals. The calculation is deterministic: the error columns are zero."),
        sources=("K. Huang, Statistical Mechanics, 2nd ed. (1987), ch. 8, 11, 12", "R.K. Pathria, P.D. Beale, Statistical Mechanics, 3rd ed. (2011), ch. 7, 8",
                 "J.E. Robinson, Phys. Rev. 83, 678 (1951)"),
        exact=_exact_gas, analyse=_analyse_gas, extra=_extra_gas, numeric=("T",),
        labels={"T": ("T/T_F", "T/T_F")},
        defaults={"field": "T", "start": 0.02, "stop": 0.6, "step": 0.02, "series": None, "values": "", "repeats": 1, "fields": {}}),
    ("qstat", "trap"): Study(
        quantities=(("n0", ("N₀/N, kanonik", "N₀/N, canonical"), ""), ("n0g", ("N₀/N, büyük kanonik", "N₀/N, grand canonical"), ""),
                    ("c", ("C/Nk, kanonik", "C/Nk, canonical"), ""), ("cg", ("C/Nk, büyük kanonik", "C/Nk, grand canonical"), "")),
        measure=_measure_trap,
        method=("İzotropik harmonik tuzakta N ideal bozon (ħω = 1, düzey katlılığı (n+1)(n+2)/2). Kanonik bölüşüm fonksiyonu Z_N "
                "özyinelemeyle Z_N = (1/N) Σ_k Z₁(kβ) Z_(N−k) kesin, logaritmik ölçekte; N₀ = Σ_k e^(...)Z_(N−k)/Z_N; ısı sığası ln Z'nin β'ya "
                "göre sayısal ikinci türevinden. Büyük kanonik toplam aynı ortalama N için fugasiteyi Brent yöntemiyle çözer. Sıcaklık "
                "termodinamik limitin T_c'si biriminde. Kanonik ve büyük kanonik ile karşılaştırılan limitler: 1 − t³ ve 12ζ(4)/ζ(3) t³.",
                "N ideal bosons in an isotropic harmonic trap (ħω = 1, degeneracy of the levels (n+1)(n+2)/2). The canonical partition function "
                "Z_N exactly by the recursion Z_N = (1/N) Σ_k Z₁(kβ) Z_(N−k), on a logarithmic scale; N₀ from the same sums; the heat capacity "
                "from the numerical second derivative of ln Z with respect to β. The grand canonical sum solves the fugacity for the same mean N "
                "with Brent's method. Temperature in units of T_c of the thermodynamic limit. The limits compared: 1 − t³ and 12ζ(4)/ζ(3) t³."),
        sources=("P. Borrmann, G. Franke, J. Chem. Phys. 98, 2484 (1993)", "S. Grossmann, M. Holthaus, Phys. Lett. A 208, 188 (1995)",
                 "W. Ketterle, N.J. van Druten, Phys. Rev. A 54, 656 (1996)"),
        exact=_exact_trap, analyse=_analyse_trap, numeric=("N", "T"),
        labels={"N": ("N", "N"), "T": ("T/T_c", "T/T_c")},
        defaults={"field": "T", "start": 0.1, "stop": 1.4, "step": 0.1, "series": "N", "values": "125, 1000, 8000", "repeats": 1, "fields": {}}),
    ("qstat", "blackbody"): Study(
        quantities=(("M", ("Toplam ışınım M (sayısal)", "Total exitance M (numerical)"), "W/m²"), ("lam", ("Tepe dalgaboyu (sayısal)", "Peak wavelength (numerical)"), "nm"),
                    ("n", ("Foton yoğunluğu", "Photon density"), "m⁻³")),
        measure=_measure_body,
        method=("Planck yasası CODATA 2018 sabitleriyle (SciPy). Toplam ışınım B_λ'nın π ile çarpılıp sayısal integralinden (SciPy quad), tepe "
                "dalgaboyu B_λ'nın sayısal en büyüğünden (Brent); bunlar σT⁴ ve Wien yasasıyla karşılaştırılır. Foton yoğunluğu 2ζ(3)/π² (kT/ħc)³.",
                "Planck's law with the CODATA 2018 constants (SciPy). The total exitance from the numerical integral of π B_λ (SciPy quad), the "
                "peak wavelength from the numerical maximum of B_λ (Brent); these are compared with σT⁴ and Wien's law. Photon density "
                "2ζ(3)/π² (kT/ħc)³."),
        sources=("M. Planck, Ann. Phys. 4, 553 (1901)", "E. Tiesinga et al., Rev. Mod. Phys. 93, 025010 (2021) (CODATA 2018)"),
        exact=_exact_body, analyse=_analyse_body, numeric=("TK",),
        labels={"TK": ("T (K)", "T (K)")},
        defaults={"field": "TK", "start": 1000, "stop": 10000, "step": 1000, "series": None, "values": "", "repeats": 1, "fields": {}}),
}
DEFAULT_FIELDS = {("ising", "lattice"): FIELDS_LATTICE, ("walk", "walk"): FIELDS_WALK, ("walk", "return"): FIELDS_RETURN,
                  ("walk", "diffusion"): FIELDS_DIFF, ("qstat", "gas"): FIELDS_GAS, ("qstat", "trap"): FIELDS_TRAP, ("qstat", "blackbody"): FIELDS_BODY}
