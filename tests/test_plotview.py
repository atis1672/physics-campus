"""Interactive graphs (pls-34): zoom, move, read a value, linear/logarithmic axes, a point to the measurement table.

First the mathematics without a window (clipping, limits, counting what a logarithmic axis cannot show). Then every tab and
every experiment of all six laboratories, with real mouse events: the value read is a value of the data, the wheel keeps the
place under the pointer, a drag moves, a double click brings the whole graph back, a logarithmic axis says how many points it
cannot show, and the point sent to the measurement table is the point of the data. The optics and the particle laboratory are
in test_plotview_2.py; names of laboratories on the command line choose others."""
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

import numpy as np  # noqa: E402

from lab_common.decimals import shown  # noqa: E402
from lab_common import plotview as PV  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:500]}]"), flush=True)


# ------------------------------------------------------------------------------------------------ without a window
box = (0.0, 0.0, 10.0, 10.0)
got = PV.clip_line([-5, 15], [-5, 15], box)
check("a diagonal is cut at both corners", len(got) == 1 and np.allclose(got[0], [[0, 0], [10, 10]]), got)
got = PV.clip_line([1, 5, 9], [5, 25, 5], box)
check("a peak above the box gives two parts, each cut on the edge and not bent", len(got) == 2 and np.allclose(got[0], [[1, 5], [2, 10]]) and np.allclose(got[1], [[8, 10], [9, 5]]), got)
check("a line inside is one part, unchanged", np.array_equal(PV.clip_line([1, 2, 3], [4, 5, 4], box)[0], [[1, 4], [2, 5], [3, 4]]))
check("a line outside is not drawn", PV.clip_line([11, 12, 13], [1, 2, 3], box) == [] and PV.clip_line([1, 2], [-3, -1], box) == [])
rng = np.random.default_rng(5)
px, py = np.cumsum(rng.normal(0, 3, 400)) + 5, np.cumsum(rng.normal(0, 3, 400)) + 5
parts = PV.clip_line(px, py, box)
ok = all(p[:, 0].min() >= -1e-9 and p[:, 0].max() <= 10 + 1e-9 and p[:, 1].min() >= -1e-9 and p[:, 1].max() <= 10 + 1e-9 for p in parts)
dense = np.concatenate([np.column_stack([px[i] + (px[i + 1] - px[i]) * np.linspace(0, 1, 400), py[i] + (py[i + 1] - py[i]) * np.linspace(0, 1, 400)]) for i in range(399)])
seg = np.hypot(*np.diff(dense, axis=0).T)
mid = 0.5 * (dense[1:] + dense[:-1])
inside_len = float(seg[(mid >= 0).all(1) & (mid <= 10).all(1)].sum())
clip_len = float(sum(np.hypot(*np.diff(p, axis=0).T).sum() for p in parts))
check("the length of the clipped random path is the length of the path inside the box", ok and abs(clip_len - inside_len) < 2e-3 * inside_len, (clip_len, inside_len))

ser = [("line", np.arange(6.0), np.array([-1.0, 0.0, 1.0, 10.0, np.nan, 100.0]), "#000", "a"), ("bars", np.arange(4.0), np.array([0.0, 5.0, 7.0]), "#000", "b")]
check("zero and negative values are counted, an empty bar and a missing value are not", PV.not_drawable(ser, False, True) == (0, 2), PV.not_drawable(ser, False, True))
check("points with x <= 0 are counted on a logarithmic x axis", PV.not_drawable(ser[:1], True, False) == (1, 0), PV.not_drawable(ser[:1], True, False))
check("limits of a logarithmic axis come from the positive values", PV.positive_limits(ser, "y") == (1.0, 100.0), PV.positive_limits(ser, "y"))
tail = [("line", np.array([1.0, 2.0, 3.0]), np.array([1.0, 1e-3, 1e-40]), "#000", "")]
check("the smallest value does not stretch the axis over 40 decades", np.isclose(PV.positive_limits(tail, "y", None, 8)[0], 1e-8, rtol=1e-9))
check("no logarithmic axis for names, decibels, a constant or mostly negative values",
      not PV.can_log(ser, "x", "", True) and not PV.can_log(ser, "y", "dB") and not PV.can_log([("line", [1, 2], [3.0, 3.0], "", "")], "y")
      and not PV.can_log([("line", [1, 2, 3, 4, 5], [-1.0, -2.0, -3.0, 1.0, 2.0], "", "")], "y") and PV.can_log(tail, "y"))
