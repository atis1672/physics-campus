"""Measurements, predictions and data for each student (1.1.0).

The fit: every number against an independent calculation (numpy's polyfit, the closed formulas of a weighted line, scipy's
curve_fit) and against textbook cases; repeats, uncertainties combined as GUM says, chi-square and its p-value, rounding.
Student data: the seed depends on the class code, the number and the experiment only; every student's settings are
accepted by the tab (as a guided experiment must be), give results that the answer functions compute with the program,
and differ between students. The windows: the measurement table (type, paste, fit, plot), the prediction that opens what
the student will see, student data in the sheet and in the set-up, the experiment file that keeps all of it (format 2,
and format 1 without it), the report and the answer key."""
import json
import math
import os
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

import numpy as np  # noqa: E402

from lab_common.decimals import shown  # noqa: E402
from lab_common import experiment as EX  # noqa: E402
from lab_common import instructor  # noqa: E402
from lab_common import measure as M  # noqa: E402
from lab_common.guided import changed, expected, personal  # noqa: E402
from lab_common.student import Student, StudentError, parse_numbers  # noqa: E402
from lab_common.texts import COMMON  # noqa: E402
from optics_lab.guided import GUIDED as OPTICS  # noqa: E402
from stat_lab.guided import GUIDED as STAT  # noqa: E402
from quantum_lab.guided import GUIDED as QUANTUM  # noqa: E402
from solid_lab.guided import GUIDED as SOLID  # noqa: E402
from plasma_lab.guided import GUIDED as PLASMA  # noqa: E402
from particle_lab.guided import GUIDED as PARTICLE  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


def close(a, b, rel=1e-9, abs_=0.0):
    return abs(a - b) <= max(rel * abs(b), abs_)


# --------------------------------------------------------------------------------------------------------- numbers typed
check("number: comma or point, minus sign, exponent", M.number("1,5") == 1.5 and M.number(" -2.5e3 ") == -2500 and M.number("\u22123") == -3 and M.number("") is None)
for bad in ("abc", "1,2,3", "nan", "inf"):
    try:
        M.number(bad)
        check(f"number: {bad!r} is refused", False)
    except M.MeasureError as exc:
        check(f"number: {bad!r} is refused", exc.key == "m_bad_number")
t = M.Table()
for bad in ((1, 2, 0), (1, 2, -1)):
    try:
        t.add(*bad)
        check(f"table: uncertainty {bad[2]} is refused", False)
    except M.MeasureError as exc:
        check(f"table: uncertainty {bad[2]} is refused", exc.key == "m_bad_sigma")

# ------------------------------------------------------------------------------------------------------------- the fits
x = np.array([1, 2, 3, 4, 5, 6.0])
y = np.array([2.1, 3.9, 6.2, 7.8, 10.1, 12.2])
s = np.array([0.2, 0.2, 0.3, 0.2, 0.3, 0.4])
f = M.fit(M.Table(rows=[(a, b, c) for a, b, c in zip(x, y, s)]), "line")
p, cov = np.polyfit(x, y, 1, w=1 / s, cov="unscaled")
check("line, weighted: parameters as numpy polyfit", close(f.values[0], p[1], 1e-10) and close(f.values[1], p[0], 1e-10), (f.values, p))
check("line, weighted: errors as polyfit's unscaled covariance", close(f.errors[0], math.sqrt(cov[1, 1]), 1e-9) and close(f.errors[1], math.sqrt(cov[0, 0]), 1e-9))
w = 1 / s ** 2
S, Sx, Sy, Sxx, Sxy = w.sum(), (w * x).sum(), (w * y).sum(), (w * x * x).sum(), (w * x * y).sum()
D = S * Sxx - Sx ** 2
check("line, weighted: the closed formulas (Bevington 6.12, 6.21)", close(f.values[1], (S * Sxy - Sx * Sy) / D, 1e-10) and close(f.errors[1], math.sqrt(S / D), 1e-10)
      and close(f.errors[0], math.sqrt(Sxx / D), 1e-10))
