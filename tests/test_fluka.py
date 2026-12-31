"""The optional FLUKA bridge (lab_common.fluka, File → FLUKA in the Nuclear and Particle Physics lab).

Writer: every card is read back by an independent little parser (free format, name-based geometry); the geometry is checked by
classifying random points with the bodies and the region expressions (each point in exactly one region); materials are FLUKA's own
pre-defined ones; the beam energy, the areas and the bins follow the setup. Energy spread and width are held against the beam the lab's
own Monte Carlo draws, the magnetic field against the lab's own track, turned into FLUKA's axes, the ions' energies against their
definition in the manual. Reader: files in the layout of the CERN course notes,
with our own numbers, blocks and headings; the totals of a _sum.lis, including one real line from a FLUKA run (USRYIELD, 250 MeV
protons, ×4π = 0.17268 neutrons per proton). FLUKA itself is never needed."""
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

from lab_common import fluka as F  # noqa: E402
from lab_common.decimals import shown  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


# ---------------------------------------------------------------- numbers and cards
check("numbers carry a decimal point", [F.num(v) for v in (0, 1, -7, 0.15, 1e-6, 2.5e8, 6.283185307)] == ["0.", "1.", "-7.", "0.15", "1.E-06", "2.5E+08", "6.2831853"],
      [F.num(v) for v in (0, 1, -7, 0.15, 1e-6, 2.5e8, 6.283185307)])
check("a card: name, six fields, SDUM; no empty fields at the end", F.card("BEAM", -0.15, 0.0, sdum="PROTON") == "BEAM      , -0.15, 0., , , , , PROTON"
      and F.card("START", 1000.0) == "START     , 1000." and F.card("STOP") == "STOP")
for bad in (lambda: F.card("TOOLONGNAME"), lambda: F.card("X", "A,B"), lambda: F.card("X", "NAME_TOO_LONG")):
    try:
        bad()
        check("a card that cannot be written is refused", False)
    except F.FlukaError:
        check("a card that cannot be written is refused", True)

# ---------------------------------------------------------------- the writer, read back


def parse_inp(text):
    """Cards (name, fields) outside the geometry, and bodies and regions inside it."""
    cards, bodies, regions, geo, section, title_next = [], {}, {}, [], None, False
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line or line.startswith("*"):
            continue
        if title_next:
            title_next = False
            continue
        if section == "geo":
            if line.startswith("GEOEND"):
                section = None
                cards.append(("GEOEND", []))
                continue
            geo.append(line)
            continue
        if "," not in line and len(line) > 10:           # a card in fixed format: name in columns 1-10, SDUM from column 71
            name, rest = line[:10].strip(), [line[10 + 10 * k:20 + 10 * k].strip() for k in range(6)] + [line[70:78].strip()]
        else:
            name, *rest = [x.strip() for x in line.split(",")]
        cards.append((name, rest))
        if name == "TITLE":
            title_next = True
        if name == "GEOBEGIN":
            section = "geo"
    part = 0
    for line in geo[1:]:
        if line.strip() == "END":
            part += 1
            continue
        w = line.split()
        if part == 0:
            bodies[w[1]] = (w[0], [float(v) for v in w[2:]])
        elif part == 1:
            assert w[1] == "5"
            regions[w[0]] = w[2:]
    return cards, bodies, regions, geo[0]


def notes_of(text):
    """The '* NOTE:' comments, their continuation lines ('*   ') joined."""
    out = []
    for line in text.splitlines():
        if line.startswith("* NOTE:"):
            out.append(line[8:])
        elif line.startswith("*   ") and out:
            out[-1] += " " + line[4:].strip()
        elif not line.startswith("*"):
            break
    return out


