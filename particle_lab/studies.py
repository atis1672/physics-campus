"""Research mode of the Nuclear and Particle Physics Laboratory (lab_common.research): what each experiment offers to a sweep.

Here the linac tab: acceleration in the cavities (tracking against the β = 1 formulas), the chicane (exact path length against the
linear compression formula) and the infrared free-electron laser. Through matter, detector design, ring and light sources come from
particle_lab.studies_tabs. The other tabs (nuclear, decay, scatter, neutrino, crystal, events) have no research mode yet."""
from __future__ import annotations

import math

from lab_common.research import COLOURS, Study, svg_chart
from particle_lab.studies_tabs import DEFAULT_FIELDS_TABS, STUDIES_TABS

FIELDS_RF = {"w_inj": "0.25", "n_cav": "4", "e_acc": "10", "phase": "0", "sigma_ps": "2", "spread_kev": "10", "count": "1000"}
FIELDS_CHICANE = {"w_mev": "30", "v_mev": "20.8", "phase": "-10", "sigma_ps": "2", "spread_kev": "20", "q_pc": "77", "theta": "10", "lb": "0.2", "d1": "1", "d2": "0.5"}
SOURCES = ("B. Aune et al., Phys. Rev. ST Accel. Beams 3, 092001 (2000): the TESLA nine-cell cavity",
           "A. Aksoy et al., IPAC2019, TUPMP048, and tarla-fel.org: the TARLA linac")


def _rf(f):
    g = {**FIELDS_RF, **f}
    return (float(g["w_inj"]), int(float(g["n_cav"])), float(g["e_acc"]), float(g["phase"]), float(g["sigma_ps"]), float(g["spread_kev"]), int(float(g["count"])))


def _measure_rf(f, seed, stopped):
    from particle_lab import linac as L
    w0, nc, e, ph, sig, spr, n = _rf(f)
    nan = (math.nan, math.nan)
    try:
        r = L.linac(w0, nc, e, ph, sig, spr, n=n, seed=seed)
    except ValueError:                                                    # every electron stopped: no point here
        return {"w": nan, "spread": nan, "len": nan, "crest": nan, "lost": (float(n), 0.0)}
    if r["ref_lost"]:                                                     # the reference stops: the phases of the cavities have no meaning
        return {"w": nan, "spread": nan, "len": nan, "crest": nan, "lost": (float(r["lost"]), 0.0)}
    m = len(r["end"][1])
    crest = math.degrees(float(r["phases"][0])) - ph
    return {"w": (float(r["ref_w"][-1]), 0.0), "spread": (1000 * r["w_rms"], 1000 * r["w_rms"] / math.sqrt(2 * m)),
            "len": (1e12 * r["t_rms"], 1e12 * r["t_rms"] / math.sqrt(2 * m)), "crest": (crest, 0.0), "lost": (float(r["lost"]), 0.0)}


def _exact_rf(f, key):
    """The β = 1 formulas: energy w_inj + N E L cos φ, spread from the cosine over the bunch, length unchanged, crest at 0."""
    from particle_lab import linac as L
    w0, nc, e, ph, sig, spr, _n = _rf(f)
    if key == "w":
        return w0 + L.gain_relativistic(nc, e, ph)
    if key == "spread":
        return 1000 * L.spread_relativistic(nc, e, ph, sig, spr)[1]
    return {"len": sig, "crest": 0.0, "lost": 0.0}.get(key)


