"""File menu of the laboratory windows (pls-5): New, Open, Recent files, Save, Save as, Export (report, picture,
animation, data), Close; the experiment report; the Experiment menu keeps the guided experiments and the worksheets;
the command bar fits at 1536x864 with 125 % scaling in both languages and in the dark theme."""
import json
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

import tkinter as tk  # noqa: E402
import tkinter.font as tkfont  # noqa: E402
from tkinter import filedialog, ttk  # noqa: E402

from lab_common import experiment as EX  # noqa: E402
from lab_common import report as RP  # noqa: E402
from lab_common import shell  # noqa: E402
from lab_common import theme  # noqa: E402
from lab_common.texts import COMMON  # noqa: E402
from lab_common.version import __version__  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


def no_dialog(*a, **k):                           # a test must never wait for a file dialog
    raise AssertionError("a file dialog was opened")


filedialog.asksaveasfilename = filedialog.askopenfilename = no_dialog
opened = []
shell._open_file = lambda p: opened.append(Path(p))
tmp = Path(tempfile.mkdtemp())


def labels(menu):
    end = menu.index("end")
    return [] if end is None else [menu.entrycget(i, "label") for i in range(end + 1) if menu.type(i) in ("command", "cascade")]


def same(root, a, b):
    return root.winfo_rgb(a) == root.winfo_rgb(b)


def _number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False


def all_widgets(w):
    out = []
    for c in w.winfo_children():
        out += [c] + all_widgets(c)
    return out


def wait(app, root, seconds=60):
    import time
    t0 = time.time()
    while time.time() - t0 < seconds:
        root.update()
        if app.worker is None or not app.worker.is_alive():
            root.update()
            if app.has_result():
                return True
        time.sleep(0.02)
    return app.has_result()


cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
meta = RP.citation_meta()
check("report: the citation names the authors of CITATION.cff", [f for f, _ in meta["authors"]] == ["Onen", "Genc"] and all(f'"{f}"' in cff for f, _ in meta["authors"]))
cite = RP.citation(__version__)
check("report: the citation line has the version and the repository or, once there is one, the DOI", f"(version {__version__})" in cite and "Onen, S. & Genc, E." in cite
      and ("github.com/atis1672/physics-campus" in cite or "https://doi.org/10.5281/zenodo." in cite), cite)
check("report: the DOI of all versions is in CITATION.cff and README (Zenodo, v1.0.0 released)", 'doi: "10.5281/zenodo.25613115"' in cff
      and "https://doi.org/10.5281/zenodo.25613115" in cite
      and "zenodo.org/badge/github/1509467294.svg" in (ROOT / "README.md").read_text(encoding="utf-8"), cite)
unreleased = "\n".join(ln for ln in cff.splitlines() if not ln.startswith(("version:", "date-released:", "doi:")))      # also after the release
released = unreleased + '\nversion: "1.0.0"\ndate-released: "2027-01-05"\ndoi: "10.5281/zenodo.1"\n'
(tmp / "cff").mkdir()
(tmp / "cff" / "CITATION.cff").write_text(released, encoding="utf-8")
c2 = RP.citation("1.0.0", tmp / "cff")
check("report: after the release the citation carries the year and the DOI", "(2027)" in c2 and "https://doi.org/10.5281/zenodo.1" in c2, c2)
check("report: every text in Turkish and English", all(isinstance(v, tuple) and len(v) == 2 and all(v) for v in RP.TEXTS.values()))