def inside(body, p):
    kind, v = body
    if kind == "SPH":
        return np.sum((p - np.array(v[:3])) ** 2, axis=-1) < v[3] ** 2
    if kind == "RPP":
        return (p[..., 0] > v[0]) & (p[..., 0] < v[1]) & (p[..., 1] > v[2]) & (p[..., 1] < v[3]) & (p[..., 2] > v[4]) & (p[..., 2] < v[5])
    raise AssertionError(kind)


setup = F.setup_from_lab([("water", 20.0), ("pb", 1.0), ("water", 20.0), ("pb", 1.0)], "p", 150.0, 7.0, primaries=2000, seed=12345)
text = F.write_inp(setup)
cards, bodies, regions, head = parse_inp(text)
names = [c[0] for c in cards]
dline = next(x for x in text.splitlines() if x.startswith("DEFAULTS"))
check("TITLE and DEFAULTS come first, DEFAULTS in fixed format with PRECISIO from column 71; FREE after them",
      names[:3] == ["TITLE", "DEFAULTS", "FREE"] and dline[70:78] == "PRECISIO" and dline[8:70].strip() == "" and len(dline) == 78, (names[:4], dline))
check("the input ends with START and STOP", names[-2:] == ["START", "STOP"] and names.count("GEOEND") == 1
      and names.index("GEOBEGIN") < names.index("GEOEND"), names)
check("the geometry is name based (COMBNAME) with the title line '    0    0'", dict(cards)["GEOBEGIN"][-1] == "COMBNAME" and head == "    0    0")
known = {"FREE", "TITLE", "DEFAULTS", "BEAM", "BEAMPOS", "GEOBEGIN", "GEOEND", "ASSIGNMA", "USRBIN", "USRBDX", "RANDOMIZ", "START", "STOP"}
check("only known card names, none longer than 8 letters", set(names) <= known and all(len(n) <= 8 for n in names), set(names) - known)
num_fields = [f for n, fs in cards for f in fs if f and f[0] in "-0123456789"]
check("every number in a card has a decimal point", all("." in f for f in num_fields), [f for f in num_fields if "." not in f])
beam = dict(cards)["BEAM"]
check("BEAM: kinetic energy as −E in GeV, monoenergetic pencil, PROTON", float(beam[0]) == -0.15 and all(float(x) == 0 for x in beam[1:6]) and beam[6] == "PROTON")
check("the file says that thresholds come from DEFAULTS and that low energies need EMFCUT and PART-THR",
      any("EMFCUT" in x and "PART-THR" in x for x in notes_of(text)))
check("no line of the input is longer than 100 characters", max(len(x) for x in text.splitlines()) <= 100, max(text.splitlines(), key=len))
check("DEFAULTS PRECISIO, RANDOMIZ from unit 1 with a seed below 9e8", dict(cards)["DEFAULTS"][-1] == "PRECISIO" and dict(cards)["RANDOMIZ"][:2] == ["1.", "12345."])
check("START: the number of primaries of the tab", float(dict(cards)["START"][0]) == 2000)
assign = {fs[1]: fs[0] for n, fs in cards if n == "ASSIGNMA"}
check("every region has one material, every material is pre-defined by FLUKA", set(assign) == set(regions) and all(m in F.PREDEFINED for m in assign.values()), (assign, list(regions)))
check("layers in order: WATER, LEAD, WATER, LEAD; outside black hole and vacuum", [assign[f"LAYER{i}"] for i in range(1, 5)] == ["WATER", "LEAD", "WATER", "LEAD"]
      and assign["BLKBODY"] == "BLCKHOLE" and assign["VOID"] == "VACUUM" and assign["BACK"] == "VACUUM")