w = PV.zoomed((0.0, 10.0), (0.0, 10.0), 2.0, 4.0)
check("zoom keeps the place under the pointer", np.allclose(w, (1.5, 4.0)) and np.isclose((2 - w[0]) / (w[1] - w[0]), 0.2), w)
check("zooming out ends at the whole graph", PV.zoomed((1.5, 4.0), (0.0, 10.0), 2.0, 0.01) == (0.0, 10.0))
check("moving ends at the edge of the data and keeps the width", PV.moved((8.0, 12.0), (0.0, 10.0)) == (6.0, 10.0))
w = (0.0, 10.0)
for _ in range(200):
    w = PV.zoomed(w, (0.0, 10.0), 3.3, 2.0)
check("the narrowest window is a ten-thousandth of the axis", np.isclose(w[1] - w[0], 1e-3), w)
labs = [PV.tick_text(1332.45 + 0.01 * i, 0.01) for i in range(4)]
check("ticks of a zoomed axis have enough digits", len(set(labs)) == 4 and labs[0] == "1332.45", labs)
for a, b in ((0.1, 0.9), (2.31, 2.34), (-3.3, -2.9), (4.8, 5.6), (-0.01, 0.01)):
    tk_ = PV.fine_log_ticks(a, b)
    ok = 2 <= len(tk_) <= 7 and all(a - 1e-6 <= v <= b + 1e-6 for v, _l in tk_) and all(abs(math.log10(float(lab)) - v) < 0.002 for v, lab in tk_) and len({lab for _v, lab in tk_}) == len(tk_)
    check(f"ticks inside a decade ({a} … {b}) are different, in place and say their value", ok, tk_)
check("limits with a floor", PV.log_limits(1e-6, [0.0, 1e-9, 1.0])[0] == 1e-6 and PV.log_limits(1e-6, [0.0]) is None)

# ------------------------------------------------------------------------------------------------ with a window
try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP window ({exc})")


def pump(root, s):
    end = time.time() + s
    while time.time() < end:
        root.update()
        time.sleep(0.005)


def wheel(g, x, y, up=True, state=0):
    if g.tk.call("tk", "windowingsystem") == "x11" and tk.TkVersion < 8.7:
        g.event_generate("<Button-4>" if up else "<Button-5>", x=x, y=y, state=state)
    else:
        g.event_generate("<MouseWheel>", x=x, y=y, delta=120 if up else -120, state=state)


def in_data(s, h):
    """The hit is a value of the series it names (compared exactly)."""
    q = s["series"][h.series]
    x, y = PV.centres(q), np.asarray(q[2], float).ravel()
    return h.name == q[4] and h.x == x[h.index] and h.y == y[h.index]


def coords_ok(g):
    """No item of the canvas has a missing coordinate or lies far outside (a curve that was not cut)."""
    w, h = g.winfo_width(), g.winfo_height()
    for it in g.find_all():
        if g.type(it) != "text":
            c = g.coords(it)
            if any(v != v for v in c) or any(v < -40 or v > w + 40 for v in c[::2]) or any(v < -40 or v > h + 40 for v in c[1::2]):
                return False, (g.type(it), c[:6])
    return True, None


