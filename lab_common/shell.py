"""The window that every laboratory of the family uses (see LabApp)."""
from __future__ import annotations

import os
import queue
import sys
import tempfile
import threading
import time
import tkinter as tk
import traceback
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import numpy as np

from lab_common import edit_actions, palette
from lab_common.decimals import shown
from lab_common import experiment as EX
from lab_common import report as RP
from lab_common import textsize, theme, window
from lab_common.history import table_text
from lab_common.plotview import to_table
from lab_common.runlog import RunLog
from lab_common.settings import read_settings, save_language, shared_language, write_settings
from lab_common.textsize import fnt
from lab_common.undo import FormUndo
from lab_common.view3d import Plot, View3D
from lab_common.widgets import FormScroll, Tooltip, icon_button


class LabApp:
    """The window of a laboratory: menus, one row of buttons, tabs, a form and results on the left, the picture and three graphs
    (the parts around the experiment are in lab_common.window). A laboratory gives the names below, its texts and its command words."""
    NAME = "Laboratory"                       # in the title of saved files and of error messages
    ICON = "physics-campus"                   # assets/icons/<ICON>-icon-*.png and <ICON>.ico
    FILES = "lab_"                            # start of the names of saved files
    KEY = ""                                  # key of the laboratory in campus.labs.LABS, written into experiment files
    USES_SEED = False                         # pages that draw random numbers show the seed (Page.uses_seed)
    GUIDED: tuple = ()                        # lab_common.guided.Guided, at least one per tab
    PAGES: dict = {}                          # key -> class of the page, in the order of the tabs
    GROUPS: tuple = ()                        # ((text key, (page keys...)), ...): the tab row shows one group at a time
    SOURCES: dict = {}                        # key of a page -> data and method sources it uses (for the report)
    CATALOG = None                            # module with entries(text, lang) -> [lab_common.catalog.Entry] (Catalogue window)
    THEORY = None                             # module with TOPICS: page key -> (Turkish, English) background texts (Help, F1)
    FLUKA = False                             # File → FLUKA (optional): write an input from a tab with fluka_setup(), read FLUKA results
    STUDIES: dict = {}                        # (page key, experiment) -> lab_common.research.Study: what research mode offers
    OWN_MATERIALS = False                     # the catalogue can take the user's own materials
    RECENT = 8                                # files in File → Recent files
    CLOSE_WAIT = 10.0                         # seconds the window waits, saying so, for a calculation to stop when it is closed
    HELP = ("", "")                           # Turkish, English
    commands = None                           # module with parse(sentence) and vocabulary(language)

    def text(self, key, **kw) -> str:         # texts of the laboratory
        raise NotImplementedError

    def route(self, d: dict) -> str | None:   # the page that a command without a page name belongs to
        return None

    def also(self, act, val) -> None: ...     # actions of a command that only this laboratory knows

    def describe(self, act, val) -> str:
        return f"{act}={val:g}" if isinstance(val, float) else f"{act}={val}" if val is not None else act

    def __init__(self, root, page: str | None = None):
        self.root = root
        self.q: queue.Queue = queue.Queue()
        self.job, self.stop_flag = 0, threading.Event()
        self.worker = None
        self.speed, self._clicked, self.recorder, self._rec = 1.0, 0.0, None, None
        self.failed = None                    # the last unexpected error, for the self-test
        self.last_in = {}                     # the page last open in each tab group
        self.lang = shared_language()
        self.page = None
        self._after = None
        # these are kept through a change of language, which builds the window again
        self.seed_var = tk.StringVar(master=root)
        self.seed_auto = tk.BooleanVar(master=root, value=True)
        self.glow_var, self.spin_var, self.sound_var, self.full_var = (tk.BooleanVar(master=root, value=v) for v in (True, False, False, False))
        self.lang_var, self.theme_var, self.lab_var = (tk.StringVar(master=root) for _ in range(3))
        for v in (self.seed_var, self.seed_auto):
            v.trace_add("write", lambda *_a: self.undo.look())
        self.undo = FormUndo(self)                         # the settings of each tab, step by step (Edit → Undo)
        self.more_open: dict = {}                          # tab -> its rarely used settings are shown
        self.palette = None                                # the open command palette
        self.last_seed = None                              # the seed of the last run, for the data file
        self.guide = None                                  # the open GuidedWindow
        self.current_file = None                           # the experiment file last opened or saved (File → Save writes it again)
        self.catalog = None                                # the open CatalogWindow
        self.saved_rows: dict = {}                         # page -> its readings as they are in a file
        self.tables = {}                                   # page -> lab_common.measure.Table, the student's readings
        self.predictions = {}                              # guided key -> {"text", "at"}: written before the result was shown
        self.student = None                                # lab_common.student.Student, or None
        self.measure = None                                # the open MeasureWindow
        self.dialog = None                                 # the open student or answer key dialog
        self.runs_window = None                            # the open HistoryWindow
        self.runlog = RunLog(self)                         # the run that goes on, and the runs kept (Experiment → Run history)
        self.load_own_materials()
        try:
            from lab_common.icon import apply_app_icon
            apply_app_icon(root, self.ICON)
        except Exception:
            pass
        root.minsize(900, 600)
        w, h = min(1320, root.winfo_screenwidth() - 40), min(840, root.winfo_screenheight() - 90)
        root.geometry(self.place_before() or f"{w}x{h}+15+10")
        root.protocol("WM_DELETE_WINDOW", self.ask_close)
        root.bind("<<TextSize>>", lambda _e: self._text_size(), add="+")
        root.bind("<Control-space>", lambda _e: (self.listen(), "break")[1])
        root.bind("<F1>", lambda _e: (self.help(), "break")[1])
        for seq in ("<Control-Shift-K>", "<Control-Shift-k>"):
            root.bind(seq, lambda _e: (self.open_catalog(), "break")[1])
        root.bind("<F5>", lambda _e: (self.start(), "break")[1])
        root.bind("<Shift-F5>", lambda _e: (self.stop(), "break")[1])
        root.bind("<Control-s>", lambda _e: (self.save(), "break")[1])
        root.bind("<Control-Shift-S>", lambda _e: (self.save_experiment(), "break")[1])
        root.bind("<Control-o>", lambda _e: (self.open_experiment(), "break")[1])
        root.bind("<Control-n>", lambda _e: (self.ask_new(), "break")[1])
        for k in ("m", "M"):
            root.bind(f"<Control-{k}>", lambda _e: (self.open_measure(), "break")[1])
        for k in ("g", "G"):
            root.bind(f"<Control-{k}>", lambda _e: (self.open_history(), "break")[1])
        for k, f in (("S", self.save), ("O", self.open_experiment), ("N", self.ask_new)):     # the same with Caps Lock on
            root.bind(f"<Control-{k}>", lambda _e, f=f: (f(), "break")[1])
        palette.install(self)
        edit_actions.provide(root, self.undo)
        self.build(page if page in self.PAGES else next(iter(self.PAGES)))
        self._last = time.time()
        self.loop()

    def t(self, key, **kw):
        return self.text(key, **kw)

    # ------------------------------------------------------------------ layout
    def build(self, page):
        root = self.root
        for w in root.winfo_children():
            w.destroy()
        self.pal = p = dict(theme.palette())
        theme.apply_ttk(root, p)
        root.configure(bg=p["bg"])
        self.show_title()
        self.ui = max(1.0, float(root.tk.call("tk", "scaling")) / 1.3333)    # 1 at 100 %, 1.25 at 125 %: fixed widths follow the scaling
        self.page = None
        window.menus(self)
        window.bar(self)
        window.tabs(self)
        window.status_line(self)

        body = tk.Frame(root, bg=p["bg"])
        body.pack(fill="both", expand=True, padx=8)
        self.side = tk.Frame(body, bg=p["bg"], width=self.side_width())
        self.side.pack(side="left", fill="y", padx=(0, 8))
        self.side.pack_propagate(False)
        self.form = FormScroll(self.side, p["bg"], room=lambda: textsize.px(self.px(132)))
        self.form.pack(fill="x")
        self.seed_row = tk.Frame(self.form.body, bg=p["bg"])
        tk.Label(self.seed_row, text=self.t("seed_short"), bg=p["bg"], fg=p["ink"], anchor="w").grid(row=0, column=0, sticky="w", padx=(2, 0))
        self.seed_entry = ttk.Entry(self.seed_row, textvariable=self.seed_var, width=7)
        self.seed_entry.grid(row=0, column=1, sticky="ew", padx=(6, 0))
        self.seed_entry.bind("<Key>", lambda _e: self.seed_auto.set(False) if _e.char.isdigit() else None)
        Tooltip(self.seed_entry, self.t("tip_seed"))
        ttk.Checkbutton(self.seed_row, text=self.t("seed_new"), variable=self.seed_auto).grid(row=0, column=2, sticky="e", padx=(8, 0))
        self.seed_row.columnconfigure(1, weight=1)
        self.left = tk.Frame(self.form.body, bg=p["bg"])
        self.left.pack(fill="x")
        # a text box, so that long results can be scrolled with the wheel and copied
        self.info_box = tk.Text(self.side, bg=p["surface"], fg=p["ink"], wrap="word", width=1, height=1, padx=8, pady=6, bd=0, relief="flat", font="TkDefaultFont", cursor="arrow",
                                state="disabled", highlightbackground=p["line"], highlightcolor=p["line"], highlightthickness=1)
        self.info_box.pack(fill="both", expand=True, pady=(8, 0))

        right = tk.Frame(body, bg=p["bg"])
        right.pack(side="left", fill="both", expand=True)
        graphs = tk.Frame(right, bg=p["bg"])
        graphs.pack(side="bottom", fill="x", pady=(6, 0))
        graphs.rowconfigure(0, weight=1)
        self.graphs, self.big_graph = graphs, None
        self.plots = [Plot(graphs, p) for _ in range(3)]
        for i, g in enumerate(self.plots):
            g.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 6, 0))
            graphs.columnconfigure(i, weight=1, uniform="g")
            g.lang, g.on_send = self.lang, lambda hit, g=g: self.guard(to_table, self, g, hit)
            g.on_big = self.enlarge_graph
        root.bind("<Escape>", lambda _e: self.enlarge_graph(None))
        bar = tk.Frame(right, bg=p["bg"])
        bar.pack(side="bottom", fill="x", pady=(4, 0))
        self.play_bar = bar
        icon_button(bar, "rotate", self.replay, text=self.t("replay"), tip=self.t("tip_replay")).pack(side="left")
        self.slider = tk.Scale(bar, from_=0, to=1000, orient="horizontal", showvalue=0, bg=p["accent"], troughcolor=p["line"], activebackground=p["accent"], highlightthickness=0, bd=0,
                               sliderrelief="flat", sliderlength=16, width=11)
        self.slider.pack(side="left", fill="x", expand=True, padx=8)
        Tooltip(self.slider, self.t("tip_slider"))
        for ev in ("<ButtonPress-1>", "<B1-Motion>"):
            self.slider.bind(ev, self._slide)
        tk.Label(bar, text=self.t("speed"), bg=p["bg"], fg=p["muted"]).pack(side="left")
        self.speed_box = ttk.Combobox(bar, values=["¼×", "½×", "1×", "2×", "4×", "10×", "50×"], width=4, state="readonly")
        self.speed_box.pack(side="left", padx=4)
        self.speed_box.bind("<<ComboboxSelected>>", lambda _e: self.set_speed([0.25, 0.5, 1, 2, 4, 10, 50][self.speed_box.current()]))
        icon_button(bar, "fit", lambda: self.view.fit(), text=self.t("fit"), tip=self.t("tip_fit")).pack(side="left", padx=(4, 0))
        self.view = View3D(right)
        self.view.on_pick = lambda x, y: self.page.pick(x, y)
        self.view.pack(fill="both", expand=True)
        self.view.glow = self.glow_var.get()
        self.set_speed(self.speed)
        self.pages = {k: c(self) for k, c in self.PAGES.items()}
        self.undo.built()
        self.show_page(page)

    def enlarge_graph(self, g):
        """One graph in the place of the 3D view and of the other two, or (the same graph again, or None) all back as they were.
        It is the same widget, so a running animation goes on in it and its zoom and picked point stay."""
        if g is self.big_graph:
            g = None
        if g is None and self.big_graph is None:
            return
        self.big_graph = g
        for i, q in enumerate(self.plots):
            q.big = q is g
            if g is None or q is g:
                q.grid()
            else:
                q.grid_remove()
            on = g is None or q is g
            self.graphs.columnconfigure(i, weight=1 if on else 0, uniform="g" if g is None else "")
            q.grid_configure(padx=(6 if g is None and i else 0, 0)) if on else None
        if g is None:
            self.graphs.pack_configure(fill="x", expand=False)
            self.view.pack(fill="both", expand=True)
        else:
            self.view.pack_forget()
            self.graphs.pack_configure(fill="both", expand=True)
            g.redraw()

    def show_page(self, key):
        self.stop(quiet=True)
        self.enlarge_graph(None)
        if self.page is not None:
            self.page.frame.pack_forget()
            self.page.show_safety(False)
        self.page = self.pages[key]
        self.page.show_safety(True)
        self.page.frame.pack(fill="x")
        self.form.canvas.yview_moveto(0)
        self.page.ask_fit()      # the text size may have changed while another tab was open
        window.show_tab(self, key)
        for g in self.plots:
            g.spec = None
            g.delete("all")
        self.set_info(self.t(key + "_d") + "\n\n" + self.t("ready"))
        self.page.reset()
        self.page.scene()
        self.page.opened()
        if self.guided_for(key):
            self.say(self.t("gd_hint"))                  # the results of the page soon fill the info box; the status line keeps it
        self.seed_shown()
        self.view.draw()
        self.undo.opened(key)

    # ------------------------------------------------------------ random seed
    def seed_shown(self):
        """Show the seed row only on pages (and experiments of a page) that draw random numbers."""
        want = bool(self.USES_SEED and self.page is not None and self.page.uses_seed())
        if want and not self.seed_row.winfo_manager():
            self.seed_row.pack(fill="x", pady=(0, 6), before=self.left)
        elif not want and self.seed_row.winfo_manager():
            self.seed_row.pack_forget()
        window.look_status(self)

    def take_seed(self) -> int:
        """The seed of the run that is starting: a new one when "new seed at every start" is ticked (and shown, so that the run
        can be repeated), otherwise the typed one. Same seed and same fields give the same result."""
        if self.seed_auto.get():
            s = int(np.random.default_rng().integers(1, 10 ** 6))
            self.seed_var.set(str(s))
        else:
            s = EX.parse_seed(self.seed_var.get())
            if s is None:
                raise ValueError(self.t("bad_seed"))
        self.last_seed = s
        window.look_status(self)
        return s

    def _menu(self, parent):
        p = self.pal
        m = tk.Menu(parent, tearoff=False, bg=p["surface"], fg=p["ink"], activebackground=p["sel"], activeforeground=p["ink"], disabledforeground=p["muted"], selectcolor=p["ink"],
                    bd=0, activeborderwidth=0, relief="flat", font=fnt(theme.FONT, 9))
        return m

    def px(self, n) -> int:
        """A width in pixels at 100 %, for the scaling of this screen (125 %: 1.25 times)."""
        return int(round(n * getattr(self, "ui", 1.0)))

    def side_width(self) -> int:
        """The column of settings and results: wider with larger text."""
        return textsize.px(self.px(290))

    def _text_size(self) -> None:
        self.side.configure(width=self.side_width())
        self.page.ask_fit()
        self.root.after(60, lambda: self.root.winfo_exists() and self.page.ask_fit())      # once Tk has measured the lists in the new size

    def busy(self) -> bool:
        """Something is running that Stop would stop: a calculation, or an animation of the tab."""
        pg = self.page
        if self.worker is not None:
            return True
        if pg is None:
            return False
        playing = getattr(pg, "playing", None)
        return bool(pg.live() or (pg.running if playing is None else playing))

    def open_program(self, key) -> None:
        """Laboratory menu: another laboratory or the start screen, as a program of its own; this window stays."""
        from lab_common import family
        name = family.name(key, self.lang)
        self.lab_var.set(self.KEY)
        if key == self.KEY:
            return
        try:
            family.start(key)
            self.say(self.t("lab_opening", n=name))
        except Exception as exc:
            self.say(self.t("lab_failed", n=name, e=exc), error=True)

    def open_palette(self):
        """Ctrl+K: find a command, a tab or a laboratory, or type what the laboratory should do."""
        return palette.show(self)

    # ------------------------------------------------------------- catalogue
    def catalog_entries(self) -> list:
        return (self.CATALOG.entries(self.t, self.lang) if self.CATALOG is not None else []) + self.own_entries()

    def own_entries(self) -> list:                  # a laboratory that takes own materials lists them here
        return []

    def load_own_materials(self) -> None: ...

    def add_own_material(self, path=None): ...

    def remove_own_material(self, entry): ...

    def open_catalog(self):
        """The Catalogue window (Ctrl+Shift+K): not modal, one at a time."""
        if self.CATALOG is None:
            return None
        from lab_common.catalog import CatalogWindow
        if self.catalog is not None and self.catalog.alive():
            self.catalog.win.lift()
            return self.catalog
        self.catalog = CatalogWindow(self)
        return self.catalog

    def use_entry(self, e) -> str:
        """Set the tab that the catalogue entry belongs to up with it, without starting."""
        from lab_common.catalog import tr as ctr
        page, kind, fields = e.use
        self.stop(quiet=True)
        if page != self.page.key:
            self.show_page(page)
        pg = self.page
        form = pg.form_choice()
        if kind is not None and form is not None and form[1] != kind and pg.can_choose(kind):
            pg.choose(kind)
        for k, v in fields.items():
            if k in pg.vars and (k not in pg.maps or v in pg.maps[k]):
                pg.put(k, v)
        pg.reset()
        pg.restored()
        self.seed_shown()
        self.view.draw()
        msg = ctr("c_used", self.lang, n=e.name, p=self.t(page))
        self.say(msg)
        return msg

    def copy_citation(self) -> str:
        """Help → Copy the citation: the line of the report's How to cite, on the clipboard."""
        from lab_common.version import __version__
        text = RP.citation(__version__)
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.say(self.t("h_cited"))
        return text

    def show_title(self):
        name = f" — {Path(self.current_file).name}" if self.current_file else ""
        self.root.title(self.t("title") + name + " · Physics Campus")

    # -------------------------------------------------------------- File menu
    def recent(self) -> list:
        """The experiment files of this laboratory opened or saved last, newest first."""
        got = read_settings().get(f"recent_{self.KEY}", [])
        return [str(x) for x in got if isinstance(x, str)][: self.RECENT] if isinstance(got, list) else []

    def remember(self, path):
        p = str(Path(path).resolve())
        rest = [x for x in self.recent() if os.path.normcase(x) != os.path.normcase(p)]
        write_settings(**{f"recent_{self.KEY}": [p] + rest[: self.RECENT - 1]})
        self.fill_recent()

    def forget(self, path):
        write_settings(**{f"recent_{self.KEY}": [x for x in self.recent() if x != path]})
        self.fill_recent()

    def fill_recent(self):
        m = self.recent_menu
        m.delete(0, "end")
        files = self.recent()
        for i, f in enumerate(files):
            m.add_command(label=f"{i + 1}  {Path(f).name}", command=lambda f=f: self.open_recent(f))
        if not files:
            m.add_command(label=self.t("f_recent_none"), state="disabled")

    def open_recent(self, path):
        if not Path(path).is_file():
            self.forget(path)
            msg = self.t("f_recent_gone", f=Path(path).name)
            self.say(msg, error=True)
            return msg
        return self.open_experiment(path, user=True)

    # ---------------------------------------------------------- nothing measured is lost without a question
    @staticmethod
    def _rows(table) -> str:
        return repr(table.rows) if table is not None else "[]"

    def unsaved(self) -> list:
        """The tabs whose measurement table has readings that are in no file."""
        return [k for k, tab in self.tables.items() if tab.rows and self._rows(tab) != self.saved_rows.get(k)]

    def may_drop(self, pages) -> bool:
        """Before readings of these tabs go: save them, let them go, or stay (False)."""
        left = [k for k in self.unsaved() if k in pages]
        if not left:
            return True
        n = sum(len(self.tables[k].rows) for k in left)
        ans = messagebox.askyesnocancel(self.t("us_title"), self.t("us_text", n=n, p=", ".join(self.t(k) for k in left)), parent=self.root)
        if ans is None:
            return False
        if ans:
            for k in left:
                if self.page.key != k:
                    self.show_page(k)
                if self.save_experiment() is None:
                    return False
        return True

    def ask_new(self):
        return self.new_experiment() if self.may_drop([self.page.key]) else None

    def ask_close(self):
        """The close button and File → Close."""
        if self.may_drop(list(self.PAGES)):
            self.remember_place()
            self.close()

    def remember_place(self):
        from lab_common import maximize
        full = maximize.is_full(self.root)
        place = read_settings().get("window_" + self.KEY)
        old = place.get("at", "") if isinstance(place, dict) else ""
        write_settings(**{"window_" + self.KEY: {"at": old if full else self.root.geometry(), "full": full}})

    def place_before(self) -> str:
        """Size and place of the window when it was last closed, if that still fits on the screen."""
        import re
        d = read_settings().get("window_" + self.KEY)
        m = re.fullmatch(r"(\d+)x(\d+)\+(-?\d+)\+(-?\d+)", str(d.get("at", ""))) if isinstance(d, dict) else None
        if isinstance(d, dict) and d.get("full"):
            from lab_common import maximize
            self.root.after(50, lambda: self.root.winfo_exists() and not maximize.is_full(self.root) and maximize.toggle(self.root))
        if m is None:
            return ""
        w, h, x, y = map(int, m.groups())
        sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
        if not (900 <= w <= sw and 600 <= h <= sh and -20 <= x <= sw - 200 and -20 <= y <= sh - 200):
            return ""
        return f"{w}x{h}+{x}+{y}"

    def new_experiment(self) -> str:
        """The tab as it opens, with no file: File → New experiment."""
        self.stop(quiet=True)
        self.page.fresh()
        self.seed_auto.set(True)
        self.tables.pop(self.page.key, None)
        for g in self.GUIDED:
            if g.page == self.page.key:
                self.predictions.pop(g.key, None)
        self._measure_follow(self.page.key)
        self.current_file = None
        self.show_title()
        self.page.reset()
        self.page.restored()
        self.seed_shown()
        self.view.draw()
        msg = self.t("f_new_done", p=self.t(self.page.key))
        self.say(msg)
        return msg

    def save(self):
        """File → Save: into the file last opened or saved, or as a new file. A file of another tab is not written over."""
        if self.current_file and Path(self.current_file).parent.is_dir() and self._file_page(self.current_file) == self.page.key:
            return self.save_experiment(self.current_file)
        return self.save_experiment()

    @staticmethod
    def _file_page(path):
        try:
            import json
            return json.loads(Path(path).read_text(encoding="utf-8")).get("page")
        except Exception:
            return None

    def has_result(self) -> bool:
        return self.page.table() is not None or self.page.progress() is not None

    def info_text(self) -> str:
        return self.info_box.get("1.0", "end")

    def save_report(self, path=None):
        path = path or self._ask(".md", f"{self.FILES}{self.page.key}_report")
        if not path:
            return None
        try:
            RP.write(self, path)
        except OSError as exc:
            self.say(self.t("error", e=exc), error=True)
            return None
        self.say(self.t("saved", f=path))
        return path

    def worksheet(self) -> Path:
        return RP.ROOT / "docs" / f"GUIDED_EXPERIMENTS_{'TR' if self.lang == 'tr' else 'EN'}.md"

    def open_worksheet(self):
        """The student and instructor sheets of the guided experiments, in the program that opens .md files."""
        f = self.worksheet()
        try:
            _open_file(f)
        except Exception as exc:
            self.say(self.t("f_no_open", f=str(f), e=exc), error=True)
            return None
        self.say(self.t("f_opened", f=f.name))
        return f

    # --------------------------------------------------------- experiment file
    def experiment(self) -> dict:
        """What the current page is set to, as an experiment file would hold it."""
        from lab_common.version import __version__
        pg = self.page
        form = pg.form_choice()
        fields = {k: pg.get(k) for k in pg.vars if form is None or k != form[0]}
        seed = EX.parse_seed(self.seed_var.get()) if self.USES_SEED and pg.uses_seed() else None
        table = self.tables.get(pg.key)
        preds = {g.key: self.predictions[g.key] for g in self.GUIDED if g.page == pg.key and g.key in self.predictions}
        st = {"class": self.student.code, "number": self.student.number} if self.student is not None else None
        return EX.make(self.KEY, pg.key, fields, form=form, seed=seed, auto_seed=self.seed_auto.get() if seed is not None else True, version=__version__,
                       measurements=table.to_dict() if table is not None and table.rows else None, predictions=preds, student=st)

    def save_experiment(self, path=None):
        path = path or filedialog.asksaveasfilename(parent=self.root, defaultextension=EX.EXT, initialfile=f"{self.FILES}{self.page.key}_experiment{EX.EXT}",
                                                    filetypes=[(self.t("exp_files"), "*" + EX.EXT)])
        if not path:
            return None
        try:
            EX.write(self.experiment(), path)
        except OSError as exc:
            self.say(self.t("error", e=exc), error=True)
            return None
        self.saved_rows[self.page.key] = self._rows(self.tables.get(self.page.key))
        self.current_file = str(path)
        self.show_title()
        self.remember(path)
        self.say(self.t("exp_saved", f=path))
        return path

    def open_experiment(self, path=None, user=False):
        """Read an experiment file and set the page as it was, without starting it. Returns the message shown, or None."""
        ask = path is None
        path = path or filedialog.askopenfilename(parent=self.root, filetypes=[(self.t("exp_files"), "*" + EX.EXT), ("*", "*")])
        if not path:
            return None
        name = Path(path).name
        try:
            d = EX.read(path, self.KEY, self._lab_names())
            if (ask or user) and not self.may_drop([d["page"]]):
                return None
            msg = self._restore(d, name)
            self.saved_rows[d["page"]] = self._rows(self.tables.get(d["page"]))
        except EX.ExperimentError as exc:
            msg = self.t(exc.key, **exc.kw)
            self.say(msg, error=True)
            if ask:
                messagebox.showerror(self.t("exp_title"), msg, parent=self.root)
            return msg
        self.current_file = str(path)
        self.show_title()
        self.remember(path)
        self.say(msg)
        return msg

    # ------------------------------------------------------- guided experiments
    def guided_for(self, page):
        from lab_common.guided import for_page
        return for_page(self.GUIDED, page)

    def open_guided(self, key: str | None = None):
        """The sheet of this tab's guided experiment (or the one named), beside the window; not modal."""
        g = next((x for x in self.GUIDED if x.key == key), None) if key else self.guided_for(self.page.key)
        g = g or (self.GUIDED[0] if self.GUIDED else None)
        if g is None:
            return None
        from lab_common.guided import GuidedWindow
        if self.guide is not None and self.guide.alive() and self.guide.g.page == g.page:   # same tab: the same list of experiments
            self.guide.show(g)
        else:
            if self.guide is not None and self.guide.alive():
                self.guide.close()
            self.guide = GuidedWindow(self, g)
        return self.guide

    def apply_guided(self, g) -> str:
        """Set the tab up as the guided experiment says (the fields it names, the rest at their default), without starting."""
        from lab_common.guided import personal
        fields, seed = personal(g, self.student)
        d = {"page": g.page, "form": None if g.form is None else (self.pages[g.page].form_choice()[0], g.form), "fields": fields, "seed": seed,
             "auto_seed": seed is None}
        name = g.text("title", self.lang)
        try:
            self._restore(d, name, guided=True)
        except EX.ExperimentError as exc:                  # only if the list of experiments and the tab disagree (tests/test_guided.py)
            msg = self.t(exc.key, **exc.kw)
            self.say(msg, error=True)
            return msg
        self.current_file = None                           # File → Save must not write the guided set-up over the file opened before
        self.show_title()
        msg = self.t("gd_done_student", s=self.student.label(), t=name) if self.student is not None else self.t("gd_done", t=name)
        self.say(msg)
        return msg

    # ------------------------------------------- measurements, predictions, student data
    def table_for(self, page):
        from lab_common.measure import Table
        return self.tables.setdefault(page, Table())

    def open_measure(self):
        """The measurement table of the tab that is open (Ctrl+M); not modal, one at a time."""
        from lab_common.measure_window import MeasureWindow
        if self.measure is not None and self.measure.alive():
            if self.measure.page == self.page.key:
                self.measure.win.lift()
                return self.measure
            self.measure.close()
        self.measure = MeasureWindow(self, self.page.key)
        return self.measure

    def _measure_follow(self, page):
        """An opened file or a new experiment changed the table of page: the open window shows the new one."""
        m = self.measure
        if m is not None and m.alive() and m.page == page:
            m.table = self.table_for(page)
            m.x_var.set(m.table.x_name)
            m.y_var.set(m.table.y_name)
            m.model_box.current(m.models.index(m.table.model))
            m.refresh()
            m.steps.reset()

    def add_prediction(self, key, text):
        from datetime import datetime
        self.predictions[key] = {"text": text, "at": datetime.now().astimezone().replace(microsecond=0).isoformat()}

    def set_student(self, code, number) -> str:
        """Student data on (raises lab_common.student.StudentError); the class code is remembered, the number is not."""
        from lab_common.student import Student
        self.student = Student.make(code, number)
        write_settings(class_code=self.student.code)
        self._guide_refresh()
        msg = self.t("st_on", s=self.student.label())
        self.say(msg)
        return msg

    def clear_student(self) -> str:
        self.student = None
        self._guide_refresh()
        msg = self.t("st_cleared")
        self.say(msg)
        return msg

    def _guide_refresh(self):
        if self.guide is not None and self.guide.alive():
            self.guide.shown = False
            self.guide.fill()

    def remembered_code(self) -> str:
        got = read_settings().get("class_code", "")
        return got if isinstance(got, str) else ""

    def open_fluka(self, write=False, read=False):
        """File → FLUKA (optional): the bridge window; write or read at once when asked from the menu."""
        from lab_common.fluka_window import FlukaWindow
        if getattr(self, "fluka", None) is not None and self.fluka.alive():
            self.fluka.close()
        self.fluka = FlukaWindow(self)
        if write:
            self.fluka.write()
        elif read:
            self.fluka.load()
        return self.fluka

    def open_history(self):
        """Experiment → Run history (Ctrl+G): the runs kept, one shown again, two or three compared; not modal, one at a time."""
        from lab_common.history_window import HistoryWindow
        if self.runs_window is not None and self.runs_window.alive():
            self.runs_window.win.lift()
            self.runs_window.refresh()
            return self.runs_window
        self.runs_window = HistoryWindow(self)
        return self.runs_window

    def open_research(self):
        """Experiment → Research mode: the current experiment over a sweep, with repeats, written out for a paper."""
        from lab_common.research_window import ResearchWindow
        if getattr(self, "research", None) is not None and self.research.alive():
            self.research.close()
        self.research = ResearchWindow(self)
        return self.research

    def open_student(self):
        """Experiment → Student data: class code and number."""
        return self._dialog("st_title", self._student_body)

    def open_answer_key(self):
        """Experiment → Instructor: answer key (only in instructor mode)."""
        from lab_common import instructor
        if not instructor.on():
            self.say(self.t("in_off"), error=True)
            return None
        return self._dialog("key_title", self._key_body)

    def open_instructor(self):
        """View → Instructor mode: on, off, PIN."""
        return self._dialog("in_title", self._instructor_body)

    def _instructor_body(self, w, f):
        from lab_common.instructor_box import InstructorBox
        w.box = InstructorBox(f, self.instructor_changed, self.px(380))
        w.box.pack(fill="both", expand=True)
        ttk.Button(f, text=self.t("gd_close"), command=w.destroy).pack(anchor="e", pady=(10, 0))

    def instructor_changed(self):
        """The mode was switched: the menus are made again (the key appears or goes), the line at the bottom says so."""
        old = self.menu_bar
        window.menus(self, before=old)
        old.destroy()
        window.look_status(self)

    def _dialog(self, title, body):
        if self.dialog is not None:
            try:
                self.dialog.destroy()
            except tk.TclError:
                pass
        p = self.pal
        w = tk.Toplevel(self.root, bg=p["bg"])
        w.title(self.t(title))
        w.transient(self.root)
        w.resizable(False, False)
        w.bind("<Escape>", lambda _e: w.destroy())
        self.dialog = w
        frame = tk.Frame(w, bg=p["bg"], padx=14, pady=12)
        frame.pack(fill="both", expand=True)
        body(w, frame)
        return w

    def _student_body(self, w, f):
        p = self.pal
        tk.Label(f, text=self.t("st_note"), bg=p["bg"], fg=p["muted"], justify="left", wraplength=self.px(360)).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))
        code = tk.StringVar(master=w, value=self.student.code if self.student else self.remembered_code())
        num = tk.StringVar(master=w, value=self.student.number if self.student else "")
        for r, (lab, var) in enumerate(((self.t("st_code"), code), (self.t("st_number"), num)), 1):
            tk.Label(f, text=lab, bg=p["bg"], fg=p["ink"]).grid(row=r, column=0, sticky="w", pady=2)
            e = ttk.Entry(f, textvariable=var, width=24)
            e.grid(row=r, column=1, sticky="ew", padx=(8, 0), pady=2)
            if r == 1:
                e.focus_set()
        msg = tk.Label(f, text="", bg=p["bg"], fg=p["err"], justify="left", wraplength=self.px(360))
        msg.grid(row=3, column=0, columnspan=2, sticky="w")
        row = tk.Frame(f, bg=p["bg"])
        row.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))

        def use(_e=None):
            from lab_common.student import StudentError
            try:
                self.set_student(code.get(), num.get())
            except StudentError as exc:
                msg.configure(text=self.t(exc.key, **exc.kw))
                return
            w.destroy()

        def off():
            self.clear_student()
            w.destroy()
        ttk.Button(row, text=self.t("st_use"), command=use).pack(side="left")
        ttk.Button(row, text=self.t("st_off"), command=off).pack(side="left", padx=6)
        ttk.Button(row, text=self.t("gd_close"), command=w.destroy).pack(side="right")
        w.bind("<Return>", use)
        w.use, w.code, w.num, w.msg = use, code, num, msg          # for the tests

    def _key_body(self, w, f):
        p = self.pal
        tk.Label(f, text=self.t("key_note"), bg=p["bg"], fg=p["muted"], justify="left", wraplength=self.px(380)).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))
        code = tk.StringVar(master=w, value=self.student.code if self.student else self.remembered_code())
        nums = tk.StringVar(master=w, value="1-30")
        for r, (lab, var) in enumerate(((self.t("st_code"), code), (self.t("key_numbers"), nums)), 1):
            tk.Label(f, text=lab, bg=p["bg"], fg=p["ink"]).grid(row=r, column=0, sticky="w", pady=2)
            ttk.Entry(f, textvariable=var, width=24).grid(row=r, column=1, sticky="ew", padx=(8, 0), pady=2)
        msg = tk.Label(f, text="", bg=p["bg"], fg=p["err"], justify="left", wraplength=self.px(380))
        msg.grid(row=3, column=0, columnspan=2, sticky="w")
        row = tk.Frame(f, bg=p["bg"])
        row.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))

        def write(path=None):
            from lab_common.student import StudentError, clean_code, parse_numbers
            try:
                c, ns = clean_code(code.get()), parse_numbers(nums.get())
            except StudentError as exc:
                msg.configure(text=self.t(exc.key, **exc.kw))
                return None
            path = path or self._ask(".md", f"{self.FILES}answer_key_{c.replace(' ', '_')}")
            if not path:
                return None
            out = self.write_answer_key(c, ns, path)
            if out:
                w.destroy()
            return out
        ttk.Button(row, text=self.t("key_write"), command=write).pack(side="left")
        ttk.Button(row, text=self.t("gd_close"), command=w.destroy).pack(side="right")
        w.write, w.code, w.nums, w.msg = write, code, nums, msg

    def write_answer_key(self, code, numbers, path):
        from lab_common import answer_key as AK
        from lab_common import instructor
        if not instructor.on():
            self.say(self.t("in_off"), error=True)
            return None
        try:
            AK.write(self, code, numbers, path)
        except OSError as exc:
            self.say(self.t("error", e=exc), error=True)
            return None
        self.say(self.t("key_saved", f=path))
        return path

    def _lab_names(self) -> dict:
        return EX.LAB_NAMES

    def _restore(self, d, name, guided=False, keep=False) -> str:
        """keep: the student's table, predictions and data stay as they are (a run from the history has none)."""
        if d["page"] not in self.PAGES:
            raise EX.ExperimentError("x_page", f=name, k=d["page"])
        pg = self.pages[d["page"]]
        form, have = d["form"], pg.form_choice()                 # everything is checked before the window changes
        if (form is None) != (have is None) or (form is not None and form[0] != have[0]):
            raise EX.ExperimentError("x_broken", f=name)
        if form is not None and not pg.can_choose(form[1]):
            raise EX.ExperimentError("x_kind", f=name, k=form[1])
        self.stop(quiet=True)
        if d["page"] != self.page.key:
            self.show_page(d["page"])
        if form is not None:
            pg.choose(form[1])
        else:
            pg.defaults()                         # a field that the file does not have keeps its default, not the last value typed
        skip = form[0] if form else None
        fields = {k: v for k, v in d["fields"].items() if k != skip}
        bad = [k for k, v in fields.items() if k not in pg.vars or (k in pg.maps and v not in pg.maps[k])]
        good = {k: v for k, v in fields.items() if k not in bad}
        for k, v in good.items():                 # in the order of the form: a list that sets fields below it comes first
            pg.put(k, v)
        for k, v in good.items():                 # and once more for the typed fields, in case such a list changed them
            if k not in pg.maps and pg.vars[k].get() != v:
                pg.put(k, v)
        missing = [k for k in pg.vars if k not in fields and k != skip]
        if self.USES_SEED and pg.uses_seed() and d["seed"] is not None:
            self.seed_var.set(str(d["seed"]))
            self.seed_auto.set(False)                # the file is opened to repeat that run
        if guided and bad:
            raise EX.ExperimentError("x_broken", f=name)
        if not guided and not keep:               # what the student wrote and measured comes back with the file
            from lab_common.measure import Table
            if d.get("measurements"):
                self.tables[d["page"]] = Table.from_dict(d["measurements"])
            else:
                self.tables.pop(d["page"], None)
            self.predictions.update(d.get("predictions") or {})
            if d.get("student"):
                from lab_common.student import Student
                self.student = Student.make(d["student"]["class"], d["student"]["number"])
            self._measure_follow(d["page"])
        pg.reset()
        pg.restored()
        self.seed_shown()
        self.view.draw()
        seeded = self.USES_SEED and pg.uses_seed() and d["seed"] is not None
        msg = self.t("exp_opened_seed", f=name, s=d["seed"]) if seeded else self.t("exp_opened", f=name)
        if bad:
            msg += " " + self.t("exp_skipped", k=", ".join(bad))
        if missing:
            msg += " " + self.t("exp_missing", k=", ".join(missing))
        return msg

    def set_language(self, lang):
        """The window in the other language. What was typed in the tabs stays; a result that has to be calculated does not."""
        kept, had = {k: self.undo.state(pg) for k, pg in self.pages.items()}, self.page is not None and self.has_result()
        save_language(lang)
        self.stop(quiet=True)
        self.lang = lang
        self.undo.keep = kept
        self.build(self.page.key if self.page else None)
        if had and not self.has_result():
            self.say(self.t("lang_done"))

    def set_theme(self, mode):
        """Light, dark or as the system, in every window of the laboratory; nothing is built again, a run goes on."""
        old = dict(self.pal)
        theme.set_mode(mode)
        self.pal.clear()
        self.pal.update(theme.palette())
        self.theme_var.set(mode)
        theme.apply(self.root, old=old)
        swap = {v.lower(): self.pal[k] for k, v in old.items() if isinstance(v, str) and k in ("ink", "muted")}
        for g in self.plots:
            g.follow(swap)
        window.show_tab(self, self.page.key)
        window.look_status(self)
        theme.update_titlebars(self.root)

    def set_info(self, s):
        s = shown(s, self.lang)
        box = self.info_box
        if box.get("1.0", "end-1c") == s:
            return
        top, sel = box.yview()[0], box.tag_ranges("sel")
        if sel:                                                            # somebody is copying from it
            return
        same = box.get("1.0", "1.4") == s[:4]
        box.configure(state="normal")
        box.delete("1.0", "end")
        box.insert("1.0", s)
        box.configure(state="disabled")
        box.yview_moveto(top if same else 0)

    def say(self, s, error=False):
        self.status.configure(text=shown(s, self.lang), fg=self.pal["err"] if error else self.pal["muted"])

    def _glow(self):
        self.view.glow = self.glow_var.get()
        self.view.draw()

    def set_speed(self, v):
        opts = [0.25, 0.5, 1, 2, 4, 10, 50]
        self.speed = min(opts, key=lambda q: abs(np.log(q / max(v, 1e-3))))
        self.speed_box.current(opts.index(self.speed))

    def _slide(self, e):
        w = max(self.slider.winfo_width() - 16, 1)
        u = min(max((e.x - 8) / w, 0.0), 1.0)
        self.page.seek(u)
        return "break"

    # -------------------------------------------------------------- run / stop
    def guard(self, fn, *a):
        try:
            return fn(*a)
        except ValueError as exc:
            self.say(str(exc), error=True)
        except Exception as exc:
            traceback.print_exc()
            self.failed = f"{type(exc).__name__}: {exc}"
            self.say(self.t("error", e=exc), error=True)

    def start(self):
        self.stop(quiet=True)
        self.user_run = True
        self.runlog.mark()
        self.guard(self._start)

    def _start(self):
        self.page.start()
        self.runlog.begin()                              # not reached when the page refuses the settings (ValueError)

    def run_started(self, note=""):
        """A page started a calculation of its own at the user's wish (after stop() and runlog.mark()): a run like any other."""
        self.user_run = True
        self.runlog.begin(note)

    def stop(self, quiet=False):
        self.guard(self.runlog.close)                    # while the page still has its result
        self.stop_flag.set()
        self.stop_flag = threading.Event()
        self.job += 1
        self.worker = None
        self.user_run = False                            # a calculation the page starts by itself when it opens is not a run
        if self.page is not None:
            self.page.halt()
        if quiet:                                        # another run, experiment or tab follows: its graphs start whole
            for g in self.plots:
                g.reset_view(draw=False)
        if not quiet:
            self.say(self.t("stopped"))

    def replay(self):
        self.page.replay()

    def work(self, page, fn):
        """Run fn(put, stopped) in a thread; what it puts arrives in page.message in the Tk thread."""
        job, flag = self.job, self.stop_flag

        def run():
            try:
                fn(lambda k, d: self.q.put((job, page, k, d)), flag.is_set)
                self.q.put((job, page, "finished", None))
            except Exception as exc:
                self.q.put((job, page, "error", f"{type(exc).__name__}: {exc}"))
            finally:
                _RUNNING.pop(threading.current_thread(), None)
        self.worker = threading.Thread(target=run, daemon=True)
        _RUNNING[self.worker] = flag
        self.worker.start()

    def loop(self):
        t0 = time.time()
        dt, self._last = min(t0 - self._last, 0.25), t0
        try:
            while True:
                job, page, kind, data = self.q.get_nowait()
                if job != self.job:
                    continue
                if kind == "error":
                    self.failed = data
                    self.say(self.t("error", e=data), error=True)
                    self.worker = None
                    self.guard(self.runlog.close, "failed", data)
                elif kind == "finished":
                    self.worker = None
                    # a page that fills itself in when it opens keeps the pointer to its guided experiment in the status line
                    if getattr(self, "user_run", True) or self.status.cget("text") != self.t("gd_hint"):
                        self.say(self.t("done"))
                    self.guard(self.runlog.close, "done")
                else:
                    self.guard(page.message, kind, data)
                if time.time() - t0 > 0.05:
                    break
        except queue.Empty:
            pass
        if self.spin_var.get():
            self.view.yaw += 0.35 * dt
        self.guard(self.page.tick, dt)
        if self.spin_var.get():
            self.view.draw()
        self.slider.set(int(1000 * (self.page.progress() or 0)))
        window.look_stop(self)
        self._poll_voice()
        self._after = self.root.after(max(12, int(1000 * (time.time() - t0) * 0.6)), self.loop)

    def close(self):
        if getattr(self, "_closing", False):
            return
        self._closing = True
        busy = self.worker is not None and self.worker.is_alive()
        self.stop(quiet=True)
        if self._after is not None:
            self.root.after_cancel(self._after)
        if self.recorder is not None:
            self.recorder.stop()
        if busy:
            self.wait_for_workers()
        self.root.destroy()

    def wait_for_workers(self) -> float:
        """A calculation that is still running is told to stop; the window says so and waits for it (CLOSE_WAIT at most), so
        that the program does not end inside the numerical library. Returns the seconds waited."""
        t0 = time.time()
        alive = lambda: [t for t in list(_RUNNING) if t.is_alive()]  # noqa: E731
        if not alive():
            return 0.0
        try:
            self.status.configure(text=self.t("closing_wait"), fg=self.pal["warn"])
            self.root.configure(cursor="watch")
            self.root.update()
        except tk.TclError:
            pass
        while alive() and time.time() - t0 < self.CLOSE_WAIT:
            try:
                self.root.update()
            except tk.TclError:
                break
            time.sleep(0.05)
        return time.time() - t0

    # ---------------------------------------------------------------- commands
    ACT_WORDS = {"run": "run_word", "stop": "stop_word", "replay": "replay_word", "fit": "v_fit", "help": "help", "save_picture": "f_picture", "save_data": "f_data",
                 "save_animation": "f_animation", "save_report": "f_report", "new": "f_new", "spin": "spin", "sound": "sound", "speed": "speed", "zoom": "act_zoom", "turn": "act_turn"}

    def told(self, acts, pg) -> str:
        """What a sentence would do, in the words of the form of tab pg (for the palette)."""
        out = [] if pg is self.page else [self.t(pg.key)]
        for act, val in acts:
            if act == "page":
                continue
            if act in pg.vars:
                shown = pg.maps[act].get(val, val) if act in pg.maps else self.describe(act, val).rpartition("=")[2]
                out.append(f"{pg.label_of(act)}: {shown}")
            elif act == "kind" and getattr(pg, "kinds", ()) and val in pg.kinds:
                out.append(self.t(f"k_{val}"))
            elif act in self.ACT_WORDS:
                out.append(self.t(self.ACT_WORDS[act]).rstrip("…"))
            else:
                out.append(self.describe(act, val))
        return " · ".join(out) or self.t(pg.key)

    def command(self, sentence: str) -> list:
        """Do what a typed or spoken sentence asks; returns the understood actions."""
        acts = self.commands.parse(sentence)
        if not acts:
            if sentence.strip():
                self.say(self.t("bad_cmd", t=sentence.strip()), error=True)
            return []
        d = dict(acts)
        want = d.get("page")
        if want is None:
            want = self.route(d)
        if want and want != self.page.key:
            self.show_page(want)
        self.say(self.t("did", t=", ".join(self.describe(k, v) for k, v in acts)))
        changed = False
        for act, val in acts:
            changed |= bool(self.page.apply(act, val))
        if changed and "run" not in d:
            self.stop(quiet=True)
            self.page.changed()
            self.view.draw()
        do = {"run": self.start, "stop": self.stop, "replay": self.replay, "fit": self.view.fit, "help": self.help, "save_picture": self.save_picture, "save_data": self.save_data,
              "save_animation": self.save_animation, "save_report": self.save_report, "new": self.ask_new, "spin": lambda: self.spin_var.set(not self.spin_var.get())}
        for act, val in acts:
            if act in do:
                do[act]()
            elif act == "zoom":
                self.view.zoom_by(val)
            elif act == "turn":
                self.view.turn_by(val)
            elif act == "speed":
                self.set_speed(self.speed * val)
            elif act == "sound":
                self.sound_var.set(val)
            else:
                self.also(act, val)
        return acts

    # ------------------------------------------------------------------- voice
    def listen(self):
        from lab_common.voice import models as VM
        if self.recorder is not None:
            self.recorder.finished.set()
            return
        if getattr(sys, "frozen", False):                  # the installed program is built without the voice packages
            self.say(self.t("voice_frozen"), error=True)
            return
        s = VM.load_settings()
        if s["engine"] == "off" or not VM.model_ready(s["engine"], self.lang, s["whisper_size"]):
            self.say(self.t("voice_off"), error=True)
            return
        miss = VM.libs_missing(s["engine"])
        if miss:
            self.say(self.t("voice_missing", p=", ".join(miss)), error=True)
            return
        try:
            from lab_common.voice.listen import Recorder
            self.recorder = Recorder(auto_stop=True)
            self.recorder.start()
        except Exception as exc:
            self.recorder = None
            self.say(self.t("error", e=exc), error=True)
            return
        self._mic_look()
        self.say(self.t("mic_on"))

    def _mic_look(self):
        """Red while the microphone listens."""
        from lab_common import icons
        icons.put(self.mic, "mic", "ink" if self.recorder is None else "err")

    def _poll_voice(self):
        if self.recorder is not None and self.recorder.finished.is_set():
            pcm, self.recorder = self.recorder.stop(), None
            self._mic_look()
            self.say("")
            threading.Thread(target=self._recognise, args=(pcm, self.lang), daemon=True).start()
        if self._rec is not None:
            (kind, s), self._rec = self._rec, None
            if kind == "error":
                self.say(self.t("error", e=s), error=True)
            else:
                self.heard(s)

    def heard(self, s: str):
        if not s.strip():
            self.say(self.t("voice_none"), error=True)
            return []
        return self.command(s)

    def _recognise(self, pcm, lang):
        try:
            from lab_common.voice import models as VM
            from lab_common.voice.listen import make_recognizer
            st = VM.load_settings()
            key = (st["engine"], lang, st["whisper_size"])
            if getattr(self, "_recogniser", (None,))[0] != key:
                self._recogniser = (key, make_recognizer(st["engine"], VM.model_dir(*key), lang, self.commands.vocabulary(lang)))
            self._rec = ("text", self._recogniser[1].transcribe(pcm) if pcm else "")
        except Exception as exc:
            self._rec = ("error", str(exc))

    # ------------------------------------------------------------------- sound
    def click(self):
        """A short tick, like a counter (Windows only, off until switched on)."""
        if not self.sound_var.get() or time.time() - self._clicked < 0.07:
            return
        self._clicked = time.time()
        try:
            import winsound
            winsound.PlaySound(_click_file(), winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT)
        except Exception:
            self.sound_var.set(False)

    # -------------------------------------------------------------------- save
    def _ask(self, ext, name):
        return filedialog.asksaveasfilename(parent=self.root, defaultextension=ext, initialfile=name + ext, filetypes=[(ext[1:].upper(), "*" + ext)])

    def save_picture(self, path=None):
        path = path or self._ask(".png", self.FILES + self.page.key)
        if path:
            w, h = self.view.winfo_width(), self.view.winfo_height()
            self.view.render(2 * w, 2 * h, 2.0).save(path)
            self.say(self.t("saved", f=path))

    def save_animation(self, path=None, frames=60):
        if self.page.progress() is None:
            self.say(self.t("nothing"), error=True)
            return
        path = path or self._ask(".gif", self.FILES + self.page.key)
        if not path:
            return
        v, was = self.view, self.page.progress()
        w = min(v.winfo_width(), 800)
        h = int(v.winfo_height() * w / v.winfo_width())
        out = []
        for i in range(frames):
            self.page.seek(i / (frames - 1))
            self.page.tick(0)
            out.append(v.render(w, h).quantize(96))
            self.root.update_idletasks()
        out[0].save(path, save_all=True, append_images=out[1:] + [out[-1]] * 12, duration=70, loop=0)
        self.page.seek(was)
        self.say(self.t("saved", f=path))

    def save_data(self, path=None):
        tab = self.page.table()
        if tab is None:
            self.say(self.t("nothing"), error=True)
            return
        path = path or self._ask(".csv", self.FILES + self.page.key)
        if path:
            with open(path, "w", newline="", encoding="utf-8") as fh:
                fh.write(table_text(self.NAME, tab, self.last_seed if self.USES_SEED and self.page.uses_seed() else None))
            self.say(self.t("saved", f=path))

    def help(self, commands=False):
        """Help (F1): physics and mathematics of the open tab and experiment (lab_common.help_window); commands=True opens the list
        of commands and limits."""
        from lab_common.help_window import HelpWindow
        if getattr(self, "help_win", None) is not None and self.help_win.alive():
            self.help_win.close()
        key = section = None
        if not commands and self.page is not None:
            key = self.page.key
            kind = getattr(self.page, "kind", None)
            topic = getattr(self.page, "topic", None)
            if kind and getattr(self.page, "kinds", ()):
                section = self.t(f"k_{kind}")
            elif isinstance(topic, str) and topic:              # a page of topics (Nucleus): its sections are named after them
                section = self.t(f"t_{topic}")
        self.help_win = HelpWindow(self, key, section)
        return self.help_win.win