chi2 = float((((y - f.values[0] - f.values[1] * x) / s) ** 2).sum())
check("line, weighted: chi-square and dof", close(f.chi2, chi2, 1e-10) and f.dof == 4 and close(f.reduced, chi2 / 4, 1e-10))
from scipy.stats import chi2 as CHI2  # noqa: E402
check("line, weighted: p-value is the chi-square survival function", close(f.p_value, float(CHI2.sf(chi2, 4)), 1e-10))
check("line, weighted: pulls are residual / σ", np.allclose(f.pulls, (y - f.predict(x)) / s))
fu = M.fit(M.Table(rows=[(a, b, None) for a, b in zip(x, y)]), "line")
p, cov = np.polyfit(x, y, 1, cov=True)
check("line, unweighted: errors from the scatter, as polyfit(cov=True)", close(fu.errors[1], math.sqrt(cov[0, 0]), 1e-9) and fu.chi2 is None and fu.p_value is None
      and not fu.weighted)
check("unweighted: the summary says chi-square means nothing", any("χ²" in ln and ("anlamsız" in ln) for ln in M.summary(fu, "tr")))
fp = M.fit(M.Table(rows=[(a, b, c) for a, b, c in zip(x, y, s)]), "prop")
check("line through zero: b = Σwxy / Σwx², σ = 1/√Σwx²", close(fp.values[0], (w * x * y).sum() / (w * x * x).sum(), 1e-12) and close(fp.errors[0], 1 / math.sqrt((w * x * x).sum()), 1e-12)
      and fp.dof == 5)
xq = np.linspace(-2, 3, 9)
yq = 1.5 - 0.7 * xq + 0.25 * xq ** 2
fq = M.fit(M.Table(rows=[(a, b, 0.01) for a, b in zip(xq, yq)]), "quad")
check("parabola: exact data come back exactly, chi-square 0", np.allclose(fq.values, (1.5, -0.7, 0.25), atol=1e-12) and fq.chi2 < 1e-20)
from scipy.optimize import curve_fit  # noqa: E402
xp = np.array([0.5, 1, 1.5, 2, 3, 4, 5])
yp = 3 * xp ** 1.5 * (1 + 0.02 * np.sin(7 * xp))
sp = 0.03 * yp
fw = M.fit(M.Table(rows=[(a, b, c) for a, b, c in zip(xp, yp, sp)]), "power")
q, qc = curve_fit(lambda xx, a, n: a * xx ** n, xp, yp, p0=(1, 1), sigma=sp, absolute_sigma=True)
check("power law: as scipy curve_fit with absolute σ", np.allclose(fw.values, q, rtol=1e-6) and np.allclose(fw.errors, np.sqrt(np.diag(qc)), rtol=1e-4), (fw.values, q))
xe = np.array([0, 1, 2, 3, 4, 5.0])
ye = 50 * np.exp(-0.3 * xe)
fe = M.fit(M.Table(rows=[(a, b, 0.5) for a, b in zip(xe, ye)]), "exp")
check("exponential: decay constant back from exact data", close(fe.values[1], -0.3, 1e-6) and close(fe.values[0], 50, 1e-6))
for model, rows, key in (("line", [(1, 1, None), (2, 2, None)], "m_few"), ("line", [(1, 1, 0.1), (2, 2, None), (3, 3, 0.1)], "m_mixed"),
                         ("power", [(-1, 1, None), (2, 2, None), (3, 3, None)], "m_positive_x"), ("exp", [(1, -1, None), (2, 2, None), (3, 3, None)], "m_positive_y"),
                         ("line", [(1, 1, None), (1, 2, None), (1, 3, None)], "m_few")):
    try:
        M.fit(M.Table(rows=rows), model)
        check(f"fit refuses: {key}", False)
    except M.MeasureError as exc:
        check(f"fit refuses: {key} ({model})", exc.key == key, exc.key)
check("every refusal has a text in both languages", all(k in COMMON for k in ("m_few", "m_mixed", "m_positive_x", "m_positive_y", "m_same_x", "m_no_fit", "m_bad_line",
                                                                             "m_full", "m_bad_sigma", "m_bad_number", "m_need_xy", "m_unknown", "m_model")))
