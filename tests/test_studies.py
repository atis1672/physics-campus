"""Research mode of four tabs of the Nuclear and Particle Physics lab (particle_lab.studies_tabs): through matter, detector design,
accelerator ring, light sources. Every result is held against something the study was not made from: exp(-μx) and NIST's
coefficient, PSTAR's ranges, a second integration of the ring in this file, closed formulas, root finding here, published machines.
The default fields are those of the window, every study runs in the window and on the command line."""
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

import numpy as np  # noqa: E402

from lab_common import research as R  # noqa: E402
from particle_lab import design as D  # noqa: E402
from particle_lab import studies_tabs as T  # noqa: E402
from particle_lab.studies import DEFAULT_FIELDS, STUDIES  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


def study(page, kind, fields, field, values, repeats=1, seed=1, series=None):
    spec = {"lab": "particle", "page": page, "experiment": kind, "fields": fields, "sweep": {"field": field, "values": values}, "repeats": repeats, "seed": seed}
    if series:
        spec["series"] = {"field": series[0], "values": series[1]}
    st = STUDIES[(page, kind)]
    rows = R.combine(R.run(spec, st, DEFAULT_FIELDS[(page, kind)]), st)
    return spec, st, rows


def chi2(rows, key, want):
    return sum(((r[key] - w) / r[key + "_err"]) ** 2 for r, w in zip(rows, want)) / len(rows)


KINDS = [("matter", None), ("design", "tracking"), ("design", "calorimetry"), ("design", "timing"), ("ring", None), ("light", "bend"), ("light", "undulator"), ("light", "mba"),
         ("light", "fel"), ("light", "plasma")]
check("research mode covers every experiment of the four tabs (and the linac)", set(STUDIES) == set(KINDS) | {("linac", "rf"), ("linac", "chicane"), ("linac", "irfel")} and set(DEFAULT_FIELDS) == set(STUDIES))
for k in KINDS:
    st = STUDIES[k]
    q = [x[0] for x in st.quantities]
    m = st.method(DEFAULT_FIELDS[k]) if callable(st.method) else st.method
    check(f"{k}: Turkish and English texts, sources, labels of every swept field, a default sweep", len(m) == 2 and all(len(x) > 200 for x in m) and (st.sources(DEFAULT_FIELDS[k]) if callable(st.sources) else st.sources)
          and set(st.labels) == set(st.numeric) <= set(DEFAULT_FIELDS[k]) and st.defaults["field"] in st.numeric and set(st.compare) <= set(q) and all(len(x[1]) == 2 for x in st.quantities))

# ---------------------------------------------------------------- through matter
MU = 0.1103 * 11.35                                                       # NIST: μ/ρ of lead at 662 keV, cm²/g (between 0.1248 at 600 and 0.0887 at 800 keV)
spec, st, rows = study("matter", None, {"beam": "gamma", "energy": "662 keV", "material": "pb", "n_total": "20000"}, "thickness", [0.5, 1, 2, 3])
want = [100 * math.exp(-MU * r["x"]) for r in rows]
check(f"photons of 662 keV through 0.5–3 cm lead without interaction: exp(−μx) with NIST's μ (χ²/n = {chi2(rows, 'straight', want):.2f})", chi2(rows, "straight", want) < 3.5, (rows, want))
check("  more photons come out than without interaction (build-up)", all(r["through"] > r["straight"] for r in rows))
lines, _c = st.analyse(spec, rows, "en")
mu = next(x for x in lines if x.startswith("μ ="))
got, err = float(mu.split()[2]), float(mu.split()[4])
check(f"  μ from the slope of ln T: {got:.4g} ± {err:.2g} cm⁻¹ (NIST {MU:.4g})", abs(got - MU) < 3.5 * err, mu)
PSTAR = {50: 2.227, 100: 7.718, 150: 15.77}                               # CSDA range of protons in water, g/cm² (NIST SRD 124)
spec, st, rows = study("matter", None, {"n_total": "1000"}, "energy", list(PSTAR))
for r in rows:
    check(f"protons of {r['x']:g} MeV stop in water at {r['range']:.3f} ± {r['range_err']:.3f} cm (PSTAR {PSTAR[r['x']]}, within 0.6 %)", abs(r["range"] / PSTAR[r["x"]] - 1) < 0.006)
    w = 0.012 * PSTAR[r["x"]] ** 0.935
    check(f"  range straggling {r['straggle']:.4f} cm (Bortfeld {w:.4f}, within 15 %)", abs(r["straggle"] / w - 1) < 0.15)