for lab, mod in (("particle", "particle_lab.gui"), ("optics", "optics_lab.gui"), ("stat", "stat_lab.gui"), ("quantum", "quantum_lab.gui"), ("solid", "solid_lab.gui"), ("plasma", "plasma_lab.gui")):
    App = __import__(mod, fromlist=["App"]).App
    check(f"{lab}: every tab lists its sources (empty only for tabs of closed formulas)", set(App.SOURCES) == set(App.PAGES)
          and all(isinstance(v, tuple) for v in App.SOURCES.values()), sorted(App.SOURCES))
    root = tk.Tk()
    errors = []
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
    app = App(root)
    root.update()
    i = 0 if app.lang == "tr" else 1
    fm = app.file_menu
    want = [COMMON[k][i] for k in ("f_new", "f_open", "f_recent", "f_save", "f_save_as", "f_export", "f_close")]
    if App.FLUKA:                                  # the optional FLUKA bridge sits after Export (lab_common.fluka_window)
        from lab_common.fluka_window import TEXTS as FK
        want.insert(6, FK["fk_menu"][i])
    check(f"{lab}: the FLUKA bridge only in the Nuclear and Particle Physics lab", App.FLUKA == (lab == "particle"))
    row = app.menu_bar
    check(f"{lab}: File, Experiment and Help in the menu row at the top left, above the tabs",
          [w.cget("text") for w in row.pack_slaves()] == [COMMON[k][i] for k in ("file", "exp", "catalog", "help")] and all(w.winfo_ismapped() for w in row.pack_slaves())
          and row.winfo_y() < app.tab_bar.winfo_y() and app.file_button.winfo_x() < app.exp_button.winfo_x() < app.help_button.winfo_x())
    check(f"{lab}: the menu buttons are flat, without an arrow, in the colours of the theme", all(
        (w.winfo_class() == "Button" or w.cget("indicatoron") in (0, "0", False)) and w.cget("relief") == "flat" and same(root, w.cget("bg"), app.pal["bg"]) and same(root, w.cget("fg"), app.pal["ink"])
        for w in row.pack_slaves()))
    check(f"{lab}: Help menu: physics and mathematics (F1), commands, worksheets, citation", labels(app.help_menu) == [COMMON[k][i] for k in ("h_theory", "h_commands", "f_worksheet", "h_cite")]
          and bool(root.bind("<F1>")))
    cited = app.copy_citation()
    check(f"{lab}: Help → Copy the citation puts the citation on the clipboard", root.clipboard_get() == cited == RP.citation(__version__))
    check(f"{lab}: File menu entries in order", labels(fm) == want, labels(fm))
    check(f"{lab}: shortcuts shown in the menu", [fm.entrycget(k, "accelerator") for k in (0, 1, 4, 5)] == ["Ctrl+N", "Ctrl+O", "Ctrl+S", "Ctrl+Shift+S"])
    check(f"{lab}: Export offers report, picture, animation and data", labels(app.export_menu) == [COMMON[k][i] for k in ("f_report", "f_picture", "f_animation", "f_data")])
    for seq in ("<Control-n>", "<Control-o>", "<Control-s>", "<Control-Shift-S>", "<Control-S>", "<Control-N>", "<Control-O>"):
        check(f"{lab}: shortcut {seq}", bool(root.bind(seq)))
    check(f"{lab}: shortcut <Control-g> opens the run history", bool(root.bind("<Control-g>")))
    exp = app.exp_button.nametowidget(app.exp_button.cget("menu"))
    check(f"{lab}: the Experiment menu keeps the guided experiment and the worksheets, then the measurement table, the run history, student data and the answer key",
          labels(exp) == [COMMON[k][i] for k in ("guided", "f_worksheet", "m_menu", "hs_menu") + (("rs_menu",) if App.STUDIES else ()) + ("st_menu", "key_menu")], labels(exp))
    check(f"{lab}: no save buttons left under the picture (they are in File → Export)", not any(
        w.winfo_class() == "TButton" and w.cget("text") in (COMMON["save_picture"][i], COMMON["save_data"][i]) for w in all_widgets(root)))
    p = app.pal
    check(f"{lab}: the menus take the colours of the theme", all(same(root, m.cget("bg"), p["surface"]) and same(root, m.cget("fg"), p["ink"]) for m in (fm, app.export_menu, app.recent_menu, exp)),
          [(m.cget("bg"), m.cget("fg")) for m in (fm, exp)] + [p["surface"], p["ink"]])
    check(f"{lab}: Recent files is empty at first", labels(app.recent_menu) == [COMMON["f_recent_none"][i]] and app.recent_menu.entrycget(0, "state") == "disabled")

    # ---------------------------------------------------------------- Save as, Save, title, recent
    for first in App.PAGES:                      # the first tab with a number field
        app.show_page(first)
        pg = app.page
        name = next((k for k in pg.vars if k not in pg.maps and _number(pg.vars[k].get())), None)
        if name:
            break
    old = pg.vars[name].get()
    f1 = tmp / f"{lab}_1{EX.EXT}"
    check(f"{lab}: Save as writes the file", app.save_experiment(str(f1)) == str(f1) and f1.is_file())
    check(f"{lab}: the title shows the file", f1.name in root.title(), root.title())
    pg.vars[name].set("7")
    check(f"{lab}: Save writes the same file again without a dialog", app.save() == str(f1) and json.loads(f1.read_text(encoding="utf-8"))["fields"][name] == "7")
    other = next((k for k in App.PAGES if k != first), None)
    if other is not None:                        # a laboratory with one tab has no other tab to save from
        app.show_page(other)
        try:
            app.save()
            asked = False
        except AssertionError:
            asked = True
        check(f"{lab}: on another tab Save asks for a new file and does not write over the first", asked and json.loads(f1.read_text(encoding="utf-8"))["page"] == first)
        app.show_page(first)
    f2 = tmp / f"{lab}_2{EX.EXT}"
    app.save_experiment(str(f2))
    rec = app.recent()
    check(f"{lab}: Recent files, newest first, no repeats", rec[:2] == [str(f2.resolve()), str(f1.resolve())] and len(rec) == len(set(rec)), rec)
    check(f"{lab}: Recent files menu shows them", labels(app.recent_menu)[:2] == [f"1  {f2.name}", f"2  {f1.name}"], labels(app.recent_menu))
    for k in range(10):
        app.remember(tmp / f"{lab}_many_{k}{EX.EXT}")
    check(f"{lab}: Recent files keeps {app.RECENT}", len(app.recent()) == app.RECENT and len(labels(app.recent_menu)) == app.RECENT)
    app.remember(f1)
    pg.vars[name].set("3")
    app.recent_menu.invoke(0)
    root.update()
    check(f"{lab}: a recent file opens from the menu", pg.vars[name].get() == "7" and app.current_file == str(f1.resolve()), (pg.vars[name].get(), app.current_file, str(f1.resolve())))
    gone = app.recent()[1]
    msg = app.open_recent(gone)
    check(f"{lab}: a recent file that is gone is said and taken off the list", gone not in app.recent() and Path(gone).name in (msg or ""), msg)
    app.set_language("en" if app.lang == "tr" else "tr")
    root.update()
    check(f"{lab}: Recent files and the file stay after a change of language", labels(app.recent_menu)[0] == f"1  {f1.name}" and f1.name in root.title(), (labels(app.recent_menu), root.title()))
    app.set_language("tr")
    root.update()
    pg = app.page
    i = 0

    # ---------------------------------------------------------------- New
    msg = app.new_experiment()
    check(f"{lab}: New puts the tab back to its default and forgets the file", pg.vars[name].get() == old and app.current_file is None and f1.name not in root.title()
          and msg == COMMON["f_new_done"][0].format(p=app.t(first)), (pg.vars[name].get(), old, msg))
    if pg.form_choice() is not None:
        kinds = list(pg.maps[pg.form_choice()[0]])
        pg.choose(kinds[-1])
        app.new_experiment()
        check(f"{lab}: New goes back to the first experiment of the list", pg.form_choice()[1] == kinds[0])

    # ---------------------------------------------------------------- old files and guided experiments
    old_file = tmp / f"{lab}_old{EX.EXT}"
    EX.write(EX.make(lab, first, {name: "5"}, form=pg.form_choice(), version="1.0.0"), old_file)
    app.open_experiment(str(old_file))
    check(f"{lab}: an experiment file of pls-2 still opens", pg.vars[name].get() == "5")
    app.apply_guided(app.GUIDED[0])
    check(f"{lab}: a guided set-up is not saved over the file opened before", app.current_file is None)
    app.open_worksheet()
    check(f"{lab}: the worksheet in the language of the window opens", opened and opened[-1].name == "GUIDED_EXPERIMENTS_TR.md" and opened[-1].is_file(), opened[-1:])

    # ---------------------------------------------------------------- report on every tab
    for key in App.PAGES:
        app.show_page(key)
        root.update()
        out = tmp / f"{lab}_{key}.md"
        app.save_report(str(out))
        text = out.read_text(encoding="utf-8") if out.is_file() else ""
        pg = app.page
        parts = {"head": text.startswith(f"# {app.NAME} · {app.t(key)}"), "version": f"Physics Campus {__version__}" in text,
                 "results": (RP.tr("r_no_results", "tr") in text) != (app.has_result() and "```text" in text),
                 "fields": all(f"| {pg.label_of(k)} |" in text for k in pg.vars), "cite": cite in text}
        src = App.SOURCES[key]
        parts["sources"] = all(s in text for s in src) if src else RP.tr("r_no_sources", "tr") in text
        parts["seed"] = (RP.tr("r_seed_none", "tr") in text) != (app.USES_SEED and pg.uses_seed())
        parts["limit"] = pg.safety_text() in text
        check(f"{lab}: report of {key}", all(parts.values()), [k for k, v in parts.items() if not v])

    run_key = app.GUIDED[0].page
    app.show_page(run_key)
    app.new_experiment()
    app.start()
    got = wait(app, root)
    out = tmp / f"{lab}_run.md"
    app.save_report(str(out))
    text = out.read_text(encoding="utf-8")
    shown = app.info_text().strip().splitlines()
    check(f"{lab}: after a run the report holds the results of the window", got and "```text" in text and shown and shown[0] in text, text[:800])
    if app.USES_SEED and app.page.uses_seed():
        check(f"{lab}: after a run the report holds the seed of that run", RP.tr("r_seed_last", "tr", s=app.last_seed) in text)
    app._ask = lambda ext, n: str(tmp / f"{lab}_cmd{ext}")
    app.command("rapor kaydet")
    check(f"{lab}: typed command 'rapor kaydet' saves the report", (tmp / f"{lab}_cmd.md").is_file())
    del app._ask
    app.command("yeni deney")
    check(f"{lab}: typed command 'yeni deney'", app.current_file is None and app.status.cget("text").startswith(COMMON["f_new_done"][0].split("{")[0]))
    check(f"{lab}: no error in the window", not errors, errors)
    app.close()

