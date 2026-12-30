"""What every page of a laboratory window has: a small form, a run/tick/seek cycle and a table to save."""
from __future__ import annotations

import gc
import re
import tkinter as tk
import tkinter.font as tkfont
from tkinter import ttk

from lab_common.widgets import Tooltip, icon_button

C1, C2, C3, C4 = "#2563eb", "#d97706", "#16a34a", "#dc2626"


def fmt_energy(ev: float) -> str:
    for lim, name in ((1e12, "TeV"), (1e9, "GeV"), (1e6, "MeV"), (1e3, "keV")):
        if ev >= lim:
            return f"{ev / lim:.4g} {name}"
    return f"{ev:.4g} eV"


MORE = 500                                     # the grid row where the rarely used settings begin
_NO_UNIT = re.compile(r"[:=]|^(örn?\.|e\.g\.|from 0|0'dan|γT )")


def split_label(text: str) -> tuple:
    """(name, unit, note) of the text of a field: "Density (g/cm³, 0 = vacuum)" -> ("Density", "g/cm³", "0 = vacuum")."""
    m = re.match(r"^(.*\S)\s*\(([^()]*(?:\([^()]*\))?[^()]*)\):?$", text.strip())
    if m is None:
        return text.strip().rstrip(":"), "", ""
    words, unit, note = m.group(1), m.group(2).strip(), ""
    for sep in ("; ", ", "):
        if sep in unit:
            unit, note = (x.strip() for x in unit.split(sep, 1))
            break
    if _NO_UNIT.search(unit):
        return words, "", ", ".join(x for x in (unit, note) if x)
    return words, unit, note


def list_need(w) -> int:
    """The width in which a closed list shows its longest entry whole: the entry, the arrow and the frame as they are drawn now."""
    fn = tkfont.Font(root=w, font=str(w.cget("font")) or "TkTextFont")
    drawn = w.winfo_reqwidth() - int(w.cget("width")) * fn.measure("0")      # what the list has around its text
    return max((fn.measure(v) for v in w.tk.splitlist(w.cget("values"))), default=0) + drawn + 4