def _analyse_rf(spec, rows, lang):
    tr = lang == "tr"
    if not rows:
        return [], []
    field = (spec.get("sweep") or {}).get("field", "phase")
    lines = []
    rows = [r for r in rows if math.isfinite(r["w"])]
    if not rows:
        return [], []
    worst = max(rows, key=lambda r: abs(r["w"] - (_exact_rf({**spec.get("fields", {}), field: str(r["x"])}, "w") or 0)))
    d = worst["w"] - _exact_rf({**spec.get("fields", {}), field: str(worst["x"])}, "w")
    lines.append((f"izlenen enerji ile β = 1 formülü arasındaki en büyük fark {d:+.4g} MeV ({field} = {worst['x']:g})" if tr else
                  f"largest difference between the tracked energy and the β = 1 formula {d:+.4g} MeV ({field} = {worst['x']:g})"))
    best = min(rows, key=lambda r: r["spread"])
    lines.append((f"en küçük enerji yayılımı {best['spread']:.4g} keV ({field} = {best['x']:g})" if tr else
                  f"smallest energy spread {best['spread']:.4g} keV ({field} = {best['x']:g})"))
    short = min(rows, key=lambda r: r["len"])
    lines.append((f"en kısa demet {short['len']:.4g} ps ({field} = {short['x']:g}); β = 1'de boy değişmez" if tr else
                  f"shortest bunch {short['len']:.4g} ps ({field} = {short['x']:g}); at β = 1 the length does not change"))
    sub = sorted(rows, key=lambda r: r["x"])
    x = [r["x"] for r in sub]
    chart = svg_chart("E", field, "MeV", [("tracking", x, [r["w"] for r in sub], None, COLOURS[0], False),
                                          ("β = 1", x, [_exact_rf({**spec.get("fields", {}), field: str(v)}, "w") for v in x], None, COLOURS[1], True)])
    return lines, [("analysis_energy.svg", chart)]


def _chicane(f):
    g = {**FIELDS_CHICANE, **f}
    return {k: float(v) for k, v in g.items()}


def _measure_chicane(f, seed, stopped):
    from particle_lab import linac as L
    g = _chicane(f)
    n = 20000
    c = L.compress(g["w_mev"], g["v_mev"], g["phase"], g["sigma_ps"], g["spread_kev"], g["q_pc"], g["theta"], g["lb"], g["d1"], g["d2"], n=n, seed=seed)
    ps = 1e12 / L.C
    top = max(int(c["hist"].max()), 1)
    return {"sigma": (c["sigma1"] * ps, c["sigma1"] * ps / math.sqrt(2 * n)), "ipeak": (c["i1"], c["i1"] / math.sqrt(top)), "r56": (1e3 * c["r56"], 0.0)}


def _exact_chicane(f, key):
    """σt from the linear formula √((1 + h R56)² σ² + R56² σδ²) with the exact R56; R56 from the small-angle formula."""
    from particle_lab import linac as L
    g = _chicane(f)
    if key == "r56":
        return 1e3 * L.r56_small_angle(g["theta"], g["lb"], g["d1"])
    if key != "sigma":
        return None
    p0 = g["w_mev"] + L.ME
    k = 2 * math.pi * L.F_RF / L.C
    h = g["v_mev"] * k * math.sin(math.radians(g["phase"])) / p0
    r56 = L.chicane_r56(g["theta"], g["lb"], g["d1"], g["d2"])[0]
    s0 = g["sigma_ps"] * 1e-12 * L.C
    sd = g["spread_kev"] * 1e-3 / p0
    return 1e12 / L.C * math.sqrt((1 + h * r56) ** 2 * s0 * s0 + (r56 * sd) ** 2)


def _analyse_chicane(spec, rows, lang):
    tr = lang == "tr"
    if not rows:
        return [], []
    field = (spec.get("sweep") or {}).get("field", "theta")
    best = min(rows, key=lambda r: r["sigma"])
    lin = _exact_chicane({**spec.get("fields", {}), field: str(best["x"])}, "sigma")
    lines = [(f"en kısa demet {best['sigma']:.4g} ps ({field} = {best['x']:g}, R56 = {best['r56']:.4g} mm); doğrusal formül orada {lin:.4g} ps" if tr else
              f"shortest bunch {best['sigma']:.4g} ps ({field} = {best['x']:g}, R56 = {best['r56']:.4g} mm); the linear formula gives {lin:.4g} ps there")]
    lines.append(("tam sıkıştırmaya yakın fark T566'dan (ikinci derece) ve başlangıç enerji yayılımından gelir" if tr else
                  "near full compression the difference comes from T566 (second order) and from the initial energy spread"))
    sub = sorted(rows, key=lambda r: r["x"])
    x = [r["x"] for r in sub]
    chart = svg_chart("σt", field, "ps", [("tracking", x, [r["sigma"] for r in sub], [r["sigma_err"] for r in sub], COLOURS[0], False),
                                          ("linear", x, [_exact_chicane({**spec.get("fields", {}), field: str(v)}, "sigma") for v in x], None, COLOURS[1], True)])
    return lines, [("analysis_compression.svg", chart)]