p, pe = T.power_law(rows, "range")
check(f"  range ∝ E^{p:.3f} (Bragg-Kleeman exponent 1.77)", abs(p - 1.77) < 0.02)
_s, _st, rows = study("matter", None, {"energy": "150 MeV", "n_total": "1500"}, "spread", [1, 3])
for r in rows:                                                            # dR/dT = 1.77·R/T: the spread adds in quadrature
    w = math.hypot(0.012 * 15.77 ** 0.935, 1.77 * 15.77 * r["x"] / 100)
    check(f"energy spread of {r['x']:g} %: straggling {r['straggle']:.3f} ± {r['straggle_err']:.3f} cm (Bortfeld and 1.77·R·σ_E/E in quadrature {w:.3f})", abs(r["straggle"] - w) < 3.5 * r["straggle_err"] + 0.03 * w)
_s, _st, rows = study("matter", None, {"beam": "alpha", "material": "air", "thickness": "6", "n_total": "300"}, "energy", [5.486])
near = T._exact_matter({**T.FIELDS_MATTER, "beam": "alpha", "material": "air", "thickness": "6", "energy": "5.486"}, "range")
check(f"alphas in air: the comparison ends at the energy where the Monte Carlo stops them ({rows[0]['range']:.3f}, {near:.3f} cm)", abs(rows[0]["range"] / near - 1) < 0.005)
_s, _st, rows = study("matter", None, {"beam": "e-", "material": "pb", "thickness": "14", "n_total": "40"}, "energy", [1000, 5000])
for r in rows:
    t = r["peak"] / 0.5612
    w = math.log(r["x"] / 7.43) - 0.5
    check(f"shower of a {r['x'] / 1000:g} GeV electron in lead: maximum at {t:.2f} X₀ (PDG {w:.2f}, this model up to 0.9 earlier)", -0.9 < t - w < 0.4)
grow = (rows[1]["peak"] - rows[0]["peak"]) / 0.5612
check(f"  it moves by ln 5 = 1.61 X₀ from 1 to 5 GeV ({grow:.2f})", abs(grow - math.log(5)) < 0.6)
_s, _st, rows = study("matter", None, {"beam": "mu+", "material": "fe", "thickness": "30", "n_total": "100"}, "energy", [60])
check("energy shares count the rest energy set free by decays: deposited + escaping ≤ 100 %", rows[0]["dep"] + rows[0]["esc"] <= 100 + 1e-6, rows[0])
for bad in ({"beam": "kaon"}, {"energy": "much"}, {"material": "gold"}, {"thickness": "-1"}):
    try:
        T.matter_setup({**T.FIELDS_MATTER, **bad})
        check(f"a wrong field stops the study with a sentence: {bad}", False)
    except R.ResearchError as exc:
        check(f"a wrong field stops the study with a sentence: {bad}", next(iter(bad)) in str(exc))

# ---------------------------------------------------------------- detector design
_s, _st, rows = study("design", "tracking", {}, "b_t", [1, 2, 4], repeats=6)
for key, _pt, _i in T.POINTS_PT:
    w = [T._exact_track({"b_t": str(r["x"])}, key) for r in rows]
    check(f"tracking, {key}: simulated tracks against the covariance formula (χ²/n = {chi2(rows, key, w):.2f})", chi2(rows, key, w) < 4, rows)