import ast  # noqa: E402
import collections  # noqa: E402
_dups = []
for _p in [ROOT / "lab_common" / "texts.py", *sorted((ROOT / "particle_lab").glob("texts*.py")), ROOT / "optics_lab" / "texts.py", ROOT / "stat_lab" / "texts.py", ROOT / "quantum_lab" / "texts.py", ROOT / "solid_lab" / "texts.py", ROOT / "plasma_lab" / "texts.py"]:
    for _n in ast.walk(ast.parse(_p.read_text(encoding="utf-8"))):
        if isinstance(_n, ast.Dict):
            _keys = [k.value for k in _n.keys if isinstance(k, ast.Constant)]
            _dups += [f"{_p.name}:{k}" for k, c in collections.Counter(_keys).items() if c > 1]
check("no two texts share a key (a later one would hide the first)", not _dups, _dups)

# repeats and the combination of uncertainties (GUM: type A s/√n, type B as typed, in quadrature)
pts = M.points([(1.0, 10.0, 0.05), (1.0, 10.4, 0.05), (1.0, 9.9, 0.05), (2.0, 20.0, None)])
p0 = pts[0]
sa = float(np.std([10.0, 10.4, 9.9], ddof=1) / math.sqrt(3))
check("repeats: mean, n, s/√n and the typed part in quadrature", p0.n == 3 and close(p0.y, 10.1) and close(p0.s_a, sa) and close(p0.s_b, 0.05)
      and close(p0.s, math.hypot(sa, 0.05)))
check("repeats: a single reading without σ has none", pts[1].n == 1 and pts[1].s is None)
check("repeats: readings without σ get the statistical part only", close(M.points([(1, 1, None), (1, 3, None)])[0].s, math.sqrt(2) / math.sqrt(2) * 1.0))

# rounding of value ± error
for v, e, want in ((9.8123, 0.0461, "9.812 ± 0.046"), (1234.5, 23, "1234 ± 23"), (0.512, 0.0034, "0.5120 ± 0.0034"), (2.5e-7, 3e-9, "(2.500 ± 0.030)e-7"),
                   (128.6, 4.4, "128.6 ± 4.4"), (91187.6, 2.1, "91187.6 ± 2.1"), (54321, 1234, "54300 ± 1200")):
    check(f"rounding: {v} ± {e} → {want}", M.rounded(v, e) == want, M.rounded(v, e))

# paste
t = M.Table()
n = t.paste("λ (nm)\tr (mm)\tσ\n450\t0,55\t0,01\n500\t0,61\t0,01\n\n550\t0,67\t0,01")
check("paste: tab separated with a header and decimal commas", n == 3 and t.rows[0] == (450.0, 0.55, 0.01), t.rows)
t = M.Table()
check("paste: commas as separators with decimal points, two or three columns", t.paste("1.0,2.0,0.1\n2,4") == 2 and t.rows == [(1.0, 2.0, 0.1), (2.0, 4.0, None)], t.rows)
t = M.Table(rows=[(9, 9, None)])
try:
    t.paste("1 2\n3 x\n")
    check("paste: a bad line adds nothing", False)
except M.MeasureError as exc:
    check("paste: a bad line stops and adds nothing", exc.key == "m_bad_line" and t.rows == [(9, 9, None)], (exc.key, t.rows))
d = M.Table("x", "y", [(1.0, 2.0, 0.1), (2.0, 3.0, None)], "quad").to_dict()
check("table: to_dict and back", M.Table.from_dict(json.loads(json.dumps(d))).to_dict() == d)
for bad in ({"rows": [[1, "a", None]]}, {"rows": [[1, 2]]}, {"rows": [[1, 2, -1]]}, {"rows": "x"}, [1]):
    try:
        M.Table.from_dict(bad)
        check(f"table: a broken table is refused: {bad}", False)
    except M.MeasureError:
        check(f"table: a broken table is refused: {str(bad)[:30]}", True)