# ---------------------------------------------------------------- a calculation still running when the window closes or the program ends
import subprocess  # noqa: E402
import threading  # noqa: E402
import time  # noqa: E402
script = r"""
import os, sys, tempfile, threading
sys.path.insert(0, sys.argv[1])
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
import numpy as np, tkinter as tk
from lab_common import shell
from particle_lab.gui import App
root = tk.Tk(); app = App(root); root.update()
started = threading.Event()
def fn(put, stopped):
    a = np.random.default_rng(1).random((1200, 1200)) + 1200 * np.eye(1200)   # big enough to keep the OpenBLAS threads busy
    started.set()
    while not stopped():
        np.linalg.inv(a)
app.work(app.page, fn)
started.wait(10)
print("exiting", len(shell._RUNNING), flush=True)
sys.exit(0)
"""
times = []
for _ in range(4):
    t0 = time.time()
    try:
        r = subprocess.run([sys.executable, "-c", script, str(ROOT)], capture_output=True, text=True, timeout=90)
        times.append((r.returncode, round(time.time() - t0, 1), r.stdout.strip()))
    except subprocess.TimeoutExpired:
        times.append(("hung", 90, ""))
check("a calculation still running at the end is stopped, and the program exits (no hang in the numerical library)",
      all(rc == 0 and out == "exiting 1" and dt < 60 for rc, dt, out in times), times)

