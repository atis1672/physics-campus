"""The measurement table beside a laboratory (Experiment → Measurement table, Ctrl+M): the student types the readings with
their uncertainties (or pastes them from a spreadsheet), chooses a model and fits it; the window shows the result with
its error, chi-square, the fitted curve over the points with their error bars and the residuals. Not modal.

The table belongs to the tab that was open when the window was opened (app.tables); it is saved in the experiment file
and written into the report. All numbers come from lab_common.measure."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

import numpy as np

from lab_common import measure as M
from lab_common.decimals import shown
from lab_common import textsize
from lab_common.edit_actions import EditStrip, History, HistoryProvider, provide, touch
from lab_common.view3d import Plot
from lab_common.widgets import Tooltip, icon_button


class MeasureWindow:
    def __init__(self, app, page: str):
        self.app, self.page = app, page
        self.table = app.table_for(page)
        self.result = None                               # the last Fit
        p, t = app.pal, app.t
        self.win = w = tk.Toplevel(app.root, bg=p["bg"])
        w.transient(app.root)
        w.minsize(app.px(640), app.px(460))
        w.geometry(f"{app.px(820)}x{app.px(560)}")
        w.bind("<Escape>", lambda _e: self.close())

        bottom = tk.Frame(w, bg=p["bg"])
        bottom.pack(side="bottom", fill="x", padx=10, pady=(4, 10))
        tk.Label(bottom, text=t("m_note"), bg=p["bg"], fg=p["muted"], anchor="w", justify="left", wraplength=app.px(600)).pack(side="left", fill="x", expand=True)
        ttk.Button(bottom, text=t("gd_close"), command=self.close).pack(side="right")

        names = tk.Frame(w, bg=p["bg"])
        names.pack(side="top", fill="x", padx=10, pady=(10, 4))
        self.x_var = tk.StringVar(master=w, value=self.table.x_name)
        self.y_var = tk.StringVar(master=w, value=self.table.y_name)
        tk.Label(names, text=t("m_xname"), bg=p["bg"], fg=p["ink"]).pack(side="left")
        ttk.Entry(names, textvariable=self.x_var, width=16).pack(side="left", padx=(4, 12))
        tk.Label(names, text=t("m_yname"), bg=p["bg"], fg=p["ink"]).pack(side="left")
        ttk.Entry(names, textvariable=self.y_var, width=16).pack(side="left", padx=4)
        for v in (self.x_var, self.y_var):
            v.trace_add("write", lambda *_a: self._names())

        body = tk.Frame(w, bg=p["bg"])
        body.pack(fill="both", expand=True, padx=10)
        left = tk.Frame(body, bg=p["bg"], width=textsize.px(app.px(350)))
        left.pack(side="left", fill="y")
        left.pack_propagate(False)
        right = tk.Frame(body, bg=p["bg"])
        right.pack(side="left", fill="both", expand=True, padx=(10, 0))

        # the readings
        add = tk.Frame(left, bg=p["bg"])
        add.pack(side="bottom", fill="x", pady=(4, 0))
        self.e_x, self.e_y, self.e_s = (ttk.Entry(add, width=7) for _ in range(3))
        for i, (lab, e) in enumerate(((t("m_x"), self.e_x), (t("m_y"), self.e_y), (t("m_s"), self.e_s))):
            tk.Label(add, text=lab, bg=p["bg"], fg=p["muted"]).grid(row=0, column=i, sticky="w")
            e.grid(row=1, column=i, sticky="ew", padx=(0, 4))
            e.bind("<Return>", lambda _e: self.add())
            add.columnconfigure(i, weight=1, uniform="xy")
        Tooltip(self.e_s, t("m_s_tip"))
        icon_button(add, "plus", self.add, text=t("m_add"), style="TButton").grid(row=1, column=3, sticky="ew")
        tools = tk.Frame(left, bg=p["bg"])
        tools.pack(side="top", fill="x", pady=(0, 4))
        EditStrip(tools, ("undo", "redo")).pack(side="left", padx=(0, 8))
        icon_button(tools, "delete", self.delete, tip=t("m_delete") + "  (Del)").pack(side="left")
        icon_button(tools, "paste", self.paste, text=t("m_paste"), tip=t("m_paste_tip")).pack(side="left")
        icon_button(tools, "close", self.clear, text=t("m_clear")).pack(side="right")
        self.tree = ttk.Treeview(left, columns=("n", "x", "y", "s"), show="headings", selectmode="extended", height=8)
        for c, lab, wd in (("n", "#", 34), ("x", "x", 80), ("y", "y", 80), ("s", "σy", 70)):
            self.tree.heading(c, text=lab)
            self.tree.column(c, width=app.px(wd), anchor="e", stretch=c != "n")
        self.tree.pack(side="top", fill="both", expand=True)
        self.tree.bind("<Delete>", lambda _e: self.delete())

        # the fit
        row = tk.Frame(right, bg=p["bg"])
        row.pack(side="top", fill="x")
        tk.Label(row, text=t("m_model"), bg=p["bg"], fg=p["ink"]).pack(side="left")
        self.models = list(M.MODELS)
        self.model_box = ttk.Combobox(row, state="readonly", width=22, values=[f"{t('m_' + m)}: {M.FORMULA[m]}" for m in self.models])
        self.model_box.current(self.models.index(self.table.model))
        self.model_box.bind("<<ComboboxSelected>>", lambda _e: self._model())
        self.model_box.pack(side="left", padx=6)
        ttk.Button(row, text=t("m_fit"), command=self.fit, style="Accent.TButton").pack(side="left")
        self.out = tk.Text(right, height=6, bg=p["surface"], fg=p["ink"], wrap="word", bd=0, relief="flat", padx=8, pady=6, font="TkDefaultFont",
                           highlightbackground=p["line"], highlightthickness=1, width=1, state="disabled")
        self.out.pack(side="top", fill="x", pady=(6, 6))
        self.out.tag_configure("err", foreground=p["err"])
        plots = tk.Frame(right, bg=p["bg"])
        plots.pack(side="top", fill="both", expand=True)
        self.plot = Plot(plots, p)
        self.plot.pack(side="top", fill="both", expand=True)
        self.res_plot = Plot(plots, p)
        self.res_plot.configure(height=app.px(110))
        self.res_plot.pack(side="top", fill="x", pady=(6, 0))
        # undo here is for the readings of this table: a deleted or cleared row comes back
        self.steps = History(lambda: {"rows": [tuple(r) for r in self.table.rows]}, self._put_rows, on_change=lambda: touch(w))
        provide(w, HistoryProvider(self.steps, lambda _what: t("m_rows"), self.app.say, owns=False))
        self.refresh()

    def _put_rows(self, state):
        self.table.rows[:] = [tuple(r) for r in state["rows"]]
        self.refresh()

    # ------------------------------------------------------------------ title and table
    def title(self):
        self.win.title(f"{self.app.t('m_title')} · {self.app.t(self.page)}")

    def refresh(self):
        self.title()
        self.tree.heading("x", text=self.table.x_name or "x")
        self.tree.heading("y", text=self.table.y_name or "y")
        self.tree.delete(*self.tree.get_children())
        for i, (x, y, s) in enumerate(self.table.rows):
            self.tree.insert("", "end", iid=str(i), values=(i + 1, *(shown(v, self.app.lang) for v in (f"{x:.6g}", f"{y:.6g}", "" if s is None else f"{s:.3g}"))))
        self.fit(quiet=True)
        self.steps.note()

    def _names(self):
        self.table.x_name, self.table.y_name = self.x_var.get().strip()[:60] or "x", self.y_var.get().strip()[:60] or "y"
        self.tree.heading("x", text=self.table.x_name)
        self.tree.heading("y", text=self.table.y_name)
        self._plot()

    def _model(self):
        self.table.model = self.models[self.model_box.current()]
        self.fit()

    def say(self, s, error=False):
        self.out.configure(state="normal")
        self.out.delete("1.0", "end")
        self.out.insert("1.0", s, "err" if error else ())
        self.out.configure(state="disabled")

    def _error(self, exc: M.MeasureError):
        msg = self.app.t(exc.key, **exc.kw)
        self.say(msg, error=True)
        return msg

    def add(self, x=None, y=None, s=None):
        """Add the row typed in the three boxes (or the values given); returns None or the message of the problem."""
        try:
            if x is None:
                x, y, s = M.number(self.e_x.get()), M.number(self.e_y.get()), M.number(self.e_s.get())
                if x is None or y is None:
                    raise M.MeasureError("m_need_xy")
            self.table.add(x, y, s)
        except M.MeasureError as exc:
            return self._error(exc)
        for e in (self.e_x, self.e_y):
            e.delete(0, "end")
        self.e_x.focus_set()
        self.refresh()
        return None

    def delete(self):
        rows = sorted((int(i) for i in self.tree.selection()), reverse=True)
        for i in rows:
            del self.table.rows[i]
        if rows:
            self.refresh()

    def clear(self):
        self.table.rows.clear()
        self.refresh()

    def paste(self, text=None):
        try:
            text = text if text is not None else self.win.clipboard_get()
        except tk.TclError:
            text = ""
        try:
            n = self.table.paste(text)
        except M.MeasureError as exc:
            return self._error(exc)
        self.refresh()
        self.app.say(self.app.t("m_pasted", n=n))
        return n

    # ------------------------------------------------------------------ fit and pictures
    def fit(self, quiet=False):
        pts = M.points(self.table.rows)
        self.result = None
        if not self.table.rows:
            self.say(self.app.t("m_empty"))
            self._plot()
            return None
        try:
            self.result = M.fit(pts, self.table.model)
        except M.MeasureError as exc:
            if quiet:
                self.say(self.app.t(exc.key, **exc.kw))
                self._plot()
                return None
            msg = self._error(exc)
            self._plot()
            return msg
        lines = [self.app.t("m_counts", r=len(self.table.rows), n=len(pts))] + M.summary(self.result, self.app.lang)
        self.say("\n".join(lines))
        self._plot()
        return self.result

    def _plot(self):
        p, t = self.app.pal, self.app.t
        pts = M.points(self.table.rows)
        if not pts:
            self.plot.blank()
            self.res_plot.blank()
            return
        x = np.array([q.x for q in pts])
        y = np.array([q.y for q in pts])
        err = np.array([q.s if q.s is not None else 0.0 for q in pts])
        series = [("points", x, y, p["accent"], t("m_points"), err)]
        f = self.result
        if f is not None:
            xs = np.linspace(x.min(), x.max(), 200)
            series.append(("line", xs, f.predict(xs), p["ok"], M.FORMULA[f.model]))
        self.plot.show(t("m_plot"), series, xlabel=self.table.x_name, ylabel=self.table.y_name)
        if f is not None:
            r = f.pulls if f.pulls is not None else f.residuals
            lab = t("m_pulls") if f.pulls is not None else t("m_resid")
            span = float(np.max(np.abs(r))) or 1.0
            self.res_plot.show(lab, [("line", [x.min(), x.max()], [0, 0], p["muted"], ""), ("points", f.x, r, p["accent"], lab, np.ones_like(r) if f.pulls is not None else np.zeros_like(r))],
                               xlabel=self.table.x_name, ylim=(-1.2 * max(span, 1.0 if f.pulls is not None else span), 1.2 * max(span, 1.0 if f.pulls is not None else span)))
        else:
            self.res_plot.blank()

    def alive(self) -> bool:
        try:
            return bool(self.win.winfo_exists())
        except tk.TclError:
            return False

    def close(self):
        try:
            self.win.destroy()
        except tk.TclError:
            pass