check("tracking: the hit term falls as 1/B", abs(T.power_law(rows, "a")[0] + 1) < 1e-6)
_s, _st, rows = study("design", "calorimetry", {}, "e_gev", [10, 50, 200])
for r in rows:                                                            # b = 0.5: by numerical integration of the profile written here
    a = 0.5 * (math.log(r["x"] * 1000 / 9.64) - 0.5) + 1
    x = np.linspace(0, 25.8, 20001)
    inside = np.trapezoid(0.5 * (0.5 * x) ** (a - 1) * np.exp(-0.5 * x), x) / math.gamma(a)
    check(f"electron of {r['x']:g} GeV: leakage behind 25.8 X₀ {r['leak']:.3f} ± {r['leak_err']:.3f} % (integral of the profile {100 * (1 - inside):.3f} %)", abs(r["leak"] - 100 * (1 - inside)) < 3.5 * r["leak_err"])
for sw_, words in (([10, 50, 180], "against the ATLAS Tile"), ([3, 5], "10–180 GeV")):
    spec, st, rows = study("design", "calorimetry", {"particle": "pi"}, "e_gev", sw_)
    said_ = [st.analyse(spec, rows, x)[0] for x in ("tr", "en")]
    check(f"pions at {sw_} GeV: the summary says that the simple profile understates the leakage and that the Tile fit is for sizing",
          any(words in x and "understates the leakage" in x and "sizing" in x for x in said_[1]) and any("az gösterir" in x and "boyutlandırmada" in x for x in said_[0]), said_)
check("  and it is short of the Tile fit at every energy of the test beam", all(D.depth_for(0.98, e, em=False) < float(D.tile_98(e, "peak")) for e in (10, 20, 50, 100, 180)))
_s, _st, rows = study("design", "timing", {}, "sigma_ps", [20, 80, 160])
for r in rows:                                                            # flight times along the arc, written out here
    p, b, rr = r["lim_pk"], 2.0, 1.1
    rad = p / (0.299792458 * b)
    way = 2 * rad * math.asin(rr / (2 * rad))
    dt = way / 0.299792458 * (math.hypot(p, 0.493677) - math.hypot(p, 0.13957)) / p * 1000
    check(f"π/K at σ_t = {r['x']:g} ps: 3σ apart at {p:.3f} GeV/c", abs(dt / r["x"] - 3) < 1e-6, dt / r["x"])
    check(f"  pions taken for kaons there {r['mis']:.2f} ± {r['mis_err']:.2f} % (6.68)", abs(r["mis"] - 6.6807) < 3.5 * r["mis_err"])
check("a curl that never reaches the layer gives no limit", math.isnan(T.tof_limit(0.000511, 0.13957, 3.0, 80, 0, 6)))

