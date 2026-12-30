"""What every page of a laboratory window has: a small form, a run/tick/seek cycle and a table to save."""
from __future__ import annotations

import gc
import tkinter as tk
from tkinter import ttk

C1, C2, C3, C4 = "#2563eb", "#d97706", "#16a34a", "#dc2626"


def fmt_energy(ev: float) -> str:
    for lim, name in ((1e12, "TeV"), (1e9, "GeV"), (1e6, "MeV"), (1e3, "keV")):
        if ev >= lim:
            return f"{ev / lim:.4g} {name}"
    return f"{ev:.4g} eV"


class Page:
    """Controls and results of one page. start() begins a run, tick(dt) is called some 30 times a second."""
    key = ""

    def __init__(self, app):
        self.app, self.t = app, app.t
        self.frame = tk.Frame(app.left, bg=app.pal["bg"])
        self.vars: dict[str, tk.StringVar] = {}
        self.maps: dict[str, dict] = {}
        self.labels: dict[str, str] = {}      # field -> text key of its label (for the report)
        self.safety_label = None
        self.running = False
        self.info_lines: list[str] = []
        self._row = 0
        self.build()
        self.frame.after_idle(self.fit_lists)

    def clear_form(self):
        for w in self.frame.winfo_children():
            w.destroy()
        self.vars, self.maps, self.labels, self._row = {}, {}, {}, 0
        self.safety_label = None
        self.frame.after_idle(self.fit_lists)        # once the new form is built
        # collect the old fields here, in the Tk thread: left to the garbage collector, a Tk variable can be freed
        # in a calculation thread, which Tk does not allow ("main thread is not in main loop")
        gc.collect()

    # ------------------------------------------------------------- small form
    def new_var(self, name) -> tk.StringVar:
        """The value of a field; the undo steps of the tab hear of every change."""
        var = self.vars[name] = tk.StringVar(master=self.frame)
        var.trace_add("write", self.app.undo.look)
        return var

    def field(self, name, label, value, choices=None):
        """An entry, or a list when choices ({value: shown text}) are given; the value is read with get()."""
        p = self.app.pal
        wide = choices is not None and max(len(v) for v in choices.values()) > 22
        tk.Label(self.frame, text=self.t(label), bg=p["bg"], fg=p["ink"], anchor="w").grid(row=self._row, column=0, sticky="w", pady=2, columnspan=2 if wide else 1)
        var = self.new_var(name)
        self.labels[name] = label
        if choices is not None:
            self.maps[name] = choices
            w = ttk.Combobox(self.frame, textvariable=var, values=list(choices.values()), state="readonly", width=34 if wide else 16)
        else:
            w = ttk.Entry(self.frame, textvariable=var, width=18)
            w.bind("<Return>", lambda _e: self.app.start())
        if wide:
            self._row += 1
            w.grid(row=self._row, column=0, columnspan=2, sticky="ew", pady=(0, 4))
        else:
            w.grid(row=self._row, column=1, sticky="ew", pady=2, padx=(6, 0))
        self.frame.columnconfigure(1, weight=1)
        self._row += 1
        self.put(name, value)
        return w

    def pair(self, label, *fields):
        """Two entries behind one label; fields are (name, value), read with get() like the others."""
        p = self.app.pal
        tk.Label(self.frame, text=self.t(label), bg=p["bg"], fg=p["ink"], anchor="w").grid(row=self._row, column=0, sticky="w", pady=2)
        box = tk.Frame(self.frame, bg=p["bg"])
        box.grid(row=self._row, column=1, sticky="ew", pady=2, padx=(6, 0))
        for i, (name, value) in enumerate(fields):
            self.new_var(name)
            self.labels[name] = (label, i + 1, len(fields))
            w = ttk.Entry(box, textvariable=self.vars[name], width=6)
            w.bind("<Return>", lambda _e: self.app.start())
            w.grid(row=0, column=i, sticky="ew", padx=(4 * i, 0))
            box.columnconfigure(i, weight=1)
            self.put(name, value)
        self._row += 1

    def wide(self, name, label, value):
        """An entry over the whole width, below its label (for lists of elements or layers)."""
        p = self.app.pal
        tk.Label(self.frame, text=self.t(label), bg=p["bg"], fg=p["ink"], anchor="w").grid(row=self._row, column=0, columnspan=2, sticky="w", pady=(2, 0))
        self.new_var(name)
        self.labels[name] = label
        w = ttk.Entry(self.frame, textvariable=self.vars[name])
        w.bind("<Return>", lambda _e: self.app.start())
        w.grid(row=self._row + 1, column=0, columnspan=2, sticky="ew", pady=(0, 4))
        self._row += 2
        self.put(name, value)
        return w

    def button(self, label, command):
        w = ttk.Button(self.frame, text=self.t(label), command=lambda: self.app.guard(command))
        w.grid(row=self._row, column=0, columnspan=2, sticky="ew", pady=2)
        self._row += 1
        return w

    def fit_lists(self):
        """Every list shows its longest entry whole: where a label is too long for that, it wraps to two lines (125 % too)."""
        import tkinter.font as tkfont
        try:
            if not self.frame.winfo_exists():
                return
            box_font = tkfont.Font(root=self.frame, font=ttk.Style(self.frame).lookup("TCombobox", "font") or "TkDefaultFont")
            need = 0
            for w in self.frame.grid_slaves(column=1):
                if w.winfo_class() == "TCombobox":
                    vals = self.frame.tk.splitlist(w.cget("values"))
                    if vals:
                        need = max(need, max(box_font.measure(v) for v in vals) + self.app.px(30))
            if not need:
                return
            limit = max(self.app.side_width() - need - self.app.px(14), self.app.px(100))
            for w in self.frame.grid_slaves(column=0):
                if w.winfo_class() == "Label" and int(w.grid_info().get("columnspan", 1)) == 1:
                    if tkfont.Font(root=self.frame, font=w.cget("font")).measure(w.cget("text")) > limit:
                        w.configure(wraplength=limit, justify="left")
        except tk.TclError:
            pass

    def label_of(self, name) -> str:
        """The label that the form shows for a field ("label (1/2)" for the two entries behind one label)."""
        lab = self.labels.get(name)
        if lab is None:
            return name
        if isinstance(lab, tuple):
            return f"{self.t(lab[0]).rstrip(':')} ({lab[1]}/{lab[2]})"
        return self.t(lab).rstrip(":")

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
        try:
            v = float(self.get(name).strip().replace(",", "."))
        except ValueError:
            v = float("nan")
        if not lo <= v <= hi:
            raise ValueError(self.t("bad", f=f"{self.t(label)} ({lo:g} … {hi:g})"))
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
        """A line under the form that the user cannot miss: what the page does not calculate."""
        p = self.app.pal
        w = tk.Label(self.frame, text=self.t(key), bg=p["bg"], fg=p["warn"], wraplength=self.app.px(270), justify="left", anchor="w")
        w.grid(row=self._row, column=0, columnspan=2, sticky="ew", pady=(8, 2))
        self._row += 1
        self.safety_label = w
        return w

    def info(self, lines):
        self.info_lines = lines
        self.app.set_info("\n".join(lines))