check("names of bodies and regions are at most 8 characters", all(len(k) <= 8 for k in list(bodies) + list(regions)))
check("every body a region uses exists", all(t[1:] in bodies for r in regions.values() for t in r), regions)
z = [(bodies[f"slab{i}"][1][4], bodies[f"slab{i}"][1][5]) for i in range(1, 5)]
check("the slabs follow one another along z: 0–20, 20–21, 21–41, 41–42 cm", z == [(0, 20), (20, 21), (21, 41), (41, 42)], z)
rng = np.random.default_rng(3)
pts = np.concatenate([rng.uniform(-60, 60, (40000, 3)), rng.uniform([-8, -8, -1], [8, 8, 43], (40000, 3))])
pts = pts[np.sum(pts ** 2, axis=1) < bodies["blkbody"][1][3] ** 2]
count = np.zeros(len(pts), int)
for rname, expr in regions.items():
    m = np.ones(len(pts), bool)
    for t in expr:
        m &= inside(bodies[t[1:]], pts) if t[0] == "+" else ~inside(bodies[t[1:]], pts)
    count += m
check(f"the regions fill the black-hole sphere without gaps or overlaps ({len(pts)} random points)", np.all(count == 1), np.unique(count, return_counts=True))
bdx = [fs for n, fs in cards if n == "USRBDX"]
main_ = [b for b in bdx if b[-1] != "&"]
cont = [b for b in bdx if b[-1] == "&"]
check("USRBDX: fluence, one way, logarithmic in energy (99) for the beam particle, photons and neutrons", [b[0] for b in main_] == ["99."] * 3
      and [b[1] for b in main_] == ["PROTON", "PHOTON", "NEUTRON"])
check("USRBDX: from the last layer into the thin region behind it, area (2·7 cm)² = 196 cm²", all(b[3] == "LAYER4" and b[4] == "BACK" and float(b[5]) == 196 for b in main_))
check("USRBDX continuation: up to the beam energy, 50 intervals, one solid-angle bin of 2π", all(float(c[0]) >= 0.15 and float(c[2]) == 50 and abs(float(c[3]) - 2 * math.pi) < 1e-6
                                                                                         and float(c[5]) == 1 for c in cont))
ub = [fs for n, fs in cards if n == "USRBIN"]
check("USRBIN: energy deposition, Cartesian, the whole stack in 100 bins along z", ub[0][:3] == ["10.", "ENERGY", "-21."] and float(ub[0][5]) == 42
      and float(ub[1][2]) == 0 and float(ub[1][5]) == 100 and ub[1][-1] == "&")
el = F.write_inp(F.setup_from_lab([("al", 1.0)], "e-", 10.0, 5.0))
check("an electron beam scores electrons and photons, not neutrons", "ELECTRON" in el and "BACKPHOT" in el and "NEUTRON" not in el)
try:
    F.setup_from_lab([("water", 1.0)], "n", 100, 5)
    check("a particle without a FLUKA name is refused", False)
except F.FlukaError:
    check("a particle without a FLUKA name is refused", True)

# ---------------------------------------------------------------- energy spread, width, magnetic field, ions
from particle_lab import transport as TR  # noqa: E402
from particle_lab.particles import ID, MASS  # noqa: E402

check("rest energies are those of the laboratory", all(abs(F.MASS[v] - MASS[ID[k]]) <= 2e-4 * max(MASS[ID[k]], 1e-9) for k, v in F.PARTICLE.items()),
      [(k, F.MASS[v], float(MASS[ID[k]])) for k, v in F.PARTICLE.items()])