# ---------------------------------------------------------------- ring
_s, st, rows = study("ring", None, {}, "focal", [2.4, 3.6, 5, 6.4])
check("ring: below f = L/4 there is no stable cell, the point stays empty", all(math.isnan(rows[0][q[0]]) for q in st.quantities))
check("ring: on a whole-number tune (f = 5 m, Q = 4) the beam centre gives no tune, the chromaticity stays", math.isnan(rows[2]["qx"]) and abs(rows[2]["chrom"] + 4.4106) < 1e-3, rows[2])
for r in (rows[1], rows[3]):
    f, L, n = r["x"], 10.0, 24
    q = n * 2 * math.asin(L / (4 * f)) / (2 * math.pi)
    d = (r["qx"] - q + 0.5) % 1 - 0.5
    check(f"ring, f = {f:g} m: tracked tune {r['qx']:.4f} ± {r['qx_err']:.4f} (thin lens {q % 1:.4f})", abs(d) < 2.5 * r["qx_err"])
    check(f"  tracked chromaticity {r['chrom']:.4f} (−N/π·tan(μ/2) = {-n / math.pi * math.tan(math.asin(L / (4 * f))):.4f})", abs(r["chrom"] / (-n / math.pi * math.tan(math.asin(L / (4 * f)))) - 1) < 1e-4)
    # bucket and synchrotron tune from the pendulum written here: δ' = V/(β²E) sin, φ' = 2π h η δ
    g = T.ring_of({"focal": str(f)})[0]
    e, m = g.energy_gev, g.mass_gev
    beta2 = 1 - (m / e) ** 2
    eta = abs(g.compaction() - (m / e) ** 2)
    qs = math.sqrt(40 * eta * 1e-3 / (2 * math.pi * beta2 * e))
    check(f"  synchrotron tune {r['qs'] / 1000:.6f} (√(hηeV/2πβ²E) = {qs:.6f})", abs(r["qs"] / 1000 / qs - 1) < 2e-3)
    check(f"  bucket half height {r['bucket']:.4f} ± {r['bucket_err']:.4f} % (2Q_s/hη = {200 * qs / (40 * eta):.4f})", abs(r["bucket"] - 200 * qs / (40 * eta)) < 3 * r["bucket_err"])
spec, st, rows = study("ring", None, {"offset": "0"}, "focal", [3.6, 6.4])
check("ring: without displacement the emittance is kept, and the noise of the beam centre is not taken for a tune", all(abs(r["emit"] - 1) < 3.5 * r["emit_err"] and math.isnan(r["qx"]) for r in rows)
      and any("offset" in x for x in st.analyse(spec, rows, "en")[0]), rows)
spec, st, rows = study("ring", None, {"n_total": "3000"}, "dp", [0.01, 0.2])
full = 1 + 4 ** 2 / (2 * T.ring_of({})[0].twiss()[0])
check(f"ring: a beam displaced by 4 mm filaments to ε + x₀²/2β = {full:.3f} ({rows[1]['emit']:.3f} ± {rows[1]['emit_err']:.3f}), and hardly at a small momentum spread", abs(rows[1]["emit"] - full) < 4 * rows[1]["emit_err"]
      and abs(rows[0]["emit"] - 1) < 4 * rows[0]["emit_err"], rows)
check("  the analysis says so", any("filamented" in x for x in st.analyse(spec, rows, "en")[0]))
_s, _st, rows = study("ring", None, {"beam": "e-", "p_gev": "5", "volt": "6", "offset": "0", "n_total": "3000"}, "p_gev", [3, 5, 10])
rho = 240 * 0.6 / (2 * math.pi)
check(f"electrons: radiated per turn {rows[1]['u0']:.0f} keV (88.46 E⁴/ρ = {88.46 * 625 / rho:.0f})", abs(rows[1]["u0"] / (88.46 * 625 / rho) - 1) < 1e-3)
check("  a cavity too weak for the losses at 10 GeV: the point stays empty", math.isnan(rows[2]["emit"]))
w = T._exact_ring({"beam": "e-", "p_gev": "5", "volt": "6", "offset": "0"}, "emit")
check(f"  emittance on its way to equilibrium after 512 turns: {rows[1]['emit']:.3f} ± {rows[1]['emit_err']:.3f} (formula {w:.3f})", abs(rows[1]["emit"] - w) < 3.5 * rows[1]["emit_err"])

