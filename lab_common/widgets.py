"""Small shared widgets: the explanation under the mouse, buttons with a drawn icon, a bar that keeps one row (as in MLIP Workbench)."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class Tooltip:
    """Text shown under a widget while the mouse rests on it. ``text`` may be a string or a function."""

    _now: "Tooltip | None" = None      # the one waiting or shown: a box and the button in it both hear the mouse, the inner one wins

    def __init__(self, widget, text, delay: int = 450) -> None:
        self.widget, self.text, self.delay = widget, text, delay
        widget._tooltip = self
        self.tip: tk.Toplevel | None = None
        self._job = None
        widget.bind("<Enter>", self._schedule, add="+")
        widget.bind("<Leave>", self._hide, add="+")
        widget.bind("<ButtonPress>", self._hide, add="+")

    def current_text(self) -> str:
        try:
            return str(self.text() if callable(self.text) else self.text)
        except Exception:
            return ""

    def _schedule(self, _e=None) -> None:
        if Tooltip._now is not None and Tooltip._now is not self:
            Tooltip._now._hide()
        Tooltip._now = self
        self._cancel()
        self._job = self.widget.after(self.delay, self.show)

    def _cancel(self) -> None:
        if self._job is not None:
            try:
                self.widget.after_cancel(self._job)
            except Exception:
                pass
            self._job = None

    def show(self) -> None:
        text = self.current_text()
        if not text or self.tip is not None:
            return
        try:
            from lab_common import theme
            p, w = theme.palette(), self.widget                 # the theme in use now, both colours from it
            self.tip = tw = theme.keep(tk.Toplevel(w))           # keep: the recolouring of new windows leaves the pair alone
            tw.wm_overrideredirect(True)
            tw.wm_geometry("+-3000+-3000")
            tw.configure(bg=p["tip_line"])
            x0, y0 = w.winfo_vrootx(), w.winfo_vrooty()
            x1, y1 = x0 + max(w.winfo_vrootwidth(), w.winfo_screenwidth()), y0 + max(w.winfo_vrootheight(), w.winfo_screenheight())
            lab = theme.keep(tk.Label(tw, text=text, justify="left", bg=p["tip_bg"], fg=p["tip_ink"], bd=0, padx=7, pady=4,
                                      wraplength=min(440, x1 - x0 - 30)))
            lab.pack(padx=1, pady=1)
            tw.update_idletasks()
            tip_w, tip_h = tw.winfo_reqwidth(), tw.winfo_reqheight()
            x, y = w.winfo_rootx() + 12, w.winfo_rooty() + w.winfo_height() + 4
            if y + tip_h > y1 - 4:                               # no room under the widget: over it
                y = w.winfo_rooty() - tip_h - 4
            tw.wm_geometry(f"+{max(x0 + 2, min(x, x1 - tip_w - 4))}+{max(y0 + 2, min(y, y1 - tip_h - 4))}")
        except tk.TclError:
            self.tip = None

    def _hide(self, _e=None) -> None:
        self._cancel()
        if self.tip is not None:
            try:
                self.tip.destroy()
            except tk.TclError:
                pass
            self.tip = None


def auto_hide(bar: ttk.Scrollbar) -> ttk.Scrollbar:
    """A gridded scrollbar that goes away while there is nothing to scroll."""
    plain = bar.set

    def put(lo, hi):
        plain(lo, hi)
        there = bar.winfo_manager() == "grid"
        if float(lo) <= 0 and float(hi) >= 1:
            if there:
                bar.grid_remove()
        elif not there:
            bar.grid()
    bar.set = put
    return bar


def icon_button(master, icon: str, command, tip=None, text: str = "", role: str = "ink", style: str = "Tool.TButton", **kw) -> ttk.Button:
    """A button with one of the program's icons (lab_common/icons.py), alone or beside its text. ``tip``: a text or a function."""
    from lab_common import icons
    b = icons.put(ttk.Button(master, text=text, style=style, command=command, **kw), icon, role)
    if tip:
        Tooltip(b, tip)
    return b


def _need(w) -> int:
    """The width a widget of a row asks for now (``_flow_need``: a group that knows it before Tk has laid it out)."""
    if getattr(w, "_flow_fill", False):
        return 0
    need = getattr(w, "_flow_need", None)
    return need() if need is not None else w.winfo_reqwidth()