rng = np.random.default_rng(11)
for beam_, e_, sp in (("p", 150.0, 0.01), ("e-", 30.0, 0.02), ("gamma", 10.0, 0.03), ("alpha", 600.0, 0.01), ("mu+", 60.0, 0.005)):
    card_ = dict(parse_inp(F.write_inp(F.setup_from_lab([("water", 1.0)], beam_, e_, 5, spread=sp)))[0])["BEAM"]
    t_ = e_ * (1 + sp * rng.standard_normal(400000))                        # the beam the lab draws (transport.simulate), as momenta
    m_ = float(MASS[ID[beam_]])
    p_ = np.sqrt(t_ * (t_ + 2 * m_)) / 1000
    x_ = np.sort(p_)
    lo, hi = np.searchsorted(x_, p_.mean() - abs(float(card_[1])) / 2), np.searchsorted(x_, p_.mean() + abs(float(card_[1])) / 2)
    check(f"{beam_}, {e_:g} MeV, σ_E {100 * sp:g} %: WHAT(2) = {card_[1]} (negative: Gaussian) is the FWHM of the momenta in GeV/c (2.3548·σ = {2.35482 * p_.std():.6f}); "
          f"{100 * (hi - lo) / len(p_):.2f} % within it (76.10)", float(card_[1]) < 0 and abs(-float(card_[1]) / (2.35482 * p_.std()) - 1) < 0.006 and abs((hi - lo) / len(p_) - 0.7610) < 0.004)
T_, tr_ = TR.simulate(TR.Setup([("vacuum", 1.0)], "p", 150.0, width=0.3, half=50.0), 4000, np.random.default_rng(5), keep_tracks=True)
first = tr_.a[(tr_.a[:, 0] == 0)]
card_ = dict(parse_inp(F.write_inp(F.setup_from_lab([("water", 1.0)], "p", 150, 5, width=0.3)))[0])["BEAM"]
check(f"beam width: WHAT(4) = WHAT(5) = {card_[3]} cm (negative: Gaussian FWHM), the lab's own beam has 2.3548·σ = {2.35482 * first[:, 1].std():.4f} and {2.35482 * first[:, 2].std():.4f} cm",
      card_[3] == card_[4] and abs(float(card_[3]) + 0.3 * 2.354820) < 1e-5 and all(abs(2.35482 * first[:, k].std() / -float(card_[3]) - 1) < 0.04 for k in (1, 2)), (len(first), card_))
check("without spread and width the beam stays a monoenergetic pencil", [float(x) for x in beam[1:6]] == [0] * 5)


def fluka_bend(b, charge, e, m, length):
    """End point and direction of a particle of charge e·charge that starts along FLUKA's +z in the uniform field b (T): the Lorentz force, RK4."""
    p = math.sqrt(e * (e + 2 * m)) / 1000                                  # GeV/c
    k = 0.299792458 * charge / p / 100                                     # du/ds = k u × B, per cm
    y = np.array([0, 0, 0, 0, 0, 1.0])
    b = np.array(b)
    n = 2000
    h = length / n
    rhs = lambda q: np.concatenate([q[3:], k * np.cross(q[3:], b)])  # noqa: E731
    for _ in range(n):
        k1 = rhs(y); k2 = rhs(y + h / 2 * k1); k3 = rhs(y + h / 2 * k2); k4 = rhs(y + h * k3)  # noqa: E702
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return y


for beam_, e_, b_ in (("p", 100.0, 2.0), ("e-", 50.0, 0.3), ("mu+", 60.0, -0.5), ("alpha", 400.0, 3.0)):
    t_ = F.write_inp(F.setup_from_lab([("vacuum", 8.0), ("vacuum", 2.0)], beam_, e_, 50, field_t=b_))
    cs = parse_inp(t_)[0]
    mg = [float(x) for x in dict(cs)["MGNFIELD"]]
    _T, tk_ = TR.simulate(TR.Setup([("vacuum", 10.0)], beam_, e_, field_t=b_, half=50.0, decays=False), 1, np.random.default_rng(1), keep_tracks=True)
    end = tk_.b[np.argmax(tk_.b[:, 0])]                                    # the lab: x along the beam, B along z
    q_ = {"p": 1, "e-": -1, "mu+": 1, "alpha": 2}[beam_]
    way = float(np.linalg.norm(tk_.b - tk_.a, axis=1).sum())
    y_ = fluka_bend(mg[3:6], q_, e_, float(MASS[ID[beam_]]), way)
    check(f"{beam_}, {e_:g} MeV, {b_:g} T: MGNFIELD's field bends the beam in FLUKA's axes as the lab's track bends (lab y = {end[1]:+.4f}, FLUKA x = {y_[0]:+.4f} cm)",
          mg[3] == 0 and mg[5] == 0 and mg[4] == b_ and abs(y_[0] - end[1]) < 0.01 * abs(end[1]) + 1e-3 and abs(y_[2] - end[0]) < 0.02 and abs(y_[1] - end[2]) < 1e-9
          and (y_[0] < 0) == (q_ * b_ > 0), (mg, end, y_))
    flagged = {fs[1]: (fs[4] if len(fs) > 4 else "") for n, fs in cs if n == "ASSIGNMA"}
    check(f"{beam_}: the layers, and only they, feel the field (WHAT(5) of ASSIGNMA)", flagged == {"BLKBODY": "", "VOID": "", "BACK": "", "LAYER1": "1.", "LAYER2": "1."}, flagged)