# ---------------------------------------------------------------------------------------------------------- student data
a, b = Student.make("FIZ501-2027", "17"), Student.make(" fiz501-2027 ", "17")
# x far from zero (nm, keV): the parabola against numpy's scaled polynomial (it lost all digits from x = 10^4 on)
for x0_ in (650.0, 1e4, 5e5):
    xx_ = x0_ + np.arange(10.0)
    yy_ = 3 + 0.5 * (xx_ - x0_) + 0.1 * (xx_ - x0_) ** 2 + 0.05 * np.array([1, -1, 0, 1, 1, -1, 0, -1, 1, 0])
    f_ = M.fit([M.Point(a_, b_, 0.05, 1, None, 0.05) for a_, b_ in zip(xx_, yy_)], "quad")
    ref_ = np.polynomial.Polynomial.fit(xx_, yy_, 2)(xx_)
    c0_ = np.linalg.inv((lambda A_: A_.T @ A_)(np.vander(xx_ - x0_, 3) / 0.05))[0, 0] ** 0.5
    check(f"fit: a parabola with x near {x0_:g} keeps its digits (values, chi-square, error of c)",
          np.abs(f_.predict(xx_) - ref_).max() < 1e-5 and abs(f_.chi2 - (((yy_ - ref_) / 0.05) ** 2).sum()) < 1e-3 and abs(f_.errors[2] / c0_ - 1) < 1e-6,
          (np.abs(f_.predict(xx_) - ref_).max(), f_.chi2, f_.errors[2], c0_))
check("rounding: 9.996 ± 0.0996 is 10.00 ± 0.10", M.rounded(9.996, 0.0996) == "10.00 ± 0.10", M.rounded(9.996, 0.0996))
check("student: the seed ignores case and outer spaces of the class code", a.seed("airy") == b.seed("airy"))
check("student: the seed differs with number, experiment and class", len({a.seed("airy"), Student.make("FIZ501-2027", "18").seed("airy"), a.seed("bragg"),
                                                                          Student.make("FIZ502-2027", "17").seed("airy")}) == 4)
check("student: FIZ501, FİZ501, fiz501 and fız501 are one class (Turkish I ı İ i)",
      len({Student.make(c_, "7").seed("airy") for c_ in ("FIZ501", "F\u0130Z501", "fiz501", "f\u0131z501", "Fi\u0307z501".replace("i\u0307", "\u0130"))}) == 1)
check("student: leading zeros count", Student.make("A", "07").seed("x") != Student.make("A", "7").seed("x"))
check("student: the seed is fixed (same on every computer and in every version)", Student.make("FIZ501-2027", "17").seed("airy") == 1190254911,
      Student.make("FIZ501-2027", "17").seed("airy"))
for code, num, key in (("", "1", "st_no_code"), ("x" * 41, "1", "st_bad_code"), ("a<b", "1", "st_bad_code"), ("A", "", "st_no_number"), ("A", "12a", "st_bad_number"),
                       ("A", "1" * 13, "st_bad_number")):
    try:
        Student.make(code, num)
        check(f"student: refused {key}", False)
    except StudentError as exc:
        check(f"student: refused ({key})", exc.key == key and key in COMMON)
check("numbers: ranges and lists", parse_numbers("1-3, 7 9\n11") == ["1", "2", "3", "7", "9", "11"] and parse_numbers("01-03") == ["01", "02", "03"]
      and parse_numbers("5,5,6") == ["5", "6"])
for bad, key in (("5-3", "st_bad_range"), ("1-600", "st_too_many"), ("", "st_no_number"), ("a", "st_bad_number")):
    try:
        parse_numbers(bad)
        check(f"numbers: {bad!r} refused", False)
    except StudentError as exc:
        check(f"numbers: {bad!r} refused ({key})", exc.key == key, exc.key)

class_ = [Student.make("FIZ501-2027", str(i)) for i in range(1, 41)]
for lab, guided in (("particle", PARTICLE), ("optics", OPTICS), ("stat", STAT), ("quantum", QUANTUM), ("solid", SOLID), ("plasma", PLASMA)):
    for g in guided:
        check(f"{lab}/{g.key}: a prediction to write first, in Turkish and English", g.predict[0].strip() and g.predict[1].strip() and g.predict[0] != g.predict[1]
              and "?" in g.predict[0] and "?" in g.predict[1])
        check(f"{lab}/{g.key}: without student data the sheet's own settings and seed", personal(g, None) == (dict(g.fields), g.seed))
        got = [personal(g, st) for st in class_]
        if g.variant is not None:
            kinds = {tuple(sorted(changed(g, f).items())) for f, _s in got}
            check(f"{lab}/{g.key}: 40 students get at least 3 different settings", len(kinds) >= 3, len(kinds))
            check(f"{lab}/{g.key}: a student changes only fields of the experiment", all(set(f) == set(g.fields) for f, _s in got))
        if g.seed is not None:
            check(f"{lab}/{g.key}: every student has an own seed", len({s for _f, s in got}) == 40)
        if g.answers is not None:
            ex = [expected(g, f) for f, _s in got[:12]]
            check(f"{lab}/{g.key}: answers are finite numbers with a label in both languages", all(all(isinstance(v, float) and math.isfinite(v) and lab_[0] and lab_[1]
                                                                                                    for lab_, v, _u in e) for e in ex))
            # the answer for the sheet's own settings is the number the sheet's check() tests
            own = {round(v, 2) for _l, v, _u in expected(g, dict(g.fields))}
            checked = {round(r[2], 2) for r in g.check()}
            check(f"{lab}/{g.key}: with the sheet's settings an answer agrees with a checked number", any(any(close(o, c, 0.01) for c in checked) for o in own),
                  (own, checked))