# ---------------------------------------------------------------- light sources
_s, _st, rows = study("light", "bend", {}, "kev", [1, 5.985, 30])
G1 = {5.985: 0.6514}                                                      # X-Ray Data Booklet, G1(1)
f = 2.457e13 * 3 * 0.5 * G1[5.985] / 1e13                                 # 2.457·10¹³ E I G1(y): photons/(s mrad 0.1 %)
check(f"bending magnet: flux at E_c by adding up the vertical angles {rows[1]['flux']:.4f}·10¹³ (2.457·10¹³·E·I·G1(1) = {f:.4f})", abs(rows[1]["flux"] / f - 1) < 1e-3)
check(f"  power of the ring {rows[0]['power']:.2f} kW (88.46 E⁴I/ρ = {88.46 * 81 / (3 / 0.299792458) * 0.5:.2f})", abs(rows[0]["power"] / (88.46 * 81 / (3 / 0.299792458) * 0.5) - 1) < 1e-3)
check("  the light is narrower and more polarised at higher photon energy", rows[0]["open"] > rows[1]["open"] > rows[2]["open"] and rows[0]["pol"] < rows[1]["pol"] < rows[2]["pol"])
_s, _st, rows = study("light", "undulator", {}, "k", [0.6, 1.8], series=("harmonic", [1, 3]))
check("undulator: density on the axis from the electron's path equals the Bessel formula to 1e-6", all(abs(r["dens"] / T._exact_und({"k": str(r["x"]), "harmonic": str(r["series"])}, "dens") - 1) < 1e-6 for r in rows))
u = [r for r in rows if r["series"] == 1 and r["x"] == 1.8][0]
check(f"  first harmonic {u['ev']:.4f} keV (0.950E²/λu(1 + K²/2) = {0.950 * 9 / 1.8 / 2.62:.4f}), power {u['power']:.3f} kW (0.633E²B²LI)", abs(u["ev"] / (0.950 * 9 / 1.8 / 2.62) - 1) < 1e-3
      and abs(u["power"] / (0.633 * 9 * u["field"] ** 2 * 3.6 * 0.5) - 1) < 1e-3)
try:
    study("light", "undulator", {}, "harmonic", [2])
    check("an even harmonic is refused with a sentence", False)
except R.ResearchError as exc:
    check("an even harmonic is refused with a sentence", "harmonic" in str(exc))
spec, st, rows = study("light", "mba", {"circ": "2000"}, "achromats", [20, 25, 30, 40])
k = T.power_law(rows, "emit")
check(f"achromats: the emittance falls as the number of dipoles to the power {k[0]:.3f} (−3)", abs(k[0] + 3) < 0.01)
_s, _st, rows = study("light", "mba", {}, "e_gev", [3])
check(f"achromats: MAX IV's cell gives {rows[0]['emit']:.0f} pm (published 328; the ends are idealised), loss {rows[0]['loss']:.0f} keV (360), α {rows[0]['alpha']:.2f}·10⁻⁴ (3.07)",
      abs(rows[0]["emit"] / 328 - 1) < 0.16 and abs(rows[0]["loss"] / 360 - 1) < 0.05 and abs(rows[0]["alpha"] / 3.07 - 1) < 0.02)
check("  the published value stands only at that cell", T._exact_mba({}, "emit") == 328 and T._exact_mba({"bends": "9"}, "emit") is None)
for q in (0.0, 0.2, 0.6, 1.0):
    # the dispersion relation solved here by brute force: λ = ∫ f(p)/(λ − p)² dp on a fine grid of p, by secant steps
    pp = np.linspace(-8, 8, 40001) * max(q, 1e-9)
    w = np.exp(-pp ** 2 / 2 / max(q, 1e-9) ** 2)
    w /= w.sum()
    lam = complex(-0.5, math.sqrt(3) / 2)
    for step in np.linspace(0, 1, 26):
        for _ in range(12):
            h = lambda z: z - np.sum(w / (z - pp * step) ** 2)  # noqa: E731
            d = 1e-6
            lam -= h(lam) * d / (h(lam + d) - h(lam))
    check(f"FEL, spread {q:g} ρ: growth rate {T.cubic_growth(q):.5f} (integral on a grid {2 * lam.imag:.5f}; equations {T.fel_growth(max(q, 1e-6))[0]:.4f})",
          abs(T.cubic_growth(q) - 2 * lam.imag) < 1e-4 and abs(T.fel_growth(max(q, 1e-6))[0] / T.cubic_growth(q) - 1) < 0.015)