check("MGNFIELD: steps of 20 degrees, boundaries well inside the thinnest layer", mg[0] == 20 and mg[1] <= 0.02 and mg[2] <= 0.1 and "STEPSIZE" in " ".join(notes_of(t_)))
check("no field, no MGNFIELD", "MGNFIELD" not in text and all(len(fs) == 2 for n, fs in cards if n == "ASSIGNMA"))

t_ = F.write_inp(F.setup_from_lab([("air", 6.0)], "alpha", 5.486, 5, spread=0.01, width=0.1))
cs = dict(parse_inp(t_)[0])
check("α: 4-HELIUM with the kinetic energy of the whole nucleus, no HI-PROPE, ions transported", cs["BEAM"][-1] == "4-HELIUM" and abs(float(cs["BEAM"][0]) + 5.486e-3) < 1e-12
      and "HI-PROPE" not in cs and cs["IONTRANS"] == ["-2."] and not any("DPMJET" in x for x in notes_of(t_)), cs)
t_ = F.write_inp(F.setup_from_lab([("water", 20.0)], "C12", 3400.0, 7, spread=0.01, width=0.1))
cs = dict(parse_inp(t_)[0])
check("¹²C: HEAVYION, HI-PROPE 6, 12, the energy per nuclear mass unit (3400 MeV / 12 = 283.33 MeV)", cs["BEAM"][-1] == "HEAVYION" and abs(float(cs["BEAM"][0]) * 12 + 3.4) < 1e-6
      and [float(x) for x in cs["HI-PROPE"]][:2] == [6, 12], cs)
nt = notes_of(t_)
check("  its spread is a note, not a value (the manual leaves its unit open); the width is written", float(cs["BEAM"][1]) == 0 and any("spread" in x and "NOT written" in x for x in nt) and float(cs["BEAM"][3]) < 0, nt)
check("  above 125 MeV per nucleon the note on DPMJET and RQMD; the energy scale of the spectrum is said", any("DPMJET" in x for x in nt) and any("USRBDX" in x for x in nt), nt)
bd = [fs for n, fs in parse_inp(t_)[0] if n == "USRBDX"]
check("  scored as HEAVYION up to its total kinetic energy", bd[0][1] == "HEAVYION" and abs(float(bd[1][0]) - 3.4 * 1.05) < 1e-6, bd[:2])
known |= {"HI-PROPE", "IONTRANS", "MGNFIELD"}
check("only known card names with ions and a field", {c[0] for c in parse_inp(F.write_inp(F.setup_from_lab([("water", 1.0)], "C12", 1200, 5, field_t=1, width=0.1)))[0]} <= known)
for kw in ({"spread": 0.9}, {"width": -1}, {"field_t": 100}):
    try:
        F.write_inp(F.setup_from_lab([("water", 1.0)], "p", 100, 5, **kw))
        check(f"a value out of range is refused: {kw}", False)
    except F.FlukaError:
        check(f"a value out of range is refused: {kw}", True)