class FlowFrame(tk.Frame):
    """A row of buttons that wraps onto the next line when the frame is too narrow, so no button is ever cut off.
    Add children with ``add(widget, gap=...)``; they are laid out left to right in the order added."""

    def __init__(self, master, gap: int = 3, **kw) -> None:
        if "bg" not in kw and "background" not in kw:   # Tk's grey default would show around the buttons
            try:
                kw["bg"] = ttk.Style(master).lookup("TFrame", "background") or None
            except tk.TclError:
                pass
            if not kw.get("bg"):
                kw.pop("bg", None)
        super().__init__(master, **kw)
        self.gap = gap
        self.items: list[tuple[tk.Widget, int]] = []
        self._width = 0
        self.bind("<Configure>", self._on_configure, add="+")

    def add(self, widget, gap: int | None = None, middle: bool = True, push: bool = False, fill: bool = False, at: int | None = None):
        """``middle``: a low widget stands halfway up its row (all in a row are as high as the highest). ``push``: this and what
        follows go to the right end of the row. ``fill``: it asks for no room and gets what is left. ``at``: its place in the row."""
        self.items.insert(len(self.items) if at is None else at, (widget, self.gap if gap is None else gap))
        widget._flow_middle, widget._flow_push, widget._flow_fill = middle, push, fill
        # a child whose text changes (language switch) changes size: lay the row out again
        widget.bind("<Configure>", lambda _e: self.after_idle(self._relayout_if_needed), add="+")
        self.relayout()
        return widget

    def one_row(self, folds, room=None) -> None:
        """Keep one row on a narrow window: the ``folds`` give up their words one after another (a button keeps its icon; an object with
        ``fold(on)`` folds itself). ``room``: what the filling widget should at least get."""
        self._folds, self._room = tuple(folds), room or (lambda: 0)
        self.relayout()

    def _fit_row(self, width: int) -> None:
        from lab_common import icons

        def show(w, folded: bool) -> None:
            w.fold(folded) if hasattr(w, "fold") else icons.fold(w, folded)

        here = {str(w) for w, _g in self.items}
        folds = [w for w in self._folds if hasattr(w, "fold") or str(w) in here]
        for w in folds:                                       # first all of them with their words
            show(w, False)
        over = sum(_need(w) + g for w, g in self.items) + self._room() - width
        for w in folds:
            if over <= 0:
                break
            before = _need(getattr(w, "_flow_item", w))
            show(w, True)
            over -= before - _need(getattr(w, "_flow_item", w))
        for w in folds:                                       # a word that is shown only at times (Stop): the row was measured with it
            shows = getattr(w, "_flow_shows", None)
            if shows is not None and not shows():
                show(w, True)

    def add_line(self, gap: int = 8) -> tk.Frame:
        """A thin upright line between two groups; it is not shown where a row begins or ends with it."""
        box = tk.Frame(self, bg=self.cget("bg"), width=1)
        box._flow_line = True
        line = tk.Frame(box, width=1, height=14)
        line.pack(fill="y", expand=True, pady=5)

        def tint(_e=None):
            from lab_common import theme
            p = theme.palette()
            box.configure(bg=p["bg"])
            line.configure(bg=p["line"])
        box._theme_keep = True
        box.bind("<<ThemeChanged>>", tint, add="+")
        tint()
        return self.add(box, gap=gap)

    def drop(self, widget) -> None:
        """Take a widget off the row (it is not destroyed)."""
        self.items = [(w, g) for w, g in self.items if w is not widget]
        widget.place_forget()
        self.relayout(getattr(self, "_used_width", None))

    def _relayout_if_needed(self) -> None:
        try:
            if self.winfo_exists():
                self.relayout(getattr(self, "_used_width", None))
        except tk.TclError:
            pass

    def _on_configure(self, event) -> None:
        if event.width != self._width:
            self._width = event.width
            self.relayout(event.width)

    def rows(self) -> int:
        return len({int(w.place_info().get("y", 0)) for w, _g in self.items if w.place_info()})

    def relayout(self, width: int | None = None) -> None:
        width = width or self.winfo_width()
        self._used_width = width
        if getattr(self, "_folds", None) and width > 1 and not getattr(self, "_fitting", False):
            self._fitting = True
            try:
                self._fit_row(width)
            finally:
                self._fitting = False
        if width <= 1:                       # not mapped yet: one row (the next <Configure> lays it out for real)
            width = 10 ** 6
        rows: list[list] = [[]]
        x = 0
        for w, gap in self.items:
            rw = _need(w)
            if x and x + rw > width and rw:
                rows.append([])
                x = 0
            rows[-1].append((w, gap, rw))
            x += rw + gap
        y = 0
        for k, row in enumerate(rows):
            while row and getattr(row[-1][0], "_flow_line", False):
                row.pop()[0].place_forget()
            while row and getattr(row[0][0], "_flow_line", False):
                row.pop(0)[0].place_forget()
            if not row:
                continue
            row_h = max(w.winfo_reqheight() for w, _g, _r in row)
            left = max(0, width - sum(r + g for _w, g, r in row) + row[-1][1])          # room not asked for
            if width == 10 ** 6:
                left = 0
            x = 0
            fills = any(getattr(w, "_flow_fill", False) for w, _g, _r in row)
            for w, gap, rw in row:
                if getattr(w, "_flow_fill", False):
                    rw, left = left, 0
                elif getattr(w, "_flow_push", False) and not fills:
                    x, left = x + left, 0
                high = row_h if getattr(w, "_flow_middle", True) else ""
                w.place(x=x, y=y, height=high, width=rw if getattr(w, "_flow_fill", False) else "")
                x += rw + gap
            y += row_h + 3
        y, row_h = (y - 3 if y else 0), 0
        total = y + row_h
        if int(self.cget("height") or 0) != total:
            self.configure(height=total)