from particle_lab.gui import App as _Particle  # noqa: E402
for slow, wait in ((1.5, 10.0), (30.0, 1.0)):            # stops after 1.5 s; does not look at its stop flag for 30 s
    root = tk.Tk()
    app = _Particle(root)
    root.update()
    app.CLOSE_WAIT = wait
    go, release = threading.Event(), threading.Event()

    def fn(put, stopped, slow=slow):
        go.set()
        t0 = time.time()
        while time.time() - t0 < slow and not release.is_set():
            time.sleep(0.01)
        while not stopped():
            time.sleep(0.01)
    app.work(app.page, fn)
    go.wait(5)
    seen = []
    root.after(200, lambda: seen.append(app.status.cget("text")))
    t0 = time.time()
    app.close()
    took = time.time() - t0
    release.set()
    gone = True
    try:
        root.winfo_exists()
        gone = False
    except tk.TclError:
        pass
    if slow < wait:
        check("closing during a calculation: the window says that it is stopping it, waits for it, then closes",
              seen == [COMMON["closing_wait"][0]] and 1.0 < took < 5.0 and gone, (seen, round(took, 1), gone))
    else:
        check("closing during a calculation that does not stop: the window waits CLOSE_WAIT at most, saying so, then closes",
              seen == [COMMON["closing_wait"][0]] and wait - 0.2 < took < wait + 2 and gone, (seen, round(took, 1), gone))
shell._finish_workers(0.1)