_s, _st, rows = study("light", "fel", {}, "ka", [1, 2, 4, 8])
check("FEL: ρ grows with the cube root of the current; LCLS's 1.5 Å", abs(T.power_law(rows, "rho")[0] - 1 / 3) < 1e-6 and abs(rows[0]["lam"] - 1.5) < 0.003)
_s, _st, rows = study("light", "fel", {"spread": "2"}, "ka", [1])
check("FEL: without gain the point stays empty", math.isnan(rows[0]["gain"]))
_s, _st, rows = study("light", "plasma", {}, "a0", [0.1, 0.2, 2])
s_ = 30e-15 * 299792458 * 2 * math.pi / 33.389e-6 / (2 * math.sqrt(math.log(2)))
for r in rows[:2]:
    w = r["x"] ** 2 / 4 * math.sqrt(math.pi) * s_ * math.exp(-s_ * s_ / 4) * 96.16
    check(f"plasma, a₀ = {r['x']:g}: field {r['amp']:.4f} GV/m (linear theory {w:.4f})", abs(r["amp"] / w - 1) < 0.015)
w = T._exact_plasma({"a0": "2"}, "gain")
check(f"plasma, a₀ = 2: energy of the electron {rows[2]['gain']:.4f} GeV, from the constant of motion {w:.4f}", abs(rows[2]["gain"] / w - 1) < 1e-3)
_s, _st, rows = study("light", "plasma", {}, "density", [1, 200])
check("plasma: where the laser cannot enter the point stays empty", math.isfinite(rows[0]["amp"]) and math.isnan(rows[1]["amp"]))

# ---------------------------------------------------------------- the figures of docs/TARLA_TRIAL_*.md are those of the program
notes = [(ROOT / "docs" / f"TARLA_TRIAL_{x}.md").read_text(encoding="utf-8") for x in ("TR", "EN")]


def said(*values):
    return all(v.replace(".", ",") in notes[0] and v in notes[1] for v in values)


_s, _st, rf = study("linac", "rf", {}, "phase", [-10, 0])
_s, _st, low = study("linac", "rf", {}, "e_acc", [9.6])
check("TARLA note, RF cavities", said("41.6 MeV", "9.6 MV/m") and abs(rf[1]["w"] - 41.6) < 0.05 and abs(low[0]["w"] - 40) < 0.1 and abs(rf[1]["crest"] + 36) < 0.5
      and abs(rf[1]["spread"] - 20) < 3 and abs(rf[0]["spread"] - 112) < 8, (rf, low))
_s, _st, ch = study("linac", "chicane", {}, "theta", [10, 14])
check("TARLA note, chicane", said("1.54 ps", "1.12 ps", "71 mm") and abs(ch[0]["sigma"] - 1.54) < 0.03 and abs(ch[1]["sigma"] - 1.12) < 0.03 and abs(ch[0]["r56"] - 71.4) < 0.1, ch)
lam = lambda e, k: 0.09 * (1 + k * k / 2) / 2 / (1 + e / 0.51099895) ** 2 * 1e6  # noqa: E731
_s, _st, fe = study("linac", "irfel", {}, "w_mev", [15, 30, 40], series=("k", [0.554, 1.5, 3.048]))
lams = [r["lam"] for r in fe]
check(f"TARLA note, infrared FEL: {min(lams):.1f}–{max(lams):.0f} µm", said("26.8 µm", "8.3–276 µm") and all(abs(r["lam"] / lam(r["x"], r["series"]) - 1) < 1e-4 for r in fe) and abs(min(lams) - 8.3) < 0.05
      and abs(max(lams) - 276) < 0.5 and abs(lam(30, 1.5) - 26.8) < 0.05, lams)
