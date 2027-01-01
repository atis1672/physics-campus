"""Research mode of four more tabs of the Nuclear and Particle Physics Laboratory: through matter, detector design (tracking,
calorimetry, timing), accelerator ring and light sources (bending magnet, undulator, multi-bend achromat, free-electron laser,
plasma accelerator). Each study runs the calculation of its tab without the window and puts it beside something it was not made
from: a closed formula, a published formula, the program's covariance against simulated tracks, or a second way to the same number.

Fields are the strings of the tab's form; their limits are those of the tab. A point that cannot exist (an unstable ring, a
free-electron laser without gain) is left empty (nan), so that a sweep may run over the edge of what works; a field that is no
number or is out of the tab's limits stops the study with a sentence."""
from __future__ import annotations

import math
from functools import lru_cache

import numpy as np

from lab_common.research import COLOURS, ResearchError, Study, svg_chart

NAN = (math.nan, math.nan)
MASS_GEV = {"e": 0.000511, "pi": 0.13957, "K": 0.493677, "p": 0.938272}       # as the detector design tab uses them


def _get(f, key, lo, hi, whole=False):
    """A field as a number within the limits of the tab."""
    try:
        v = float(str(f[key]).strip().replace(",", "."))
    except (KeyError, ValueError):
        v = math.nan
    if not lo <= v <= hi:
        raise ResearchError(f"{key} = {f.get(key)!r}: {lo:g} ... {hi:g}")
    return int(round(v)) if whole else v


def _of(spec):
    """(swept field, series field or None, fields as a function of a summary row)."""
    sw, se = spec["sweep"]["field"], (spec.get("series") or {}).get("field")

    def fields(r):
        return {**spec.get("fields", {}), **({se: f"{float(r['series']):.12g}"} if se else {}), sw: f"{r['x']:.12g}"}
    return sw, se, fields


def _groups(rows):
    out = {}
    for r in rows:
        out.setdefault(r["series"], []).append(r)
    return [(s, sorted(g, key=lambda r: r["x"])) for s, g in out.items()]


def power_law(rows, key):
    """(exponent, error) of y ~ x^k by least squares on the logarithms, or None with fewer than three usable points."""
    pts = [(math.log(r["x"]), math.log(r[key])) for r in rows if r["x"] > 0 and math.isfinite(r[key]) and r[key] > 0]
    if len(pts) < 3 or len({p[0] for p in pts}) < 3:
        return None
    x, y = np.array(pts).T
    c, cov = np.polyfit(x, y, 1, cov=True) if len(pts) > 3 else (np.polyfit(x, y, 1), np.zeros((2, 2)))
    return float(c[0]), float(math.sqrt(max(cov[0, 0], 0.0)))


def _power_line(rows, key, field, name, expected, lang, why=""):
    out = []
    for s, g in _groups(rows):
        p = power_law(g, key)
        if p is not None:
            tail = f" ({s:g})" if s is not None else ""
            err = f" ± {p[1]:.2g}" if p[1] > 1e-6 else ""                  # a slope without scatter has no statistical error
            out.append((f"{name} ∝ {field}^k{tail}: k = {p[0]:.4g}{err}; beklenen {expected}{why}" if lang == "tr" else
                        f"{name} ∝ {field}^k{tail}: k = {p[0]:.4g}{err}; expected {expected}{why}"))
    return out


def _label(spec, lang) -> str:
    """Name of the swept field, as the window shows it."""
    k = spec["sweep"]["field"]
    return STUDIES_TABS[(spec["page"], spec.get("experiment"))].labels.get(k, (k, k))[0 if lang == "tr" else 1]


def _compare_lines(rows, spec, exact, keys, lang, turns=()):
    """For each quantity the largest difference from its comparison, in units of the error where there is one, else in per cent."""
    fields = _of(spec)[2]
    sw = _label(spec, lang)
    out = []
    for key, name, unit in keys:
        unit = f" {unit}" if unit else ""
        worst, chi, n = None, 0.0, 0
        for r in rows:
            e = exact(fields(r), key)
            if e is None or not math.isfinite(e) or not math.isfinite(r[key]):
                continue
            d, err = r[key] - e, r[key + "_err"]
            if key in turns:                                              # a fraction of a turn: 0.99 and 0.01 are neighbours
                d = (d + 0.5) % 1 - 0.5
            if err < 1e-6 * abs(r[key]):                                  # rounding, not an uncertainty
                err = 0.0
            size = abs(d) / err if err > 0 else abs(d / e) if e else abs(d)
            n += 1
            chi += (d / err) ** 2 if err > 0 else 0.0
            if worst is None or size > worst[0]:
                worst = (size, r["x"], r[key], e, err, d)
        if worst is None:
            continue
        _s, x, got, e, err, d = worst
        rel = f"{100 * d / e:+.2g} %" if e else ""
        if err > 0:
            out.append((f"{name}: en büyük ayrılık {sw} = {x:g}: {got:.5g} ± {err:.2g}{unit}, karşılaştırma {e:.5g} ({d / err:+.1f}σ, {rel}); χ²/n = {chi / n:.2f}, n = {n}" if lang == "tr" else
                        f"{name}: largest departure at {sw} = {x:g}: {got:.5g} ± {err:.2g}{unit}, comparison {e:.5g} ({d / err:+.1f}σ, {rel}); χ²/n = {chi / n:.2f}, n = {n}"))
        else:
            out.append((f"{name}: en büyük ayrılık {sw} = {x:g}: {got:.6g}{unit}, karşılaştırma {e:.6g} ({rel})" if lang == "tr" else
                        f"{name}: largest departure at {sw} = {x:g}: {got:.6g}{unit}, comparison {e:.6g} ({rel})"))
    return out


# ------------------------------------------------------------------------------------------------------ through matter
FIELDS_MATTER = {"preset": "bragg", "beam": "p", "energy": "150 MeV", "material": "water", "thickness": "20", "second": "", "thickness2": "1", "repeat": "1",
                 "field": "0", "spread": "0", "width": "0", "n_show": "25", "n_total": "2000"}
BATCHES = 10
CRITICAL = {"water": 78.33, "al": 42.70, "si": 40.19, "fe": 21.68, "pb": 7.43}      # MeV, electrons (PDG, Atomic and Nuclear Properties)


def energy_of(text) -> float:
    """Kinetic energy in MeV of '150 MeV', '5 GeV' or a bare number (MeV), as the tab reads it."""
    from particle_lab import commands
    e = dict(commands.parse(str(text))).get("energy")
    if e is None:
        try:
            e = float(str(text).replace(",", "."))
        except ValueError:
            e = 0.0
    if not 0.01 <= e <= 1e6:
        raise ResearchError(f"energy = {text!r}: 10 keV ... 1 TeV")
    return e


def matter_setup(fields):
    """The tab's experiment. The cuts follow the energy by one rule at every point (50 keV below 300 MeV, 0.5 MeV above; knock-on
    electrons and photons are made from four times that, or from 1e-4 of the energy above 20 GeV) and the half width is 0.35 of the
    length. The tab's ready experiments keep cuts and a width of their own, which would make one point of a sweep differ from its
    neighbours, and above 2 GeV the tab makes photons only from 1e-3 of the energy, for speed, which moves the maximum of a shower forward."""
    from particle_lab import matter as M
    from particle_lab import transport as TR
    from particle_lab.particles import BEAMS
    f = {**FIELDS_MATTER, **fields}
    e = energy_of(f["energy"])
    for k in ("material", "second"):
        if f[k] not in M.MATERIALS and not (k == "second" and not f[k]):
            raise ResearchError(f"{k} = {f[k]!r}: {', '.join(M.MKEYS)}")
    if f["beam"] not in BEAMS:
        raise ResearchError(f"beam = {f['beam']!r}: {', '.join(BEAMS)}")
    layers = [(f["material"], _get(f, "thickness", 1e-5, 1e6))]
    if f["second"]:
        layers.append((f["second"], _get(f, "thickness2", 1e-5, 1e6)))
    layers *= _get(f, "repeat", 1, 100, True)
    cut = 0.05 if e < 300 else 0.5
    return TR.Setup(layers, f["beam"], e, spread=_get(f, "spread", 0, 20) / 100, width=_get(f, "width", 0, 1000) / 10, field_t=_get(f, "field", -20, 20), cut=cut, knock=max(4 * cut, 1e-4 * e)), _get(f, "n_total", 1, 10 ** 6, True)


def shower_peak(depth, length) -> float:
    """Depth of the maximum of a noisy profile from its moments: for dE/dt ~ t^(a-1) exp(-bt), t_max = mean - variance/mean."""
    x = (np.arange(len(depth)) + 0.5) * length / len(depth)
    tot = float(depth.sum())
    if tot <= 0:
        return math.nan
    m = float((depth * x).sum() / tot)
    return m - float((depth * (x - m) ** 2).sum() / tot) / m


def _batch_error(vals):
    v = [x for x in vals if math.isfinite(x)]
    return float(np.std(v, ddof=1) / math.sqrt(len(v))) if len(v) > 1 else math.nan