# answers against independent formulas for students' settings
from particle_lab import nuclear as N  # noqa: E402
g = next(x for x in PARTICLE if x.key == "rutherford")
for st in class_[:8]:
    f, _s = personal(g, st)
    t_ = N.find(f["target"])
    d = 1.439964 * 2 * t_.z / (float(f["e_lab"]) * t_.a / (t_.a + 4.0026 * 0 + 4))
    got = expected(g, f)[0][1]
    check(f"rutherford/{st.number}: closest approach 2·Z·1.44 MeV fm / E_cm ({f['target']}, {f['e_lab']} MeV)", close(got, d, 0.003), (got, d))
g = next(x for x in OPTICS if x.key == "airy")
for st in class_[:8]:
    f, _s = personal(g, st)
    want = 1.22 * float(f["lam"]) * 1e-9 * float(f["z"]) / (float(f["size"]) * 1e-3) * 1e3
    check(f"airy/{st.number}: 1.22 λ z / D ({f['lam']} nm, {f['size']} mm, {f['z']} m)", close(expected(g, f)[0][1], want, 1e-3))
g = next(x for x in STAT if x.key == "order")
for st in class_[:8]:
    f, _s = personal(g, st)
    T = float(f["T"])
    want = (1 - math.sinh(2 / T) ** -4) ** 0.125
    check(f"order/{st.number}: Yang's magnetisation (1 − sinh⁻⁴(2/T))^(1/8) at T = {f['T']}", close(expected(g, f)[0][1], want, 1e-9))
g = next(x for x in PARTICLE if x.key == "fodo")
from particle_lab import accelerator as A  # noqa: E402
for st in class_[:6]:
    f, _s = personal(g, st)
    cell, focal = float(f["cell_m"]), float(f["focal"])
    check(f"fodo/{st.number}: stable at its own focal length, unstable just below L/4, stable just above", A.Ring(cell_m=cell, focal_m=focal).stable()
          and not A.Ring(cell_m=cell, focal_m=cell / 4 * 0.995).stable() and A.Ring(cell_m=cell, focal_m=cell / 4 * 1.005).stable())
g = next(x for x in OPTICS if x.key == "cavity")
from optics_lab import beams as B  # noqa: E402
for st in class_[:6]:
    f, _s = personal(g, st)
    r1, r2 = float(f["r1"]) / 1e3, float(f["r2"]) / 1e3
    lo, hi = min(r1, r2), max(r1, r2)
    st_ = lambda L_: B.Resonator(L_, r1, r2, 1064e-9).stable()  # noqa: E731
    ok = st_(0.3) and (not st_((lo + hi) / 2) if hi - lo > 0.01 else True) and st_(hi + 0.01) and not st_(r1 + r2 + 0.01) and st_(lo - 0.01)
    check(f"cavity/{st.number}: the program's own stability changes at the answer's lengths ({f['r1']}, {f['r2']} mm)", ok)

# ------------------------------------------------------------------------------------------------------- experiment file
plain = EX.make("particle", "events", {"a": "1"}, version="1.1.0")
check("file: without measurements it stays format 1 (1.0.0 opens it)", plain["format_version"] == 1 and "measurements" not in plain)
full = EX.make("particle", "events", {"a": "1"}, version="1.1.0", measurements=M.Table("x", "y", [(1.0, 2.0, 0.1)]).to_dict(),
               predictions={"zpeak": {"text": "near 91", "at": "2026-12-25T10:00:00+03:00"}}, student={"class": "FIZ501", "number": "17"})
