"""Timers die with their widget. tkinter names a callback's Tcl command after the object's id and the function's name, so a
timer left behind by a destroyed widget can call a NEW callback that got the freed name (GitHub's Windows run of pls-16:
after a child window closed and the language switch rebuilt the window, an old timer called an Entry's
"lambda _e: ..." with no argument). Here the name is reused on purpose, so the test fails on the old code every time; the
laboratory windows are checked with a child window open and closed, then a language switch."""
import os
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{info}]"), flush=True)


try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP window ({exc})")


def jobs(root):
    """{job id: command name} of the pending timers."""
    out = {}
    for j in root.tk.splitlist(root.tk.call("after", "info")):
        try:
            out[j] = str(root.tk.splitlist(root.tk.splitlist(root.tk.call("after", "info", j))[0])[0])
        except tk.TclError:
            pass
    return out


def pump(root, s):
    end = time.time() + s
    while time.time() < end:
        root.update()
        time.sleep(0.01)


if window:
    from tkinter import ttk

    from campus.labs import LABS
    from lab_common import theme

    root = tk.Tk()
    root.withdraw()
    theme.apply_ttk(root, theme.palette())
    errors = []
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))

    # a closed child window: its timers go at once, before anything else can run or take their names
    w = tk.Toplevel(root)
    root.update()
    a, b = w.after(150, lambda: None), w.after_idle(lambda: None)
    w.destroy()
    left = jobs(root)
    check("a closed window's timers are cancelled at once", a not in left and b not in left, left)

    # a destroyed frame inside a window that stays (what a rebuild does to the old page)
    f = tk.Frame(root)
    a, b = f.after(150, lambda: None), f.after_idle(lambda: None)
    f.destroy()
    left = jobs(root)
    check("a destroyed frame's timers are cancelled at once", a not in left and b not in left, left)

    # the failure itself: a new callback gets the freed name of an old timer's command
    called = []
    w = tk.Toplevel(root)
    root.update()
    j = w.after(100, lambda: None)
    name = jobs(root)[j]
    w.destroy()
    e = ttk.Entry(root)
    root.tk.createcommand(name, tk.CallWrapper(lambda _e: called.append(1), None, e).__call__)
    pump(root, 0.35)
    check("an old timer never calls a new callback that took its command's name", not errors and not called, (errors, called))
    root.tk.deletecommand(name)
    e.destroy()

    # timers of a window that stays open still run
    ran = []
    w = tk.Toplevel(root)
    w.after(50, lambda: ran.append("after"))
    w.after_idle(lambda: ran.append("idle"))
    pump(root, 0.3)
    check("timers of an open window still run", sorted(ran) == ["after", "idle"], ran)
    w.destroy()
    root.destroy()

    # every laboratory: open a child window, close it, switch the language; no timer of a destroyed widget is left
    for lab in LABS:
        App = __import__(f"{lab.package}.gui", fromlist=["App"]).App
        root = tk.Tk()
        errors = []
        root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
        app = App(root)
        pump(root, 0.4)
        old = {j for j, c in jobs(root).items() if c not in (root._tclCommands or ())}
        child = tk.Toplevel(root)
        root.update()
        old |= {j for j, c in jobs(root).items() if c not in (root._tclCommands or ())}
        child.destroy()
        app.set_language("en")
        left = old & set(jobs(root))
        pump(root, 0.5)
        check(f"{lab.key}: closing a window and switching the language leaves no timer of a destroyed widget",
              not left and not errors and app.failed is None, (left, errors, app.failed))
        alive = any(c in (root._tclCommands or ()) for c in jobs(root).values())
        check(f"{lab.key}: the window's own loop still runs after the rebuild", alive, jobs(root))
        app.close()
        try:
            root.destroy()
        except Exception:
            pass

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
