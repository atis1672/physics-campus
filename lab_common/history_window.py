"""The run history beside a laboratory (Experiment → Run history, Ctrl+G): the runs kept, one of them shown again in the
laboratory window, two or three drawn over each other with their difference. Not modal. Everything is computed in
lab_common.history; here it is only shown."""
from __future__ import annotations

import tkinter as tk
from tkinter import filedialog, ttk

import numpy as np

from lab_common import history as H
from lab_common.decimals import shown
from lab_common import theme
from lab_common.page import C1, C2, C3
from lab_common.view3d import Plot
from lab_common.textsize import fnt
from lab_common.widgets import icon_button

LETTERS = "ABC"
COLOURS = (C1, C2, C3)


class HistoryWindow:
    def __init__(self, app):
        self.app, self.t = app, app.t
        self.log = app.runlog
        self.rows: list[H.Run] = []
        self.picked: list[H.Run] = []          # the selected runs, the oldest first: A, B, C
        self.graphs: list = []                 # their graphs (arguments of Plot.show)
        self.messages: list[str] = []
        self.error = False
        p, t = app.pal, app.t
        self.win = w = tk.Toplevel(app.root, bg=p["bg"])
        w.title(t("hs_title"))
        w.transient(app.root)
        wide, high = min(app.px(940), w.winfo_screenwidth() - 24), min(app.px(640), w.winfo_screenheight() - 90)
        w.geometry(f"{wide}x{high}")
        w.minsize(min(app.px(640), wide), min(app.px(460), high))
        w.bind("<Escape>", lambda _e: self.close())
        w.protocol("WM_DELETE_WINDOW", self.close)

        bottom = tk.Frame(w, bg=p["bg"])
        bottom.pack(side="bottom", fill="x", padx=10, pady=(4, 10))
        self.back_btn = icon_button(bottom, "undo", lambda: app.guard(self.back), text=t("hs_back_btn"), style="TButton")
        self.back_btn.pack(side="left")
        self.csv_btn = icon_button(bottom, "save", lambda: app.guard(self.save_csv), text=t("hs_csv"), style="TButton")
        self.csv_btn.pack(side="left", padx=6)
        self.del_btn = icon_button(bottom, "delete", lambda: app.guard(self.delete), text=t("hs_delete"), style="TButton")
        self.del_btn.pack(side="left")
        ttk.Button(bottom, text=t("gd_close"), command=self.close).pack(side="right")
        self.note = tk.Label(w, bg=p["bg"], fg=p["muted"], anchor="w", justify="left", font=fnt(theme.FONT, 9))
        self.note.pack(side="bottom", fill="x", padx=10)
        self.note.bind("<Configure>", lambda e: self.note.configure(wraplength=max(e.width - 4, 100)))

        top = tk.Frame(w, bg=p["bg"])
        top.pack(side="top", fill="x", padx=10, pady=(10, 4))
        self.only = tk.BooleanVar(master=w, value=True)
        for v, k in ((True, "hs_this_tab"), (False, "hs_all_tabs")):
            ttk.Radiobutton(top, text=t(k), variable=self.only, value=v, command=self.refresh).pack(side="left", padx=(0, 10))
        self.hint = tk.Label(top, text=t("hs_hint"), bg=p["bg"], fg=p["muted"], anchor="e", font=fnt(theme.FONT, 9))
        self.hint.pack(side="right")

        box = tk.Frame(w, bg=p["bg"])
        box.pack(side="top", fill="both", expand=True, padx=10)
        cols = ("mark", "time", "run", "set", "seed", "dur", "status")
        self.tree = ttk.Treeview(box, columns=cols, show="headings", selectmode="extended", height=6)
        for c, k, wd, grow in (("mark", "", 26, False), ("time", "hs_c_time", 118, False), ("run", "hs_c_run", 150, True), ("set", "hs_c_set", 200, True),
                               ("seed", "hs_c_seed", 70, False), ("dur", "hs_c_dur", 70, False), ("status", "hs_c_status", 90, False)):
            self.tree.heading(c, text=t(k) if k else "")
            self.tree.column(c, width=app.px(wd), minwidth=app.px(min(wd, 60)), stretch=grow, anchor="e" if c in ("seed", "dur") else "center" if c == "mark" else "w")
        bar = ttk.Scrollbar(box, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", lambda _e: app.guard(self.select))
        self.tree.bind("<Double-Button-1>", lambda e: app.guard(self.back) if self.tree.identify_row(e.y) else None)
        self.tree.bind("<Delete>", lambda _e: app.guard(self.delete))

        lower = tk.Frame(w, bg=p["bg"])
        lower.pack(side="top", fill="both", expand=True, padx=10, pady=(6, 0))
        pick = tk.Frame(lower, bg=p["bg"])
        pick.pack(fill="x")
        self.boxes = {}
        for k, wd in (("graph", 24), ("curve", 20), ("ref", 4)):
            tk.Label(pick, text=t("hs_" + k), bg=p["bg"], fg=p["ink"]).pack(side="left", padx=(0, 4))
            b = self.boxes[k] = ttk.Combobox(pick, state="readonly", width=wd)
            b.bind("<<ComboboxSelected>>", lambda _e, k=k: app.guard(self.chosen, k))
            b.pack(side="left", padx=(0, 10))
        pair = tk.Frame(lower, bg=p["bg"])
        pair.pack(fill="both", expand=True, pady=(4, 4))
        self.plot, self.diff = Plot(pair, p), Plot(pair, p)
        for i, g in enumerate((self.plot, self.diff)):
            g.lang = app.lang
            g.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 6, 0))
            pair.columnconfigure(i, weight=1, uniform="g")
        pair.rowconfigure(0, weight=1)
        self.out = tk.Text(lower, height=5, width=1, bg=p["surface"], fg=p["ink"], relief="flat", bd=0, wrap="word", padx=8, pady=6, font="TkDefaultFont",
                           highlightbackground=p["line"], highlightthickness=1, state="disabled")
        self.out.tag_configure("warn", foreground=p["warn"])
        self.out.pack(fill="x")
        self.refresh()
        if self.rows:                                      # the last run is the one of interest
            self.tree.selection_set(self.rows[0].job_id)

    # ------------------------------------------------------------------ list
    def seconds(self, s) -> str:
        if s is None:
            return ""
        return self.t("hs_minutes", m=int(s) // 60, s=int(s) % 60) if s >= 60 else self.t("hs_seconds", s=f"{s:.3g}")

    def status(self, r: H.Run) -> str:
        if r.newer:
            return self.t("hs_s_newer")
        if r.status in ("running", "queued") and (self.log.run is None or r.job_id != self.log.run.job_id):
            return self.t("hs_s_lost")                      # the program ended during the run (or another window has it)
        return self.t("hs_s_" + r.status) if r.status in H.STATUSES else r.status

    def refresh(self):
        """Read the runs again; what was selected stays selected."""
        keep = set(self.tree.selection())
        h = self.log.history
        runs = h.runs()
        self.rows = [r for r in runs if not self.only.get() or r.page_key == self.app.page.key]
        varies = {}
        for r in self.rows:                                # among the runs of one experiment: which settings are not always the same
            varies.setdefault(r.group, []).append(r)
        varies = {g: [k for k in dict.fromkeys(k for r in rr for k in r.fields()) if len({r.fields().get(k) for r in rr}) > 1] for g, rr in varies.items()}
        self.tree.delete(*self.tree.get_children())
        for r in self.rows:
            d = H.when(r.created_at)
            sets = ", ".join(f"{r.labels[k][0]}: {r.labels[k][1]}" if k in r.labels else f"{k}: {r.fields()[k]}" for k in varies[r.group] if k in r.fields())
            name = r.title.split(" · ", 1)[-1] if self.only.get() else r.title       # the tab is known when only its runs are listed
            self.tree.insert("", "end", iid=r.job_id, values=("", d.strftime("%d.%m. %H:%M:%S") if d else "", shown(name, self.app.lang), shown(sets, self.app.lang), "" if r.seed is None else r.seed,
                                                              self.seconds(r.duration_s), self.status(r)))
        note = [self.t("hs_kept", n=h.keep)] if self.rows else [self.t("hs_empty")]
        if h.unreadable:
            note.append(self.t("hs_unreadable", n=h.unreadable))
        if h.unsaved:
            note.append(self.t("hs_unsaved", e=h.problem))
        self.note.configure(text=" ".join(note), fg=self.app.pal["warn"] if h.unsaved else self.app.pal["muted"])
        keep = [i for i in keep if self.tree.exists(i)]
        if keep:
            self.tree.selection_set(keep)
        self.select()

    def select(self):
        ids = set(self.tree.selection())
        runs = [r for r in reversed(self.rows) if r.job_id in ids]
        same = [r.job_id for r in runs] == [r.job_id for r in self.picked] and [r.status for r in runs] == [r.status for r in self.picked]
        self.picked = runs
        for r in self.rows:
            self.tree.set(r.job_id, "mark", LETTERS[runs.index(r)] if r in runs and 1 < len(runs) <= 3 else "")
        one = runs[0] if len(runs) == 1 else None
        self.back_btn.configure(state="normal" if one is not None and not one.newer else "disabled")
        self.csv_btn.configure(state="normal" if one is not None and (one.artifacts.get("data") or "data" in one.memory) else "disabled")
        self.del_btn.configure(state="normal" if any(not r.newer for r in runs) else "disabled")
        if not same or not runs:
            self.graphs = [self.log.history.graphs(r, self.log.colours()) for r in runs[:3]]
            self.fill_boxes()
        self.draw()

    def fill_boxes(self):
        first = next((g for g in self.graphs if g is not None), None) or []
        self.index = [i for i, g in enumerate(first) if g is not None]
        self.boxes["graph"].configure(values=[shown(first[i]["title"], self.app.lang) or self.t("hs_graph_n", n=i + 1) for i in self.index])
        self.boxes["ref"].configure(values=list(LETTERS[: len(self.picked)]) if 1 < len(self.picked) <= 3 else [])
        for k in ("graph", "ref"):
            if self.boxes[k].cget("values"):
                self.boxes[k].current(0)
            else:
                self.boxes[k].set("")
        self.fill_curves()

    def fill_curves(self):
        g = self.graph_of(0)
        names = [shown(q[4], self.app.lang) or self.t("hs_curve_n", n=i + 1) for i, q in enumerate(g["series"])] if g else []
        self.boxes["curve"].configure(values=names + [self.t("hs_all_curves")] if len(names) > 1 else names)
        if names:
            self.boxes["curve"].current(len(names) if len(self.picked) == 1 and len(names) > 1 else 0)     # one run: the graph as it was
        else:
            self.boxes["curve"].set("")

    def graph_of(self, run: int):
        i = self.boxes["graph"].current()
        g = self.graphs[run] if run < len(self.graphs) else None
        return g[self.index[i]] if g is not None and 0 <= i < len(self.index) and self.index[i] < len(g) else None

    def chosen(self, box):
        if box == "graph":
            self.fill_curves()
        self.draw()

    # ------------------------------------------------------------------ pictures
    def say(self, lines, error=False):
        self.messages, self.error = lines, error
        self.out.configure(state="normal")
        self.out.delete("1.0", "end")
        lines = [shown(s, self.app.lang) for s in lines]
        self.out.insert("1.0", "\n".join(lines), "warn" if error else ())
        self.out.configure(state="disabled")

    def draw(self):
        self.diff.blank()
        if len(self.picked) > 1:
            self.plot.grid_configure(columnspan=1)
            self.diff.grid()
        else:                                              # one run needs no second graph
            self.diff.grid_remove()
            self.plot.grid_configure(columnspan=2)
        self.boxes["ref"].configure(state="readonly" if 1 < len(self.picked) <= 3 else "disabled")
        runs = self.picked
        if not runs:
            self.plot.blank()
            return self.say([self.t("hs_hint") if self.rows else self.t("hs_empty")])
        if len(runs) == 1:
            return self.draw_one(runs[0])
        try:
            if len(runs) > 3:
                raise H.CompareError("hs_too_many")
            if any(r.newer for r in runs):
                raise H.CompareError("hs_newer", v=max(r.schema for r in runs), n=H.SCHEMA)
            if len({r.group for r in runs}) > 1:
                raise H.CompareError("hs_no_group")
            i = self.boxes["graph"].current()
            H.comparable(self.graphs, self.index[i] if 0 <= i < len(self.index) else -1)
        except H.CompareError as exc:
            self.plot.blank()
            return self.say([self.t(exc.key, **exc.kw)], error=True)
        self.draw_over(runs, [self.graph_of(k) for k in range(len(runs))])

    def draw_one(self, r):
        g = self.graph_of(0)
        lines = [f"{r.title} · {self.status(r)}" + (f" · {self.t('hs_seed')} {r.seed}" if r.seed is not None else "")]
        if r.newer:
            lines.append(self.t("hs_newer", v=r.schema, n=H.SCHEMA))
        elif g is None:
            lines.append(self.t("hs_no_result"))
        if r.error:
            lines.append(r.error)
        if g is None:
            self.plot.blank()
        else:
            c = self.boxes["curve"].current()
            self.plot.show(**{**g, "series": [g["series"][c]] if c < len(g["series"]) else g["series"]})
        text = self.log.history.text(r, "info")
        self.say(lines + ([text] if text else []), error=r.newer or bool(r.error))

    def draw_over(self, runs, graphs):
        t, ref = self.t, max(self.boxes["ref"].current(), 0)
        c = self.boxes["curve"].current()
        n = min(len(g["series"]) for g in graphs)
        everything = c >= len(graphs[0]["series"])
        which = range(n) if everything else [c] if c < n else []
        a = graphs[0]
        ser = []
        for i in which:
            names = [g["series"][i][4] for g in graphs]
            for k, g in enumerate(graphs):                  # a curve that is named after a setting has another name in each run
                q = H.outline(g["series"][i])
                name = f"{LETTERS[k]}: {q[4]}" if q[4] and (everything or len(set(names)) > 1) else LETTERS[k]
                ser.append((q[0], q[1], q[2], COLOURS[k], name if i == which[0] or everything and q[4] else "", *q[5:]))
        lims = {k: None if any(g[k] is None for g in graphs) else (min(g[k][0] for g in graphs), max(g[k][1] for g in graphs)) for k in ("xlim", "ylim")}
        title = a["title"] if len({g["title"] for g in graphs}) == 1 else " / ".join(dict.fromkeys(g["title"] for g in graphs))
        self.plot.show(title, ser, a["xlabel"], a["ylabel"], a["logx"], a["logy"], xticks=a["xticks"], **lims)
        diffs = H.differing(runs)
        lines = [t("hs_differ") + " (" + ", ".join(LETTERS[: len(runs)]) + "): " + "; ".join(f"{t('hs_seed') if lab == '@seed' else lab}: {' / '.join(v)}" for lab, v in diffs)
                 if diffs else t("hs_same_settings")]
        cut = [f"{LETTERS[k]} {self.status(r)}" for k, r in enumerate(runs) if r.status != "done"]
        if cut:
            lines.append("; ".join(cut) + ".")
        if everything or not len(which):
            return self.say(lines + [t("hs_d_choose")])
        out, errs = [], False
        for k, g in enumerate(graphs):
            if k == ref:
                continue
            what = f"{LETTERS[k]} − {LETTERS[ref]}"
            try:
                d = H.difference(graphs[ref]["series"][c], g["series"][c])
            except H.CompareError as exc:
                lines.append(t("hs_no", a=what, e=t(exc.key, **exc.kw)))
                continue
            if graphs[ref]["series"][c][0] == "bars":       # drawn over the bars it belongs to
                e = np.asarray(graphs[ref]["series"][c][1], float)
                out.append(H.outline(("bars", e, d.d, COLOURS[k], what)))
            elif d.err is not None:
                out.append(("points", d.x, d.d, COLOURS[k], what, d.err))
                errs = True
            else:
                out.append((graphs[ref]["series"][c][0], d.x, d.d, COLOURS[k], what))
            lines.append(t("hs_d_interp", a=what, r=LETTERS[ref], n=len(d.x), lo=f"{d.lo:.6g}", hi=f"{d.hi:.6g}") if d.interpolated else t("hs_d_same", a=what, n=len(d.x)))
        if errs:
            lines.append(t("hs_d_err"))
        if out and graphs[0]["series"][c][0] == "bars":
            lines.append(t("hs_d_bars", s=" / ".join(f"{float(np.nansum(np.asarray(g['series'][c][2], float))):.6g}" for g in graphs)))
        if out:
            x = np.concatenate([np.asarray(q[1], float) for q in out])
            v = np.concatenate([np.asarray(q[2], float) for q in out] + [[0.0]])
            v = v[np.isfinite(v)]
            pad = 0.08 * (float(np.ptp(v)) or 2.0 * max(abs(float(v[0])), 1.0))
            zero = ("line", [float(x.min()), float(x.max())], [0.0, 0.0], self.app.pal["muted"], "")
            top = max([float(np.nanmax(np.asarray(q[5], float))) for q in out if len(q) > 5] or [0.0])
            self.diff.show(t("hs_diff", a=", ".join(q[4] for q in out)), [zero] + out, a["xlabel"], a["ylabel"], a["logx"], False, xlim=lims["xlim"],
                           ylim=(float(v.min()) - pad - top, float(v.max()) + pad + top), xticks=a["xticks"])
        self.say(lines)

    # ------------------------------------------------------------------ buttons
    def back(self):
        if len(self.picked) == 1:
            r = self.picked[0]
            msg = self.log.show(r)
            if self.alive():
                self.refresh()
            return msg
        return None

    def save_csv(self, path=None):
        r = self.picked[0] if len(self.picked) == 1 else None
        text = None if r is None else self.log.history.text(r, "data")
        if text is None:
            return None
        path = path or filedialog.asksaveasfilename(parent=self.win, defaultextension=".csv", initialfile=f"{self.app.FILES}{r.page_key}_{r.job_id}.csv", filetypes=[("CSV", "*.csv")])
        if not path:
            return None
        try:
            with open(path, "w", newline="", encoding="utf-8") as fh:
                fh.write(text)
        except OSError as exc:
            self.app.say(self.t("error", e=exc), error=True)
            return None
        self.app.say(self.t("saved", f=path))
        return path

    def delete(self):
        for r in self.picked:
            if self.log.run is None or r.job_id != self.log.run.job_id:
                self.log.history.delete(r)
        self.refresh()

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
