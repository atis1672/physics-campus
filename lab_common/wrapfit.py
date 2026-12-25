"""Wrap labels to the width they really get, without a resize loop.

A label's wraplength decides how wide it asks to be, and that width can decide the size of its window. Setting wraplength from
the window's width inside a <Configure> handler can therefore feed back on itself: the window shrinks or grows, a new
<Configure> comes, the wrap changes again. On some systems that never settles and the window hangs.

WrapFitter breaks the loop:
- the labels are re-wrapped only from an idle callback (one waiting call at a time), never inside <Configure>;
- a label is changed only when its new wraplength differs by more than a few pixels;
- after a (re)build the window may grow for a few rounds until everything fits, then its size is fixed with wm geometry,
  so later changes of the content can no longer resize the window; a size the user gives the window is kept;
- the rounds that change something are capped (BURST): a loop cannot keep the window busy.
"""
from __future__ import annotations

import time
import tkinter as tk

STEP = 6               # px: smaller changes of a wrap length are ignored
GROW_ROUNDS = 8        # after a (re)build: rounds in which the window may still grow to fit its content
BURST = (20, 2.0)      # at most 20 rounds that change anything within 2 s; more would be a loop, so the fitter waits


class WrapFitter:
    def __init__(self, root: tk.Misc, margin=(20, 60), grow: bool = True):
        self.root = root
        self.may_grow = grow               # False: a window whose size is already set (it never grows)
        self.top = root.winfo_toplevel()
        self.margin = margin               # px kept free on the screen when the window grows
        self.items: list = []              # (widget, function: its width -> wrap length or None, label)
        self.pending = None
        self.changes: list = []            # times of the rounds that changed a wrap
        self.grow = GROW_ROUNDS if grow else 0
        self.events = 0                    # <Configure> events seen (for tests)
        self.top.bind("<Configure>", self._poke, add="+")

    def reset(self):
        """After the content was rebuilt: forget the old labels, allow the window to grow again for a few rounds."""
        self.items = []
        self.changes = []
        self.grow = GROW_ROUNDS if self.may_grow else 0
        self._poke()

    def add(self, widget: tk.Misc, wrap_of_width, label: tk.Misc | None = None):
        """Re-wrap label (or widget itself) to wrap_of_width(widget's width)."""
        self.items.append((widget, wrap_of_width, label if label is not None else widget))
        self._poke()

    def _poke(self, _e=None):
        self.events += 1
        now = time.monotonic()
        self.changes = [c for c in self.changes if now - c < BURST[1]]
        if self.pending is None and len(self.changes) < BURST[0]:
            try:
                self.pending = self.top.after_idle(self._run)
            except tk.TclError:
                self.pending = None

    def _run(self):
        self.pending = None
        try:
            changed = False
            for widget, fn, label in self.items:
                if not widget.winfo_exists() or not label.winfo_exists():
                    continue
                width = widget.winfo_width()
                if width <= 1:
                    continue
                new = fn(width)
                if new is None:
                    continue
                new = int(new)
                old = int(float(label.cget("wraplength") or 0))
                if abs(new - old) > STEP:
                    label.configure(wraplength=new)
                    changed = True
            if changed:
                self.changes.append(time.monotonic())
            if self.grow > 0:
                self.grow -= 1
                self.top.update_idletasks()
                w = max(self.top.winfo_width(), self.top.winfo_reqwidth())
                h = max(self.top.winfo_height(), self.top.winfo_reqheight())
                w = min(w, self.top.winfo_screenwidth() - self.margin[0])
                h = min(h, self.top.winfo_screenheight() - self.margin[1])
                if w > 1 and h > 1:
                    self.top.geometry(f"{w}x{h}")    # fixed from now on: the content no longer resizes the window
        except tk.TclError:
            pass