check("file: with them format 2", full["format_version"] == 2 and full["measurements"]["rows"] == [[1.0, 2.0, 0.1]] and full["student"]["number"] == "17")
tmp = Path(tempfile.mkdtemp())
EX.write(full, tmp / "f.json")
back = EX.read(tmp / "f.json", "particle")
check("file: measurements, prediction and student come back", back["measurements"] == full["measurements"] and back["predictions"]["zpeak"]["text"] == "near 91"
      and back["student"] == {"class": "FIZ501", "number": "17"})
for key, bad in (("measurements", {"rows": [[1, "x", None]]}), ("predictions", {"k": "text"}), ("student", {"class": "", "number": "1"}), ("student", {"class": "A", "number": "x"})):
    d = dict(full)
    d[key] = bad
    (tmp / "b.json").write_text(json.dumps(d), encoding="utf-8")
    try:
        EX.read(tmp / "b.json", "particle")
        check(f"file: a broken {key} is refused", False)
    except EX.ExperimentError as exc:
        check(f"file: a broken {key} is refused", exc.key == "x_broken")
d = dict(full)
d["format_version"] = 3
(tmp / "n.json").write_text(json.dumps(d), encoding="utf-8")
try:
    EX.read(tmp / "n.json", "particle")
    check("file: format 3 is newer", False)
except EX.ExperimentError as exc:
    check("file: format 3 is newer", exc.key == "x_newer")

# ------------------------------------------------------------------------------------------------------------ the windows
try:
    import tkinter as tk
    tk.Tk().destroy()
except Exception as exc:
    print(f"SKIP windows ({exc})")
    print(f"\n{sum(results)}/{len(results)} passed")
    sys.exit(0 if all(results) else 1)


def settle(app, root, limit=120.0):
    t0 = time.time()
    while time.time() - t0 < limit:
        root.update()
        if app.worker is None and app.q.empty():
            root.update()
            return True
        time.sleep(0.01)
    return False