class FormScroll(tk.Frame):
    """The settings at the left: as high as they are, but never so high that the results below lose their ``room``; what does
    not fit is scrolled with the wheel, the bar or the Tab key. Children go into ``body``."""

    def __init__(self, master, bg: str, room=lambda: 130):
        super().__init__(master, bg=bg)
        self.room, self.asked = room, False
        self.foot = tk.Frame(self, bg=bg)                 # below the settings and never scrolled: the safety line of a tab
        self.foot.pack(side="bottom", fill="x")
        tk.Frame(self.foot, bg=bg, width=1, height=1).pack()      # with it an empty foot shrinks to nothing again
        self.canvas = tk.Canvas(self, bg=bg, highlightthickness=0, bd=0, width=1, height=1, takefocus=0)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.bar = ttk.Scrollbar(self, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.bar.set)
        self.body = tk.Frame(self.canvas, bg=bg)
        self.win = self.canvas.create_window(0, 0, anchor="nw", window=self.body)
        self.body.bind("<Configure>", self.ask)
        self.foot.bind("<Configure>", self.ask)
        # the fields stretch with the canvas; nothing else may follow its width, because the scroll bar changes it (see inner_width)
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(self.win, width=e.width))
        master.bind("<Configure>", self.ask, add="+")
        top = self.winfo_toplevel()
        for ev in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            top.bind(ev, self.wheel, add="+")
            top.unbind_class("TCombobox", ev)            # the wheel moves the form; it never changes a list it passes over
        top.bind("<FocusIn>", self.focused, add="+")

    def inner_width(self, column: int) -> int:
        """The width that names and lists are laid out for in a column of this width: always without the place of the scroll bar, shown or
        not. A layout that followed the bar could go round for ever: with the bar a list moves below its name, the form gets another
        height, the bar goes, the list moves back, the bar comes."""
        return column - self.bar.winfo_reqwidth() - 4

    def ask(self, _e=None) -> None:
        if not self.asked:
            self.asked = True
            self.after_idle(self.fit)

    def fit(self) -> None:
        self.asked = False
        if not self.winfo_exists():
            return
        need, whole = self.body.winfo_reqheight(), self.master.winfo_height()
        most = max(whole - self.room() - self.foot.winfo_reqheight(), 60) if whole > 1 else need
        high = min(need, most)
        self.canvas.configure(scrollregion=(0, 0, 1, need))
        if int(float(self.canvas.cget("height"))) != high:
            self.canvas.configure(height=high)
        if self.scrolls() != bool(self.bar.winfo_manager()):
            if self.scrolls():
                self.bar.pack(side="right", fill="y", before=self.canvas, padx=(4, 0))
            else:
                self.bar.pack_forget()
                self.canvas.yview_moveto(0)

    def scrolls(self) -> bool:
        return self.body.winfo_reqheight() > int(float(self.canvas.cget("height")))

    def holds(self, w) -> bool:
        return str(w).startswith(str(self.canvas))

    def wheel(self, e):
        if self.scrolls() and self.holds(e.widget):
            up = e.num == 4 or getattr(e, "delta", 0) > 0
            self.canvas.yview_scroll(-1 if up else 1, "units")

    def focused(self, e) -> None:
        if self.holds(e.widget) and e.widget is not self.canvas and self.scrolls():
            self.see(e.widget)

    def see(self, w, top: bool = False) -> None:
        """Bring a field into sight (``top``: to the top of the form)."""
        self.update_idletasks()
        self.fit()
        if not self.scrolls():
            return
        y, h = w.winfo_rooty() - self.body.winfo_rooty(), w.winfo_height()
        a, need, high = self.canvas.canvasy(0), self.body.winfo_reqheight(), self.canvas.winfo_height()
        if top or y < a:
            self.canvas.yview_moveto(y / need)
        elif y + h > a + high:
            self.canvas.yview_moveto((y + h - high + 4) / need)
