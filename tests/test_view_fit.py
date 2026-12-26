"""Every 3D view and every chart of every laboratory fits at first drawing (pls-16).

For each tab, each of its experiments (and each topic of the Nucleus tab), in Turkish and English, at the window size of
1536x864 at 125 % and of the test window (1320x774): the wire frames of the 3D view lie inside the view at the first
drawing and again after Fit; no label of the y axis of a chart touches the chart's title."""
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


def frames_out(v):
    """Share of the frame points outside the view, and the extent on screen."""
    w, h = v.winfo_width(), v.winfo_height()
    pts = [np.asarray(p, float).reshape(-1, 3) for p, *_r in (v.frames or [])] + [np.asarray(p, float).reshape(-1, 3) for p, *_r in (v.faces or [])]
    if not pts:
        return 0.0, None
    x, y, _d = v.project(np.concatenate(pts), w, h)
    out = float(((x < -1) | (x > w + 1) | (y < -1) | (y > h + 1)).mean())
    return out, (round(float(x.min())), round(float(x.max())), round(float(y.min())), round(float(y.max())), w, h)


def touching(a, b):
    return bool(a and b and a[0] < b[2] and a[2] > b[0] and a[1] < b[3] and a[3] > b[1])


try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP window ({exc})")

if window:
    from campus.labs import LABS
    for lab, package in ((x.key, x.package) for x in LABS):
        App = __import__(f"{package}.gui", fromlist=["App"]).App
        for lang, geometry in (("tr", "1536x824+0+0"), ("en", "1536x824+0+0"), ("tr", "1320x774+0+0")):
            with open(os.path.join(os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"], "settings.json"), "w", encoding="utf-8") as fh:
                json.dump({"theme": "light", "language": lang}, fh)
            bad_frames, bad_fit, bad_ticks = [], [], []
            for key in App.PAGES:
                root = tk.Tk()
                root.tk.call("tk", "scaling", 1.6667)

                def pump(s=0.05, limit=60.0):
                    """Until the calculation of the tab has come back and the window is idle (at least s seconds): no fixed waits."""
                    t0 = time.time()
                    while time.time() - t0 < limit:
                        root.update()
                        if time.time() - t0 >= s and getattr(app, "worker", None) is None and app.q.empty():
                            for _ in range(3):
                                root.update_idletasks()
                                root.update()
                            return
                        time.sleep(0.005)
                app = App(root, key)
                app.set_language(lang)
                root.geometry(geometry)
                pump(0.1)
                states = [(k, None) for k in (getattr(app.page, "kinds", ()) or (None,))]
                if key == "nuclear":
                    from particle_lab.gui_nuclear import TOPICS
                    states = [(None, t) for t in TOPICS]
                for kind, topic in states:
                    if kind is not None and app.page.kind != kind:
                        app.page.set_kind(kind)
                        pump()
                    if topic is not None and app.page.topic != topic:
                        app.page.set_topic(topic)
                        pump()
                    name = f"{key}/{kind or topic or '-'}"
                    out, ext = frames_out(app.view)
                    if out > 0:
                        bad_frames.append((name, f"{100 * out:.1f} %", ext))
                    app.view.fit()
                    pump(0.02)
                    out, ext = frames_out(app.view)
                    if out > 0:
                        bad_fit.append((name, f"{100 * out:.1f} %", ext))
                    for i, g in enumerate(app.plots):
                        if g.spec and any(touching(getattr(g, "title_box", None), b) for b in getattr(g, "tick_boxes", [])):
                            bad_ticks.append((name, i, g.spec["title"]))
                app.close()
                try:
                    root.destroy()
                except Exception:
                    pass
            size = geometry.split("+")[0]
            check(f"{lab} {lang} {size}: every 3D frame inside the view at first drawing", not bad_frames, bad_frames)
            check(f"{lab} {lang} {size}: and after Fit", not bad_fit, bad_fit)
            check(f"{lab} {lang} {size}: no label of a y axis touches the title of its chart", not bad_ticks, bad_ticks)

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