check("TARLA note: says that TARLA has not approved the preset and that the input was never run in FLUKA", "onaylamadı" in notes[0] and "has not seen or approved" in notes[1]
      and "gerçek FLUKA ile koşulmadı" in notes[0] and "has not been run in real FLUKA" in notes[1])

# ---------------------------------------------------------------- output: comparison names, empty quantities, series
TMP = Path(tempfile.mkdtemp())
META = {"program": "Physics Campus", "version": "test", "lab": "Lab", "page": "Matter", "experiment": "", "sweep_label": "x", "series_label": "s"}
spec = {"lab": "particle", "page": "matter", "experiment": None, "fields": {"n_total": "40"}, "sweep": {"field": "energy", "values": [60, 100]}, "repeats": 1, "seed": 1}
rows = R.run(spec, STUDIES[("matter", None)], T.FIELDS_MATTER)
out = R.write(TMP / "m", spec, rows, STUDIES[("matter", None)], "en", META)
check("the chart names the comparison (CSDA range), not 'exact'; a quantity the setting does not have gets no chart", "CSDA range" in out["chart_range"].read_text(encoding="utf-8") and ">exact<" not in out["chart_range"].read_text(encoding="utf-8")
      and "chart_straight" not in out)
check("a tab without experiments: no empty name in the headings", out["methods"].read_text(encoding="utf-8").splitlines()[0] == "# Methods: Lab, Matter" and out["summary"].read_text(encoding="utf-8").splitlines()[0].endswith("Lab, Matter"))
spec = {"lab": "particle", "page": "light", "experiment": "bend", "fields": {}, "sweep": {"field": "e_gev", "values": [1, 2, 3]}, "series": {"field": "b_t", "values": [0.5, 1]}, "repeats": 1, "seed": 1}
rows = R.run(spec, STUDIES[("light", "bend")], T.FIELDS_BEND)
out = R.write(TMP / "b", spec, rows, STUDIES[("light", "bend")], "tr", META)
svg = out["chart_ec"].read_text(encoding="utf-8")
check("a comparison that depends on the series is drawn for each value of it", svg.count("stroke-dasharray") == 2 and "0,665" in svg, svg.count("stroke-dasharray"))