_CLICK = None
# calculation threads still running, with their stop flags. When the program ends, each is told to stop and given time to
# leave the numerical library: a thread killed inside OpenBLAS while the library shuts down leaves the process hanging at
# exit (seen in the tests, and possible when a window is closed during a calculation).
_RUNNING: dict = {}


def _finish_workers(limit: float = 30.0) -> None:
    end = time.time() + limit
    for t, flag in list(_RUNNING.items()):
        flag.set()
        t.join(max(0.0, end - time.time()))


import atexit  # noqa: E402

atexit.register(_finish_workers)


def _open_file(path) -> None:
    """Open a file in the program the system gives for its type."""
    p = str(path)
    if not Path(p).is_file():
        raise FileNotFoundError(p)
    if sys.platform.startswith("win"):
        os.startfile(p)                                     # noqa: S606  (Windows only)
    else:
        import subprocess
        subprocess.Popen(["open" if sys.platform == "darwin" else "xdg-open", p], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def _click_file() -> str:
    global _CLICK
    if _CLICK is None:
        import wave
        t = np.arange(260) / 22050
        s = (9000 * np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 500)).astype("<i2")
        fd, _CLICK = tempfile.mkstemp(suffix=".wav", prefix="lab_")
        os.close(fd)
        with wave.open(_CLICK, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(22050)
            w.writeframes(s.tobytes())
        import atexit
        atexit.register(lambda: Path(_CLICK).unlink(missing_ok=True))
    return _CLICK


def run(lab, page: str | None = None) -> None:
    """Open the window of a laboratory (a LabApp class) as a program of its own."""
    if sys.platform.startswith("win"):
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass
        from lab_common.icon import set_taskbar_identity
        set_taskbar_identity(lab.ICON)
    root = tk.Tk()
    try:
        lab(root, page)
    except Exception as exc:
        traceback.print_exc()
        messagebox.showerror(lab.NAME, str(exc))
        raise
    root.mainloop()
