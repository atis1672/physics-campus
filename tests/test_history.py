"""The run history and the comparison of runs (pls-35).

First without a window: the record on the disk (its schema, the experiment file's content inside it, relative artifacts), what a
reader does with unknown fields, a newer schema and broken files, how old runs go, and the difference of two curves. Then every tab
and experiment of all six laboratories: a run is recorded with the graphs it drew, the tab goes back to it, Start repeats it exactly,
and two runs are drawn over each other with a difference that is recomputed here. The optics and the particle laboratory are in
test_history_2.py; names of laboratories on the command line choose others."""
import csv
import hashlib
import json
import os
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()

import numpy as np  # noqa: E402

from lab_common import experiment as EX  # noqa: E402
from lab_common import history as H  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:500]}]"), flush=True)


def fails(key, f, *a):
    try:
        f(*a)
    except H.CompareError as exc:
        return exc.key == key
    return False


# --------------------------------------------------------------------------------------------- the difference of two curves
x = np.linspace(0, 10, 101)
L = lambda x, y, *r: ("line", x, y, "#000", "", *r)  # noqa: E731
d = H.difference(L(x, x ** 2), L(x, x ** 2 + 3))
check("the same x: point by point", not d.interpolated and np.array_equal(d.d, (x ** 2 + 3) - x ** 2) and np.array_equal(d.x, x))
xb = np.linspace(2, 14, 77)
d = H.difference(L(x, 2 * x - 1), L(xb, 5 * xb + 4))
check("other x: a straight line is interpolated exactly, at the x of the reference, only where both exist",
      d.interpolated and np.allclose(d.d, 3 * d.x + 5) and np.all(np.isin(d.x, x)) and d.x.min() >= 2 and d.x.max() <= 10 and (d.lo, d.hi) == (2.0, 10.0), d)
d = H.difference(L(x, np.sin(x)), L(xb, np.sin(xb)))
step = xb[1] - xb[0]
check("a curve is interpolated within the bound h²/8 of its second derivative", np.abs(d.d).max() <= step ** 2 / 8 * 1.0001, (np.abs(d.d).max(), step ** 2 / 8))
d = H.difference(L(x[::-1], x[::-1]), L(x, x + 1))
check("a curve given from right to left is turned round", np.allclose(d.d, 1) and np.all(np.diff(d.x) > 0))
P = lambda x, y, e: ("points", x, y, "#000", "", e)  # noqa: E731
d = H.difference(P([3, 1, 2], [3, 1, 2], [0.3, 0.1, 0.2]), P([1, 2, 3], [2, 4, 6], [0.4, 0.4, 0.4]))
check("points are sorted; uncertainties are added in quadrature", np.array_equal(d.d, [1, 2, 3]) and np.allclose(d.err, np.hypot([0.1, 0.2, 0.3], 0.4)), d)
check("no uncertainty is given to interpolated points", H.difference(P([1, 2, 3], [1, 1, 1], [1, 1, 1]), P([1, 2.5, 3], [1, 1, 1], [1, 1, 1])).err is None)
B = lambda e, n: ("bars", np.asarray(e, float), np.asarray(n, float), "#000", "")  # noqa: E731
check("bars with the same edges are subtracted", np.array_equal(H.difference(B([0, 1, 2], [5, 7]), B([0, 1, 2], [6, 3])).d, [1, -4]))
check("bars with other edges are not", fails("hs_no_bars", H.difference, B([0, 1, 2], [5, 7]), B([0, 2, 4], [6, 3])))
check("a loop, a cloud, two kinds and separate ranges have no difference",
      fails("hs_no_function", H.difference, L(np.cos(x), np.sin(x)), L(np.cos(x), np.sin(x))) and fails("hs_no_function", H.difference, ("scatter", x, x, "", ""), ("scatter", x, x, "", ""))
      and fails("hs_no_kind", H.difference, L(x, x), P(x, x, x)) and fails("hs_no_overlap", H.difference, L(x, x), L(x + 20, x)))