# ---------------------------------------------------------------- command line, all ten at once
SMALL = {("matter", None): {"n_total": "20"}, ("ring", None): {"n_total": "20"}}
procs = []
for k in KINDS:
    d = STUDIES[k].defaults
    f = TMP / f"{k[0]}_{k[1]}.json"
    f.write_text(json.dumps({"lab": "particle", "page": k[0], "experiment": k[1], "fields": SMALL.get(k, {}), "sweep": {"field": d["field"], "start": d["start"], "stop": d["start"], "step": d["step"]},
                             "repeats": 1, "seed": 1}), encoding="utf-8")
    procs.append((k, f, subprocess.Popen([sys.executable, str(ROOT / "launch_particle_lab.py"), "--research", str(f), "--lang", "tr"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)))
    if len(procs) % 4 == 0:
        procs[-4][2].wait(timeout=300)
for k, f, p in procs:
    o, e = p.communicate(timeout=300)
    d = f.with_name(f.stem + "_results")
    check(f"command line: {k[0]} / {k[1]} runs and writes its folder", p.returncode == 0 and (d / "methods.md").is_file() and (d / "summary.csv").is_file(), (o.decode("utf-8", "replace")[-300:], e.decode("utf-8", "replace")[-300:]))
f = TMP / "wrong.json"
f.write_text(json.dumps({"lab": "particle", "page": "crystal", "experiment": None, "fields": {}, "sweep": {"field": "x", "values": [1]}}), encoding="utf-8")
o = subprocess.run([sys.executable, str(ROOT / "launch_particle_lab.py"), "--research", str(f)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
check("command line: a tab without research mode is refused with the list of those that have it", o.returncode == 1 and "light/plasma" in o.stdout and "matter," in o.stdout and "Traceback" not in o.stderr, o.stdout + o.stderr)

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
    from particle_lab import transport as TR
    from particle_lab.gui import App

    def inside_(widget, top) -> bool:
        x0, y0 = top.winfo_rootx(), top.winfo_rooty()
        x, y = widget.winfo_rootx(), widget.winfo_rooty()
        return x >= x0 - 1 and y >= y0 - 1 and x + widget.winfo_width() <= x0 + top.winfo_width() + 1 and y + widget.winfo_height() <= y0 + top.winfo_height() + 1

    def all_widgets(w):
        out = []
        for c in w.winfo_children():
            out += [c] + all_widgets(c)
        return out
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

        def pump(s=0.1):
            end = time.time() + s
            while time.time() < end:
                root.update()
                time.sleep(0.01)
        for page, kind in KINDS:
            app.show_page(page)
            if kind:
                app.page.set_kind(kind)
            pump(0.2)
            pg = app.page
            tag = f"{lang}/{mode} {page}/{kind}"
            shown = {k: pg.get(k) for k in pg.vars if k != "kind"}
            check(f"{tag}: the study's default fields are those of the form", shown == DEFAULT_FIELDS[(page, kind)], (shown, DEFAULT_FIELDS[(page, kind)]))
            if page == "matter":
                for key in TR.PRESETS:                                    # the study builds the same experiment as the tab
                    pg.load(key)
                    a, (b, n) = pg.read(), T.matter_setup({k: pg.get(k) for k in pg.vars})
                    check(f"{tag}: ready experiment {key}: same layers, beam, energy and field as the tab", a.layers == b.layers and (a.beam, a.energy, a.field_t, a.spread, a.width) == (b.beam, b.energy, b.field_t, b.spread, b.width) and n == int(pg.get("n_total")))
                pg.load("bragg")
            w = app.open_research()
            pump(0.2)
            cut = [str(x) for x in all_widgets(w.win) if x.winfo_ismapped() and not inside_(x, w.win)]
            cut += [str(x) for x in all_widgets(w.win) if x.winfo_class() in ("TButton", "Label") and x.winfo_ismapped() and x.winfo_width() < x.winfo_reqwidth() - 1]
            boxes = [w.sweep_box, w.series_box]
            from tkinter import font as tkfont
            bf = tkfont.Font(font="TkDefaultFont")
            narrow = [v for x in boxes for v in x.cget("values") if bf.measure(v) > x.winfo_width() - app.px(18)]
            check(f"{tag} at 125 %: the research window fits 1536 x 864 and nothing in it is cut off", w.win.winfo_width() <= 1536 and w.win.winfo_height() <= 816 and not cut, (w.win.winfo_width(), w.win.winfo_height(), cut[:4]))
            check(f"{tag}: names of the swept fields fit their list", not narrow, narrow)
            check(f"{tag}: it starts from the default sweep, ready to run", w.count.cget("text") and w.count.cget("fg") == app.pal["muted"] and not any(x.winfo_class() == "Label" and x.cget("text").endswith("·") for x in all_widgets(w.win)), w.count.cget("text"))
            if lang == "tr":
                d = STUDIES[(page, kind)].defaults
                w.v["stop"].set(str(d["start"]))
                w.v["series"].set(w.none)
                w.v["folder"].set(str(TMP / f"win_{page}_{kind}"))
                if "n_total" in pg.vars:
                    pg.put("n_total", 20)
                w.run()
                t0 = time.time()
                while w.thread is not None and time.time() - t0 < 120:
                    pump(0.05)
                check(f"{tag}: Run writes the study, no error", w.paths and Path(w.paths["methods"]).is_file() and not errors and app.failed is None, (w.msg.cget("text"), errors, app.failed))
            w.close()
        check(f"{lang}/{mode}: no error", not errors and app.failed is None, (errors, app.failed))
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

failed = [n_ for n_, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