def try_narrow(small, spec):
    """The graph in 150 pixels, as with a font a third wider: every text and every box stays on the canvas (the fonts of Windows,
    of GitHub and of a Linux desktop are not equally wide)."""
    small.show(**spec)
    w, bad = small.winfo_width(), []
    for zoomed in (False, True):
        if zoomed and small._tf is not None:
            wheel(small, 100, 110)
        for it in small.find_all():
            box = small.bbox(it) if small.type(it) in ("text", "rectangle") else None
            if box and (box[0] < -2 or box[2] > w + 2):
                bad.append(f"{spec['title']}, 150 px{' zoomed' if zoomed else ''}: {small.type(it)} {box} {small.itemcget(it, 'text') if small.type(it) == 'text' else ''}")
    return bad


def try_graph(app, g, errors):
    """All the steps on one graph; returns a list of what went wrong."""
    root, bad = app.root, []
    s = g.spec
    t = g._tf
    if t is None:
        return [f"{s['title']}: not drawn"]
    g._on_leave()                                          # the real pointer may rest on the graph while the test runs
    before = len(g.find_all())
    if g.title_box[2] > g.winfo_width() - 11:
        bad.append(f"{s['title']}: the title runs under the menu dots ({g.title_box}, {g.winfo_width()} px)")
    # read: aim at a value of every series that lies in the window
    aimed = 0
    for i, q in enumerate(s["series"]):
        x, y = PV.centres(q), np.asarray(q[2], float).ravel()
        n = min(len(x), len(y))
        if not n:
            continue
        qx, qy = g.pixels(x[:n], y[:n])
        seen = np.isfinite(qx) & np.isfinite(qy) & (qx > t["x0"] + 1) & (qx < t["x1"] - 1) & (qy > t["y0"] + 1) & (qy < t["y1"] - 1)
        if not seen.any():
            continue
        k = int(np.nonzero(seen)[0][seen.sum() // 2])
        X, Y = int(round(qx[k])), int(round(qy[k]))
        g.event_generate("<Motion>", x=X, y=Y)
        h = g.hit
        aimed += 1
        # where a curve crosses the top of a bar the bar may be read, and its middle lies further away than a point of the curve
        if h is None or not in_data(g.effective(), h) or (h.kind != "bars" and math.hypot(h.px - X, h.py - Y) > 1.5):
            bad.append(f"{s['title']}/{q[4]}: read {h}")
        elif not any(shown(PV.value_text(h.y), g.lang) in g.itemcget(it, "text") for it in g.find_withtag("hover") if g.type(it) == "text"):
            bad.append(f"{s['title']}/{q[4]}: the value is not on the screen")
    # zoom with the wheel around a place, move, back
    X, Y = int(0.6 * t["x0"] + 0.4 * t["x1"]), int(0.5 * (t["y0"] + t["y1"]))
    v0, full = g.values_at(X, Y), g._full
    for _ in range(3):
        wheel(g, X, Y)
    z = g._zoom
    v1 = g.values_at(X, Y) if z else None
    if not z or not all(abs(p - q) <= 1e-6 * max(abs(p), abs(q), 1e-3 * (full[1] - full[0]) if i == 0 else 1e-3 * (full[3] - full[2]), 1e-300) + 1e-12 for i, (p, q) in enumerate(zip(v0, v1))):
        bad.append(f"{s['title']}: zoom {v0} -> {v1}, {z}")
    if z and not z[1] - z[0] < 0.6 * (full[1] - full[0]):
        bad.append(f"{s['title']}: three steps of the wheel give {z} of {full}")
    ok, info = coords_ok(g)
    if not ok:
        bad.append(f"{s['title']} zoomed: {info}")
    if z:
        g.event_generate("<ButtonPress-1>", x=X, y=Y)
        g.event_generate("<B1-Motion>", x=X + 30, y=Y + 5, state=0x100)
        g.event_generate("<ButtonRelease-1>", x=X + 30, y=Y + 5, state=0x100)
        m = g._zoom
        if not m or not (m[0] < z[0] or z[0] <= g.extent()[0][0] + 1e-12) or abs((m[1] - m[0]) - (z[1] - z[0])) > 1e-9 * (z[1] - z[0]) + 1e-15 * abs(z[1]):
            bad.append(f"{s['title']}: a drag to the right shows {m} after {z}")
        g.event_generate("<ButtonPress-1>", x=X, y=Y, time=1000)
        g.event_generate("<ButtonRelease-1>", x=X, y=Y, state=0x100, time=1010)
        g.event_generate("<ButtonPress-1>", x=X, y=Y, time=1080)
        g.event_generate("<ButtonRelease-1>", x=X, y=Y, state=0x100, time=1090)
        g._on_leave()
        if g._zoom is not None or g.pinned is not None or abs(len(g.find_all()) - before) > 0:
            bad.append(f"{s['title']}: a double click leaves {g._zoom}, {len(g.find_all())} items instead of {before}")
    # the other scale of each axis
    for ax in "xy":
        was = g.is_log(ax)
        if not g.log_possible(ax):
            if g.set_log(ax, True) != was:
                bad.append(f"{s['title']}: a logarithmic {ax} axis that makes no sense was drawn")
            g.set_log(ax, was)
            continue
        now = g.set_log(ax, not was)
        if now == was or g._tf is None:
            bad.append(f"{s['title']}: the {ax} axis stayed {'logarithmic' if was else 'linear'}")
        ok, info = coords_ok(g)
        if not ok:
            bad.append(f"{s['title']} {ax} switched: {info}")
        e = g.effective()
        want = PV.not_drawable(s["series"], e["logx"], e["logy"], e["xlim"] if not e["logx"] or g._over["x"] is None else None)
        text = " ".join(g.itemcget(it, "text") for it in g.find_all() if g.type(it) == "text")
        if any(want) != ("log " in text and "≤ 0" in text) or any(v and str(v) not in text for v in want):
            bad.append(f"{s['title']} {ax}: {want} points cannot be shown, the graph says: {e['note2']!r}")
        g.set_log(ax, was)
        g._on_leave()
    if abs(len(g.find_all()) - before) > 0 or g._over != {"x": None, "y": None}:
        bad.append(f"{s['title']}: not as before after switching the axes")
    # a point to the measurement table
    if aimed:
        rows = len(app.table_for(app.page.key).rows)
        g.event_generate("<ButtonPress-1>", x=1, y=40)
        h = None
        for q in s["series"]:
            x, y = PV.centres(q), np.asarray(q[2], float).ravel()
            n = min(len(x), len(y))
            qx, qy = g.pixels(x[:n], y[:n])
            seen = np.isfinite(qx) & np.isfinite(qy) & (qx > t["x0"] + 1) & (qx < t["x1"] - 1) & (qy > t["y0"] + 1) & (qy < t["y1"] - 1)
            if seen.any():
                k = int(np.nonzero(seen)[0][0])
                h = g.nearest(float(qx[k]), float(qy[k]))
                break
        item = g.menu_items(h)[0]
        if h is None or not item[2] or shown(PV.value_text(h.y), g.lang) not in item[1]:
            bad.append(f"{s['title']}: the menu does not offer the point {h}")
        else:
            item[3]()
            table = app.table_for(app.page.key)
            if len(table.rows) != rows + 1 or table.rows[-1] != (h.x, h.y, h.err):
                bad.append(f"{s['title']}: sent {h}, the table has {table.rows[-1:]}")
    root.update()
    if errors or app.failed:
        bad.append(f"{s['title']}: {errors} {app.failed}")
        errors.clear()
    return bad


def own_spectrum(field):
    """A small file as a counter writes it: energies and counts (a beta spectrum's shape, or two lines on a slope)."""
    f = Path(os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"]) / f"{field}.csv"
    if field == "file":
        e = np.arange(10.0, 1500.0, 20.0)
        n = 400 * np.sqrt(e / 500) * np.clip(1 - e / 1450, 0, None) ** 2 * (1 + e / 511)
    else:
        e = np.arange(1.5, 1500.0, 3.0)
        n = 300 * np.exp(-e / 700) + sum(a * np.exp(-0.5 * ((e - c) / 20) ** 2) for a, c in ((900, 661.7), (500, 1173.2)))
    n = np.random.default_rng(3).poisson(n)
    f.write_text("energy_keV,counts\n" + "\n".join(f"{a:g},{b}" for a, b in zip(e, n)) + "\n", encoding="utf-8")
    return f


if window:
    from campus.labs import LABS
    only = sys.argv[1:] or ["stat", "quantum", "solid", "plasma"]       # the other two: test_plotview_2.py
    for lab in LABS:
        if lab.key not in only:
            continue
        App = __import__(f"{lab.package}.gui", fromlist=["App"]).App
        for lang, theme in (("tr", "light"), ("en", "dark")):
            with open(os.path.join(os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"], "settings.json"), "w", encoding="utf-8") as fh:
                json.dump({"theme": theme, "language": lang}, fh)
            os.environ["PHYSICS_CAMPUS_LANG"] = lang
            root = tk.Tk()
            root.tk.call("tk", "scaling", 1.6667)
            errors = []
            root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
            app = App(root, None)
            app.set_language(lang)
            top = tk.Toplevel(root)
            top.geometry("150x200+0+0")
            top.overrideredirect(True)                      # Windows gives a window with a frame a least width
            from lab_common.view3d import Plot
            small = Plot(top, app.pal)
            small.lang = lang
            small.pack(fill="both", expand=True)
            root.geometry("1320x774+0+0" if lang == "tr" else "984x678+0+0")       # 1536 x 864 and 1024 x 768 at 125 %
            pump(root, 0.3)
            for key in App.PAGES:
                app.show_page(key)
                pump(root, 0.05)
                form = app.page.form_choice()
                kinds = list(app.page.maps[form[0]]) if form is not None else [None]
                for kind in kinds:
                    if kind is not None and app.page.form_choice()[1] != kind:
                        (app.page.set_kind if hasattr(app.page, "set_kind") else app.page.set_topic)(kind)
                    for field in ("file", "gfile"):         # the two experiments of the Decays tab that need the user's own spectrum
                        if key == "decay" and field in app.page.vars:
                            app.page.put(field, str(own_spectrum(field)))
                            app.start()
                    pump(root, 0.05)
                    t0, started = time.time(), False
                    drawn = lambda: [g for g in app.plots if g.spec and any(len(np.ravel(q[2])) for q in g.spec["series"])]  # noqa: E731
                    while not drawn() and time.time() - t0 < 240:
                        if not started and time.time() - t0 > 0.4 and app.worker is None:
                            app.start()
                            started = True
                        pump(root, 0.05)
                    pump(root, 0.05)
                    app.stop()
                    pump(root, 0.02)
                    graphs = drawn()
                    bad = [] if graphs else ["no graph"]
                    for g in graphs:
                        bad += try_graph(app, g, errors) + try_narrow(small, g.spec)
                    check(f"{lab.key} {lang} {key}/{kind or '-'}: read, zoom, move, whole graph, axes and table in {len(graphs)} graph(s)", not bad, bad)
                    app.tables.clear()
            if lang == "tr":                                # the rest once per laboratory
                g = next(g for g in app.plots if g.spec and g.spec["series"])
                wheel(g, *(int(0.5 * (g._tf[a] + g._tf[b])) for a, b in (("x0", "x1"), ("y0", "y1"))))
                check(f"{lab.key}: a zoomed graph has a coloured frame", g.is_zoomed() and str(g.cget("highlightbackground")).lower() == app.pal["accent"].lower())
                app.start()
                check(f"{lab.key}: a new run shows the whole graph again", not any(q.is_zoomed() for q in app.plots))
                app.stop()
            app.close()

    # one graph with zeros, by hand: what is drawn and what is said
    from lab_common import theme as TH
    from lab_common.view3d import Plot
    root = tk.Tk()
    root.geometry("420x260")
    TH.apply_ttk(root, TH.palette())
    g = Plot(root, TH.palette())
    g.lang = "en"
    g.pack(fill="both", expand=True)
    pump(root, 0.2)
    x = np.arange(1.0, 9.0)
    y = np.array([100.0, 0.0, 10.0, -3.0, 1.0, 5.0, 0.0, 20.0])
    g.show("counts", [("line", x, y, "#2563eb", ""), ("points", x, y, "#d97706", "p", np.full(8, 2.0))], "E (keV)", "N", logy=True)
    root.update()
    e = g.effective()
    check("a page's own logarithmic axis: three values of each series cannot be shown and the graph says so", "6 points ≤ 0" in e["note2"], e["note2"])
    tri = [it for it in g.find_all() if g.type(it) == "polygon"]
    check("markers of zero and negative values are triangles at the lower edge", len(tri) == 3 and all(abs(max(g.coords(it)[1::2]) - g._tf["y1"]) < 1e-6 for it in tri), len(tri))
    lines = [g.coords(it) for it in g.find_all() if g.type(it) == "line" and g.itemcget(it, "fill") == g.seen("#2563eb")]
    low = g._tf["y1"] + 0.02 * (g._tf["y1"] - g._tf["y0"])
    check("the curve leaves the picture where the value is zero and is not joined over it", len(lines) == 4 and all(max(c[1::2]) >= low - 0.5 for c in lines), [len(c) // 2 for c in lines])
    px, py = g.pixels(x[1], y[1])
    h = g.nearest(float(px), g._tf["y1"] - 2)
    check("the pointer reads the zero itself", h is not None and h.y == 0.0 and h.x == 2.0, h)
    h = g.nearest(*(float(v) for v in g.pixels(x[0], y[0])))
    check("the uncertainty is read with a point that has one", h.y == 100.0 and (h.kind != "points" or h.err == 2.0), h)
    check("switched to linear: nothing is left out", g.set_log("y", False) is False and g.effective()["note2"] == "" and not [it for it in g.find_all() if g.type(it) == "polygon"])
    g.show("bars", [("bars", np.array([0.0, 1.0, 2.0, 3.0]), np.array([5.0, 0.0, 7.0]), "#2563eb", "")], "t (s)", "n")
    root.update()
    ex = [float(g.pixels(v, 1.0)[0]) for v in (0.5, 1.5, 2.5)]
    hs = [g.nearest(v, g._tf["y1"] - 20) for v in ex]
    check("every bar is read, the empty one as 0, with its edges", [q.y for q in hs] == [5.0, 0.0, 7.0] and [(q.lo, q.hi) for q in hs] == [(0, 1), (1, 2), (2, 3)], hs)
    g.set_log("x", True)
    check("a first bar edge at 0 on a logarithmic axis: the bar starts at the edge of the picture", coords_ok(g)[0] and g.is_log("x"), coords_ok(g))
    g.show("other", [("line", x, y, "#2563eb", "")], "λ (nm)", "T")
    check("another graph starts as the page draws it", not g.is_log("x") and not g.is_zoomed())
    real = tk.Menu.tk_popup                                 # on Windows it waits until the menu is closed
    shown = []
    tk.Menu.tk_popup = lambda self, *a, **k: shown.append(self)
    g.event_generate("<Button-3>", x=60, y=60)
    g.event_generate("<ButtonPress-1>", x=g.winfo_width() - 6, y=10)
    tk.Menu.tk_popup = real
    m = shown[-1] if shown else None
    labels = [m.entrycget(i, "label") for i in range(m.index("end") + 1) if m.type(i) != "separator"] if m else []
    check("the right button and the three dots open the menu", len(shown) == 2 and "Logarithmic y axis" in labels and "Whole graph (double click)" in labels, labels)
    g.show("empty", [], "", "")
    root.update()
    g.event_generate("<Motion>", x=100, y=80)
    wheel(g, 100, 80)
    check("an empty graph takes the mouse without an error", g.hit is None and not g.is_zoomed())
    root.destroy()

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