y = x.copy()
y[50] = np.nan
check("a missing value is left out", len(H.difference(L(x, y), L(x, y)).x) == 100)
o = H.outline(B([0, 1, 3], [5, 7]))
check("the outline of bars keeps their edges and heights", o[0] == "line" and np.array_equal(o[1], [0, 1, 1, 3]) and np.array_equal(o[2], [5, 5, 7, 7]), o)
G = lambda **k: [{"xlabel": "E (keV)", "ylabel": "N", "xticks": None, "series": [1], **k}]  # noqa: E731
check("graphs in other units are not drawn over each other", fails("hs_no_units", H.comparable, [G(), G(ylabel="kW")], 0) and fails("hs_no_graph", H.comparable, [G(), [None]], 0)
      and H.comparable([G(), G()], 0) is None)

# --------------------------------------------------------------------------------------------- the record
root = Path(tempfile.mkdtemp())
h = H.History("stat", root, keep=5)
exp = EX.make("stat", "ising", {"T": "2.27", "L": "32"}, form=("kind", "lattice"), seed=7, auto_seed=False, version="1.1.0",
              measurements={"x": "x", "y": "y", "model": "line", "rows": [[1, 2, None]]}, predictions={"g": {"text": "t", "at": ""}}, student={"class": "FIZ501", "number": "12345"})
spec = {"title": "p", "xlabel": "x", "ylabel": "y", "logx": False, "logy": True, "xlim": (0, 3), "ylim": None, "marks": [(1.5, "#1C2430", "m")], "note": "", "xticks": None,
        "series": [("line", np.array([0.0, 1.0, 2.0]), np.array([1.0, np.nan, 1 / 3]), "#1c2430", "a"), ("points", [1], [2], "#d97706", "b", np.array([0.5]))]}
graphs = H.graphs_to_dict([spec, None, None], {"#1C2430": "ink"})
r = h.begin("ising", exp, title="Ising · Örgü", seed=7, lang="tr", version="1.1.0", labels={"T": ["Sıcaklık T", "2.27"]})
mid = json.loads((r.folder / "manifest.json").read_text(encoding="utf-8"))
h.finish(r, "done", graphs=graphs, data="# a\nx\n1\n", info="satır 1\nsatır 2")
raw = (r.folder / "manifest.json").read_text(encoding="utf-8")
m = json.loads(raw, parse_constant=lambda c: 1 / 0)
want = {"format", "schema", "job_id", "lab_key", "page_key", "experiment", "seed", "status", "created_at", "started_at", "finished_at", "duration_s", "program_version", "artifacts"}
check("the manifest has the fields of the job queue and the project folder", want <= set(m) and m["schema"] == 1 and m["job_id"] == r.folder.name and m["lab_key"] == "stat"
      and m["page_key"] == "ising" and m["seed"] == 7 and m["status"] == "done" and m["program_version"] == "1.1.0", want - set(m))
check("while a run goes on its record says so", mid["status"] == "running" and mid["artifacts"] == {} and mid["finished_at"] == "")
check("times with their zone, the duration between them", H.when(m["started_at"]).tzinfo is not None and 0 <= m["duration_s"] < 5 and H.when(m["finished_at"]) >= H.when(m["started_at"]))
plain = {k: v for k, v in exp.items() if k not in ("measurements", "predictions", "student", "format_version")}
check("the settings are the content of an experiment file, unchanged", {k: v for k, v in m["experiment"].items() if k != "format_version"} == plain
      and EX.validate(m["experiment"], "f", "stat")["fields"] == {"T": "2.27", "L": "32"})