check("every lab material has a pre-defined FLUKA name", set(F.MATERIAL.values()) <= set(F.PREDEFINED) and len(F.PREDEFINED) == 2 + 23 + 12)

# ---------------------------------------------------------------- the reader
tab = """ # Detector n:   1 BACKBEAM   (integrated over solid angle)
 # N. of energy intervals   4
 # Emin  Emax  Result  Error (%)
   1.000E-03   1.000E-02   2.000E-01   5.000E+00
   1.000E-02   1.000E-01   1.000E-02   2.000E+00
   1.000E-01   1.000E+00   1.000D-03   1.000E+00
   1.000E+00   2.000E+00   5.000E-04   9.000E+00
 # double differential distributions
 # number of solid angle intervals   2
 # Block n:   1   0.00000000 :  3.14159265
   1.000E-03   1.000E-02   0.1   5.
   1.000E-02   1.000E-01   5.0E-03   2.
   1.000E-01   1.000E+00   5.0E-04   1.
   1.000E+00   2.000E+00   2.5E-04   9.
 # Block n:   2   3.14159265 :  6.28318531
   1.000E-03   1.000E-02   0.1   5.
   1.000E-02   1.000E-01   5.0E-03   2.
   1.000E-01   1.000E+00   5.0E-04   1.
 # Detector n:   2 BACKPHOT   (integrated over solid angle)
 # N. of energy intervals   2
   1.000E-06   1.000E-03   3.000E+00   4.000E+00
   1.000E-03   1.000E-01   2.000E-02   6.000E+00
"""
dets = F.read_tab(tab)
check("_tab.lis: two detectors, names and numbers", [(d.number, d.name) for d in dets] == [(1, "BACKBEAM"), (2, "BACKPHOT")])
b = dets[0].blocks
check("_tab.lis: the integrated block and the solid-angle blocks with their limits", [x.title for x in b] == ["integrated", "block 1", "block 2"]
      and b[1].lo == 0.0 and abs(b[2].hi - 2 * math.pi) < 1e-7)
check("_tab.lis: rows as numbers, Fortran D exponents read", b[0].rows[2] == [0.1, 1.0, 1e-3, 1.0] and len(b[0].rows) == 4)
check("_tab.lis: a block shorter than announced is reported", dets[0].warnings == ["BACKBEAM block 2: 3 rows read, 4 announced"] and not dets[1].warnings, dets[0].warnings)
want = 0.2 * 0.009 + 0.01 * 0.09 + 1e-3 * 0.9 + 5e-4 * 1.0
check(f"_tab.lis: the integral over energy Σ result·ΔE ({F.integral(b[0]):.6g})", abs(F.integral(b[0]) - want) < 1e-15)
csv = F.to_csv(dets).splitlines()
check("_tab.lis to CSV: one line per row with detector and block", csv[0] == "detector,block,lo,hi,result,error_percent" and len(csv) == 1 + 4 + 4 + 3 + 2
      and csv[1].startswith("BACKBEAM,integrated,0.001,0.01,0.2,5"), csv[:3])
yie = """ # Detector n:   1 YIELDN
 # N. of x1 intervals   3
 #  Thetamin  Thetamax  Result  Error (%)
   0.000000   0.1745329   2.0E-02   10.9
   0.1745329  0.3490658   1.5E-02   12.0
   0.3490658  0.5235988   1.0E-02   15.0
"""
d = F.read_tab(yie)
check("_tab.lis of USRYIELD: x1 intervals read the same way", len(d) == 1 and d[0].name == "YIELDN" and len(d[0].blocks[0].rows) == 3 and not d[0].warnings)
summ = """ Total primaries run:  5000
 Detector n:   1 ( 1 ) BACKBEAM
   (Area:  196.000000 cmq,
 Tot. resp. (Part/cmq/pr)  2.5000000E-03 +/-   1.250000     %
 ( --> (Part/pr)  0.4900000     +/-   1.250000     % )
"""
s = F.read_sum(summ)
t0 = s["totals"][0]
check("_sum.lis of USRBDX: primaries, area, total per cm² and per primary", s["primaries"] == 5000 and t0.name == "BACKBEAM" and t0.area == 196.0
      and t0.value == 2.5e-3 and t0.error_pct == 1.25 and abs(t0.per_primary - t0.value * t0.area) < 1e-12 and t0.unit == "Part/cmq/pr")
