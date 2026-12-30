"""The ⤢ button of the graphs (pls-39), in every tab of the six laboratories: a graph takes the place of the 3D view and of the
other two and comes back to where it was; and the isobar graph of the nuclei tab shows the whole liquid-drop curve."""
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

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


def pump(root, seconds):
    end = time.time() + seconds
    while time.time() < end:
        root.update()
        time.sleep(0.005)


def place(q):
    return q.winfo_rootx(), q.winfo_rooty(), q.winfo_width(), q.winfo_height()


def press(g):
    """The button as the user presses it."""
    x = g.winfo_width() - 22
    g.event_generate("<ButtonPress-1>", x=x, y=10)
    g.event_generate("<ButtonRelease-1>", x=x, y=10)
    g.update()


try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP window ({exc})")

if window:
    from campus.labs import LABS
    for lab in (x for x in LABS if not sys.argv[1:] or x.key in sys.argv[1:]):       # names on the command line choose laboratories
        App = __import__(f"{lab.package}.gui", fromlist=["App"]).App
        lang = "en" if lab.key == LABS[-1].key else "tr"
        with open(os.path.join(os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"], "settings.json"), "w", encoding="utf-8") as fh:
            json.dump({"theme": "dark", "language": lang}, fh)
        root, errors = tk.Tk(), []
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        app = App(root, None)
        root.geometry("984x678+0+0")                       # 1024 x 768
        pump(root, 0.3)
        bad, count = [], 0
        for key in App.PAGES:
            app.show_page(key)
            pump(root, 0.05)
            app.start()
            t0 = time.time()
            while time.time() - t0 < 60 and not any(g.has_data() for g in app.plots):
                pump(root, 0.05)
            before = [place(g) for g in app.plots] + [place(app.view)]
            for g in app.plots:
                if not g.has_data():
                    continue
                count += 1
                if g.title_box[2] > g.winfo_width() - 30:
                    bad.append((key, "the title runs under the button", g.title_box, g.winfo_width()))
                press(g)
                pump(root, 0.03)
                others = [q for q in app.plots if q is not g]
                if not g.big or app.view.winfo_ismapped() or any(q.winfo_ismapped() for q in others):
                    bad.append((key, "not alone", g.big))
                if g.winfo_width() < 0.97 * app.graphs.winfo_width() or g.winfo_height() < before[-1][3] or g._tf is None:
                    bad.append((key, "does not fill the place", place(g), before))
                press(g)
                pump(root, 0.03)
                after = [place(q) for q in app.plots] + [place(app.view)]
                if g.big or after != before:
                    bad.append((key, "not back", before, after))
        check(f"{lab.key}: every graph ({count}) fills the place of the 3D view and comes back", count >= 3 and not bad, bad[:3])

        g = next(q for q in app.plots if q.has_data())
        pump(root, 0.3)
        press(g)
        g.zoom_at(g.winfo_width() / 2, g.winfo_height() / 2, 1.6)
        w = g._zoom
        app.enlarge_graph(None)
        check(f"{lab.key}: Esc is bound; the zoom stays", bool(root.bind("<Escape>")) and not g.big and w is not None and g._zoom == w, (w, g._zoom))
        press(g)
        app.show_page(next(iter(App.PAGES)))
        pump(root, 0.1)
        check(f"{lab.key}: another tab opens with the 3D view and three graphs", app.view.winfo_ismapped() and all(q.winfo_ismapped() for q in app.plots))
        g = next(q for q in app.plots if q.has_data()) if any(q.has_data() for q in app.plots) else None
        if g is not None:
            press(g)
        app.set_language("en" if lang == "tr" else "tr")
        pump(root, 0.2)
        check(f"{lab.key}: the other language opens with the whole window", app.big_graph is None and app.view.winfo_ismapped() and all(q.winfo_ismapped() for q in app.plots))
        if lab.key == "particle":
            from particle_lab import nuclear as N
            app.show_page("nuclear")
            pg, cut = app.page, []
            isobars = {}
            for (a, z, i), q in N.table().items():
                if not i and q.excess is not None and a > 20:
                    isobars.setdefault(a, q)
            for a in sorted(isobars)[::12] + [238]:
                q = N.find("U-238") if a == 238 else isobars[a]
                pg.nuclide = lambda q=q: q
                pg.start_chart()
                s = app.plots[2].spec
                y = np.concatenate([np.asarray(q[2], float) for q in s["series"]])
                if y.min() < s["ylim"][0] or y.max() > s["ylim"][1]:
                    cut.append((a, float(y.min()), float(y.max()), s["ylim"]))
            check("nuclei: the isobar graph shows the points and the whole curve", not cut, cut[:3])
        check(f"{lab.key}: no error", not errors, errors[:3])
        root.destroy()

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