FIELDS_FEL = {"w_mev": "30", "und": "U90", "period": "90", "k": "1.5", "periods": "40"}


def _measure_fel(f, seed, stopped):
    from particle_lab import linac as L
    g = {**FIELDS_FEL, **f}
    e, per, k, n = float(g["w_mev"]), float(g["period"]), float(g["k"]), int(float(g["periods"]))
    lam = float(L.fel_wavelength(e, per, k))
    return {"lam": (1e6 * lam, 0.0), "ev": (1239.84198 / (1e6 * lam), 0.0), "width": (100.0 / n, 0.0), "b": (k / (0.93372 * per / 10), 0.0)}


def _analyse_fel(spec, rows, lang):
    tr = lang == "tr"
    if not rows:
        return [], []
    lo, hi = min(r["lam"] for r in rows), max(r["lam"] for r in rows)
    inside = [r for r in rows if 5 <= r["lam"] <= 350]
    return [(f"taranan aralıkta λ = {lo:.4g}–{hi:.4g} µm; {len(inside)}/{len(rows)} nokta TARLA'nın 5–350 µm aralığında" if tr else
             f"over the sweep λ = {lo:.4g}–{hi:.4g} µm; {len(inside)}/{len(rows)} points inside TARLA's 5–350 µm")], []