f = root / "as_file.json"
EX.write(m["experiment"], f)
check("and written to a file it opens as an experiment file", EX.read(f, "stat")["seed"] == 7 and EX.read(f, "stat")["form"] == ("kind", "lattice"))
check("the student's number, table and predictions are not in it", "12345" not in raw and "FIZ501" not in raw and "measurements" not in raw and "predictions" not in raw)
check("artifacts are relative paths of files that exist", set(m["artifacts"]) == {"graphs", "data", "info"} and all(not os.path.isabs(p) and (r.folder / p).is_file() for p in m["artifacts"].values()), m["artifacts"])
check("the folder name is legal on Windows and sorts by time", r.job_id == "".join(c for c in r.job_id if c.isalnum() or c == "-") and r.job_id[:8] == H.when(m["created_at"]).strftime("%Y%m%d"))
h2 = H.History("stat", root, keep=5)
q = h2.runs()[0]
back = h2.graphs(q, {"ink": "#ffffff"})
check("the graphs come back number by number, a missing value stays missing, ink takes the colour of the theme",
      np.array_equal(back[0]["series"][0][2], spec["series"][0][2], equal_nan=True) and back[0]["series"][0][3] == "#ffffff" and back[0]["marks"][0][1] == "#ffffff"
      and back[0]["series"][1][3] == "#d97706" and back[0]["series"][1][5][0] == 0.5 and back[1] is None and back[0]["xlim"] == (0.0, 3.0), back)
check("text and table too", h2.text(q, "info") == "satır 1\nsatır 2" and h2.text(q, "data") == "# a\nx\n1\n")

# --------------------------------------------------------------------------------------------- records of other versions and broken ones
base = root / "stat"


def put(name, content, files=()):
    p = base / name
    p.mkdir()
    (p / "manifest.json").write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")
    for n, t in files:
        (p / n).write_text(t, encoding="utf-8")
    return p


put("20300101-000000-aaaaaa", {**m, "job_id": "20300101-000000-aaaaaa", "created_at": "2030-01-01T00:00:00+03:00", "queue": {"lane": 2}, "future": [1, {"a": None}], "status": "paused",
                               "artifacts": {"video": "v.mp4", "graphs": "graphs.json", "info": 5}, "experiment": {**m["experiment"], "new_field": 1}}, [("graphs.json", json.dumps({**graphs, "extra": 1}))])
put("20300102-000000-bbbbbb", {**m, "schema": 2, "created_at": "2030-01-02T00:00:00+03:00", "experiment": "in another file", "artifacts": ["x"]})
put("broken-json", '{"format": "physics-campus-run", "schema": 1, "job')
put("not-ours", {"format": "something else", "schema": 1})
put("wrong-types", {**m, "seed": "7", "created_at": 5, "duration_s": "long", "labels": [1], "title": None, "error": {}, "experiment": [1], "artifacts": "graphs.json", "status": None})
put("no-schema", {k: v for k, v in m.items() if k != "schema"})
put("other-lab", {**m, "lab_key": "plasma"})
put("traversal", {**m, "created_at": "2001-01-01T00:00:00+03:00", "artifacts": {"info": "../../as_file.json", "data": str(f), "graphs": "graphs.json"}}, [("graphs.json", '{"graphs": [{"title": 3}]}')])
put("binary", "")
(base / "binary" / "manifest.json").write_bytes(bytes(range(256)))
(base / "deep").mkdir()
(base / "deep" / "manifest.json").write_text("[" * 100000, encoding="utf-8")
(base / "empty").mkdir()
(base / "a file").write_text("x", encoding="utf-8")


def tree(p):
    return {str(q.relative_to(p)): hashlib.sha256(q.read_bytes()).hexdigest() for q in sorted(p.rglob("*")) if q.is_file()}


before = tree(base)
h3 = H.History("stat", root, keep=50)
runs = {r.job_id: r for r in h3.runs()}
check("records that can be read are listed, the others are counted, nothing raises", set(runs) == {q.job_id, "20300101-000000-aaaaaa", "20300102-000000-bbbbbb", "wrong-types", "traversal"}
      and h3.unreadable == 6, (sorted(runs), h3.unreadable))
u = runs["20300101-000000-aaaaaa"]
check("unknown fields, an unknown status and unknown artifacts are ignored; the run still opens", u.status == "paused" and not u.newer and h3.graphs(u) is not None and h3.text(u, "info") is None
      and EX.validate(u.experiment, "f", "stat")["fields"]["T"] == "2.27")