errors = []
for lab, mod, guided in (("particle", "particle_lab.gui", PARTICLE), ("optics", "optics_lab.gui", OPTICS), ("stat", "stat_lab.gui", STAT), ("quantum", "quantum_lab.gui", QUANTUM), ("solid", "solid_lab.gui", SOLID), ("plasma", "plasma_lab.gui", PLASMA)):
    root = tk.Tk()
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
    App = __import__(mod, fromlist=["App"]).App
    app = App(root)
    root.update()
    if app.lang != "tr":
        app.set_language("tr")
        root.update()
    i = 0
    menu = app.exp_menu
    labels = [menu.entrycget(k, "label") for k in range((menu.index("end") or 0) + 1) if menu.type(k) == "command"]
    check(f"{lab}: the Experiment menu offers the table and student data, and no answer key", all(COMMON[k][i] in labels for k in ("m_menu", "st_menu"))
          and COMMON["key_menu"][i] not in labels and app.open_answer_key() is None, labels)

    # every student's settings are accepted by the tab (strict: a guided set-up refuses any field the tab does not have)
    for st in class_[:10]:
        app.student = st
        for g in guided:
            msg = app.apply_guided(g)
            root.update()
            want, seed = personal(g, st)
            pg = app.page
            got = {k: pg.get(k) for k in want}
            ok = pg.key == g.page and got == want and msg == COMMON["gd_done_student"][i].format(s=st.label(), t=g.title[i])
            if seed is not None and app.USES_SEED and pg.uses_seed():
                ok = ok and app.seed_var.get() == str(seed) and not app.seed_auto.get()
            if st.number in ("1", "2") or not ok:
                check(f"{lab}/{g.key}/{st.number}: set up with the student's settings and seed", ok, (msg, {k: (v, want[k]) for k, v in got.items() if v != want[k]}))
    # a student run starts without an error on every tab but the crystal (that one takes minutes)
    app.student = class_[2]
    for g in guided:
        if g.page == "crystal":
            continue
        app.apply_guided(g)
        app.start()
        settle(app, root)
        for _ in range(3):
            root.update()
        check(f"{lab}/{g.key}: Start with a student's settings runs without an error", app.failed is None and not errors, (app.failed, errors))
        app.stop(quiet=True)

    # the sheet: prediction first, student settings, no answer for a student
    app.student = None
    g = guided[0]
    app.predictions.clear()
    w = app.open_guided(g.key)
    root.update()
    text = w.box.get("1.0", "end")
    check(f"{lab}: before the prediction the sheet hides what you will see and the question", g.observe[i] not in text and g.question[i] not in text
          and g.predict[i] in text and w.pred.winfo_ismapped() and str(w.btn_answer.cget("state")) == "disabled")
    check(f"{lab}: an empty prediction is not taken", not w.save_prediction() and g.key not in app.predictions)
    w.pred_box.insert("1.0", "  tepe 91 GeV civarında,\n dar olur  ")
    check(f"{lab}: the prediction is saved", w.save_prediction() and app.predictions[g.key]["text"] == "tepe 91 GeV civarında, dar olur")
    root.update()
    text = w.box.get("1.0", "end")
    check(f"{lab}: then what you will see and the question open, the prediction stays on the sheet", g.observe[i] in text and g.question[i] in text
          and "tepe 91 GeV civarında, dar olur" in text and not w.pred.winfo_ismapped() and str(w.btn_answer.cget("state")) == "normal")
    w.toggle()
    check(f"{lab}: and the answer when asked", g.answer[i] in w.box.get("1.0", "end"))
    app.set_student("FIZ501-2027", "17")
    root.update()
    text = w.box.get("1.0", "end")
    st17 = Student.make("FIZ501-2027", "17")
    mine, seed = personal(g, st17)
    check(f"{lab}: with student data the sheet names the student's own settings", COMMON["gd_yours"][i].format(s=st17.label()) in text
          and all(shown(str(v), "tr") in text for v in changed(g, mine).values()) and (seed is None or str(seed) in text), text[-400:])
    check(f"{lab}: and keeps the answer for the instructor", g.answer[i] not in text and str(w.btn_answer.cget("state")) == "disabled"
          and w.btn_answer.cget("text") == COMMON["gd_answer_teacher"][i])
    from lab_common.settings import read_settings  # noqa: E402
    check(f"{lab}: the class code is remembered, the number is not", read_settings().get("class_code") == "FIZ501-2027" and "17" not in json.dumps(read_settings()))
    w.close()

    # the student dialog
    dlg = app.open_student()
    root.update()
    dlg.num.set("abc")
    dlg.use()
    root.update()
    check(f"{lab}: the dialog refuses a bad number and says why", dlg.winfo_exists() and dlg.msg.cget("text") == COMMON["st_bad_number"][i].format(n=12))
    dlg.num.set("18")
    dlg.use()
    root.update()
    check(f"{lab}: and takes a good one", app.student == Student.make("FIZ501-2027", "18"))

    # the measurement table
    app.apply_guided(g)
    root.update()
    mw = app.open_measure()
    root.update()
    check(f"{lab}: the measurement table opens beside the window, not modal, for this tab", mw.alive() and root.grab_current() is None and mw.page == app.page.key
          and app.t(app.page.key) in mw.win.title())
    mw.x_var.set("λ (nm)")
    mw.y_var.set("r (mm)")
    for xv, yv, sv in (("450", "0,55", "0,01"), ("500", "0,61", "0,01"), ("550", "0,67", "0,01"), ("600", "0,73", "0,01")):
        mw.e_x.insert(0, xv)
        mw.e_y.insert(0, yv)
        mw.e_s.insert(0, sv)
        check(f"{lab}: a reading is added ({xv}, {yv} ± {sv})", mw.add() is None)
        mw.e_s.delete(0, "end")
    mw.e_x.insert(0, "650")
    check(f"{lab}: a row without y is refused and says so", mw.add() == COMMON["m_need_xy"][i] and len(app.tables[app.page.key].rows) == 4)
    mw.e_x.delete(0, "end")
    check(f"{lab}: pasting adds rows", mw.paste("650\t0,79\t0,01\n650\t0,80\t0,01") == 2 and len(mw.tree.get_children()) == 6)
    res = mw.fit()
    root.update()
    out = mw.out.get("1.0", "end")
    check(f"{lab}: the fit shows the result with its error, chi-square and p", isinstance(res, M.Fit) and "b = " in out and "χ²" in out and "p = " in out
          and COMMON["m_counts"][i].format(r=6, n=5) in out, out)
    check(f"{lab}: the plots show points with error bars, the line and the residuals", mw.plot.spec is not None and len(mw.plot.spec["series"]) == 2
          and mw.res_plot.spec is not None)
    mw.model_box.current(mw.models.index("power"))
    mw._model()
    check(f"{lab}: another model is fitted at once", app.tables[app.page.key].model == "power" and "y = A·xⁿ" in mw.out.get("1.0", "end"))
    mw.tree.selection_set("0")
    mw.delete()
    check(f"{lab}: a row can be deleted", len(app.tables[app.page.key].rows) == 5)
    # the table follows the experiment file
    path = tmp / f"{lab}_exp.json"
    app.save_experiment(str(path))
    d = json.loads(path.read_text(encoding="utf-8"))
    check(f"{lab}: the experiment file keeps the table, the prediction and the student (format 2)", d["format_version"] == 2 and len(d["measurements"]["rows"]) == 5
          and d["measurements"]["x"] == "λ (nm)" and g.key in d["predictions"] and d["student"] == {"class": "FIZ501-2027", "number": "18"})
    rep = tmp / f"{lab}_report.md"
    app.save_report(str(rep))
    text = rep.read_text(encoding="utf-8")
    check(f"{lab}: the report has the student, the prediction, the table and the fit", "FIZ501-2027" in text and "tepe 91 GeV civarında" in text and "λ (nm)" in text
          and "y = A·xⁿ" in text and "χ²" in text and "## Ölçümler" in text, text[-800:])
    app.new_experiment()
    root.update()
    check(f"{lab}: a new experiment empties the table and the prediction of the tab", not app.table_for(app.page.key).rows and g.key not in app.predictions
          and len(mw.tree.get_children()) == 0)
    app.student = None
    app.open_experiment(str(path))
    root.update()
    check(f"{lab}: opening the file brings them back, also into the open table", len(app.tables[app.page.key].rows) == 5 and g.key in app.predictions
          and app.student == Student.make("FIZ501-2027", "18") and len(mw.tree.get_children()) == 5 and mw.x_var.get() == "λ (nm)")
    mw.close()

    # the answer key: only in instructor mode (tests/test_instructor.py)
    instructor.turn_on()
    kd = app.open_answer_key()
    root.update()
    kd.nums.set("1-5, 9")
    key_path = tmp / f"{lab}_key.md"
    check(f"{lab}: the answer key is written", kd.write(str(key_path)) == str(key_path) and key_path.exists())
    text = key_path.read_text(encoding="utf-8")
    ok, missed = all(g_.title[i] in text for g_ in guided), []
    for g_ in guided:
        if g_.answers is None:
            continue
        for n_ in ("1", "9"):
            f_, s_ = personal(g_, Student.make("FIZ501-2027", n_))
            sec = next(part for part in text.split("\n## ") if part.split("\n")[0].endswith(g_.title[i]))
            row = next((ln for ln in sec.splitlines() if ln.startswith(f"| {n_} |") and (s_ is None or str(s_) in ln)
                        and all(shown(str(v), "tr") in ln for v in changed(g_, f_).values())), None)
            good = row is not None and all(shown(f"{v:.4g}", "tr") in row for _l, v, _u in expected(g_, f_))
            if not good:
                missed.append((g_.key, n_, row))
            ok = ok and good
    check(f"{lab}: the key lists every experiment, and each student's settings, seed and expected values", ok, missed)
    check(f"{lab}: the key holds no name, only numbers", "Serdar" not in text and "FIZ501-2027" in text)
    kd2 = app.open_answer_key()
    kd2.nums.set("5-1")
    check(f"{lab}: a bad range is refused and says so", kd2.write(str(tmp / "never.md")) is None and kd2.msg.cget("text") == COMMON["st_bad_range"][i].format(r="5-1"))
    kd2.destroy()
    instructor.turn_off()

    # English and the dark theme build the same windows
    app.set_language("en")
    root.update()
    mw = app.open_measure()
    root.update()
    check(f"{lab}/en: the table window in English", mw.win.title().startswith("Measurement table") and mw.tree.get_children())
    mw.close()
    app.close()
check("no error in the windows", not errors, errors)

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