def _measure_matter(f, seed, stopped):
    from particle_lab import transport as TR
    from particle_lab.particles import ID
    s, n = matter_setup(f)
    rng = np.random.default_rng(seed)
    light = s.beam in ("e-", "e+", "gamma")
    sizes = [n // BATCHES + (i < n % BATCHES) for i in range(BATCHES)]
    total, straight, parts = None, 0, []
    for k in (q for q in sizes if q):
        if stopped():
            break
        T, tr = TR.simulate(s, k, rng, keep_tracks=s.beam == "gamma", cancelled=stopped)
        if tr is not None:                                                # photons that crossed without any interaction are still exactly on the axis
            straight += int(((tr.pid == ID["gamma"]) & (tr.b[:, 0] >= s.length * (1 - 1e-6)) & (tr.b[:, 1] == 0) & (tr.b[:, 2] == 0)).sum())
        parts.append((100 * T.deposited / (T.e_in + T.q), 100 * T.escaped / (T.e_in + T.q), T.out.get("gamma", 0) / T.n, shower_peak(T.depth, s.length) if light and s.energy >= 100 else math.nan))
        if total is None:
            total = T
        else:
            total.add(T)
    if total is None:
        return {}
    T, done = total, total.n

    def share(count):                                                     # per cent of the primaries, binomial error (at least that of one count)
        p = count / done
        return 100 * p, 100 * math.sqrt(max(p * (1 - p), 1 / done) / done)
    stops = np.array(T.stops)
    m = len(stops)
    heavy = not light and m >= 20                                        # electrons scatter too much for a stopping depth to be a range
    sd = float(np.std(stops, ddof=1)) if m > 1 else math.nan
    cols = list(zip(*parts))
    peak = shower_peak(T.depth, s.length) if light and s.energy >= 100 else math.nan
    if T.truncated:                                                       # too many particles to follow: the energies would be wrong
        cols = [(math.nan,)] * 4
    return {"through": share(T.through), "straight": share(straight) if s.beam == "gamma" and not s.width else NAN,
            "range": (float(stops.mean()), sd / math.sqrt(m)) if heavy else NAN, "straggle": (sd, sd / math.sqrt(2 * (m - 1))) if heavy else NAN,
            "peak": (peak, _batch_error(cols[3])) if not T.truncated else NAN,
            "dep": (100 * T.deposited / (T.e_in + T.q), _batch_error(cols[0])) if not T.truncated else NAN,
            "esc": (100 * T.escaped / (T.e_in + T.q), _batch_error(cols[1])) if not T.truncated else NAN,
            "gout": (T.out.get("gamma", 0) / done, _batch_error(cols[2])) if not T.truncated else NAN}


@lru_cache(maxsize=2048)
def _range_cm(e, beam, mat):
    """Range in continuous slowing down, to the energy at which the Monte Carlo stops the particle (0.1 MeV; α 0.2, ¹²C 0.6 MeV)."""
    from particle_lab import matter as M
    from particle_lab.particles import ID, MASS
    stop = 0.05 * float(MASS[ID[beam]]) / 938.272 if beam in ("alpha", "C12") else 0.1
    return (M.csda_range(e, beam, mat) - M.csda_range(min(stop, e), beam, mat)) / M.MATERIALS[mat].rho


def _exact_matter(f, key):
    """straight: exp(-Σ μρd); range: the range in continuous slowing down; straggle: Bortfeld's fit for protons in water; peak: PDG's t_max."""
    from particle_lab import matter as M
    s, _n = matter_setup(f)
    one = len({m for m, _t in s.layers}) == 1 and s.layers[0][0] != "vacuum"
    m0 = s.layers[0][0]
    u, w = np.polynomial.hermite_e.hermegauss(9) if s.spread else (np.zeros(1), np.ones(1))      # the beam's Gaussian energy spread
    energies, w = s.energy * np.maximum(1 + s.spread * u, 1e-3), w / w.sum()
    if key == "straight" and s.beam == "gamma":
        return 100 * sum(q * math.exp(-sum(float(sum(M.photon_mu(e, m))[0]) * M.MATERIALS[m].rho * d for m, d in s.layers)) for e, q in zip(energies, w))
    if key in ("range", "straggle") and one and s.beam not in ("e-", "e+", "gamma") and not s.field_t:
        rs = np.array([_range_cm(float(e), s.beam, m0) for e in energies])
        r = float((w * rs).sum())
        if rs[w > 1e-3].max() >= s.length:
            return None
        if key == "range":
            return r
        return math.hypot(0.012 * r ** 0.935, math.sqrt(float((w * (rs - r) ** 2).sum()))) if s.beam == "p" and m0 == "water" and 50 <= s.energy <= 250 else None
    if key == "peak" and one and s.beam in ("e-", "e+", "gamma") and s.energy >= 1000 and m0 in CRITICAL:
        mat = M.MATERIALS[m0]
        t = math.log(s.energy / CRITICAL[m0]) + (0.5 if s.beam == "gamma" else -0.5)
        return t * mat.x0 / mat.rho if t * mat.x0 / mat.rho < s.length else None
    return None


def _analyse_matter(spec, rows, lang):
    tr = lang == "tr"
    names = (("straight", "etkileşmeden geçen foton" if tr else "photons without interaction", "%"), ("range", "durma derinliği" if tr else "stopping depth", "cm"),
             ("straggle", "menzil dağılması" if tr else "range straggling", "cm"), ("peak", "duş doruğu" if tr else "shower maximum", "cm"))
    lines = _compare_lines(rows, spec, _exact_matter, names, lang)
    sw, fields = _label(spec, lang), _of(spec)[2]
    charts = []
    gamma = [r for r in rows if math.isfinite(r["straight"]) and r["straight"] > 0]
    if gamma:
        best = max(gamma, key=lambda r: r["through"] / r["straight"])
        lines.append((f"yığılma (geçen birincil / etkileşmeden geçen) en çok {best['through'] / best['straight']:.4g} ({sw} = {best['x']:g}); saçılıp yandan çıkanlar sayılmaz, blok sonludur"
                      if tr else f"build-up (primaries through / through without interaction) at most {best['through'] / best['straight']:.4g} ({sw} = {best['x']:g}); photons scattered out of the sides do not count, the block is finite"))
    if spec["sweep"]["field"] == "energy":
        for s, g in _groups(rows):
            p = power_law(g, "range")
            if p:
                lines.append((f"menzil ∝ E^p: p = {p[0]:.4g} ± {p[1]:.2g}" if tr else f"range ∝ E^p: p = {p[0]:.4g} ± {p[1]:.2g}")
                             + (" (Bragg–Kleeman, protonlar suda 1,77: Bortfeld 1997)" if tr else " (Bragg-Kleeman, protons in water 1.77: Bortfeld 1997)"))
    if spec["sweep"]["field"] == "thickness" and gamma and not spec.get("fields", {}).get("second"):
        for s, g in _groups(gamma):
            if len(g) >= 3:                                               # weights from the counting errors
                x, y = np.array([r["x"] for r in g]), np.log([r["straight"] / 100 for r in g])
                w = np.array([r["straight"] / r["straight_err"] for r in g])
                c, cov = np.polyfit(x, y, 1, w=w, cov="unscaled")
                e = -math.log(_exact_matter({**fields(g[0]), "thickness": "1"}, "straight") / 100)
                lines.append((f"μ = {-c[0]:.4g} ± {math.sqrt(cov[0, 0]):.2g} cm⁻¹ (ln T doğrusunun eğimi); tablodan {e:.4g} cm⁻¹" if tr else
                              f"μ = {-c[0]:.4g} ± {math.sqrt(cov[0, 0]):.2g} cm⁻¹ (slope of ln T); from the table {e:.4g} cm⁻¹"))
    return lines, charts


# -------------------------------------------------------------------------------------------------- detector design
FIELDS_TRACK = {"b_t": "2", "sig_pix": "10", "sig_strip": "25", "x_layer": "1", "n_strip": "6", "r_out": "1", "eta": "0"}
FIELDS_CALO = {"particle": "e", "e_gev": "50", "ecal_x0": "25.8", "hcal_lam": "7.26", "eta": "0"}
FIELDS_TIME = {"sigma_ps": "80", "r_tof": "1.1", "b_t": "2", "eta": "0"}
TRACKS = 4000
POINTS_PT = (("r1", 1.0, 0), ("r10", 10.0, 0), ("r100", 100.0, 0), ("d1", 1.0, 1), ("d10", 10.0, 1))


def _track_layers(f):
    from particle_lab import design as D
    g = {**FIELDS_TRACK, **f}
    b, eta = _get(g, "b_t", 0.1, 6), _get(g, "eta", 0, D.ETA_MAX)
    lay = D.turna(b, _get(g, "sig_pix", 1, 500), _get(g, "sig_strip", 1, 500), _get(g, "x_layer", 0.05, 10) / 100, _get(g, "r_out", 0.3, 2.5), _get(g, "n_strip", 1, 12, True))
    return lay, b, eta


def simulated_tracks(layers, pt, eta, b, rng, n=TRACKS, mass=0.13957):
    """n pions of transverse momentum pt drawn hit by hit: a kick in every layer, then the point error of every measuring layer; each track
    fitted with the parabola y0 + φr + κr²/2, weighted with the covariance of hits and scattering. (rms of δκ/κ, rms of y0 in µm.)"""
    from particle_lab import design as D
    meas = [q for q in layers if q.sigma_um > 0]
    r = np.array([q.r for q in meas])
    inner = [q for q in layers if q.r < r.max()]
    p, ch = pt * math.cosh(eta), math.cosh(eta)
    x_all = sum(q.x0 for q in inner) * ch
    kappa = D.KAPPA * b / pt
    y = np.tile(kappa * r * r / 2, (n, 1))
    for q in inner:
        kick = D.theta0(q.x0 * ch, p, mass, x_all) * ch * rng.standard_normal(n)
        y += np.outer(kick, np.clip(r - q.r, 0, None))
    y += rng.standard_normal((n, len(r))) * np.array([q.sigma_um for q in meas]) * 1e-6
    v = np.diag([(q.sigma_um * 1e-6) ** 2 for q in meas])
    for q in inner:
        d = np.clip(r - q.r, 0, None)
        v += (D.theta0(q.x0 * ch, p, mass, x_all) * ch) ** 2 * np.outer(d, d)
    a = np.column_stack([np.ones_like(r), r, r * r / 2])
    left = np.linalg.solve(a.T @ np.linalg.solve(v, a), np.linalg.solve(v, a).T)
    fit = y @ left.T
    return float(np.sqrt(np.mean((fit[:, 2] / kappa - 1) ** 2))), float(1e6 * np.sqrt(np.mean(fit[:, 0] ** 2)))


def _measure_track(f, seed, stopped):
    from particle_lab import design as D
    lay, b, eta = _track_layers(f)
    rng = np.random.default_rng(seed)
    got = {pt: simulated_tracks(lay, pt, eta, b, rng) for pt in (1.0, 10.0, 100.0)}
    rel = 1 / math.sqrt(2 * TRACKS)
    out = {k: ((100 if i == 0 else 1) * got[pt][i], (100 if i == 0 else 1) * got[pt][i] * rel) for k, pt, i in POINTS_PT}
    hits, scatter = D.resolution_terms(lay, b, eta)
    return {**out, "a": (1e4 * hits, 0.0), "b": (100 * scatter, 0.0), "x0": (100 * float(D.budget(lay, eta)), 0.0)}


def _exact_track(f, key):
    from particle_lab import design as D
    for k, pt, i in POINTS_PT:
        if k == key:
            lay, b, eta = _track_layers(f)
            return (100 if i == 0 else 1) * D.track_fit(lay, pt, eta, b)[i]
    return None


def _analyse_track(spec, rows, lang):
    tr = lang == "tr"
    names = [(k, (f"σ(pT)/pT, {pt:g} GeV/c" if i == 0 else f"σ(d₀), {pt:g} GeV/c"), "%" if i == 0 else "µm") for k, pt, i in POINTS_PT]
    lines = _compare_lines(rows, spec, _exact_track, names, lang)
    sw = spec["sweep"]["field"]
    if sw == "b_t":
        lines += _power_line(rows, "a", "B", "a", "−1", lang) + _power_line(rows, "b", "B", "b", "−1", lang)
    if sw == "x_layer":
        lines += _power_line(rows, "b", "(x/X₀)", "b", "< 1/2", lang, " (ince katmanlarda boru ve logaritma payı kalır)" if tr else " (the beam pipe and the logarithm keep their share)")
    if sw == "r_out":
        lines += _power_line(rows, "a", "R", "a", "≈ −2", lang, " (Gluckstern: σ/BL²)")
    return lines, []


def _calo(f):
    from particle_lab import design as D
    g = {**FIELDS_CALO, **f}
    if g["particle"] not in ("e", "gamma", "pi"):
        raise ResearchError(f"particle = {g['particle']!r}: e, gamma, pi")
    e, eta = _get(g, "e_gev", 1, 5000), _get(g, "eta", 0, D.ETA_MAX)
    lay = D.turna(ecal_x0=_get(g, "ecal_x0", 5, 40), hcal_lam=_get(g, "hcal_lam", 1, 15))
    return g["particle"], e, eta, lay, _get(g, "ecal_x0", 5, 40) * math.cosh(eta)


SHOWERS = 200000


def _measure_calo(f, seed, stopped):
    """Depths drawn from the profile, one by one: the share beyond the calorimeter and the depths that hold 95 and 98 %."""
    from particle_lab import design as D
    part, e, eta, lay, x_path = _calo(f)
    rng = np.random.default_rng(seed)
    if part == "pi":
        a, b = D._had_shape(e)
        depth_end, tmax = float(D.lambda_to(lay, eta)), D.had_tmax(max(e, 1.0))
    else:
        tmax = float(D.em_tmax(e, D.MATERIALS["pbwo4"][3], part == "gamma"))
        a, b, depth_end = D.B_EM * max(tmax, 0.0) + 1, D.B_EM, x_path
    t = np.sort(rng.gamma(a, 1 / b, SHOWERS))
    p = float((t > depth_end).mean())

    def quantile(q):                                                      # error of a quantile: from the ranks one σ of the count apart
        k, dk = q * SHOWERS, math.sqrt(q * (1 - q) * SHOWERS)
        return float(t[int(k)]), float(t[min(int(k + dk), SHOWERS - 1)] - t[int(k - dk)]) / 2
    trk = D.track_fit(lay, e / math.cosh(eta), eta)[0]
    res = float(D.resolution(e, D.HCAL_STOCH, D.HCAL_CONST) if part == "pi" else D.resolution(e, D.ECAL_STOCH, D.ECAL_CONST))
    return {"tmax": (tmax, 0.0), "d95": quantile(0.95), "d98": quantile(0.98), "leak": (100 * p, 100 * math.sqrt(max(p * (1 - p), 1 / SHOWERS) / SHOWERS)),
            "res": (100 * res, 0.0), "trk": (100 * trk, 0.0)}


def _exact_calo(f, key):
    from particle_lab import design as D
    part, e, eta, lay, x_path = _calo(f)
    ec = D.MATERIALS["pbwo4"][3]
    if key == "leak":
        return 100 * (1 - float(D.had_contained(D.lambda_to(lay, eta), e) if part == "pi" else D.em_contained(x_path, e, ec, part == "gamma")))
    if key in ("d95", "d98"):
        return float(D.depth_for(int(key[1:]) / 100, e, part != "pi", ec, part == "gamma"))
    return None


def _analyse_calo(spec, rows, lang):
    from particle_lab import design as D
    tr = lang == "tr"
    names = (("d95", "%95 derinliği" if tr else "95 % depth", ""), ("d98", "%98 derinliği" if tr else "98 % depth", ""), ("leak", "sızan pay" if tr else "share leaking", "%"))
    lines = _compare_lines(rows, spec, _exact_calo, names, lang)
    _sw, _se, fields = _of(spec)
    charts = []
    pions = [(r, _calo(fields(r))) for r in rows if _calo(fields(r))[0] == "pi"]
    inside = [(r, c[1]) for r, c in pions if 10 <= c[1] <= 180]
    if inside:
        r, e = max(inside, key=lambda q: abs(q[0]["d98"] / D.tile_98(q[1], "peak") - 1))
        lines.append((f"ATLAS Tile ölçümüyle (%98, pionlar, 180 GeV'e kadar): {e:g} GeV'de model {r['d98']:.3g} λ, ölçüm {float(D.tile_98(e, 'peak')):.3g} λ (doruk) – {float(D.tile_98(e, 'mean')):.3g} λ (ortalama); "
                      "basit profil sızmayı olduğundan az gösterir, boyutlandırmada Tile ölçümüne uyarlanmış formülü kullanın" if tr else
                      f"against the ATLAS Tile measurement (98 %, pions up to 180 GeV): at {e:g} GeV the model gives {r['d98']:.3g} λ, measured {float(D.tile_98(e, 'peak')):.3g} λ (peak) – {float(D.tile_98(e, 'mean')):.3g} λ (mean); "
                      "the simple profile understates the leakage, use the Tile fit for sizing"))
    elif pions:
        lines.append("basit hadron profili düşük enerjide ölçülenden kısadır ve sızmayı olduğundan az gösterir; boyutlandırmada ATLAS Tile ölçümüne uyarlanmış formülü (10–180 GeV) kullanın" if tr else
                     "the simple hadron profile is shorter than measured at low energy and understates the leakage; for sizing use the ATLAS Tile fit (10–180 GeV)")
        if spec["sweep"]["field"] == "e_gev" and len(pions) > 2 and not spec.get("series"):
            g = sorted((c[1], r) for r, c in pions)
            es = [x for x, _r in g]
            charts.append(("analysis_tile.svg", svg_chart("98 %", "E (GeV)", "λ", [("model", es, [r["d98"] for _x, r in g], [r["d98_err"] for _x, r in g], COLOURS[0], False)]
                                                          + [(f"Tile {w}", es, [float(D.tile_98(x, w)) if x <= 180 else math.nan for x in es], None, COLOURS[j + 1], True) for j, w in enumerate(("mean", "peak"))])))
    return lines, charts


PAIRS = (("lim_ep", "e", "pi"), ("lim_pk", "pi", "K"), ("lim_kp", "K", "p"))


def tof_limit(m1, m2, r, sigma_ps, eta, b, sigmas=3.0) -> float:
    """Highest momentum (GeV/c) at which the two masses are `sigmas` apart over the curved path; nan if never."""
    from scipy.optimize import brentq

    from particle_lab import design as D
    g = lambda p: (D.tof_separation(p, m1, m2, r, sigma_ps, eta, b) or 0.0) - sigmas  # noqa: E731
    lo, hi = D.KAPPA * b * r / 2 * math.cosh(eta) * 1.0001, 50.0           # the slowest track that still reaches the layer
    if lo >= hi or g(lo) < 0:
        return math.nan
    return hi if g(hi) >= 0 else float(brentq(g, lo, hi, xtol=1e-12, rtol=1e-12))


def _timing(f):
    from particle_lab import design as D
    g = {**FIELDS_TIME, **f}
    return _get(g, "r_tof", 0.2, 3), _get(g, "sigma_ps", 5, 1000), _get(g, "eta", 0, D.ETA_MAX), _get(g, "b_t", 0.1, 6)


PARTICLES = 20000


def _measure_timing(f, seed, stopped):
    """The three limits, and at the π/K limit 20 000 pions with a measured time: how many look like kaons (cut half way)."""
    from particle_lab import design as D
    r, s, eta, b = _timing(f)
    out = {k: (tof_limit(MASS_GEV[a], MASS_GEV[c], r, s, eta, b), 0.0) for k, a, c in PAIRS}
    p = out["lim_pk"][0]
    if not math.isfinite(p):
        return {**out, "mis": NAN, "sep": NAN}
    rng = np.random.default_rng(seed)
    way = D.path_to(r, p / math.cosh(eta), eta, b)
    times = [way / (D.C_M_NS * p / math.hypot(p, MASS_GEV[k])) + s / 1000 * rng.standard_normal(PARTICLES) for k in ("pi", "K")]
    cut = sum(way / (D.C_M_NS * p / math.hypot(p, MASS_GEV[k])) for k in ("pi", "K")) / 2
    mis = float((times[0] > cut).mean())
    sd = math.sqrt((times[0].var(ddof=1) + times[1].var(ddof=1)) / 2)
    return {**out, "mis": (100 * mis, 100 * math.sqrt(mis * (1 - mis) / PARTICLES)),
            "sep": (float(times[1].mean() - times[0].mean()) / sd, math.sqrt(2 / PARTICLES + 9 / (4 * PARTICLES)))}


def _exact_timing(f, key):
    """Limits from Δt = L Δm² / (2p²c) over a straight path (p >> m); 3σ apart: erfc(1.5/√2)/2 on the wrong side of the middle."""
    from particle_lab import readout as RO
    r, s, eta, b = _timing(f)
    for k, a, c in PAIRS:
        if k == key:
            return RO.tof_limit(MASS_GEV[a], MASS_GEV[c], 3.0, r * math.cosh(eta), s / 1000)
    p = tof_limit(MASS_GEV["pi"], MASS_GEV["K"], r, s, eta, b)
    if not math.isfinite(p) or p >= 50:
        return None
    return {"mis": 50 * math.erfc(1.5 / math.sqrt(2)), "sep": 3.0}.get(key)


def _analyse_timing(spec, rows, lang):
    tr = lang == "tr"
    names = [(k, f"{a}/{c}: 3σ", "GeV/c") for k, a, c in PAIRS] + [("mis", "K sanılan π" if tr else "π taken for K", "%"), ("sep", "ölçülen ayrılma" if tr else "separation measured", "σ")]
    lines = _compare_lines(rows, spec, _exact_timing, names, lang)
    if spec["sweep"]["field"] == "sigma_ps":
        lines += _power_line(rows, "lim_pk", "σ_t", "p(π/K)", "−1/2", lang, " (p ≫ m)")
    if spec["sweep"]["field"] == "r_tof":
        lines += _power_line(rows, "lim_pk", "R", "p(π/K)", "1/2", lang, " (p ≫ m)")
    return lines, []


# --------------------------------------------------------------------------------------------------------------- ring
FIELDS_RING = {"beam": "p", "p_gev": "7", "cells": "24", "cell_m": "10", "focal": "4", "emit": "1", "dp": "0.1", "volt": "1", "accel": "0", "sext": "0", "sext_d": "0",
               "radiate": "yes", "offset": "4", "n_total": "800"}
RING_BEAMS = ("p", "e-", "e+", "alpha", "C12")
TURNS = 512


def ring_of(fields):
    """(Ring, particles, offset in mm) of the tab's form."""
    from particle_lab import accelerator as A
    f = {**FIELDS_RING, **fields}
    if f["beam"] not in RING_BEAMS:
        raise ResearchError(f"beam = {f['beam']!r}: {', '.join(RING_BEAMS)}")
    g = A.Ring(cells=_get(f, "cells", 4, 400, True), cell_m=_get(f, "cell_m", 0.5, 500), focal_m=_get(f, "focal", 0.05, 1000), p_gev=_get(f, "p_gev", 0.01, 1e5),
               particle=f["beam"], emit_um=_get(f, "emit", 0, 1000), dp=_get(f, "dp", 0, 5) / 100, sext=_get(f, "sext", -100, 100), volt_mv=_get(f, "volt", 0, 1e5),
               sext_d=_get(f, "sext_d", -100, 100), accel_mev=_get(f, "accel", 0, 1e4), radiate=f["radiate"] == "yes")
    return g, _get(f, "n_total", 2, 5000, True), _get(f, "offset", -100, 100)


def _works(g) -> bool:
    from particle_lab import accelerator as A
    return g.stable() and g.sin_phase() <= A.SIN_MAX


def _tune_of(track):
    """Frequency (per turn, 0 to 1) of a signal with one line, from its Fourier transform with a Hann window, refined on a fine grid."""
    c = np.asarray(track) - np.mean(track)
    if not np.any(np.abs(c) > 0):
        return math.nan
    c = c * np.hanning(len(c))
    n = 16 * len(c)
    a = np.abs(np.fft.fft(c, n))
    if np.isrealobj(track):
        a = a[: n // 2]
    i = int(np.argmax(a))
    if 0 < i < len(a) - 1:                                                # parabola through the three highest points
        y0, y1, y2 = np.log(np.maximum(a[i - 1:i + 2], 1e-300))
        i = i + 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
    return float(i / n % 1)


def tracked_tune(ring, delta):
    """Horizontal tune (fraction) at the momentum deviation delta from tracking: three particles, one on the orbit D·delta, one beside it,
    one with another angle, go once round (no cavity, no radiation); their differences are the one-turn matrix M, cos 2πQ = Tr M / 2."""
    from dataclasses import replace

    from particle_lab import accelerator as A
    b = A.Beam(replace(ring, volt_mv=0.0, accel_mev=0.0, radiate=False, emit_um=0.0, dp=0.0, aperture_mm=1e9), 3, 0)
    small = 1e-3
    b.dp[:] = delta
    b.x[:], b.xp[:], b.y[:], b.yp[:] = 1e3 * b.d_f * delta + small * np.array([0, 1, 0]), small * np.array([0, 0, 1]), 0.0, 0.0
    b.turns(1)
    m11, m12, m22 = (b.x[1] - b.x[0]) / small, (b.x[2] - b.x[0]) / small, (b.xp[2] - b.xp[0]) / small
    q = math.acos(min(max((m11 + m22) / 2, -1.0), 1.0)) / (2 * math.pi)
    return q if m12 >= 0 else 1 - q


def tracked_synchrotron(ring, turns):
    """Synchrotron tune of a small oscillation, from the tracked phase of one particle (no radiation noise, no acceleration)."""
    b = _longitudinal_beam(ring, 1)
    b.dp[:] = 0.02 * ring.bucket_height()
    phi = []
    for _ in range(turns):
        b._longitudinal()
        phi.append(float(b.phi[0]))
    return _tune_of(np.array(phi))


def _longitudinal_beam(ring, n):
    """n particles at the synchronous phase with only the cavity acting: the losses are put in as a constant energy per turn, so that
    the phase of the design particle is the ring's own, without damping and quantum noise."""
    from dataclasses import replace

    from particle_lab import accelerator as A
    b = A.Beam(replace(ring, accel_mev=0.0, radiate=False), n, 0)
    b.dp[:], b.phi[:], b.x[:] = 0.0, 0.0, 0.0
    a, s = ring._phase(), np.sign(ring.slip()) or 1.0
    v, e0, p0, slip, h = ring.volt_mv * ring.z * 1e-3, ring.energy_gev, ring.p_gev, ring.slip(), ring.harmonic

    def turn():
        b.dp += v * (np.sin(a - s * b.phi) - math.sin(a)) * e0 / p0 ** 2
        b.phi += 2 * math.pi * h * slip * b.dp
    b._longitudinal = turn
    return b


def tracked_bucket(ring, qs, points=241):
    """Largest momentum deviation that stays in the bucket, by tracking a row of particles from the synchronous phase; (value, spacing)."""
    top = 1.3 * ring.bucket_height()
    if not 0 < top < 0.5:
        return NAN
    b = _longitudinal_beam(ring, points)
    start = np.linspace(0, top, points)
    b.dp[:] = start
    held = np.ones(points, bool)
    for _ in range(int(min(max(6 / qs, 100), 60000))):
        b._longitudinal()
        held &= np.abs(b.phi) < 2 * math.pi
        b.dp[~held], b.phi[~held] = 0.0, 99.0
    out = np.nonzero(~held)[0]
    if not len(out):
        return NAN
    step = top / (points - 1)
    return float(start[out[0]] - step / 2), step / math.sqrt(12)


def _whole(g) -> bool:
    """The tune is (almost) a whole number: the beam centre does not oscillate from turn to turn."""
    return abs((g.tunes()[0] + 0.5) % 1 - 0.5) < 3 / TURNS


def _measure_ring(f, seed, stopped):
    from particle_lab import accelerator as A
    g, n, offset = ring_of(f)
    if not _works(g):
        return {}
    b = A.Beam(g, n, seed, offset)
    for _ in range(TURNS):
        b.turns(1)
        if stopped() or not b.alive.any():
            break
    alive = float(b.alive.mean())
    c = np.array(b.centroid) - 1j * b.bx * np.array(b._cp)
    halves = [_tune_of(c[: len(c) // 2]), _tune_of(c[len(c) // 2:])] if len(c) >= 128 and alive > 0 else [math.nan] * 2
    wrap = (halves[1] - halves[0] + 0.5) % 1 - 0.5
    d = 2e-4
    qp, qm = tracked_tune(g, d), tracked_tune(g, -d)
    noise = math.sqrt((g.emit_um * b.bx + (1000 * b.d_f * g.dp) ** 2) / n)      # mm; a beam centre that hardly moves shows the noise of n particles, not the tune
    near = _whole(g) or abs(offset) < 5 * noise
    width = abs(g.chromaticity(True)[0]) * g.dp                           # the line of a beam with a momentum spread is this wide, with side lines at Q ± Q_s
    out = {"qx": (_tune_of(c) % 1, math.hypot(max(abs(wrap) / 2, 1 / (16 * len(c))), width)) if math.isfinite(halves[0]) and not near else NAN,
           "chrom": ((((qp - qm + 0.5) % 1) - 0.5) / (2 * d), 0.0),
           "alive": (100 * alive, 100 * math.sqrt(max(alive * (1 - alive), 1 / n) / n)),
           "emit": (b.emittance(), b.emittance() / math.sqrt(max(int(b.alive.sum()), 1))) if b.alive.sum() > 2 else NAN,
           "u0": (1000 * g.synchrotron_loss_mev(), 0.0), "qs": NAN, "bucket": NAN}
    qs = g.synchrotron_tune()
    if g.volt_mv > 0 and 1e-5 < qs < 0.2 and not stopped():
        out["qs"] = (1000 * tracked_synchrotron(g, int(min(max(40 / qs, 512), 60000))), 0.0)
        v, e = tracked_bucket(g, qs)
        out["bucket"] = (100 * v, 100 * e)
    return out


def _exact_ring(f, key):
    """Thin-lens tunes and chromaticity, small-amplitude synchrotron tune, bucket height, emittance of a linear beam after 512 turns."""
    g, _n, _offset = ring_of(f)
    if not _works(g):
        return None
    if key == "qx":
        return g.tunes()[0] % 1
    if key == "chrom":
        return g.chromaticity(True)[0]
    if key == "qs":
        return 1000 * g.synchrotron_tune() if g.volt_mv > 0 else None
    if key == "bucket":
        return 100 * g.bucket_height() if g.volt_mv > 0 and g.bucket_height() < 0.38 else None
    if key == "emit":
        if g.accel_mev and g.volt_mv > 0:                                # adiabatic damping; with radiation on top there is no closed form
            m, e1 = g.mass_gev, g.energy_gev + TURNS * g.accel_mev * 1e-3
            return None if g.radiates else g.emit_um * g.p_gev / math.sqrt(e1 * e1 - m * m)
        if g.radiates and g.volt_mv > 0:
            d = g.damping()
            if d["turns_x"] <= 0:
                return None
            return d["emit_um"] + (g.emit_um - d["emit_um"]) * math.exp(-2 * TURNS / d["turns_x"])
        return g.emit_um
    return None


def _analyse_ring(spec, rows, lang):
    tr = lang == "tr"
    names = (("qx", "izlenen ayar (kesir)" if tr else "tracked tune (fraction)", ""), ("chrom", "izlenen kromatiklik" if tr else "tracked chromaticity", ""),
             ("qs", "10³·Q_s", ""), ("bucket", "kova yarı yüksekliği" if tr else "bucket half height", "%"), ("emit", "emitans" if tr else "emittance", "mm mrad"))
    lines = _compare_lines(rows, spec, _exact_ring, names, lang, ("qx",))
    empty = [r["x"] for r in rows if not math.isfinite(r["chrom"])]
    if empty:
        lines.append((f"kararsız ya da kavitenin kayıplara yetmediği noktalar boş bırakıldı: {', '.join(f'{x:g}' for x in empty)}" if tr else
                      f"points where the ring is unstable or the cavity cannot make up the losses are left empty: {', '.join(f'{x:g}' for x in empty)}"))
    sw, fields = _label(spec, lang), _of(spec)[2]
    none = [r for r in rows if math.isfinite(r["chrom"]) and not math.isfinite(r["qx"]) and r["alive"] > 0]
    whole = [r["x"] for r in none if _whole(ring_of(fields(r))[0])]
    still = [r["x"] for r in none if r["x"] not in whole]
    if still:
        lines.append((f"demet merkezi parçacık sayısının gürültüsünden ayırt edilecek kadar salınmıyor, ayar boş (offset'i büyütün): {', '.join(f'{x:g}' for x in still)}" if tr else
                      f"the beam centre does not move enough to stand out from the noise of the particles, no tune (increase the offset): {', '.join(f'{x:g}' for x in still)}"))
    if whole:
        lines.append((f"ayar tam sayıya çok yakın, demet merkezinden ölçülemez (tam sayı rezonansı; gerçek halka burada çalışmaz): {', '.join(f'{x:g}' for x in whole)}" if tr else
                      f"the tune is too close to a whole number to be measured from the beam centre (integer resonance; a real ring does not work there): {', '.join(f'{x:g}' for x in whole)}"))
    grown = [r for r in rows if (e := _exact_ring(fields(r), "emit")) and math.isfinite(r["emit"]) and r["emit"] > e + 3 * r["emit_err"]]
    if grown:
        r = max(grown, key=lambda q: q["emit"] / _exact_ring(fields(q), "emit"))
        g, _n, off = ring_of(fields(r))
        full = _exact_ring(fields(r), "emit") + off * off / (2 * g.twiss()[0])
        lines.append((f"emitansın formülü aşması, kaydırılmış demetin kromatiklikle karışmasındandır (offset = 0 ile kaybolur); tam karışmada ε + x₀²/2β = {full:.4g}, "
                      f"{sw} = {r['x']:g} için ölçülen {r['emit']:.4g} ± {r['emit_err']:.2g} mm mrad" if tr else
                      f"where the emittance is above the formula, the displaced beam has filamented through the chromaticity (it goes away with offset = 0); fully filamented "
                      f"ε + x₀²/2β = {full:.4g}, measured at {sw} = {r['x']:g}: {r['emit']:.4g} ± {r['emit_err']:.2g} mm mrad"))
    if spec["sweep"]["field"] == "p_gev":
        lines += _power_line(rows, "u0", "p", "U₀", "4", lang)
    return lines, []


# ---------------------------------------------------------------------------------------------------- light sources
FIELDS_BEND = {"e_gev": "3", "b_t": "1", "ma": "500", "kev": "6"}
FIELDS_UND = {"e_gev": "3", "period": "18", "k": "1.8", "periods": "200", "harmonic": "5", "ma": "500", "ex": "328", "ey": "8", "bx": "9", "by": "2", "spread": "0.077"}
FIELDS_MBA = {"e_gev": "3", "achromats": "20", "bends": "7", "cell_m": "2.442", "dipole_m": "1", "tune_x": "0.265", "tune_y": "0.0816", "circ": "528", "kev": "10", "ey": "8"}
FIELDS_FEL = {"e_gev": "13.64", "period": "30", "k": "3.5", "ka": "3", "emit_n": "0.4", "spread": "0.01", "beta": "28"}
FIELDS_PLASMA = {"density": "1", "a0": "2", "laser": "800", "pulse": "30", "inject": "50"}


def _bend(f):
    g = {**FIELDS_BEND, **f}
    return _get(g, "e_gev", 0.05, 200), _get(g, "b_t", 0.001, 20), _get(g, "ma", 1e-6, 1e5) / 1000, _get(g, "kev", 1e-6, 1e6)


def _simpson(y, x):
    from scipy.integrate import simpson
    return float(simpson(y, x=x)), float(simpson(y[::2], x=x[::2]))


def _measure_bend(f, seed, stopped):
    """Flux and vertical opening by integrating the light over the vertical angle; power from the loss per turn. Errors: half the points."""
    from particle_lab import light as S
    e, b, i, w = _bend(f)
    ec, g = S.critical_kev(e, b), e / S.MC2
    if w / ec > 60:
        return {"ec": (ec, 0.0)}
    half = 1e3 / g * (w / ec) ** (-1 / 3 if w < ec else -1 / 2)
    psi = np.linspace(-12 * half, 12 * half, 4001)
    y = np.sum(S.bend_angle(e, b, i, w, psi), axis=0)
    (fl, fl2), (m2, m22) = _simpson(y, psi), _simpson(y * psi ** 2, psi)
    wid = math.sqrt(m2 / fl)
    s, _p = S.bend_angle(e, b, i, w, psi)
    pol = _simpson(s, psi)
    x = np.geomspace(1e-7, 40, 4001) * ec                                 # power: the whole spectrum, all around the ring
    pw = _simpson(S.bend_flux(e, b, i, x) * 1000 * x, np.log(x))
    k = 2 * math.pi * 1000 * 1000 * S.QE / 1000
    return {"ec": (ec, 0.0), "flux": (fl / 1e13, abs(fl - fl2) / 1e13), "open": (wid, abs(wid - math.sqrt(m22 / fl2))),
            "pol": (100 * pol[0] / fl, abs(100 * (pol[0] / fl - pol[1] / fl2))), "power": (k * pw[0], k * abs(pw[0] - pw[1]))}


def _exact_bend(f, key):
    from particle_lab import light as S
    e, b, i, w = _bend(f)
    if key == "ec":
        return 0.665 * e * e * b
    if key == "flux":
        return float(S.bend_flux(e, b, i, w)[0]) / 1e13 if w / S.critical_kev(e, b) <= 60 else None
    if key == "power":
        return 88.46 * e ** 4 / S.bend_radius(e, b) * i
    return None


def _analyse_bend(spec, rows, lang):
    tr = lang == "tr"
    names = (("ec", "E_c", "keV"), ("flux", "akı" if tr else "flux", "10¹³"), ("power", "güç" if tr else "power", "kW"))
    lines = _compare_lines(rows, spec, _exact_bend, names, lang)
    if spec["sweep"]["field"] == "e_gev":
        lines += _power_line(rows, "ec", "E", "E_c", "2", lang) + _power_line(rows, "power", "E", "P", "3", lang, " (B sabit: E⁴/ρ, ρ ∝ E)" if tr else " (B fixed: E⁴/ρ, ρ ∝ E)")
    return lines, []


def undulator_of(fields):
    from particle_lab import light as S
    f = {**FIELDS_UND, **fields}
    h = _get(f, "harmonic", 1, 31, True)
    if h % 2 == 0:
        raise ResearchError(f"harmonic = {h}: odd numbers only (on the axis)")
    u = S.Undulator(_get(f, "e_gev", 0.05, 200), _get(f, "period", 1, 1000) / 1000, _get(f, "k", 0.05, 30), _get(f, "periods", 5, 5000, True), _get(f, "ma", 1e-6, 1e5) / 1000,
                    (_get(f, "ex", 0, 1e6) * 1e-12, _get(f, "ey", 0, 1e6) * 1e-12), (_get(f, "bx", 0.01, 1000), _get(f, "by", 0.01, 1000)), _get(f, "spread", 0, 5) / 100)
    return u, h


def on_axis(u, n, per=48):
    """Photons / (s mrad² 0.1 % bandwidth) on the axis at harmonic n from the path of the electron through one period (Lienard-Wiechert),
    N periods in phase: no Bessel functions. Returns the value with `per`·n points and with half of them."""
    from particle_lab import light as S
    g, ku = u.gamma, 2 * math.pi / u.period
    w = u.energy(n) * 1000 * S.QE / S.HBAR
    out = []
    for m in (per * (n + 1), per * (n + 1) // 2):
        z = np.arange(m) / m * u.period                                   # a periodic integrand: equal weights converge fastest
        slow = (1 + u.k ** 2 / 2) / (2 * g * g) * z + u.k ** 2 / (8 * g * g * ku) * np.sin(2 * ku * z)
        amp = np.sum(u.k / g * np.cos(ku * z) * np.exp(1j * w / S.C * slow)) * u.period / m * w / S.C * u.periods
        out.append(S.ALPHA / (4 * math.pi ** 2) * abs(amp) ** 2 * 1e-3 * u.current / S.QE * 1e-6)
    return out


def _measure_und(f, seed, stopped):
    from particle_lab import light as S
    u, h = undulator_of(f)
    a, b = on_axis(u, h)
    cone = 1e6 * 2 * math.pi * u.wavelength(h) / (2 * u.length)
    bril = cone / (4 * math.pi ** 2 * float(np.prod(u.source(h)))) * 1e-12
    return {"ev": (h * S.KEV_NM / (1e9 * u.wavelength(1)), 0.0), "dens": (a / 1e17, abs(a - b) / 1e17), "flux": (a * cone / 1e14, abs(a - b) * cone / 1e14),
            "bril": (a * bril / 1e20, abs(a - b) * bril / 1e20), "coh": (100 * u.coherent(h), 0.0), "field": (u.field, 0.0), "power": (u.power() / 1000, 0.0)}


def _exact_und(f, key):
    """Practical formulas of the X-Ray Data Booklet (E1, K, P) and the Bessel-function result for the harmonic."""
    u, h = undulator_of(f)
    cm = 100 * u.period
    if key == "ev":
        return 0.950 * h * u.e_gev ** 2 / (cm * (1 + u.k ** 2 / 2))
    if key == "field":
        return u.k / (0.934 * cm)
    if key == "power":
        return 0.633 * u.e_gev ** 2 * u.field ** 2 * u.length * u.current
    return {"dens": u.density(h) / 1e17, "flux": u.flux(h) / 1e14, "bril": u.brilliance(h) / 1e20}.get(key)


def _analyse_und(spec, rows, lang):
    tr = lang == "tr"
    names = (("ev", "foton enerjisi" if tr else "photon energy", "keV"), ("dens", "eksende yoğunluk" if tr else "density on the axis", "10¹⁷"), ("power", "güç" if tr else "power", "kW"))
    lines = _compare_lines(rows, spec, _exact_und, names, lang)
    best = max(rows, key=lambda r: r["bril"])
    lines.append((f"en yüksek parlaklık {best['bril']:.4g}·10²⁰ ({_label(spec, lang)} = {best['x']:g}, {best['ev']:.4g} keV)" if tr else
                  f"highest brilliance {best['bril']:.4g}·10²⁰ ({_label(spec, lang)} = {best['x']:g}, {best['ev']:.4g} keV)"))
    if spec["sweep"]["field"] == "periods":
        lines += _power_line(rows, "dens", "N", "dens", "2", lang)
    return lines, []


def achromat_of(fields):
    from particle_lab import light as S
    f = {**FIELDS_MBA, **fields}
    a = S.Achromat(_get(f, "e_gev", 0.1, 100), _get(f, "achromats", 3, 400, True), _get(f, "bends", 3, 25, True), _get(f, "cell_m", 0.5, 100), _get(f, "dipole_m", 0.1, 50),
                   _get(f, "tune_x", 0.05, 0.48), _get(f, "tune_y", 0.02, 0.48), _get(f, "circ", 1, 1e5))
    room = a.dipole_m <= a.cell_m - 2 * a.quad_m - 0.2 and a.circumference >= a.achromats * (a.bends - 1) * a.cell_m
    return a, _get(f, "kev", 1e-3, 1e4), _get(f, "ey", 0, 1e6) * 1e-12, room


def _measure_mba(f, seed, stopped):
    from particle_lab import light as S
    a, w, ey, room = achromat_of(f)
    r = a.solve() if room else None
    if r is None:
        return {}
    return {"emit": (1e12 * r["emit"], 0.0), "ratio": (r["emit"] / S.smallest_emittance(a.e_gev, a.angle), 0.0), "loss": (1000 * r["loss_mev"], 0.0), "alpha": (1e4 * r["alpha"], 0.0),
            "spread": (100 * r["spread"], 0.0), "jx": (r["jx"], 0.0), "coh": (100 * float(S.coherent_part(w, r["emit"], ey)), 0.0), "grad": (r["gradient"], 0.0)}


# published values of the one ring that this cell describes: P.F. Tavares et al., J. Synchrotron Rad. 21, 862 (2014)
MAX_IV = {"emit": 328.0, "loss": 360.0, "alpha": 3.07, "spread": 0.077, "jx": 1.86}


def _exact_mba(f, key):
    """Published values of MAX IV, only at the point that is MAX IV's own cell; nothing elsewhere."""
    a, _w, _ey, _room = achromat_of(f)
    own = achromat_of({})[0]
    return MAX_IV.get(key) if a == own else None


def _analyse_mba(spec, rows, lang):
    tr = lang == "tr"
    rows = [r for r in rows if math.isfinite(r["emit"])]
    if not rows:
        return [("hiçbir noktada kararlı hücre yok" if tr else "no stable cell at any point")], []
    lines = _compare_lines(rows, spec, _exact_mba, (("emit", "emitans (MAX IV)" if tr else "emittance (MAX IV)", "pm"), ("loss", "tur kaybı (MAX IV)" if tr else "loss per turn (MAX IV)", "keV"),
                                                    ("alpha", "10⁴·α (MAX IV)", ""), ("jx", "J_x (MAX IV)", "")), lang)
    best = min(rows, key=lambda r: r["emit"])
    lines.append((f"en küçük emitans {best['emit']:.4g} pm ({_label(spec, lang)} = {best['x']:g}), kuramsal en küçüğün {best['ratio']:.3g} katı" if tr else
                  f"smallest emittance {best['emit']:.4g} pm ({_label(spec, lang)} = {best['x']:g}), {best['ratio']:.3g} times the theoretical minimum"))
    if spec["sweep"]["field"] == "e_gev":
        lines += _power_line(rows, "emit", "E", "ε", "2", lang)
    if spec["sweep"]["field"] == "achromats":
        lines += _power_line(rows, "emit", "N", "ε", "−3", lang, " (hücre aynı kalırsa θ³)" if tr else " (θ³ while the cell stays the same)")
    return lines, []


def fel_of(fields):
    from particle_lab import light as S
    f = {**FIELDS_FEL, **fields}
    return S.Fel(_get(f, "e_gev", 0.02, 100), _get(f, "ka", 1e-4, 100) * 1000, _get(f, "emit_n", 1e-3, 100) * 1e-6, _get(f, "spread", 0, 5) / 100, _get(f, "beta", 0.05, 500),
                 _get(f, "period", 1, 1000) / 1000, _get(f, "k", 0.05, 30))


def fel_growth(spread):
    """Growth of the power per unit z of the one-frequency equations with an energy spread (in units of ρ), from the slope of ln P in the
    exponential part; (rate, half the difference between the slopes of the two halves). 128 energies with 32 phases each."""
    from particle_lab import light as S
    start = 1e-9
    r = S.fel_run(start, 4096, 18.0 if spread < 0.4 else 40.0, 0.04, spread=spread, beamlets=32)
    z, p = r["z"], r["power"]
    i = np.nonzero((p > 1e-6) & (p < 1e-2) & (z > 5) & (np.arange(len(z)) <= int(np.argmax(p))))[0]
    if len(i) < 8:
        return NAN
    halves = [float(np.polyfit(z[q], np.log(p[q]), 1)[0]) for q in (i[: len(i) // 2], i[len(i) // 2:])]
    return float(np.polyfit(z[i], np.log(p[i]), 1)[0]), abs(halves[1] - halves[0]) / 2


def cubic_growth(spread):
    """Growth rate of the power at resonance from the dispersion relation of the linearised equations with a Gaussian energy spread:
    the field goes as exp(-iλz) with λ = ∫ f(p)/(λ - p)² dp (Bonifacio's units; without spread λ³ = 1); returns 2 Im λ. The root is
    followed from no spread to the one asked for."""
    from scipy.special import wofz

    def miss(lam, q):                                                     # the integral is -(1 + ζZ)/σ², ζ = λ/(√2 σ), Z the plasma dispersion
        if q < 0.05:                                                      # function; for a small spread its series
            return lam - (1 / lam ** 2 + 3 * q ** 2 / lam ** 4 + 15 * q ** 4 / lam ** 6)
        z = lam / (math.sqrt(2) * q)
        return lam + (1 + z * 1j * math.sqrt(math.pi) * wofz(z)) / q ** 2
    lam = complex(-0.5, math.sqrt(3) / 2)
    for q in np.linspace(0, spread, int(spread / 0.02) + 2):
        for _ in range(50):                                               # Newton with a numerical derivative
            g, d = miss(lam, q), 1e-6
            new = lam - g * d / (miss(lam + d, q) - g)
            done, lam = abs(new - lam) < 1e-12, new
            if done:
                break
    return 2 * lam.imag


def _measure_fel(f, seed, stopped):
    from particle_lab import light as S
    r = fel_of(f)
    if r.gain > 30 * r.gain_1d:
        return {}
    rate, err = fel_growth(r.spread / r.rho) if r.spread < 1.5 * r.rho else NAN
    return {"lam": (1e10 * r.wavelength, 0.0), "rho": (1e4 * r.rho, 0.0), "g1": (r.gain_1d * math.sqrt(3) / rate, r.gain_1d * math.sqrt(3) * err / rate ** 2) if rate > 0 else NAN,
            "gain": (r.gain, 0.0), "sat": (r.saturation / 1e9, 0.0), "zsat": (r.saturation_length, 0.0)}


def _exact_fel(f, key):
    """g1: the 1D gain length with this energy spread from the dispersion relation; lam: λu/2γ² (1 + K²/2) in practical units."""
    r = fel_of(f)
    if key == "g1":
        k = cubic_growth(r.spread / r.rho)
        return r.gain_1d * math.sqrt(3) / k if k > 0.05 else None
    if key == "lam":
        return 13.056 * 100 * r.period * (1 + r.k ** 2 / 2) / r.e_gev ** 2
    return None


def _analyse_fel(spec, rows, lang):
    tr = lang == "tr"
    rows = [r for r in rows if math.isfinite(r["gain"])]
    if not rows:
        return [("hiçbir noktada kazanç yok" if tr else "no gain at any point")], []
    lines = _compare_lines(rows, spec, _exact_fel, (("lam", "λ", "Å"), ("g1", "1B kazanç uzunluğu" if tr else "1D gain length", "m")), lang)
    best = min(rows, key=lambda r: r["zsat"])
    lines.append((f"en kısa doyum {best['zsat']:.4g} m ({_label(spec, lang)} = {best['x']:g}); üç boyutun kazanç uzunluğuna katkısı orada {best['gain'] / best['g1']:.3g} kat" if tr else
                  f"shortest saturation {best['zsat']:.4g} m ({_label(spec, lang)} = {best['x']:g}); three dimensions make the gain length {best['gain'] / best['g1']:.3g} times longer there"))
    if spec["sweep"]["field"] == "ka":
        lines += _power_line(rows, "rho", "I", "ρ", "1/3", lang)
    return lines, []


def plasma_of(fields):
    from particle_lab import light as S
    f = {**FIELDS_PLASMA, **fields}
    p = S.Plasma(_get(f, "density", 1e-4, 1000) * 1e24, _get(f, "a0", 0.05, 10), _get(f, "laser", 100, 20000) * 1e-9, _get(f, "pulse", 1, 5000) * 1e-15)
    ok = p.density <= 0.1 * p.critical and p.pulse * S.C <= 3 * p.wavelength
    return p, _get(f, "inject", 0.5, 1e5) / 1000, ok


@lru_cache(maxsize=256)
def _plasma_run(density, a0, laser, pulse, inject):
    from particle_lab import light as S
    p = S.Plasma(density, a0, laser, pulse)
    w = p.wake()
    return w, p.ride(w, inject)


def _measure_plasma(f, seed, stopped):
    from particle_lab import light as S
    p, inj, ok = plasma_of(f)
    if not ok:
        return {}
    w, r = _plasma_run(p.density, p.a0, p.laser, p.pulse, inj)
    amp = float(np.abs(w["field"][w["x"] < -1.5 * p.pulse * S.C * p.kp]).max())
    caught = r["energy"][-1] > 2 * inj and len(r["way"]) > 10
    i = int(np.argmax(r["energy"]))
    return {"lamp": (1e6 * p.wavelength, 0.0), "amp": (amp * p.field0 / 1e9, 0.0), "gain": (float(r["energy"][i]), 0.0) if caught else NAN, "way": (100 * float(r["way"][i]), 0.0) if caught else NAN,
            "lu": (p.gain_3d, 0.0), "drift": (1e3 * float(np.max(np.abs(r["h"] - r["h"][0]))), 0.0) if caught else NAN}


def _exact_plasma(f, key):
    """lamp: 33.4 µm / √n; amp: linear theory for a Gaussian pulse (a0 << 1); gain: energy from the constant of the motion
    γ(1 - β_p β) - φ at the top of the potential, without following the electron."""
    from particle_lab import light as S
    p, inj, ok = plasma_of(f)
    if not ok:
        return None
    if key == "lamp":
        return 33.4 / math.sqrt(p.density / 1e24)
    if key == "amp":
        s = p.pulse * S.C * p.kp / (2 * math.sqrt(math.log(2)))
        return p.a0 ** 2 / 4 * math.sqrt(math.pi) * s * math.exp(-s * s / 4) * p.field0 / 1e9
    if key == "gain":
        w, r = _plasma_run(p.density, p.a0, p.laser, p.pulse, inj)
        if not (r["energy"][-1] > 2 * inj and len(r["way"]) > 10):
            return None
        gp = p.gamma
        bp = math.sqrt(1 - 1 / gp ** 2)
        far = w["x"] < float(r["x"].max()) + 1e-9
        top = float(w["phi"][far & (w["x"] > r["x"][0])].max())
        h = float(r["h"][0]) + top
        return (gp ** 2 * (h + bp * math.sqrt(max(h * h - 1 / gp ** 2, 0.0))) - 1) * S.MC2
    return None


def _analyse_plasma(spec, rows, lang):
    tr = lang == "tr"
    rows = [r for r in rows if math.isfinite(r["amp"])]
    if not rows:
        return [("hiçbir noktada dalga yok (lazer giremiyor ya da darbe çok uzun)" if tr else "no wake at any point (the laser cannot enter, or the pulse is too long)")], []
    lines = _compare_lines(rows, spec, _exact_plasma, (("lamp", "λ_p", "µm"), ("gain", "tek elektronun enerjisi" if tr else "energy of the electron", "GeV")), lang)
    _sw, _se, fields = _of(spec)
    weak = [r for r in rows if plasma_of(fields(r))[0].a0 <= 0.3]
    if weak:
        r = max(weak, key=lambda q: abs(q["amp"] / _exact_plasma(fields(q), "amp") - 1))
        lines.append((f"zayıf lazerde (a₀ ≤ 0,3) alan doğrusal kuramdan en çok %{100 * abs(r['amp'] / _exact_plasma(fields(r), 'amp') - 1):.2g} ayrılıyor" if tr else
                      f"for a weak laser (a₀ ≤ 0.3) the field departs from linear theory by at most {100 * abs(r['amp'] / _exact_plasma(fields(r), 'amp') - 1):.2g} %"))
    best = max((r for r in rows if math.isfinite(r["gain"])), key=lambda r: r["gain"], default=None)
    if best:
        lines.append((f"en yüksek enerji {best['gain']:.4g} GeV, {best['way']:.4g} cm'de ({_label(spec, lang)} = {best['x']:g}); 3B ölçekleme (Lu 2007) orada {best['lu']:.4g} GeV" if tr else
                      f"highest energy {best['gain']:.4g} GeV after {best['way']:.4g} cm ({_label(spec, lang)} = {best['x']:g}); the 3D scaling (Lu 2007) gives {best['lu']:.4g} GeV there"))
    return lines, []


# --------------------------------------------------------------------------------------------------------- the studies
_PDG = "Particle Data Group, Review of Particle Physics, Passage of particles through matter; Atomic and Nuclear Properties of Materials"
_NIST = "J.H. Hubbell, S.M. Seltzer, NIST X-Ray Mass Attenuation Coefficients (SRD 126)"
_KIM = "K.-J. Kim, in X-Ray Data Booklet (LBNL), sec. 2.1"


def _matter_sources(fields):
    b = {**FIELDS_MATTER, **fields}["beam"]
    if b == "gamma":
        return (_NIST, _PDG)
    if b in ("e-", "e+"):
        return (_PDG, "S.M. Seltzer, M.J. Berger, NBSIR 82-2550-A (1983): collision loss of electrons")
    return ("NIST PSTAR (SRD 124): ranges of protons", _PDG, "T. Bortfeld, Med. Phys. 24, 2024 (1997): σ = 0.012·R^0.935 cm for protons in water")


STUDIES_TABS = {
    ("matter", None): Study(
        quantities=(("through", ("Arkadan çıkan birincil", "Primaries out behind"), "%"), ("straight", ("Etkileşmeden geçen foton", "Photons without interaction"), "%"),
                    ("range", ("Ortalama durma derinliği", "Mean stopping depth"), "cm"), ("straggle", ("Durma derinliğinin yayılımı", "Spread of the stopping depth"), "cm"),
                    ("peak", ("Duş doruğunun derinliği", "Depth of the shower maximum"), "cm"), ("dep", ("Bırakılan enerji", "Energy deposited"), "%"),
                    ("esc", ("Kaçan enerji", "Energy escaping"), "%"), ("gout", ("Arkadan çıkan foton / birincil", "Photons out behind / primary"), "")),
        measure=_measure_matter, exact=_exact_matter, analyse=_analyse_matter, sources=_matter_sources,
        method=("Sekmenin Monte Carlo'su (particle_lab.transport): yoğunlaştırılmış adımlar, Bethe ve Berger–Seltzer kaybı, Highland saçılması, eşik üstü "
                "vuruş elektronları, frenleme ışıması, fotoelektrik, Compton, koherent saçılma, çift oluşumu; çekirdek tepkimeleri yalın, nötronlar izlenmez. Kesme "
                "300 MeV'in altında 50 keV, üstünde 0,5 MeV; vuruş elektronları ve fotonlar bunun dört katından (20 GeV üstünde E·10⁻⁴'ten) başlayarak tek tek izlenir; bloğun yarı genişliği uzunluğunun 0,35 katı (sekmenin hazır deneylerinin kendi kesmeleri ve genişliği "
                "burada kullanılmaz, taramada her nokta aynı kurala uysun diye). Hatalar: sayımlarda binom; durma derinliğinde σ/√n ve σ/√(2(n−1)); enerjilerde, "
                "10 keV üstü foton sayısında ve doruğun yerinde 10 bağımsız dilimin standart hatası; enerji payları giren enerjiye (bozunumda açığa çıkan durgun enerjiyle) göre. Doruk, profilin momentlerinden (t^(a−1)e^(−bt) için ortalama − "
                "varyans/ortalama; 100 MeV ve üstü e±, γ). Karşılaştırma: etkileşmeden geçen fotonda exp(−Σμρd); durma derinliğinde sürekli yavaşlama menzili "
                "(tek malzeme, parçacığın durdurulduğu enerjiye kadar: 0,1 MeV, α 0,2, ¹²C 0,6; çoklu saçılma yüzünden gerçek derinlik biraz kısadır); suda 50–250 MeV protonlarda Bortfeld'in 0,012·R^0,935 cm'i; 1 GeV ve "
                "üstü duşlarda PDG'nin t = ln(E/E_c) ∓ 0,5'i (bu yalın modelin doruğu ondan 0,3–0,6 X₀ önce gelir). Doz ya da zırh kararı için değildir.",
                "The Monte Carlo of the tab (particle_lab.transport): condensed steps, Bethe and Berger-Seltzer loss, Highland scattering, knock-on electrons above a "
                "cut, bremsstrahlung, photoelectric effect, Compton, coherent scattering, pair production; nuclear reactions simplified, neutrons not followed. The cut is "
                "50 keV below 300 MeV and 0.5 MeV above; knock-on electrons and photons are followed one by one from four times that (above 20 GeV from E·10⁻⁴); the half width of the block is 0.35 of its length (the own cuts and width of the tab's ready experiments are "
                "not used here, so that every point of a sweep follows one rule). Errors: binomial for counts; σ/√n and σ/√(2(n−1)) for the stopping depth; the standard "
                "error of 10 independent parts for energies, photon numbers (above 10 keV) and the place of the maximum; shares of energy are relative to the energy brought in (with the rest energy that decays set free). The maximum comes from the moments of the profile (mean − "
                "variance/mean for t^(a−1)e^(−bt); e±, γ of 100 MeV and more). Comparison: exp(−Σμρd) for photons without interaction; the range in continuous slowing "
                "down for the stopping depth (one material, down to the energy at which the particle is stopped: 0.1 MeV, α 0.2, ¹²C 0.6; with multiple scattering the real depth is a little shorter); Bortfeld's 0.012·R^0.935 cm for protons of "
                "50–250 MeV in water; PDG's t = ln(E/E_c) ∓ 0.5 for showers of 1 GeV and more (the maximum of this simplified model comes 0.3–0.6 X₀ before it). Not for dose or shielding decisions."),
        compare={"straight": ("exp(−Σμρd)", "exp(−Σμρd)"), "range": ("sürekli yavaşlama menzili", "CSDA range"), "straggle": ("Bortfeld 1997", "Bortfeld 1997"), "peak": ("PDG formülü", "PDG formula")},
        numeric=("energy", "thickness", "thickness2", "repeat", "field", "spread", "width", "n_total"),
        labels={"energy": ("enerji (MeV)", "energy (MeV)"), "thickness": ("kalınlık (cm)", "thickness (cm)"), "thickness2": ("2. kalınlık (cm)", "2nd thickness (cm)"),
                "repeat": ("yineleme", "layers repeated"), "field": ("B (T)", "B (T)"), "spread": ("σ_E (%)", "σ_E (%)"), "width": ("demet σ (mm)", "beam σ (mm)"),
                "n_total": ("parçacık", "particles")},
        defaults={"field": "energy", "start": 60, "stop": 160, "step": 20, "repeats": 1}),
    ("design", "tracking"): Study(
        quantities=(("r1", ("σ(pT)/pT, 1 GeV/c", "σ(pT)/pT, 1 GeV/c"), "%"), ("r10", ("σ(pT)/pT, 10 GeV/c", "σ(pT)/pT, 10 GeV/c"), "%"), ("r100", ("σ(pT)/pT, 100 GeV/c", "σ(pT)/pT, 100 GeV/c"), "%"),
                    ("d1", ("σ(d₀), 1 GeV/c", "σ(d₀), 1 GeV/c"), "µm"), ("d10", ("σ(d₀), 10 GeV/c", "σ(d₀), 10 GeV/c"), "µm"),
                    ("a", ("İsabet terimi a (σ/pT = a·pT)", "Hit term a (σ/pT = a·pT)"), "10⁻⁴/GeV"), ("b", ("Saçılma terimi b", "Scattering term b"), "%"), ("x0", ("Malzeme (TOF dahil)", "Material (with TOF)"), "% X₀")),
        measure=_measure_track, exact=_exact_track, analyse=_analyse_track,
        method=("Her noktada ve her pT'de 4000 pion iz çizilir: her katmanda Highland açısıyla bir sapma, her ölçüm katmanında nokta hatası; ize isabet ve saçılma "
                "kovaryansıyla ağırlıklı y₀ + φr + κr²/2 uyarlanır. Çözünürlük, bulunan κ ve y₀'ın gerçek değerden sapmasının karekök ortalaması; hatası σ/√(2N). "
                "Karşılaştırma: sekmenin kovaryans formülü (particle_lab.design.track_fit), yani aynı modelin iz çizilmeden verdiği sonuç. TURNA bir öğretim tasarımıdır.",
                "At every point and pT 4000 pion tracks are drawn: a kick of the Highland angle in every layer, the point error in every measuring layer; y₀ + φr + κr²/2 is "
                "fitted with the covariance of hits and scattering as weight. The resolution is the rms departure of the fitted κ and y₀ from the true values, its error "
                "σ/√(2N). Comparison: the covariance formula of the tab (particle_lab.design.track_fit), the result of the same model without drawing tracks. TURNA is a "
                "teaching design."),
        compare={k: ("kovaryans", "covariance") for k, _p, _i in POINTS_PT},
        sources=("R.L. Gluckstern, Nucl. Instrum. Methods 24, 381 (1963)", _PDG), numeric=("b_t", "sig_pix", "sig_strip", "x_layer", "n_strip", "r_out", "eta"),
        labels={"b_t": ("B (T)", "B (T)"), "sig_pix": ("piksel σ (µm)", "pixel σ (µm)"), "sig_strip": ("şerit σ (µm)", "strip σ (µm)"), "x_layer": ("katman (% X₀)", "layer (% X₀)"),
                "n_strip": ("şerit katmanı", "strip layers"), "r_out": ("dış yarıçap (m)", "outer radius (m)"), "eta": ("η", "η")},
        defaults={"field": "b_t", "start": 1, "stop": 4, "step": 0.5, "repeats": 1}),
    ("design", "calorimetry"): Study(
        quantities=(("tmax", ("Doruk derinliği", "Depth of the maximum"), "X₀ | λ"), ("d95", ("%95 derinliği", "95 % depth"), "X₀ | λ"), ("d98", ("%98 derinliği", "98 % depth"), "X₀ | λ"),
                    ("leak", ("Sızan pay", "Share leaking"), "%"), ("res", ("Kalorimetre σ(E)/E", "Calorimeter σ(E)/E"), "%"), ("trk", ("İzleyici σ(p)/p", "Tracker σ(p)/p"), "%")),
        measure=_measure_calo, exact=_exact_calo, analyse=_analyse_calo,
        method=("Sağanak profilinden 200 000 derinlik çekilir; sızan pay ve %95, %98 derinlikleri bunlardan (hatalar binom ve sıra istatistiği). e ve γ: PDG'nin gama "
                "fonksiyonu profili, b = 0,5, t_max = ln(E/E_c) ∓ 0,5, PbWO₄, birim X₀. π: aynı biçim, t_max = 0,2 ln E + 0,7 ve %95'i t_max + E^0,3'te, birim λ, ECAL ve "
                "HCAL birlikte. Karşılaştırma: tamamlanmamış gama fonksiyonu; pionlarda ayrıca ATLAS Tile demet ölçümü. Profil ortalama sağanağındır, "
                "sağanaktan sağanağa dalgalanma yoktur; çözünürlük terimleri seçimdir.",
                "200 000 depths are drawn from the shower profile; the share leaking and the 95 and 98 % depths come from them (errors: binomial and from the ranks). e and γ: PDG's "
                "gamma-function profile, b = 0.5, t_max = ln(E/E_c) ∓ 0.5, PbWO₄, in X₀. π: the same shape, t_max = 0.2 ln E + 0.7 with 95 % within t_max + E^0.3, in λ, ECAL and "
                "HCAL together. Comparison: the incomplete gamma function; for pions also the ATLAS Tile beam measurement. The profile is that of the mean shower, without "
                "fluctuations from shower to shower; the resolution terms are choices."),
        compare={k: ("tamamlanmamış Γ", "incomplete Γ") for k in ("d95", "d98", "leak")},
        sources=(_PDG, "J. Stachel, Detectors in Nuclear and Particle Physics, Heidelberg lecture notes (2015), sec. 9.1",
                 "T. Carli, C. Helsens, A. Henriques Correia, C. Solans Sánchez, CERN note (2018), arXiv:1604.01415, table 2"), numeric=("e_gev", "ecal_x0", "hcal_lam", "eta"),
        labels={"e_gev": ("E (GeV)", "E (GeV)"), "ecal_x0": ("ECAL (X₀)", "ECAL (X₀)"), "hcal_lam": ("HCAL (λ)", "HCAL (λ)"), "eta": ("η", "η")},
        defaults={"field": "e_gev", "start": 20, "stop": 200, "step": 20, "repeats": 1}),
    ("design", "timing"): Study(
        quantities=(("lim_ep", ("e/π, 3σ sınırı", "e/π, 3σ limit"), "GeV/c"), ("lim_pk", ("π/K, 3σ sınırı", "π/K, 3σ limit"), "GeV/c"), ("lim_kp", ("K/p, 3σ sınırı", "K/p, 3σ limit"), "GeV/c"),
                    ("mis", ("Sınırda K sanılan π", "π taken for K at the limit"), "%"), ("sep", ("Sınırda ölçülen ayrılma", "Separation measured at the limit"), "σ")),
        measure=_measure_timing, exact=_exact_timing, analyse=_analyse_timing,
        method=("3σ sınırı, alan içinde eğri yol boyunca iki kütlenin uçuş süresi farkının 3σ_t olduğu en yüksek momentumdur (Brent). π/K sınırında 20 000 pion ve 20 000 kaonun "
                "süresi σ_t ile çekilir: ortadan kesince K sanılan pion payı (binom hatası) ve ölçülen ayrılma. Karşılaştırma: düz yolda ve p ≫ m'de "
                "p = √(LΔm²/(2c·3σ_t)); kesişim için erfc(1,5/√2)/2 = %6,68 ve 3. e/π sınırı 1 GeV/c'nin altındadır: orada p ≫ m tutmaz, ayrılık bundandır.",
                "The 3σ limit is the highest momentum at which the flight times of two masses along the curved path differ by 3σ_t (Brent). At the π/K limit the times of 20 000 "
                "pions and 20 000 kaons are drawn with σ_t: the share of pions taken for kaons by a cut half way (binomial error) and the separation measured. Comparison: "
                "p = √(LΔm²/(2c·3σ_t)) for a straight path and p ≫ m; for the overlap erfc(1.5/√2)/2 = 6.68 % and 3. The e/π limit lies below 1 GeV/c, where p ≫ m does "
                "not hold: hence the departure there."),
        compare={**{k: ("düz yol, p ≫ m", "straight path, p ≫ m") for k, _a, _b in PAIRS}, "mis": ("erfc", "erfc"), "sep": ("tanım", "definition")},
        sources=("Particle Data Group, Review of Particle Physics, Particle detectors at accelerators: time of flight",), numeric=("sigma_ps", "r_tof", "b_t", "eta"),
        labels={"sigma_ps": ("σ_t (ps)", "σ_t (ps)"), "r_tof": ("R (m)", "R (m)"), "b_t": ("B (T)", "B (T)"), "eta": ("η", "η")},
        defaults={"field": "sigma_ps", "start": 20, "stop": 160, "step": 20, "repeats": 1}),
    ("ring", None): Study(
        quantities=(("qx", ("İzlenen yatay ayar (kesir)", "Tracked horizontal tune (fraction)"), ""), ("chrom", ("İzlenen kromatiklik dQ/dδ", "Tracked chromaticity dQ/dδ"), ""),
                    ("qs", ("10³ × sinkrotron ayarı", "10³ × synchrotron tune"), ""), ("bucket", ("RF kovasının yarı yüksekliği", "Half height of the RF bucket"), "%"),
                    ("alive", ("512 turda kalan", "Left after 512 turns"), "%"), ("emit", ("512 tur sonra yatay emitans", "Horizontal emittance after 512 turns"), "mm mrad"), ("u0", ("Tur başına ışıma", "Radiated per turn"), "keV")),
        measure=_measure_ring, exact=_exact_ring, analyse=_analyse_ring,
        method=("Sekmenin izleyicisi (particle_lab.accelerator): ince mercekli FODO hücreleri, dipoller, sekstupoller, turda bir RF kavitesi ve istenirse sinkrotron ışıması. "
                "Formdaki demet 512 tur izlenir: ayar, demet merkezinin (x, x′) Hann pencereli Fourier dönüşümünden (hatası iki yarının farkı/2 ya da frekans adımı, çizgi genişliği |Q′|σ_δ ile birlikte); "
                "kalan pay binom hatasıyla; emitans, dağılım çıkarılarak, hatası ε/√n. Kromatiklik, δ = ±2·10⁻⁴'te izlenen parçacıkların bir turluk matrisinden. Sinkrotron ayarı ve kova "
                "yüksekliği boyuna haritayla: küçük salınımın frekansı ve kaçmayan en büyük δ (hatası adım/√12); kayıplar sabit enerji olarak alınır, sönüm ve gürültü yok. "
                "Karşılaştırma: ince mercek formülleri, doğrusal sinkrotron ayarı, ayrılma eğrisi; emitansta "
                "ε_d + (ε₀ − ε_d)e^(−2n/τ) (ışımalı) ya da ε₀p₀/p (hızlandırmalı). Uzay yükü, iz alanları ve mıknatıs hataları yoktur.",
                "The tracker of the tab (particle_lab.accelerator): FODO cells with thin lenses, dipoles, sextupoles, one RF cavity per turn and, if wanted, synchrotron radiation. "
                "The beam of the form is followed for 512 turns: the tune from the Fourier transform (Hann window) of the beam centre (x, x′), its error half the difference of "
                "the two halves or the frequency step, joined with the width of the line |Q′|σ_δ; the share left with its binomial error; the emittance with the dispersion taken out, error ε/√n. The "
                "chromaticity from the one-turn matrix of tracked particles at δ = ±2·10⁻⁴. Synchrotron tune and bucket height with the longitudinal map: the frequency of a small "
                "oscillation and the largest δ that does not escape (error step/√12); the losses enter as a constant energy, without damping or noise. Comparison: thin-lens "
                "formulas, the linear synchrotron tune, the separatrix; for the emittance ε_d + (ε₀ − ε_d)e^(−2n/τ) (with radiation) or ε₀p₀/p (with acceleration). No space "
                "charge, wake fields or magnet errors."),
        compare={"qx": ("ince mercek", "thin lens"), "chrom": ("formül", "formula"), "qs": ("formül", "formula"), "bucket": ("ayrılma eğrisi", "separatrix"), "emit": ("doğrusal demet", "linear beam")},
        sources=("E.D. Courant, H.S. Snyder, Ann. Phys. 3, 1 (1958)", "S.Y. Lee, Accelerator Physics, World Scientific: FODO cells, chromaticity, synchrotron motion, emittance",
                 "M. Sands, The Physics of Electron Storage Rings, SLAC-121 (1970): damping and quantum excitation"),
        numeric=("focal", "p_gev", "cells", "cell_m", "emit", "dp", "volt", "accel", "sext", "sext_d", "offset", "n_total"),
        labels={"focal": ("f (m)", "f (m)"), "p_gev": ("p (GeV/c)", "p (GeV/c)"), "cells": ("hücre", "cells"), "cell_m": ("hücre boyu (m)", "cell length (m)"), "emit": ("ε (mm mrad)", "ε (mm mrad)"),
                "dp": ("δ (%)", "δ (%)"), "volt": ("V (MV)", "V (MV)"), "accel": ("hızlandırma (MeV/tur)", "gain (MeV/turn)"), "sext": ("sekstupol QF", "sextupole QF"),
                "sext_d": ("sekstupol QD", "sextupole QD"), "offset": ("kayma (mm)", "offset (mm)"), "n_total": ("parçacık", "particles")},
        defaults={"field": "focal", "start": 3.2, "stop": 7.2, "step": 0.4, "repeats": 1}),
    ("light", "bend"): Study(
        quantities=(("ec", ("Kritik enerji E_c", "Critical energy E_c"), "keV"), ("flux", ("Akı, bütün düşey açılar", "Flux, all vertical angles"), "10¹³/(s mrad ‰)"), ("open", ("Düşey açının karekök ortalaması", "Vertical angle, rms"), "mrad"),
                    ("pol", ("Halka düzleminde kutuplu pay", "Share polarised in the plane"), "%"), ("power", ("Bütün halkanın gücü", "Power of the whole ring"), "kW")),
        measure=_measure_bend, exact=_exact_bend, analyse=_analyse_bend,
        method=("Schwinger'in açısal dağılımı (K₂/₃, K₁/₃) düşey açı üzerinden 4001 noktada Simpson'la toplanır: akı, açının karekök ortalaması ve kutuplu pay. Güç, bütün tayfın "
                "(10⁻⁷–40 E_c) toplamı. Hata, noktaların yarısıyla fark. Karşılaştırma: akıda K₅/₃ integralli evrensel fonksiyon, E_c = 0,665E²B keV, güç 88,46E⁴I/ρ kW.",
                "Schwinger's angular distribution (K₂/₃, K₁/₃) summed over the vertical angle with Simpson's rule at 4001 points: flux, rms angle and polarised share. The power is "
                "the sum of the whole spectrum (10⁻⁷–40 E_c). Error: the difference from half the points. Comparison: the universal function with the integral of K₅/₃ for the "
                "flux, E_c = 0.665E²B keV, power 88.46E⁴I/ρ kW."),
        compare={"ec": ("0,665·E²·B", "0.665·E²·B"), "flux": ("K₅/₃ integrali", "integral of K₅/₃"), "power": ("88,46·E⁴·I/ρ", "88.46·E⁴·I/ρ")},
        sources=("J. Schwinger, Phys. Rev. 75, 1912 (1949)", _KIM), numeric=("kev", "e_gev", "b_t", "ma"),
        labels={"kev": ("foton (keV)", "photon (keV)"), "e_gev": ("E (GeV)", "E (GeV)"), "b_t": ("B (T)", "B (T)"), "ma": ("I (mA)", "I (mA)")},
        defaults={"field": "kev", "start": 1, "stop": 40, "step": 1, "repeats": 1}),
    ("light", "undulator"): Study(
        quantities=(("ev", ("Foton enerjisi (harmonik)", "Photon energy (harmonic)"), "keV"), ("dens", ("Eksende yoğunluk", "Density on the axis"), "10¹⁷/(s mrad² ‰)"), ("flux", ("Merkez konide akı", "Flux in the central cone"), "10¹⁴/(s ‰)"),
                    ("bril", ("Parlaklık", "Brilliance"), "10²⁰/(s mm² mrad² ‰)"), ("coh", ("Eşevreli pay", "Coherent part"), "%"), ("field", ("Alan", "Field"), "T"), ("power", ("Güç", "Power"), "kW")),
        measure=_measure_und, exact=_exact_und, analyse=_analyse_und,
        method=("Eksendeki yoğunluk elektronun bir periyottaki yolundan (Liénard–Wiechert, uzak alan) toplanır, N periyot eş fazlı; Bessel fonksiyonu kullanılmaz. Hata, noktaların "
                "yarısıyla fark. Akı = yoğunluk × 2πλ/(2L); parlaklık = akı/(4π²ΣxΣx′ΣyΣy′), enerji yayılımının tek elektron konisine etkisi Tanaka ve Kitamura'dan. Karşılaştırma: "
                "Bessel formülü (F_n), E = 0,950nE²/(λu(1 + K²/2)) keV, K = 0,934Bλu, P = 0,633E²B²LI kW. ‰: %0,1 bant genişliği.",
                "The density on the axis is summed from the electron's path through one period (Liénard-Wiechert, far field), N periods in phase; no Bessel functions. Error: the "
                "difference from half the points. Flux = density × 2πλ/(2L); brilliance = flux/(4π²ΣxΣx′ΣyΣy′), with the effect of the energy spread on the cone of one electron after "
                "Tanaka and Kitamura. Comparison: the Bessel formula (F_n), E = 0.950nE²/(λu(1 + K²/2)) keV, K = 0.934Bλu, P = 0.633E²B²LI kW. ‰: 0.1 % bandwidth."),
        compare={"ev": ("0,950 formülü", "0.950 formula"), "dens": ("Bessel, F_n", "Bessel, F_n"), "flux": ("Bessel, F_n", "Bessel, F_n"), "bril": ("Bessel, F_n", "Bessel, F_n"),
                 "field": ("0,934 formülü", "0.934 formula"), "power": ("0,633 formülü", "0.633 formula")},
        sources=(_KIM, "T. Tanaka, H. Kitamura, J. Synchrotron Rad. 16, 380 (2009)"), numeric=("k", "e_gev", "period", "periods", "harmonic", "ma", "ex", "ey", "bx", "by", "spread"),
        labels={"k": ("K", "K"), "e_gev": ("E (GeV)", "E (GeV)"), "period": ("λu (mm)", "λu (mm)"), "periods": ("periyot sayısı", "periods"), "harmonic": ("harmonik", "harmonic"), "ma": ("I (mA)", "I (mA)"),
                "ex": ("εx (pm)", "εx (pm)"), "ey": ("εy (pm)", "εy (pm)"), "bx": ("βx (m)", "βx (m)"), "by": ("βy (m)", "βy (m)"), "spread": ("σ_E (%)", "σ_E (%)")},
        defaults={"field": "k", "start": 0.6, "stop": 2.4, "step": 0.2, "series": "harmonic", "values": "1, 3, 5", "repeats": 1}),
    ("light", "mba"): Study(
        quantities=(("emit", ("Yatay emitans", "Horizontal emittance"), "pm"), ("ratio", ("Kuramsal en küçüğe oranı", "Ratio to the theoretical minimum"), ""), ("loss", ("Tur başına kayıp", "Loss per turn"), "keV"),
                    ("alpha", ("10⁴ × momentum sıkışması", "10⁴ × momentum compaction"), ""), ("spread", ("Enerji yayılımı", "Energy spread"), "%"), ("jx", ("J_x", "J_x"), ""),
                    ("coh", ("Eşevreli pay", "Coherent part"), "%"), ("grad", ("Dipol gradyanı", "Dipole gradient"), "T/m")),
        measure=_measure_mba, exact=_exact_mba, analyse=_analyse_mba,
        method=("Birim hücrenin (gradyanlı kalın dipol, iki kuadrupol) kesin doğrusal optiği; gradyanlar istenen faz ilerlemelerine çözülür, ışıma integralleri I₁–I₅ hücre "
                "boyunca toplanır; uç dipoller ideal sayılır, bu yüzden emitans gerçek halkadan biraz küçük çıkar. Hesap belirlenimcidir. Karşılaştırma yalnız MAX IV'ün kendi hücresinde "
                "(yayımlanan 328 pm, 360 keV, 3,07·10⁻⁴, %0,077, J_x 1,86); öteki noktalarda yayımlanmış değer yoktur. Kararlı hücresi olmayan nokta boş kalır.",
                "Exact linear optics of the unit cell (thick gradient dipole, two quadrupoles); the gradients are solved for the wanted phase advances, the radiation integrals I₁–I₅ summed "
                "along the cell; the end dipoles are idealised, so the emittance comes out somewhat smaller than in the real ring. The calculation is deterministic. Comparison only at "
                "MAX IV's own cell (published 328 pm, 360 keV, 3.07·10⁻⁴, 0.077 %, J_x 1.86); there is no published value for the other points. A point without a stable cell stays empty."),
        compare={k: ("MAX IV (yayımlanan)", "MAX IV (published)") for k in MAX_IV}, fine=False,
        sources=("P.F. Tavares et al., J. Synchrotron Rad. 21, 862 (2014): MAX IV", "A. Wolski, Low-emittance storage rings, arXiv:1507.02213"),
        numeric=("bends", "achromats", "e_gev", "cell_m", "dipole_m", "tune_x", "tune_y", "circ", "kev", "ey"),
        labels={"bends": ("akromatta dipol", "dipoles per achromat"), "achromats": ("akromat", "achromats"), "e_gev": ("E (GeV)", "E (GeV)"), "cell_m": ("hücre (m)", "cell (m)"), "dipole_m": ("dipol (m)", "dipole (m)"),
                "tune_x": ("ν_x", "ν_x"), "tune_y": ("ν_y", "ν_y"), "circ": ("çevre (m)", "circumference (m)"), "kev": ("foton (keV)", "photon (keV)"), "ey": ("εy (pm)", "εy (pm)")},
        defaults={"field": "tune_x", "start": 0.2, "stop": 0.4, "step": 0.013, "repeats": 1}),
    ("light", "fel"): Study(
        quantities=(("lam", ("Dalga boyu", "Wavelength"), "Å"), ("rho", ("10⁴ × Pierce parametresi ρ", "10⁴ × Pierce parameter ρ"), ""), ("g1", ("1B kazanç uzunluğu (benzetim)", "1D gain length (simulated)"), "m"),
                    ("gain", ("3B kazanç uzunluğu (Ming Xie)", "3D gain length (Ming Xie)"), "m"), ("sat", ("Doyum gücü", "Power at saturation"), "GW"), ("zsat", ("Doyum uzunluğu", "Saturation length"), "m")),
        measure=_measure_fel, exact=_exact_fel, analyse=_analyse_fel,
        method=("Tek frekanslı, bir boyutlu denklemler 4096 elektronla, verilen enerji yayılımıyla ve rezonansta RK4 ile çözülür (128 enerji × 32 faz, sessiz başlangıç); gücün üstel büyüdüğü bölgenin (10⁻⁶–10⁻², "
                "Bonifacio birimi) eğiminden 1B kazanç uzunluğu, hatası iki yarının eğim farkı/2. Karşılaştırma: Gauss yayılımlı "
                "doğrusallaştırılmış denklemlerin dağılım bağıntısı λ = ∫f(p)/(λ − p)²dp. 3B kazanç, doyum gücü ve uzunluğu Ming Xie'nin uyarladığı formülden (Huang ve Kim 2007); "
                "dalga boyu 13,056λu[cm](1 + K²/2)/E² Å ile. SASE sivrileri ve inceltme (taper) yoktur.",
                "The one-frequency, one-dimensional equations are solved with RK4 for 4096 electrons with the given energy spread at resonance (128 energies × 32 phases, a quiet start); the slope of the exponential part of the "
                "power (10⁻⁶–10⁻² in Bonifacio's units) gives the 1D gain length, its error half the difference between the slopes of the two halves. "
                "Comparison: the dispersion relation of the linearised equations with a Gaussian spread, λ = ∫f(p)/(λ − p)²dp. 3D gain, power and length of saturation from Ming "
                "Xie's fit (Huang and Kim 2007); the wavelength against 13.056λu[cm](1 + K²/2)/E² Å. No SASE spikes, no taper."),
        compare={"lam": ("13,056 formülü", "13.056 formula"), "g1": ("dağılım bağıntısı", "dispersion relation")},
        sources=("R. Bonifacio, C. Pellegrini, L.M. Narducci, Opt. Commun. 50, 373 (1984)", "Z. Huang, K.-J. Kim, Phys. Rev. ST Accel. Beams 10, 034801 (2007), with M. Xie's fit"),
        numeric=("ka", "e_gev", "period", "k", "emit_n", "spread", "beta"),
        labels={"ka": ("I (kA)", "I (kA)"), "e_gev": ("E (GeV)", "E (GeV)"), "period": ("λu (mm)", "λu (mm)"), "k": ("K", "K"), "emit_n": ("εn (µm)", "εn (µm)"), "spread": ("σ_E (%)", "σ_E (%)"), "beta": ("β (m)", "β (m)")},
        defaults={"field": "ka", "start": 1, "stop": 6, "step": 0.5, "repeats": 1}),
    ("light", "plasma"): Study(
        quantities=(("lamp", ("Plazma dalga boyu", "Plasma wavelength"), "µm"), ("amp", ("Dalganın en büyük alanı", "Largest field of the wake"), "GV/m"), ("gain", ("Tek elektronun enerjisi (1B)", "Energy of the electron (1D)"), "GeV"),
                    ("way", ("O enerjiye kadar yol", "Way to that energy"), "cm"), ("lu", ("3B ölçekleme kazancı (Lu)", "Gain of the 3D scaling (Lu)"), "GeV"), ("drift", ("10³ × hareket sabitinin kayması", "10³ × drift of the constant of motion"), "")),
        measure=_measure_plasma, exact=_exact_plasma, analyse=_analyse_plasma,
        method=("Gauss darbesinin ardındaki bir boyutlu, doğrusal olmayan, yarı durağan plazma dalgası RK4 ile (4000 nokta); ilk dalganın arkasına konan elektron hızlandıran bölgeden çıkana dek izlenir. "
                "Hesap belirlenimcidir; γ(1 − β_pβ) − φ sabitinin kayması ayrıca yazılır. Karşılaştırma: λ_p = 33,4/√n µm (n: 10¹⁸ cm⁻³); alanda yalnız a₀ ≪ 1'de geçerli doğrusal kuram; enerjide "
                "elektron izlenmeden hareket sabitinden bulunan değer. Lazer zayıflamaz; demet yükü yoktur. Lazer giremiyorsa (n > 0,1n_c) ya da darbe 3λ_p'den uzunsa nokta boş kalır.",
                "The one-dimensional, nonlinear, quasi-static wake behind a Gaussian pulse with RK4 (4000 points); an electron put at the back of the first wave is followed until it leaves the accelerating "
                "part. The calculation is deterministic; the drift of the constant γ(1 − β_pβ) − φ is written too. Comparison: λ_p = 33.4/√n µm (n in 10¹⁸ cm⁻³); for the field linear theory, valid for "
                "a₀ ≪ 1 only; for the energy the value from the constant of motion, without following the electron. The laser does not weaken; no beam loading. The point stays empty when the laser "
                "cannot enter (n > 0.1n_c) or the pulse is longer than 3λ_p."),
        compare={"lamp": ("33,4/√n", "33.4/√n"), "amp": ("doğrusal kuram", "linear theory"), "gain": ("hareket sabiti", "constant of motion")}, fine=False,
        sources=("E. Esarey, C.B. Schroeder, W.P. Leemans, Rev. Mod. Phys. 81, 1229 (2009)", "W. Lu et al., Phys. Rev. ST Accel. Beams 10, 061301 (2007)"),
        numeric=("density", "a0", "laser", "pulse", "inject"),
        labels={"density": ("n (10¹⁸ cm⁻³)", "n (10¹⁸ cm⁻³)"), "a0": ("a₀", "a₀"), "laser": ("lazer (nm)", "laser (nm)"), "pulse": ("darbe (fs)", "pulse (fs)"), "inject": ("giriş (MeV)", "energy in (MeV)")},
        defaults={"field": "density", "start": 0.5, "stop": 3, "step": 0.25, "repeats": 1}),
}
DEFAULT_FIELDS_TABS = {("matter", None): FIELDS_MATTER, ("design", "tracking"): FIELDS_TRACK, ("design", "calorimetry"): FIELDS_CALO, ("design", "timing"): FIELDS_TIME, ("ring", None): FIELDS_RING,
                       ("light", "bend"): FIELDS_BEND, ("light", "undulator"): FIELDS_UND, ("light", "mba"): FIELDS_MBA, ("light", "fel"): FIELDS_FEL, ("light", "plasma"): FIELDS_PLASMA}