n = runs["20300102-000000-bbbbbb"]
check("a record of a newer schema is listed as such and never deleted", n.newer and n.fields() == {} and n.kind is None and not h3.delete(n) and h3.graphs(n) is None)
w = runs["wrong-types"]
check("fields of a wrong type get their default", w.seed is None and w.duration_s is None and w.labels == {} and w.artifacts == {} and w.title == "ising" and w.fields() == {} and h3.text(w, "graphs") is None)
v = runs["traversal"]
check("a path out of the run's folder is not followed; damaged graphs are no graphs", h3.text(v, "info") is None and h3.text(v, "data") is None and h3.graphs(v) is None)
check("reading changed nothing on the disk", tree(base) == before)

# --------------------------------------------------------------------------------------------- how runs go
root = Path(tempfile.mkdtemp())
h = H.History("stat", root, keep=4)
ids = []
for i in range(7):
    r = h.begin("ising", {**exp, "fields": {"T": str(i)}}, seed=i)
    time.sleep(0.002)
    h.finish(r, "done", graphs=graphs)
    ids.append(r.job_id)
    if i == 1:
        (r.folder / "my notes.txt").write_text("keep me", encoding="utf-8")
check("the newest runs are kept, the oldest go", [r.job_id for r in h.runs()] == ids[:-5:-1] and not (root / "stat" / ids[0]).exists(), [r.job_id for r in h.runs()])
check("a file the user put into a run's folder stays", [p.name for p in (root / "stat" / ids[1]).iterdir()] == ["my notes.txt"])
r = h.begin("ising", {**exp, "fields": {"T": "6"}}, seed=6)
h.finish(r, "done", graphs=graphs)
check("an exact repeat replaces the older run", ids[6] not in [x.job_id for x in h.runs()] and len(h.runs()) == 4 and h.runs()[0].job_id == r.job_id)
r = h.begin("ising", {**exp, "fields": {"T": "6"}}, seed=6)
h.finish(r, "done", graphs=H.graphs_to_dict([{**spec, "title": "other"}]))
check("the same settings with another result do not", [x.fields()["T"] for x in h.runs()].count("6") == 2)
check("differing settings, the seed last", H.differing(h.runs()[1:3])[-1] == ("@seed", ["6", "5"]) and H.differing(h.runs()[1:3])[0][1] == ["6", "5"], H.differing(h.runs()[1:3]))
(root / "blocked").write_text("a file where the folder should be", encoding="utf-8")
hb = H.History("blocked", root)
r = hb.finish(hb.begin("ising", exp, seed=1), "done", graphs=graphs, info="t")
check("a folder that cannot be written: the run is kept in memory and the reason is known", r.folder is None and hb.runs() == [r] and hb.text(r, "info") == "t" and hb.graphs(r) and hb.problem, hb.problem)
check("and can be deleted", hb.delete(r) and hb.runs() == [])

# --------------------------------------------------------------------------------------------- every tab of every laboratory
try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP window ({exc})")


def pump(root, s, until=None):
    end = time.time() + s
    while time.time() < end and not (until and until()):
        root.update()
        time.sleep(0.005)


def numbers(spec):
    """The numbers of a graph that is shown, to compare it with a stored one."""
    return None if spec is None or not spec["series"] else [(q[0], q[4], H._numbers(q[1]), H._numbers(q[2])) for q in spec["series"]]


# smaller runs than the tabs open with, where that only saves time
SMALL = {"matter": {"n_total": "300"}, "ring": {"n_total": "300"}, "ising": {"sweeps": "300"}, "ideal": {"per": "20"}, "walk": {"walkers": "500"}, "events": {"n_events": "2000"},
         "waves": {"np": "2000"}, "crystal": {"time_ps": "0.1", "size": "6"}, "decay": {"live": "20"}, "nuclear": {"count": "300", "atoms": "300"}}
LIVE = {("events", None), ("ring", None), ("nuclear", "fission")}