class Page:
    """Controls and results of one page. start() begins a run, tick(dt) is called some 30 times a second."""
    key = ""
    advanced: tuple = ()                       # fields that are rarely changed: folded under "Advanced" when there are two or more

    def __init__(self, app):
        self.app, self.t = app, app.t
        self.frame = tk.Frame(app.left, bg=app.pal["bg"])
        self.vars: dict[str, tk.StringVar] = {}
        self.maps: dict[str, dict] = {}
        self.labels: dict[str, str] = {}      # field -> text key of its label (for the report)
        self.safety_label = None
        self._fit_asked = False
        self.running = False
        self.info_lines: list[str] = []
        self._clean()
        self.build()
        self.ask_fit()

    def _clean(self):
        self._row, self._more_row = 0, MORE
        self._fitted = None                   # what the names and lists were last laid out for
        self._lists: dict = {}                # field -> (name, list, row) of the lists that stand beside their name
        self.units: dict = {}                 # field -> the widget of its unit
        self.base: dict = {}                  # field -> the text it was made with
        self.ranges: dict = {}                # field -> (lowest, highest, whole number), learned when it is read
        self._more: list = []                 # (field, widget) under "Advanced"
        self._more_button, self.more_shown = None, True

    def clear_form(self):
        for w in self.frame.winfo_children():
            w.destroy()
        self.vars, self.maps, self.labels = {}, {}, {}
        self._clean()
        if self.safety_label is not None:
            self.safety_label.destroy()
        self.safety_label = None
        self.ask_fit()        # once the new form is built
        # collect the old fields here, in the Tk thread: left to the garbage collector, a Tk variable can be freed
        # in a calculation thread, which Tk does not allow ("main thread is not in main loop")
        gc.collect()

    # ------------------------------------------------------------- small form
    # Three columns, the same for every row: the name, the value, the unit. A unit never stands under its value or wraps.
    def new_var(self, name) -> tk.StringVar:
        """The value of a field; the undo steps of the tab hear of every change."""
        var = self.vars[name] = tk.StringVar(master=self.frame)
        var.trace_add("write", self.app.undo.look)
        if name in self.advanced:
            var.trace_add("write", lambda *_a: self._more_look())
        return var

    def _line(self, name) -> int:
        """The grid row of the next field: the rarely used ones (advanced) stand below all others."""
        if name in self.advanced:
            self._more_row += 1
            return self._more_row
        self._row += 1
        return self._row - 1

    def _put_name(self, name, label, row, span=1):
        """The name of a field with its explanation under the mouse, and its unit in the third column. Returns the widgets."""
        p = self.app.pal
        words, unit, _note = split_label(self.t(label))
        lab = tk.Label(self.frame, text=words, bg=p["bg"], fg=p["ink"], anchor="w", justify="left")
        lab._field_name = span == 1
        lab.grid(row=row, column=0, sticky="w", pady=2, columnspan=span)
        Tooltip(lab, lambda: self.tip(name))
        out = [lab]
        if unit and span == 1:
            u = tk.Label(self.frame, text=unit, bg=p["bg"], fg=p["muted"], anchor="w")
            u.grid(row=row, column=2, sticky="w", padx=(5, 0))
            self.units[name] = u
            out.append(u)
        return out

    def _made(self, name, value, widgets) -> None:
        self.put(name, value)
        self.base[name] = self.vars[name].get()
        Tooltip(widgets[-1], lambda: self.tip(name))
        if name in self.advanced:
            self._more += [(name, w) for w in widgets]

    def field(self, name, label, value, choices=None):
        """An entry with its unit beside it, or a list when choices ({value: shown text}) are given; the value is read with get()."""
        wide = choices is not None and max(len(v) for v in choices.values()) > 22
        row = self._line(name)
        self.new_var(name)
        self.labels[name] = label
        out = self._put_name(name, label, row, 3 if wide else 1)
        if choices is not None:
            self.maps[name] = choices
            w = ttk.Combobox(self.frame, textvariable=self.vars[name], values=list(choices.values()), state="readonly", width=34 if wide else 14)
        else:
            w = ttk.Entry(self.frame, textvariable=self.vars[name], width=9)
            w.bind("<Return>", lambda _e: self.app.start())
        if wide:
            w.grid(row=self._line(name), column=0, columnspan=3, sticky="ew", pady=(0, 4))
        else:
            unit = name in self.units
            w.grid(row=row, column=1, columnspan=1 if unit or choices is None else 2, sticky="ew", pady=2, padx=(6, 0))
            if choices is not None:
                self._line(name)                       # a free row below: the list goes there when it has no room beside its name
                self._lists[name] = (out[0], w, row)
        self.frame.columnconfigure(1, weight=1)
        self._made(name, value, out + [w])
        return w

    def pair(self, label, *fields):
        """Fields that belong together; fields are (name, value). Each has a row, a name and a unit of its own ("<label>.1", "<label>.2")."""
        for i, (name, value) in enumerate(fields):
            self.field(name, f"{label}.{i + 1}", value)

    def wide(self, name, label, value):
        """An entry over the whole width, below its label (for lists of elements or layers)."""
        self.new_var(name)
        self.labels[name] = label
        out = self._put_name(name, label, self._line(name), 3)
        out[0].configure(text=self.t(label), wraplength=self.app.side_width() - 8)
        w = ttk.Entry(self.frame, textvariable=self.vars[name])
        w.bind("<Return>", lambda _e: self.app.start())
        w.grid(row=self._line(name), column=0, columnspan=3, sticky="ew", pady=(0, 4))
        self._made(name, value, out + [w])
        return w

    def button(self, label, command):
        w = ttk.Button(self.frame, text=self.t(label), command=lambda: self.app.guard(command))
        w.grid(row=self._row, column=0, columnspan=3, sticky="ew", pady=2)
        self._row += 1
        return w

    def tip(self, name) -> str:
        """The explanation of a field: what it is, its unit, the values it takes, what it was at first."""
        t = self.t
        lab = self.labels[name]
        words, unit, note = split_label(t(lab))
        try:
            said = t(lab + ".tip")
        except KeyError:
            said = ""
        out = [f"{words}: {said}" if said else words]
        if note:
            out.append(note)
        if unit:
            out.append(t("tip_unit", u=unit))
        if name in self.ranges:
            lo, hi, whole = self.ranges[name]
            out.append(t("tip_range", a=f"{lo:g}", b=f"{hi:g}") + (t("tip_whole") if whole else ""))
        if self.base.get(name):
            out.append(t("tip_base", v=self.base[name]))
        return "\n".join(out)

    # ---------------------------------------------------- the rarely used settings
    def _finish_form(self) -> None:
        """Once the form is built: two or more rarely used settings are folded under "Advanced", a single one is simply shown."""
        if not self.frame.winfo_exists() or self._more_button is not None:
            return
        names = list(dict.fromkeys(n for n, _w in self._more))
        if len(names) >= 2:
            self._more_button = icon_button(self.frame, "down", self.toggle_more, text=self.t("more"), tip=self._more_tip)
            self._more_button.grid(row=MORE - 1, column=0, columnspan=3, sticky="w", pady=(2, 0))
            self._show_more(self.app.more_open.get(self.key, False))

    def toggle_more(self) -> None:
        self.app.more_open[self.key] = not self.more_shown
        self._show_more(self.app.more_open[self.key])
        if self.more_shown and self._more:                # on a low screen the opened settings are brought into sight
            self.app.form.see(self._more_button, top=True)

    def _show_more(self, on: bool) -> None:
        from lab_common import icons
        self.more_shown = on
        for _n, w in self._more:
            w.grid() if on else w.grid_remove()
        icons.put(self._more_button, "up" if on else "down")
        self._more_look()

    def changed_advanced(self) -> list:
        """The rarely used settings that do not have their first value."""
        return [n for n in dict.fromkeys(n for n, _w in self._more) if n in self.vars and self.vars[n].get() != self.base.get(n)]

    def _more_look(self) -> None:
        """The name of the fold says when something under it was changed: a hidden setting never acts unseen."""
        b = self._more_button
        if b is None or not b.winfo_exists():
            return
        ch = self.changed_advanced()
        text = self.t("more")
        if ch:
            text += " · " + self.t("more_changed", n=len(ch))
        b.configure(text=text)

    def _more_tip(self) -> str:
        ch = self.changed_advanced()
        rows = [f"{self.label_of(n)}: {self.vars[n].get()}" + (self.t("more_was", v=self.base[n]) if n in ch else "") for n in dict.fromkeys(n for n, _w in self._more) if n in self.vars]
        return self.t("more_tip") + "\n" + "\n".join(rows)

    def ask_fit(self) -> None:
        """Lay the names and lists out once Tk is idle: one time, however often it was asked for."""
        if not self._fit_asked:
            self._fit_asked = True
            self.frame.after_idle(self._fit_now)

    def _fit_now(self) -> None:
        self._fit_asked = False
        self.fit_lists()

    def fit_lists(self):
        """Whatever the font, the scaling and the text size: every list shows its longest entry whole, every unit stands in one line and
        every name is whole. A name too long for that wraps to two lines; a list that has no room beside its name goes below it."""
        try:
            if not self.frame.winfo_exists():
                return
            self._finish_form()
            f, px = self.frame, self.app.px
            room = self.app.form.inner_width(self.app.side_width())       # never the width of the moment: it depends on the scroll bar
            units = max((u.winfo_reqwidth() + 5 for u in self.units.values()), default=0)
            entry = tkfont.nametofont("TkTextFont", root=f).measure("0" * 6) + px(13) + units
            names = {w: tkfont.Font(root=f, font=w.cget("font")) for w in f.winfo_children() if getattr(w, "_field_name", False)}
            lists = {n: (list_need(w), str(w)) for n, (_lab, w, _row) in self._lists.items()}
            asked = (room, units, entry, tuple((str(w), w.cget("text"), fn.measure(w.cget("text"))) for w, fn in names.items()), tuple(lists.values()))
            if asked == self._fitted:                            # laid out for exactly this already: nothing is moved a second time
                return
            # what a name needs beside a list: its longest word at least, and up to 45 % of the column before it has to wrap
            word = {w: max([min(fn.measure(w.cget("text")), room * 0.45), *(fn.measure(x) for x in w.cget("text").split())]) + 6 for w, fn in names.items()}
            beside = {n: need + 6 for n, (need, _path) in lists.items()}
            below = set()
            while beside:                                        # the widest list first, until the rest fits beside the names
                n = max(beside, key=beside.get)
                least = max((word[w] for w in names if w not in {self._lists[k][0] for k in below}), default=0)
                if beside[n] + least <= room:
                    break
                below.add(n)
                del beside[n]
            for n, (lab, w, row) in self._lists.items():
                self._put_list(n, lab, w, row, n in below)
            limit = max(room - max([entry + 6, *beside.values()]), px(60))
            free = {self._lists[k][0] for k in below}
            for w, fn in names.items():
                most = room - 4 if w in free else limit
                w.configure(wraplength=most - 6 if fn.measure(w.cget("text")) + 6 > most else 0)
            self._fitted = asked
        except tk.TclError:
            pass

    def _put_list(self, name, lab, w, row, below: bool) -> None:
        if getattr(w, "_below", False) == below:
            return
        w._below = below
        hidden = not self.more_shown and any(x is w for _n, x in self._more)
        if below:
            lab.grid(row=row, column=0, columnspan=3, sticky="w", pady=2)
            w.grid(row=row + 1, column=0, columnspan=3, sticky="ew", padx=0, pady=(0, 4))
        else:
            lab.grid(row=row, column=0, columnspan=1, sticky="w", pady=2)
            w.grid(row=row, column=1, columnspan=1 if name in self.units else 2, sticky="ew", padx=(6, 0), pady=2)
        if hidden:
            lab.grid_remove()
            w.grid_remove()

    def label_of(self, name) -> str:
        """The name of a field with its unit, as in reports."""
        lab = self.labels.get(name)
        return name if lab is None else self.t(lab).rstrip(":")

    def safety_text(self) -> str:
        w = self.safety_label
        try:
            return w.cget("text") if w is not None and w.winfo_exists() else ""
        except Exception:
            return ""

    def fresh(self):
        """The tab as it opens: the first experiment of its list (or the form) with the default values."""
        form = self.form_choice()
        if form is None:
            self.defaults()
        else:
            self.choose(next(iter(self.maps[form[0]])))

    def get(self, name):
        v = self.vars[name].get()
        if name in self.maps:
            return next((k for k, s in self.maps[name].items() if s == v), next(iter(self.maps[name])))
        return v

    def put(self, name, value):
        self.vars[name].set(self.maps[name].get(value, "") if name in self.maps else (f"{value:g}" if isinstance(value, (int, float)) else str(value)))

    def num(self, name, label, lo, hi, integer=False):
        self.ranges[name] = (lo, hi, integer)
        try:
            v = float(self.get(name).strip().replace(",", "."))
        except ValueError:
            v = float("nan")
        if not lo <= v <= hi:
            if name in self.advanced and self._more_button is not None and not self.more_shown:
                self._show_more(True)                    # the field that is wrong must be seen
            raise ValueError(self.t("bad", f=f"{self.label_of(name) if name in self.labels else self.t(label)} ({lo:g} … {hi:g})"))
        return int(round(v)) if integer else v

    def build(self): ...
    def scene(self): ...

    def halt(self):
        """The Stop button, another page, or a new start."""
        self.running = False

    def reset(self): ...                      # the page is shown again: forget the last result
    def opened(self): ...                     # after the first drawing

    def changed(self):                        # a command changed a setting
        self.scene()
    def start(self): ...
    def tick(self, dt): ...
    def replay(self): ...
    def seek(self, u): ...
    def progress(self): return None
    def table(self): return None
    def message(self, kind, data): ...
    def pick(self, x, y): ...

    def apply(self, act, val) -> bool:
        return False

    def live(self) -> bool:
        """The run goes on by itself until Stop and its results still grow (collisions, a beam that turns). A calculation in a
        thread needs nothing here: it ends with its thread."""
        return False

    # ------------------------------------------------- random seed, experiment file
    def uses_seed(self) -> bool:              # the page (in its current experiment) draws random numbers
        return False

    def form_choice(self):                    # (name, value) of the list that builds the rest of the form, or None
        return None

    def can_choose(self, value) -> bool:
        return False

    def choose(self, value): ...              # build the form of that choice (with its default values), without starting anything

    def defaults(self):                       # a page without such a list: the form with its default values
        self.clear_form()
        self.build()

    def restored(self):                       # an experiment file set the fields: draw the set-up again
        self.scene()

    def safety(self, key):
        """A line under the form that the user cannot miss: what the page does not calculate. It stays when the settings scroll."""
        p = self.app.pal
        w = tk.Label(self.app.form.foot, text=self.t(key), bg=p["bg"], fg=p["warn"], wraplength=self.app.side_width() - self.app.px(20), justify="left", anchor="w")
        self.safety_label = w
        self.show_safety(getattr(self.app, "page", None) is self)
        return w

    def show_safety(self, on: bool) -> None:
        if self.safety_label is not None:
            self.safety_label.pack(fill="x", pady=(8, 2)) if on else self.safety_label.pack_forget()

    def info(self, lines):
        self.info_lines = lines
        self.app.set_info("\n".join(lines))