real = " Tot. response (integrated over x1)  1.3741437E-02  +/-   2.411082     %"
r = F.read_sum(real)["totals"][0]
check(f"_sum.lis, a real line (USRYIELD): 1.3741437e-2 ± 2.41 %, ×4π = {r.value * 4 * math.pi:.5f} neutrons per proton",
      r.value == 1.3741437e-2 and r.error_pct == 2.411082 and abs(r.value * 4 * math.pi - 0.17268) < 5e-5 and r.unit == "integrated over x1")
check("read_any tells _tab.lis, _sum.lis and other text apart", F.read_any(tab)["kind"] == "tab" and F.read_any(summ)["kind"] == "sum"
      and F.read_any("hello\nworld")["kind"] == "unknown")
TMP = Path(tempfile.mkdtemp())
(TMP / "a_tab.lis").write_text(tab, encoding="utf-8")
out = subprocess.run([sys.executable, str(ROOT / "launch_particle_lab.py"), "--fluka-read", str(TMP / "a_tab.lis"), "--csv", str(TMP / "a.csv")],
                     capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
check("from the command line: a summary, the warning, the CSV, and the reader's status", out.returncode == 0 and "BACKBEAM" in out.stdout and "WARNING" in out.stdout
      and "not yet against a whole real output file" in out.stdout and (TMP / "a.csv").read_text().count("\n") == 14, out.stdout + out.stderr)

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
    from lab_common.fluka_window import tr
    from particle_lab.gui import App
    for mode, lang in (("light", "tr"), ("dark", "en")):
        write_settings(theme=mode, language=lang)
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        errors = []
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        app = App(root)
        app.set_language(lang)

        def pump(sec=0.3):
            end = time.time() + sec
            while time.time() < end:
                root.update()
                time.sleep(0.01)
        labels = [app.file_menu.entrycget(i, "label") for i in range(app.file_menu.index("end") + 1) if app.file_menu.type(i) == "cascade"]
        check(f"{lang}: File has the FLUKA (optional) menu", tr("fk_menu", lang) in labels, labels)
        app.show_page("nuclear")
        pump()
        w = app.open_fluka()
        pump()
        check(f"{lang}: on a tab without a setup, writing is switched off and says why", str(w.write_btn.cget("state")) == "disabled" and w.write(str(TMP / "x.inp")) is None
              and w.status.cget("text") == tr("fk_no_setup", lang))
        w.close()
        app.show_page("matter")
        pump(1.0)
        w = app.open_fluka()
        pump()
        p = w.write(str(TMP / f"m_{lang}.inp"))
        written = Path(p).read_text(encoding="ascii")
        c2, b2, r2, _h = parse_inp(written)
        check(f"{lang}: the Matter tab's experiment becomes an input file (beam, layers, primaries)", p and dict(c2)["BEAM"][-1] == "PROTON"
              and "WATER" in [fs[0] for n, fs in c2 if n == "ASSIGNMA"] and float(dict(c2)["START"][0]) == float(app.page.get("n_total")), written[:300])
        for k, v in (("beam", "alpha"), ("energy", "600 MeV"), ("spread", "1"), ("width", "2,5"), ("field", "1.5")):
            app.page.put(k, v)
        s_ = app.page.read()
        check(f"{lang}: the tab's fields for the spread (%) and the width (mm)", s_.spread == 0.01 and s_.width == 0.25)
        c3 = dict(parse_inp(Path(w.write(str(TMP / f"a_{lang}.inp"))).read_text(encoding="ascii"))[0])
        check(f"{lang}: an alpha beam with spread, width and field from the tab", c3["BEAM"][-1] == "4-HELIUM" and abs(float(c3["BEAM"][3]) + 0.25 * 2.35482) < 1e-4 and float(c3["BEAM"][1]) < 0
              and float(c3["MGNFIELD"][4]) == 1.5, c3)
        app.page.put("spread", "30")
        check(f"{lang}: a spread above 20 % is refused with a sentence", w.write(str(TMP / "no.inp")) is None and "20" in w.status.cget("text"), w.status.cget("text"))
        app.page.load("bragg")
        check(f"{lang}: a ready experiment sets them back to its own", app.page.get("spread") == "0" and app.page.get("width") == "0")
        got = w.load(str(TMP / "a_tab.lis"))
        pump(0.5)
        check(f"{lang}: a _tab.lis opens: detectors listed, graph drawn, warning shown", got["kind"] == "tab" and len(w.det_box.cget("values")) == 2 and w.plot.spec
              and "⚠" in w.text.get("1.0", "end"), (w.det_box.cget("values"), w.text.get("1.0", "end")))
        w.det_box.current(1)
        w.show()
        pump(0.2)
        check(f"{lang}: the second detector can be chosen and is drawn", "BACKPHOT" in w.plot.spec["title"])
        check(f"{lang}: no channel left out when all are positive", w.skipped == 0 and w.zeros.cget("text") == "")
        zt = tab.replace("   1.000E-02   1.000E-01   1.000E-02   2.000E+00", "   1.000E-02   1.000E-01   0.000E+00   0.000E+00", 1)
        (TMP / "z_tab.lis").write_text(zt, encoding="utf-8")
        w.load(str(TMP / "z_tab.lis"))
        pump(0.2)
        ys = w.plot.spec["series"][0][2]
        check(f"{lang}: on a logarithmic axis a zero channel is left out and counted under the graph", w.skipped == 1 and w.plot.spec["logy"]
              and len(ys) == 3 and min(ys) > 0
              and w.zeros.cget("text") == tr("fk_zeros", lang, n=1), (w.skipped, w.zeros.cget("text")))
        csvp = w.save_csv(str(TMP / f"r_{lang}.csv"))
        check(f"{lang}: CSV saved", csvp and Path(csvp).read_text().startswith("detector,block"))
        (TMP / "a_sum.lis").write_text(summ, encoding="utf-8")
        got = w.load(str(TMP / "a_sum.lis"))
        pump(0.2)
        check(f"{lang}: a _sum.lis opens with its totals", got["kind"] == "sum" and shown("0.49", lang) in w.text.get("1.0", "end") and "5000" in w.text.get("1.0", "end"))
        (TMP / "junk.lis").write_text("not a result\n", encoding="utf-8")
        w.load(str(TMP / "junk.lis"))
        check(f"{lang}: a file of another kind gives a sentence", "junk.lis" in w.status.cget("text") and not errors, w.status.cget("text"))
        check(f"{lang}: the window's texts are not cut (the introduction fits its width)", w.intro.winfo_reqheight() < w.win.winfo_height() / 3)
        w.close()
        app.close()
        try:
            root.destroy()
        except Exception:
            pass
        check(f"{lang}: no error in the window", not errors, errors)
    root = tk.Tk()
    from solid_lab.gui import App as Solid
    sapp = Solid(root)
    labels = [sapp.file_menu.entrycget(i, "label") for i in range(sapp.file_menu.index("end") + 1) if sapp.file_menu.type(i) == "cascade"]
    check("a laboratory without FLUKA setups has no FLUKA menu", not any("FLUKA" in x for x in labels), labels)
    sapp.close()

failed = [n_ for n_, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
