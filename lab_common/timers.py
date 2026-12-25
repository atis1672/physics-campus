"""Timers (after / after_idle jobs) of windows that are closed or rebuilt.

tkinter names the Tcl command of a Python callback after the object's id and the function's name, e.g. "2312...<lambda>".
When a widget is destroyed, tkinter deletes the commands of its callbacks, but Tk keeps the timer that would call one. The
freed id can then be given to a new callback of the same name (a new lambda: every lambda is called "<lambda>"), and the old
timer calls the new function: with no arguments, or as a command it was never meant to run. A language or theme switch
rebuilds the whole window, so this happens in the program, not only in tests (GitHub's Windows run of pls-16 failed on it:
"Page.pair.<locals>.<lambda>() missing 1 required positional argument").

So every timer is cancelled the moment its widget is destroyed, before tkinter deletes the widget's commands and before a
new widget can reuse a name: one <Destroy> binding on the "all" tag (every widget carries that tag) does it for all
windows, also for timers a builder sets on a frame. sweep_timers stays as a second net for timers whose command is gone."""
from __future__ import annotations

import tkinter as tk


def _jobs(root):
    """(job id, name of the command it calls) of every pending timer."""
    out = []
    for job in root.tk.splitlist(root.tk.call("after", "info")):
        try:
            what = root.tk.splitlist(root.tk.call("after", "info", job))
        except tk.TclError:                                            # fired or cancelled meanwhile
            continue
        script = root.tk.splitlist(what[0]) if what else ()
        out.append((job, str(script[0]) if script else ""))
    return out


def cancel_timers_of(widget) -> int:
    """Cancel the pending timers that would call a callback registered by this widget (tkinter keeps their names in
    widget._tclCommands until the widget is destroyed). Returns how many were cancelled."""
    names = set(getattr(widget, "_tclCommands", None) or ())
    if not names:
        return 0
    n = 0
    try:
        for job, cmd in _jobs(widget):
            if cmd in names:
                widget.tk.call("after", "cancel", job)
                n += 1
    except tk.TclError:
        pass
    return n


def sweep_timers(root, every: bool = False) -> int:
    """Remove the timers whose Python function went away with its window. Without this Tk reports each of them on stderr as
    'invalid command name "..._poll"'. Returns how many were removed. every: all timers."""
    n = 0
    try:
        for job, cmd in _jobs(root):
            if every or cmd[:1].isdigit() and not root.tk.call("info", "commands", cmd):     # tkinter's names start with a number
                root.tk.call("after", "cancel", job)
                n += 1
    except tk.TclError:
        pass
    return n


def install_timer_sweep(root) -> None:
    """Once per Tk interpreter (from lab_common.theme): timers die with their widget, and a closed window leaves none."""
    def destroyed(e):
        w = e.widget
        if isinstance(w, str):                                         # a widget tkinter does not know by its Python object
            try:
                w = root.nametowidget(w)
            except (KeyError, tk.TclError):
                return
        cancel_timers_of(w)

    def closed(e):
        if e.widget is root:
            return
        sweep_timers(root)
        try:
            root.after(0, lambda: sweep_timers(root))                  # timers whose command went with the window
        except tk.TclError:
            pass

    def ended(e):
        if e.widget is root:                                           # the program (or this window of a test) ends: no timer may outlive it
            sweep_timers(root, every=True)
    root.bind_class("all", "<Destroy>", destroyed, add="+")
    root.bind_class("Toplevel", "<Destroy>", closed, add="+")
    root.bind_class(root.winfo_class(), "<Destroy>", ended, add="+")
