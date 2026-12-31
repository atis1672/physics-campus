"""The research mode window (Experiment → Research mode): a sweep of the current experiment's settings with repeats, run in a
thread and written out by lab_common.research. Not modal: the laboratory window stays usable."""
from __future__ import annotations

import json
import queue
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, ttk

from lab_common import research as R
from lab_common.decimals import COMMA, shown, typed_list
from lab_common.version import __version__
from lab_common.textsize import fnt
from lab_common.widgets import icon_button


class ResearchWindow:
    def __init__(self, app):
        self.app, self.t = app, app.t
        pg = app.page
        self.key = (pg.key, getattr(pg, "kind", None))
        self.study = (app.STUDIES or {}).get(self.key)
        self.q, self.thread, self.flag, self.paths, self.rows = queue.Queue(), None, threading.Event(), None, []
        p = app.pal
        w = self.win = tk.Toplevel(app.root, bg=p["bg"])
        w.title(self.t("rs_title"))
        w.transient(app.root)
        w.bind("<Escape>", lambda _e: self.close())
        w.protocol("WM_DELETE_WINDOW", self.close)
        f = self.frame = tk.Frame(w, bg=p["bg"], padx=14, pady=12)
        f.pack(fill="both", expand=True)
        wrap = app.px(470)
        tk.Label(f, text=self.t("rs_note"), bg=p["bg"], fg=p["muted"], justify="left", wraplength=wrap).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 6))
        exp = app.t(f"k_{self.key[1]}") if self.key[1] else ""
        tk.Label(f, text=self.t("rs_experiment", p=app.t(pg.key), e=exp).rstrip(" ·"), bg=p["bg"], fg=p["ink"], font=fnt("TkDefaultFont", 10, "bold"),
                 justify="left", wraplength=wrap).grid(row=1, column=0, columnspan=4, sticky="w", pady=(0, 6))
        if self.study is None:
            tk.Label(f, text=self.t("rs_no_study"), bg=p["bg"], fg=p["warn"], justify="left", wraplength=wrap).grid(row=2, column=0, columnspan=4, sticky="w")
            ttk.Button(f, text=self.t("gd_close"), command=self.close).grid(row=3, column=3, sticky="e", pady=(10, 0))
            return
        i = 0 if app.lang == "tr" else 1
        d = self.study.defaults
        self.names = {k: self.study.labels.get(k, (k, k))[i] for k in self.study.numeric}
        self.none = self.t("rs_none")
        self.v = {k: tk.StringVar(master=w) for k in ("sweep", "start", "stop", "step", "series", "values", "repeats", "seed", "folder")}
        self.v["sweep"].set(self.names.get(d.get("field"), next(iter(self.names.values()))))
        for k in ("start", "stop", "step"):
            self.v[k].set(str(d.get(k, "")))
        self.v["series"].set(self.names.get(d.get("series"), self.none))
        self.v["values"].set(str(d.get("values", "")))
        self.v["repeats"].set(str(d.get("repeats", 1)))
        self.v["seed"].set(str(app.seed_var.get() if getattr(app, "seed_var", None) is not None and app.seed_var.get().strip().isdigit() else 1))
        wide = max(14, min(24, max(len(x) for x in self.names.values()) + 1))
        r = 2

        def label(text, row):
            tk.Label(f, text=self.t(text), bg=p["bg"], fg=p["ink"], anchor="w").grid(row=row, column=0, sticky="w", pady=2)
        label("rs_sweep", r)
        self.sweep_box = ttk.Combobox(f, textvariable=self.v["sweep"], values=list(self.names.values()), state="readonly", width=wide)
        self.sweep_box.grid(row=r, column=1, columnspan=3, sticky="w", padx=(8, 0), pady=2)
        r += 1
        label("rs_range", r)
        for c, k in enumerate(("start", "stop", "step"), 1):
            ttk.Entry(f, textvariable=self.v[k], width=8).grid(row=r, column=c, sticky="ew", padx=(8 if c == 1 else 4, 0), pady=2)
        r += 1
        label("rs_series", r)
        self.series_box = ttk.Combobox(f, textvariable=self.v["series"], values=[self.none] + list(self.names.values()), state="readonly", width=wide)
        self.series_box.grid(row=r, column=1, columnspan=3, sticky="w", padx=(8, 0), pady=2)
        r += 1
        label("rs_values", r)
        ttk.Entry(f, textvariable=self.v["values"], width=24).grid(row=r, column=1, columnspan=3, sticky="ew", padx=(8, 0), pady=2)
        r += 1
        label("rs_repeats", r)
        ttk.Entry(f, textvariable=self.v["repeats"], width=8).grid(row=r, column=1, sticky="ew", padx=(8, 0), pady=2)
        r += 1
        label("rs_seed", r)
        ttk.Entry(f, textvariable=self.v["seed"], width=8).grid(row=r, column=1, sticky="ew", padx=(8, 0), pady=2)
        r += 1
        label("rs_folder", r)
        ttk.Entry(f, textvariable=self.v["folder"], width=24).grid(row=r, column=1, columnspan=2, sticky="ew", padx=(8, 0), pady=2)
        icon_button(f, "folder", self.browse, text=self.t("rs_browse"), style="TButton").grid(row=r, column=3, sticky="ew", padx=(4, 0), pady=2)
        f.columnconfigure(1, weight=1)
        f.columnconfigure(2, weight=1)
        r += 1
        self.fixed = tk.Label(f, text="", bg=p["bg"], fg=p["muted"], justify="left", wraplength=wrap)
        self.fixed.grid(row=r, column=0, columnspan=4, sticky="w", pady=(6, 0))
        r += 1
        self.count = tk.Label(f, text="", bg=p["bg"], fg=p["muted"], justify="left", wraplength=wrap)
        self.count.grid(row=r, column=0, columnspan=4, sticky="w")
        r += 1
        self.bar = ttk.Progressbar(f, mode="determinate", maximum=1.0)
        self.bar.grid(row=r, column=0, columnspan=4, sticky="ew", pady=(6, 2))
        r += 1
        self.msg = tk.Label(f, text="", bg=p["bg"], fg=p["ink"], justify="left", wraplength=wrap)
        self.msg.grid(row=r, column=0, columnspan=4, sticky="w")
        r += 1
        self.out = tk.Text(f, height=6, width=60, bg=p["surface"], fg=p["ink"], relief="flat", wrap="word", padx=8, pady=6, font=fnt("TkDefaultFont", 9))
        self.out.grid(row=r, column=0, columnspan=4, sticky="nsew", pady=(4, 0))
        self.out.configure(state="disabled")
        f.rowconfigure(r, weight=1)
        r += 1
        row = tk.Frame(f, bg=p["bg"])
        row.grid(row=r, column=0, columnspan=4, sticky="ew", pady=(10, 0))
        icon_button(row, "open", self.open_input, text=self.t("rs_open"), style="TButton").pack(side="left")
        icon_button(row, "save", self.save_input, text=self.t("rs_save"), style="TButton").pack(side="left", padx=6)
        ttk.Button(row, text=self.t("gd_close"), command=self.close).pack(side="right")
        self.run_btn = icon_button(row, "play", self.toggle, text=self.t("rs_run"), style="Accent.TButton")
        self.run_btn.pack(side="right", padx=6)
        for var in self.v.values():
            var.trace_add("write", lambda *_a: self.refresh())
        self.refresh()

    # ----------------------------------------------------------------------------------------------- the study
    def field_of(self, name):
        return next((k for k, v in self.names.items() if v == name), None)

    def base_fields(self) -> dict:
        pg = self.app.page
        return {k: pg.get(k) for k in pg.vars if k != "kind"}

    def spec(self) -> dict:
        """The input file of what the window shows (raises ResearchError for what cannot be run)."""
        sw = self.field_of(self.v["sweep"].get())
        se = self.field_of(self.v["series"].get())
        try:
            sweep = {"field": sw, "start": float(self.v["start"].get().replace(",", ".")), "stop": float(self.v["stop"].get().replace(",", ".")),
                     "step": float(self.v["step"].get().replace(",", "."))}
            repeats, seed = int(self.v["repeats"].get()), int(self.v["seed"].get())
        except ValueError:
            raise R.ResearchError("from, to, step, repeats and seed must be numbers") from None
        if se == sw and se is not None:
            raise R.ResearchError("the series and the sweep must be different fields")
        fixed = {k: v for k, v in self.base_fields().items() if k not in (sw, se)}
        spec = {"lab": self.app.KEY, "page": self.key[0], "experiment": self.key[1], "fields": fixed, "sweep": sweep, "repeats": repeats, "seed": seed}
        if se is not None:
            vals = typed_list(self.v["values"].get(), self.app.lang)
            try:
                spec["series"] = {"field": se, "values": [float(x) if "." in x else int(x) for x in vals]}
            except ValueError:
                raise R.ResearchError("series values must be numbers") from None
        spec = R.complete(spec, self.study)
        R.check_spec(spec, self.study, self.base_fields())
        R.grid(spec)
        R.series_values(spec)
        return spec

    def refresh(self):
        if self.thread is not None:
            return
        try:
            spec = self.spec()
        except R.ResearchError as exc:
            self.count.configure(text=self.t("rs_bad", e=exc), fg=self.app.pal["err"])
            self.fixed.configure(text="")
            return
        self.count.configure(text=self.t("rs_points", n=len(R.points(spec))), fg=self.app.pal["muted"])
        shown_fields = [f"{self.shown_label(k)} = {self.shown_value(k, v)}" for k, v in spec["fields"].items()]
        extra = spec["sweep"].get("extra") or []
        if extra:
            shown_fields.append(self.t("rs_extra", f=self.shown_label(spec["sweep"]["field"]), x=", ".join(f"{float(v):.6g}" for v in extra)))
        self.fixed.configure(text=shown(", ".join(shown_fields), self.app.lang))

    def shown_label(self, k) -> str:
        lab = self.app.page.labels.get(k)
        return self.app.t(lab) if isinstance(lab, str) else self.names.get(k, k)

    def shown_value(self, k, v) -> str:
        return str(self.app.page.maps.get(k, {}).get(v, v))

    def browse(self):
        d = filedialog.askdirectory(parent=self.win)
        if d:
            self.v["folder"].set(d)

    def load(self, spec: dict) -> str:
        """Fill the window from an input file of this laboratory, tab and experiment; set the experiment's fields too."""
        if spec.get("lab") != self.app.KEY or spec.get("page") != self.key[0] or spec.get("experiment") != self.key[1]:
            raise R.ResearchError(self.t("rs_other_lab", x=f"{spec.get('lab')}/{spec.get('page')}/{spec.get('experiment')}"))
        pg = self.app.page
        for k, val in spec.get("fields", {}).items():
            if k not in pg.vars:
                raise R.ResearchError(f"unknown field: {k}")
            pg.put(k, str(val))
        sw = spec["sweep"]
        self.v["sweep"].set(self.names.get(sw["field"], sw["field"]))
        for k in ("start", "stop", "step"):
            if k in sw:
                self.v[k].set(str(sw[k]))
        se = spec.get("series")
        self.v["series"].set(self.names.get(se["field"], se["field"]) if se else self.none)
        self.v["values"].set(shown(("; " if self.app.lang in COMMA else ", ").join(str(x) for x in se["values"]), self.app.lang) if se else "")
        self.v["repeats"].set(str(spec.get("repeats", 1)))
        self.v["seed"].set(str(spec.get("seed", 1)))
        self.refresh()
        return "ok"

    def open_input(self, path=None):
        path = path or filedialog.askopenfilename(parent=self.win, filetypes=[("JSON", "*.json"), ("*", "*.*")])
        if not path:
            return None
        try:
            self.load(R.read_spec(path))
        except R.ResearchError as exc:
            self.msg.configure(text=str(exc), fg=self.app.pal["err"])
            return str(exc)
        self.msg.configure(text=Path(path).name, fg=self.app.pal["ink"])
        return "ok"

    def save_input(self, path=None):
        try:
            spec = self.spec()
        except R.ResearchError as exc:
            self.msg.configure(text=self.t("rs_bad", e=exc), fg=self.app.pal["err"])
            return None
        path = path or filedialog.asksaveasfilename(parent=self.win, defaultextension=".json", filetypes=[("JSON", "*.json")],
                                                    initialfile=f"{self.app.FILES}{self.key[0]}_study.json")
        if not path:
            return None
        Path(path).write_text(json.dumps({**spec, "format": R.FORMAT}, ensure_ascii=False, indent=2), encoding="utf-8")
        self.msg.configure(text=self.t("saved", f=path), fg=self.app.pal["ink"])
        return path

    def toggle(self):
        if self.thread is not None:
            self.flag.set()
            return None
        return self.run()

    def run(self):
        try:
            spec = self.spec()
        except R.ResearchError as exc:
            self.msg.configure(text=self.t("rs_bad", e=exc), fg=self.app.pal["err"])
            return None
        folder = self.v["folder"].get().strip()
        if not folder:
            self.msg.configure(text=self.t("rs_no_folder"), fg=self.app.pal["err"])
            return None
        app, study, lang = self.app, self.study, self.app.lang
        base = self.base_fields()
        meta = R.meta_for("Physics Campus", __version__, app._lab_names().get(app.KEY, app.NAME), app.t(self.key[0]),
                          app.t(f"k_{self.key[1]}") if self.key[1] else "", study, spec, lang, base)
        self.flag = threading.Event()
        flag, q = self.flag, self.q

        def work():
            try:
                rows = R.run(spec, study, base, progress=lambda k, n, row: q.put(("progress", (k, n, row))), stopped=flag.is_set)
                paths = R.write(folder, spec, rows, study, lang, meta) if rows else {}
                q.put(("done", (rows, paths, flag.is_set())))
            except Exception as exc:                                      # shown in the window, the laboratory goes on
                q.put(("error", f"{type(exc).__name__}: {exc}"))
        self.paths, self.rows = None, []
        self.bar.configure(value=0)
        self.run_btn.configure(text=self.t("rs_stop"))
        self.msg.configure(text=self.t("rs_points", n=len(R.points(spec))), fg=self.app.pal["ink"])
        self.spec_running = spec
        self.thread = threading.Thread(target=work, daemon=True)
        self.thread.start()
        self.win.after(100, self.poll)
        return spec

    def poll(self):
        try:
            while True:
                kind, data = self.q.get_nowait()
                if kind == "progress":
                    k, n, row = data
                    self.bar.configure(value=k / n)
                    sw = self.spec_running["sweep"]["field"]
                    self.msg.configure(text=self.t("rs_progress", k=k, n=n, f=self.names.get(sw, sw), x=R._num(row["x"])), fg=self.app.pal["ink"])
                elif kind == "done":
                    rows, paths, stopped = data
                    self.rows, self.paths, self.thread = rows, paths, None
                    self.run_btn.configure(text=self.t("rs_run"))
                    folder = self.v["folder"].get().strip()
                    self.msg.configure(text=self.t("rs_stopped" if stopped else "rs_done", n=len(rows), f=folder), fg=self.app.pal["ink"])
                    text = ""
                    if paths and "methods" in paths:
                        parts = Path(paths["methods"]).read_text(encoding="utf-8").split("\n## ")
                        heads = ("Çözümleme", "Analysis")
                        text = "\n".join(next((x.split("\n", 1)[1].strip() for x in parts if x.startswith(heads)), "").splitlines())
                        text += ("\n\n" if text else "") + ", ".join(Path(p).name for p in paths.values())
                    self._show(text)
                    return
                elif kind == "error":
                    self.thread = None
                    self.run_btn.configure(text=self.t("rs_run"))
                    self.msg.configure(text=self.t("error", e=data), fg=self.app.pal["err"])
                    return
        except queue.Empty:
            pass
        if self.alive():
            self.win.after(100, self.poll)

    def _show(self, text):
        self.out.configure(state="normal")
        self.out.delete("1.0", "end")
        self.out.insert("1.0", text)
        self.out.configure(state="disabled")

    def alive(self) -> bool:
        try:
            return bool(self.win.winfo_exists())
        except tk.TclError:
            return False

    def close(self):
        self.flag.set()
        if self.thread is not None:
            self.thread.join(timeout=10)
        if self.alive():
            self.win.destroy()
        self.app.research = None