if window:
    from campus.labs import LABS
    only = sys.argv[1:] or ["stat", "quantum", "solid", "plasma"]       # the other two: test_history_2.py
    slow = []
    for lab in LABS:
        if lab.key not in only:
            continue
        App = __import__(f"{lab.package}.gui", fromlist=["App"]).App
        lang = "en" if lab.key in ("optics", "solid") else "tr"
        with open(os.path.join(os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"], "settings.json"), "w", encoding="utf-8") as fh:
            json.dump({"theme": "dark" if lang == "en" else "light", "language": lang}, fh)
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        errors = []
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        app = App(root, None)
        app.set_language(lang)
        root.geometry("1320x774+0+0")
        pump(root, 0.2)
        hist = app.runlog.history
        hist.keep = 500                                    # here every run is looked at again
        check(f"{lab.key}: opening a tab is not a run", hist.runs() == [] and app.runlog.run is None)
        keys = list(App.PAGES)

        def run(live):
            """Press Start and wait for the end; returns the record and what the window showed."""
            app.start()
            if live:
                pump(root, 1.5)
                shown = [numbers(g.spec) for g in app.plots]
                app.stop()
            else:
                pump(root, 90, lambda: app.runlog.run is None and app.worker is None)
            pump(root, 0.05)
            return hist.runs()[0] if hist.runs() else None

        for key in keys:
            app.show_page(key)
            form = app.page.form_choice()
            kinds = list(app.page.maps[form[0]]) if form is not None else [None]
            for kind in kinds:
                name = f"{lab.key} {key}/{kind or '-'}"
                if app.page.key != key:
                    app.show_page(key)
                if kind is not None and app.page.form_choice()[1] != kind:
                    (app.page.set_kind if hasattr(app.page, "set_kind") else app.page.set_topic)(kind)
                pump(root, 0.05)
                pg, live = app.page, (key, kind) in LIVE
                if (key, kind) in (("decay", "own"), ("decay", "gown")):
                    p = Path(os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"]) / f"{kind}.csv"
                    e = np.arange(10.0, 1500.0, 20.0 if kind == "own" else 3.0)
                    c = 400 * np.sqrt(e / 500) * np.clip(1 - e / 1450, 0, None) ** 2 if kind == "own" else 300 * np.exp(-e / 700) + 900 * np.exp(-0.5 * ((e - 661.7) / 20) ** 2)
                    p.write_text("energy_keV,counts\n" + "\n".join(f"{a:g},{b}" for a, b in zip(e, np.random.default_rng(3).poisson(c))), encoding="utf-8")
                    pg.put("file" if kind == "own" else "gfile", str(p))
                for k, v in SMALL.get(key, {}).items():
                    if k in pg.vars and k not in pg.maps:
                        pg.put(k, v)
                n0, t0 = len(hist.runs()), time.time()
                a = run(live)
                slow.append((round(time.time() - t0, 1), name))
                stored = hist.graphs(a, app.runlog.colours()) if a else None
                shown = [numbers(g.spec) for g in app.plots]
                got = [numbers(g) for g in stored] if stored else None
                full = [i for i, s in enumerate(shown) if s and any(q[2] for q in s)]
                moving = {i for i in full if got and got[i] != shown[i]}      # a graph that follows the animation is stored at its end
                if moving and not live:
                    was, playing = pg.progress(), getattr(pg, "playing", None)
                    pg.seek(1.0)
                    pg.tick(0)
                    moving = {i for i in moving if got[i] != numbers(app.plots[i].spec)}
                    pg.seek(was)
                ok = a is not None and len(hist.runs()) == n0 + 1 and a.group == (key, kind) and a.status == ("cancelled" if live else "done") and got is not None and full \
                    and all(got[i] for i in full) and not moving and app.failed is None and not errors
                check(f"{name}: a run is recorded with the {len(full)} graph(s) it drew", ok, (a and a.status, a and a.error, n0, len(hist.runs()), full, got and [bool(x) for x in got], moving, app.failed, errors))
                if not ok:
                    app.failed = None
                    errors.clear()
                    if a is None or got is None:
                        continue
                want = app.experiment()
                check(f"{name}: with its settings, its text and its table", a.fields() == want["fields"] and a.seed == want["seed"] and len(hist.text(a, "info") or "") > 20
                      and (pg.table() is None or list(csv.reader((hist.text(a, "data") or "").splitlines()))[-1] is not None and hist.text(a, "data").count("\n") > 2),
                      (a.fields(), want["fields"], a.seed, want["seed"], hist.text(a, "data") and hist.text(a, "data")[:80]))
                # another run with one setting changed
                b = None
                for k in list(pg.vars):
                    if k in pg.maps or k in ("file", "gfile") or k == "seed":
                        continue
                    old = pg.get(k)
                    try:
                        new = f"{float(old.replace(',', '.')) * 1.1:.4g}"
                    except ValueError:
                        continue
                    if float(new) == float(old.replace(",", ".")):
                        new = f"{float(new) + 1:g}"
                    if old.strip().isdigit():
                        new = str(max(int(old) + 1, round(int(old) * 1.1)))
                    pg.put(k, new)
                    c = run(live)
                    if c is not None and c.job_id != a.job_id and c.status in ("done", "cancelled") and hist.graphs(c):
                        b = c
                        break
                    pg.put(k, old)
                app.failed = None                        # a changed value may have been refused
                # back to the first run, from another tab when there is one
                if len(keys) > 1:
                    app.show_page(next(x for x in keys if x != key))
                app.table_for(key).add(1, 2)
                app.runlog.show(a)
                pump(root, 0.05)
                shown = [numbers(g.spec) for g in app.plots]
                check(f"{name}: back at the first run: tab, settings, seed, graphs and text", app.page.key == key and (kind is None or app.page.form_choice()[1] == kind)
                      and app.experiment()["fields"] == a.fields() and (a.seed is None or app.experiment()["seed"] == a.seed) and all(shown[i] == got[i] for i in full)
                      and (hist.text(a, "info") or "").splitlines()[0] in app.info_text() and len(app.table_for(key).rows) == 1 and app.failed is None and not errors,
                      (app.page.key, app.experiment()["fields"], a.fields(), [i for i in full if shown[i] != got[i]], app.status.cget("text"), app.failed, errors))
                app.tables.clear()
                if not live:
                    n1 = len(hist.runs())
                    c = run(False)
                    check(f"{name}: Start repeats the run exactly", c is not None and c.job_id != a.job_id and hist.text(c, "graphs") is not None and len(hist.runs()) == n1
                          and a.job_id not in [x.job_id for x in hist.runs()], (c and c.status, n1, len(hist.runs())))
                    a = c
                if b is not None:
                    win = app.open_history()
                    win.tree.selection_set([a.job_id, b.job_id])
                    root.update()
                    ok, said = [], []
                    first, second = sorted((a, b), key=lambda r: r.created_at)
                    ga, gb = hist.graphs(first), hist.graphs(second)
                    for i in range(len(win.index)):
                        win.boxes["graph"].current(i)
                        win.chosen("graph")
                        root.update()
                        j = win.index[i]
                        drawn, dif = win.plot.spec, win.diff.spec
                        said.append(win.messages)
                        if drawn is None:                # refused, with the reason
                            ok.append(win.error and ga[j] is not None and (gb[j] is None or not gb[j]["series"] or not ga[j]["series"] or ga[j]["xlabel"] != gb[j]["xlabel"]
                                                                           or ga[j]["ylabel"] != gb[j]["ylabel"] or repr(ga[j]["xticks"]) != repr(gb[j]["xticks"])))
                            continue
                        qa, qb = ga[j]["series"][0], gb[j]["series"][0]
                        good = len(drawn["series"]) == 2 and np.array_equal(drawn["series"][1][2], H.outline(qb)[2], equal_nan=True) and drawn["series"][0][4][0] == "A"
                        if dif is not None:              # recomputed here with NumPy alone
                            xd, yd = np.asarray(dif["series"][1][1], float), np.asarray(dif["series"][1][2], float)
                            if qa[0] == "bars":
                                good &= np.array_equal(yd[::2], qb[2] - qa[2]) and np.array_equal(yd[1::2], qb[2] - qa[2])
                            else:
                                fa, fb = np.isfinite(qa[2]) & np.isfinite(qa[1]), np.isfinite(qb[2]) & np.isfinite(qb[1])
                                oa, ob = np.argsort(qa[1][fa]), np.argsort(qb[1][fb])
                                mine = np.interp(xd, qb[1][fb][ob], qb[2][fb][ob]) - np.interp(xd, qa[1][fa][oa], qa[2][fa][oa])
                                top = max(np.abs(qa[2][fa]).max(), np.abs(qb[2][fb]).max(), 1e-300)
                                good &= len(xd) > 0 and np.abs(yd - mine).max() <= 1e-9 * top
                                word = "ara değerleme" if lang == "tr" else "interpolation"
                                grid = fa.sum() == fb.sum() and np.allclose(qa[1][fa][oa], qb[1][fb][ob], rtol=1e-9, atol=1e-12 * max(np.ptp(qa[1][fa]), 1e-300))
                                good &= grid != any(word in s for s in win.messages)
                        else:
                            good &= any("B − A" in s for s in win.messages)
                        ok.append(bool(good))
                    check(f"{name}: two runs over each other and their difference ({len(ok)} graph(s))", ok and all(ok) and any(s for s in said) and not errors and app.failed is None,
                          (ok, said, errors, app.failed))
                    win.close()
                    if app.failed:
                        app.failed = None
        # the window itself, once
        win = app.open_history()
        pump(root, 0.2)
        win.only.set(False)
        win.refresh()
        check(f"{lab.key}: the window lists the runs of all tabs", len(win.rows) == len(hist.runs()) and len({r.page_key for r in win.rows}) >= 1)
        w, sw = win.win, root.winfo_screenwidth()
        check(f"{lab.key}: the window fits the screen", w.winfo_width() <= sw and w.winfo_height() <= root.winfo_screenheight(), (w.winfo_width(), w.winfo_height()))
        n = len(win.rows)
        win.tree.selection_set(win.rows[0].job_id)
        root.update()
        out = win.save_csv(os.path.join(os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"], "out.csv")) if str(win.csv_btn.cget("state")) != "disabled" else "none"
        check(f"{lab.key}: the data of a run is saved as it was", out == "none" or open(out, encoding="utf-8", newline="").read() == hist.text(win.picked[0], "data"))
        win.delete()
        check(f"{lab.key}: delete takes the run off", len(win.rows) == n - 1)
        # a run that is stopped before it has a result, and a page that refuses its settings
        n = len(hist.runs())
        first = next(iter(App.PAGES))
        app.show_page(first)
        bad = next((k for k in app.page.vars if k not in app.page.maps), None)
        app.page.put(bad, "abc")
        app.start()
        check(f"{lab.key}: refused settings are not a run", len(hist.runs()) == n and app.runlog.run is None)
        app.close()
        check(f"{lab.key}: closing the window leaves no error", not errors and app.failed is None, (errors, app.failed))
    slow.sort(reverse=True)
    print("slowest runs:", slow[:5])

    if "particle" in only:                     # a long run stopped at once must not take the graphs of the run before
        from particle_lab.gui import App
        root = tk.Tk()
        app = App(root, "matter")
        app.page.put("n_total", "200")
        app.start()
        pump(root, 60, lambda: app.worker is None)
        app.page.put("n_total", "200000")
        app.page.put("n_show", "2000")
        app.start()
        app.stop()
        r = app.runlog.history.runs()[0]
        g = app.runlog.history.graphs(r)
        check("a run stopped before its first result has its settings and no graphs of the run before", r.status == "cancelled" and g is None and r.fields()["n_total"] == "200000", (r.status, g and len(g)))
        app.show_page("crystal")
        app.page.put("size", "6")
        app.page.scan()
        pump(root, 3)
        app.stop()
        r = app.runlog.history.runs()[0]
        check("the threshold search of the crystal is a run with its name", r.page_key == "crystal" and r.note and r.note in r.title, (r.page_key, r.note))
        app.start()
        app._closing = False
        t0 = time.time()
        app.close()
        check("closing during a run ends its record", H.History("particle").runs()[0].status == "cancelled" and time.time() - t0 < 12, H.History("particle").runs()[0].status)

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