# ---------------------------------------------------------------- clipping at 125 % (1536 x 864), both languages, dark theme
from lab_common.settings import write_settings  # noqa: E402
write_settings(theme="dark")
for lab, mod in (("particle", "particle_lab.gui"), ("optics", "optics_lab.gui"), ("stat", "stat_lab.gui"), ("quantum", "quantum_lab.gui"), ("solid", "solid_lab.gui"), ("plasma", "plasma_lab.gui")):
    App = __import__(mod, fromlist=["App"]).App
    for lang in ("tr", "en"):
        root = tk.Tk()
        root.tk.call("tk", "scaling", 1.6667)
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        app = App(root)
        app.set_language(lang)
        root.update()
        tabs = app.tab_bar
        for _g, keys in (App.GROUPS or ((None, tuple(App.PAGES)),)):           # with groups: the row of groups and the tabs of each group
            app.show_page(keys[0])
            root.update()
            tkids = [w for w in tabs.winfo_children() if w.winfo_ismapped()]
            tneed = sum(w.winfo_reqwidth() + 8 for w in tkids) + 20
            check(f"{lab} {lang} 125 %: every tab{' of ' + _g if _g else ''} and the language list fit on 1536 x 864", tneed <= 1320 - 2 * (8 + 10 + 1),
                  (tneed, [(w.cget("text") if w.winfo_class() == "Button" else "", w.winfo_reqwidth()) for w in tkids]))
        if App.GROUPS:
            check(f"{lab} {lang}: every tab is in exactly one group", sorted(k for _g, ks in App.GROUPS for k in ks) == sorted(App.PAGES))
        mneed = sum(w.winfo_reqwidth() for w in app.menu_bar.winfo_children())
        check(f"{lab} {lang} 125 %: the menu row fits", mneed < 600 and all(w.winfo_height() >= w.winfo_reqheight() for w in app.menu_bar.winfo_children()))
        cut = []
        box_font = tkfont.Font(root=root, font=ttk.Style(root).lookup("TCombobox", "font") or "TkDefaultFont")
        for key in App.PAGES:
            app.show_page(key)
            root.update()
            pg = app.page
            fc = pg.form_choice()
            for k in (list(pg.maps[fc[0]]) if fc else [None]):
                if k is not None:
                    pg.choose(k)
                root.update()
                for w in pg.frame.winfo_children():
                    if w.winfo_class() == "TCombobox":
                        vals = root.tk.splitlist(w.cget("values"))
                        if max(box_font.measure(v) for v in vals) + 24 > w.winfo_width():
                            cut.append((key, k, max(vals, key=box_font.measure), w.winfo_width()))
        check(f"{lab} {lang} 125 %: every list on every tab shows its longest entry whole", not cut, cut)
        bar = app.cmd_bar
        kids = [w for w in bar.winfo_children() if w.winfo_ismapped() and w is not app.status]

        def pad(w):
            px = w.pack_info().get("padx", 0)
            px = [int(v) for v in (px if isinstance(px, (tuple, list)) else str(px).split())]
            return sum(px) if len(px) == 2 else 2 * px[0]
        need = sum(w.winfo_reqwidth() + pad(w) for w in kids) + 100            # and 100 px of status line
        # the window on a 1536 x 864 screen at 125 %: 1320 wide (LabApp), less the margins of the bar (8 + 10 on each side, 1 px border)
        avail = 1320 - 2 * (8 + 10 + 1)
        check(f"{lab} {lang} 125 %: the command bar fits on 1536 x 864, with room for the status line", need <= avail,
              (need, avail, [(w.winfo_class(), w.winfo_reqwidth()) for w in kids]))
        if root.winfo_screenwidth() >= 1536:
            right = max(w.winfo_x() + w.winfo_width() for w in kids)
            check(f"{lab} {lang} 125 %: nothing in the command bar is cut", all(w.winfo_width() >= w.winfo_reqwidth() for w in kids) and right <= bar.winfo_width())
            hint = COMMON["gd_hint"][0 if lang == "tr" else 1]
            room = app.status.winfo_width()
            check(f"{lab} {lang} 125 %: the hint about the guided experiment fits in the status line",
                  tkfont.Font(root=root, font=app.status.cget("font")).measure(hint) <= room, (room, hint))
        check(f"{lab} {lang}: dark theme on the File menu", same(root, app.file_menu.cget("bg"), app.pal["surface"]) and app.pal["surface"] == theme.palette()["surface"])
        app.close()

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
