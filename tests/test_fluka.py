"""The optional FLUKA bridge (lab_common.fluka, File → FLUKA in the Nuclear and Particle Physics lab).

Writer: every card is read back by an independent little parser (free format, name-based geometry); the geometry is checked by
classifying random points with the bodies and the region expressions (each point in exactly one region); materials are FLUKA's own
pre-defined ones; the beam energy, the areas and the bins follow the setup. Reader: files in the layout of the CERN course notes,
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
      any(x.startswith("* NOTE:") and "EMFCUT" in x and "PART-THR" in x for x in text.splitlines()))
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
for beam_, msg in (("alpha", "ions"), ("C12", "ions")):
    try:
        F.setup_from_lab([("water", 1.0)], beam_, 100, 5)
        check(f"a {beam_} beam is refused (FLUKA ions need HI-PROPE)", False)
    except F.FlukaError:
        check(f"a {beam_} beam is refused (FLUKA ions need HI-PROPE)", True)
noted = F.setup_from_lab([("water", 1.0)], "p", 100, 5, field_t=1.0, spread=0.01, width=0.2)
txt = F.write_inp(noted)
check("what is not written is said in the file: field, spread, width (and the thresholds)", txt.count("* NOTE:") == 4 and "MGNFIELD" in txt)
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
        check(f"{lang}: a _sum.lis opens with its totals", got["kind"] == "sum" and "0.49" in w.text.get("1.0", "end") and "5000" in w.text.get("1.0", "end"))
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