STUDIES = {
    ("linac", "rf"): Study(
        quantities=(("w", ("Çıkış enerjisi (referans)", "Energy out (reference)"), "MeV"), ("spread", ("Enerji yayılımı (rms)", "Energy spread (rms)"), "keV"),
                    ("len", ("Demet boyu σt", "Bunch length σt"), "ps"), ("crest", ("1. kovukta tepe kayması", "Crest shift in cavity 1"), "°"),
                    ("lost", ("Duran elektron", "Stopped electrons"), "")),
        measure=_measure_rf,
        method=("Her elektron 1,3 GHz, 9 hücreli π kipli duran dalga alanında E_z = 2E_acc sin(πz/d) sin(ωt + φ) izlenir (z girişteki iristen; alan irislerde sıfır): dW/dz = E_z ve dt/dz = 1/(βc), "
                "hücre başına 40 adımlı RK4. Her kovuk referans elektronun o anki enerjisiyle bulunan tepeye ayarlanır, sonra verilen faz kadar kaydırılır. "
                "20 keV'in altına düşen elektron durmuş sayılır. Yayılım ve boyun hatası σ/√(2N). Karşılaştırma: β = 1 formülleri.",
                "Every electron is tracked through the field of a 1.3 GHz nine-cell π-mode standing wave E_z = 2E_acc sin(πz/d) sin(ωt + φ) (z from the entrance iris; the field is zero at the irises): "
                "dW/dz = E_z and dt/dz = 1/(βc), RK4 with 40 steps per cell. Each cavity is set to the crest found from the reference electron's "
                "energy on arrival, then shifted by the given phase. An electron that falls below 20 keV counts as stopped. Errors of the spread "
                "and the length σ/√(2N). Comparison: the β = 1 formulas."),
        sources=SOURCES, exact=_exact_rf, analyse=_analyse_rf, numeric=("w_inj", "n_cav", "e_acc", "phase", "sigma_ps", "spread_kev"),
        labels={"w_inj": ("giriş enerjisi", "energy in"), "n_cav": ("kovuk", "cavities"), "e_acc": ("E_acc", "E_acc"), "phase": ("faz", "phase"),
                "sigma_ps": ("σt", "σt"), "spread_kev": ("σE", "σE")},
        defaults={"field": "phase", "start": -40, "stop": 20, "step": 5, "repeats": 1}),
    ("linac", "chicane"): Study(
        quantities=(("sigma", ("Demet boyu σt (sonra)", "Bunch length σt (after)"), "ps"), ("ipeak", ("Tepe akımı (sonra)", "Peak current (after)"), "A"),
                    ("r56", ("R56 (tam yol)", "R56 (exact path)"), "mm")),
        measure=_measure_chicane,
        method=("20 000 makroelektronun enerjisi son kovuklarda φ fazında kazanılır (cıvıltı ve eğrilik dahil); şikanda her birinin yolu dört dikdörtgen "
                "dipolün kesin geometrisinden hesaplanır (sin θ(δ) = sin θ₀/(1 + δ)). R56 ve T566 bu yoldan sonlu farkla. σt'nin hatası σ/√(2N), tepe "
                "akımınınki en dolu kutunun Poisson hatası. CSR, uzay yükü ve iz alanları yok.",
                "20 000 macroelectrons gain their energy in the last cavities at phase φ (chirp and curvature included); in the chicane the path of "
                "each comes from the exact geometry of four rectangular dipoles (sin θ(δ) = sin θ₀/(1 + δ)). R56 and T566 from that path by finite "
                "differences. Error of σt σ/√(2N), of the peak current the Poisson error of the fullest bin. No CSR, space charge or wake fields."),
        sources=SOURCES[:1], exact=_exact_chicane, analyse=_analyse_chicane, numeric=("theta", "lb", "d1", "d2", "phase", "v_mev", "sigma_ps", "spread_kev"),
        labels={"theta": ("θ", "θ"), "lb": ("dipol boyu", "dipole length"), "d1": ("d1", "d1"), "d2": ("d2", "d2"), "phase": ("faz", "phase"),
                "v_mev": ("son kazanç", "last gain"), "sigma_ps": ("σt", "σt"), "spread_kev": ("σE", "σE")},
        defaults={"field": "theta", "start": 2, "stop": 20, "step": 1, "repeats": 1}),
    ("linac", "irfel"): Study(
        quantities=(("lam", ("Dalga boyu λ", "Wavelength λ"), "µm"), ("ev", ("Foton enerjisi", "Photon energy"), "meV"), ("width", ("Çizgi genişliği 1/N", "Line width 1/N"), "%"),
                    ("b", ("Ondülatör alanı", "Undulator field"), "T")),
        measure=_measure_fel,
        method=("Düzlemsel ondülatörde eksen üstünde rezonans dalga boyu λ = λu(1 + K²/2)/(2γ²), alan B = K/(0,9337·λu[cm]), tek elektronun çizgi genişliği "
                "yaklaşık 1/N. Kazanç ve doyum hesaplanmaz.",
                "Resonant wavelength on the axis of a planar undulator λ = λu(1 + K²/2)/(2γ²), field B = K/(0.9337·λu[cm]), line width of one "
                "electron about 1/N. Gain and saturation are not calculated."),
        sources=("K.-J. Kim, in X-Ray Data Booklet (LBNL): undulator radiation", "H. Tugay, S. Özkorucuklu, SDU Journal of Science (E-Journal) 9, 95 (2014): U25 and U90"),
        analyse=_analyse_fel, numeric=("w_mev", "k", "period", "periods"),
        labels={"w_mev": ("elektron enerjisi", "electron energy"), "k": ("K", "K"), "period": ("periyot", "period"), "periods": ("periyot sayısı", "periods")},
        defaults={"field": "w_mev", "start": 15, "stop": 40, "step": 2.5, "series": "k", "values": "0.554, 1.5, 3.048", "repeats": 1}),
}
STUDIES.update(STUDIES_TABS)
DEFAULT_FIELDS = {("linac", "rf"): FIELDS_RF, ("linac", "chicane"): FIELDS_CHICANE, ("linac", "irfel"): FIELDS_FEL, **DEFAULT_FIELDS_TABS}
