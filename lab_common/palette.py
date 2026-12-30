"""The command palette: Ctrl+K or Ctrl+Shift+P, type a few letters, Enter.

It lists every command of the menus (read from them each time, so a command added there is here too), the tabs, the experiments of
every tab and the recent files. What is typed is also read as a sentence, as the voice commands are ("send 5 GeV electrons into
lead"): when the laboratory understands it, the first line does it. What cannot run now is pale, with the reason."""
from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import ttk

from lab_common import icons, theme
from lab_common.find_command import WORDS, Entry, exact, find
from lab_common.settings import read_settings, write_settings
from lab_common.textsize import fnt, px

USED_MAX = 12
_TEXT_CLASSES = ("Text", "Entry", "TEntry", "TCombobox")       # Tk's own Ctrl+K deletes to the end of the line there
KEYS = ("<Control-k>", "<Control-K>", "<Control-Shift-P>", "<Control-Shift-p>")
STARTER = ("cmd:run_word", "cmd:guided", "cmd:m_menu", "cmd:hs_menu", "cmd:rs_menu", "cmd:catalog_menu", "cmd:f_report", "cmd:th_dark", "cmd:th_light", "cmd:h_theory")
ICONS = {"f_new": "page", "f_open": "open", "f_save": "save", "f_save_as": "save", "f_report": "page", "f_picture": "image", "f_animation": "image", "f_data": "table", "ea_undo": "undo",
         "ea_redo": "redo", "ea_cut": "cut", "ea_copy": "copy", "ea_paste": "paste", "e_delete": "delete", "run_word": "play", "stop_word": "stop", "replay_word": "rotate", "guided": "bulb",
         "f_worksheet": "page", "m_menu": "table", "hs_menu": "history", "rs_menu": "chart", "catalog_menu": "search", "h_theory": "help", "h_commands": "help", "h_cite": "copy",
         "v_fit": "fit", "v_full": "grow", "ts_larger": "plus", "ts_smaller": "minus"}


def _plain(s: str) -> str:
    return s.removesuffix("...").removesuffix("…").strip()


def both(app, key: str) -> tuple:
    """A text of the laboratory in Turkish and in English."""
    was, out = app.lang, []
    try:
        for app.lang in ("tr", "en"):
            out.append(app.t(key))
    finally:
        app.lang = was
    return tuple(out)


def _known(app) -> dict:
    """What a label of a menu is in both languages: label -> ((Turkish, English), key)."""
    from lab_common import edit_actions, family
    from lab_common.fluka_window import TEXTS as FLUKA
    from lab_common.texts import COMMON
    k = 0 if app.lang == "tr" else 1
    out = {v[2][k]: (v[2], "lab_" + n) for n, v in family.PROGRAMS.items()}
    out["Dil / Language"] = (("Dil / Language", "Dil / Language"), "lang")
    out["Türkçe"], out["English"] = (("Türkçe", "Türkçe (Turkish)"), "lang_tr"), (("English (İngilizce)", "English"), "lang_en")
    for texts in (FLUKA, edit_actions.WORDS, {n: COMMON[n] for n in COMMON if n in MENU_TEXTS}):
        for n, v in texts.items():
            out[v[k]] = (tuple(v[:2]), n)
    return out


MENU_TEXTS = {"file", "edit", "exp", "labs", "view", "help", "f_new", "f_open", "f_recent", "f_save", "f_save_as", "f_export", "f_report", "f_picture", "f_animation", "f_data", "f_close", "e_delete",
              "run_word", "stop_word", "replay_word", "guided", "f_worksheet", "m_menu", "hs_menu", "rs_menu", "st_menu", "key_menu", "catalog_menu", "v_theme", "v_size", "v_full", "v_fit", "th_light",
              "th_dark", "th_system", "ts_larger", "ts_smaller", "ts_normal", "glow", "spin", "sound", "h_theory", "h_commands", "h_cite"}


def _menu_entries(app, menu: tk.Menu, known: dict, path: tuple) -> list:
    out = []
    look = str(menu.cget("postcommand"))
    if look:
        menu.tk.eval(look)                                      # what is on and off right now
    end = menu.index("end")
    for i in range(0 if end is None else end + 1):
        kind = menu.type(i)
        if kind == "separator":
            continue
        label = str(menu.entrycget(i, "label"))
        names, key = known.get(label, ((label, label), label))
        if kind == "cascade":
            sub = menu.nametowidget(menu.entrycget(i, "menu"))
            if not getattr(sub, "_recent", False):              # recent files have entries of their own
                out += _menu_entries(app, sub, known, tuple(f"{p} › {n}" for p, n in zip(path, names)))
        elif not (key == "f_worksheet" and any(e.key == "cmd:f_worksheet" for e in out)):
            out.append(Entry("cmd:" + key, "command", tuple(map(_plain, names)), path, str(menu.entrycget(i, "accelerator") or ""), WORDS.get(key, ""),
                             lambda m=menu, k=i: m.invoke(k), "" if str(menu.entrycget(i, "state")) != "disabled" else app.t("pl_not_now"), ICONS.get(key, "")))
    return out


def entries(app) -> list:
    """Everything the palette can find, in the order of the menus."""
    known, out = _known(app), []
    for b in app.menu_bar.winfo_children():
        out += _menu_entries(app, b.nametowidget(b.cget("menu")), known, known[str(b.cget("text"))][0])
    seen = set()
    out = [e for e in out if not (e.key in seen or seen.add(e.key))]      # the worksheets stand in two menus
    for e in out:
        if e.key == "cmd:stop_word" and not app.busy():
            e.why_not = app.t("tb_idle")
        elif e.key in ("cmd:f_animation", "cmd:replay_word") and app.page.progress() is None:
            e.why_not = app.t("pl_no_result")
        elif e.key == "cmd:lab_" + app.KEY:
            e.why_not = app.t("pl_here")
    tab = both(app, "pl_tab")
    for key, pg in app.pages.items():
        names = both(app, key)
        out.append(Entry("tab:" + key, "tab", names, tab, "", "sekme tab " + key, lambda k=key: app.show_page(k), icon="next"))
        form = pg.form_choice()
        if form is not None:
            for value, shown in pg.maps.get(form[0], {}).items():
                two = both(app, "k_" + value) if getattr(pg, "kinds", ()) else (shown, shown)
                out.append(Entry(f"exp:{key}/{value}", "tab", two, names, "", "deney experiment " + str(value), lambda k=key, v=value: open_kind(app, k, v), icon="setup"))
    where = both(app, "f_recent")
    for f in app.recent():
        out.append(Entry("file:" + f, "file", (Path(f).name,) * 2, where, "", str(Path(f).parent.name), lambda f=f: app.open_recent(f), icon="open"))
    return out


def open_kind(app, page: str, value) -> None:
    """The tab with this experiment chosen, as from its list; nothing is started."""
    if app.page.key != page:
        app.show_page(page)
    pg = app.page
    if pg.form_choice()[1] != value:
        pg.choose(value)
        pg.reset()
        pg.restored()
        app.seed_shown()
        app.view.draw()


def sentence(app, said: str):
    """What is typed as a sentence for the laboratory (the words of the voice commands), or None when it does not understand it."""
    acts = app.commands.parse(said) if said.strip() else []
    if not acts:
        return None
    d = dict(acts)
    pg = app.pages.get(d.get("page") or app.route(d) or app.page.key, app.page)
    return Entry("say", "say", (said.strip(),) * 2, (app.told(acts, pg),) * 2, run=lambda: app.command(said), icon="play")


class Palette(tk.Frame):
    """A box over the window. Esc, a click outside or a command closes it."""

    def __init__(self, app) -> None:
        p = self.pal = app.pal
        super().__init__(app.root, bg=p["accent"], padx=1, pady=1)
        self.app, self.host = app, app.root
        self.back = app.root.focus_get()
        got = read_settings().get("palette_used", [])
        self.used = [str(x) for x in got] if isinstance(got, list) else []
        self.all = entries(app)                                 # read before the palette takes the keyboard: Undo depends on where it was
        self.hits: list = []
        inner = tk.Frame(self, bg=p["surface"])
        inner.pack(fill="both", expand=True)
        top = tk.Frame(inner, bg=p["surface"])
        top.pack(fill="x", padx=px(10), pady=(px(9), px(6)))
        self._pic = icons.photo(self, "search", p["muted"], icons.size_of(self, 16))
        tk.Label(top, bg=p["surface"], **({"image": self._pic} if self._pic is not None else {})).pack(side="left", padx=(px(2), px(8)))
        self.said = tk.StringVar(master=self)
        self.entry = tk.Entry(top, textvariable=self.said, font=fnt(theme.FONT, 12), relief="flat", bd=0, highlightthickness=0, bg=p["surface"], fg=p["ink"], insertbackground=p["ink"])
        self.entry.pack(side="left", fill="x", expand=True)
        self.hint = tk.Label(self.entry, text=app.t("pl_hint", e=app.t("cmd_hint")), font=fnt(theme.FONT, 11), bg=p["surface"], fg=p["muted"], cursor="xterm")
        self.hint.bind("<Button-1>", lambda _e: self.entry.focus_set())
        tk.Frame(inner, bg=p["line"], height=1).pack(fill="x")
        mid = tk.Frame(inner, bg=p["surface"])
        mid.pack(fill="both", expand=True, padx=px(4), pady=px(4))
        st = ttk.Style(self)
        st.configure("Palette.Treeview", borderwidth=0, relief="flat", bordercolor=p["surface"])
        st.layout("Palette.Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
        self.list = ttk.Treeview(mid, show="tree", columns=("where", "key"), style="Palette.Treeview", selectmode="browse", height=1, takefocus=0)
        self.bar = ttk.Scrollbar(mid, orient="vertical", command=self.list.yview)
        self.list.configure(yscrollcommand=self.bar.set)
        self.list.pack(side="left", fill="both", expand=True)
        self.list.tag_configure("off", foreground=p["muted"])
        tk.Frame(inner, bg=p["line"], height=1).pack(fill="x")
        self.foot = tk.Label(inner, anchor="w", justify="left", font=fnt(theme.FONT, 9), bg=p["bg"], fg=p["muted"], padx=px(12), pady=px(5))
        self.foot.pack(fill="x")

        self.said.trace_add("write", lambda *_a: self.fill())
        for seq, step in (("<Down>", 1), ("<Up>", -1), ("<Next>", 9), ("<Prior>", -9), ("<Tab>", 1)):
            self.entry.bind(seq, lambda _e, s=step: self.move(s))
        for seq in ("<Return>", "<KP_Enter>"):
            self.entry.bind(seq, lambda _e: self.go())
        self.entry.bind("<Escape>", lambda _e: self.close())
        self.entry.bind("<FocusOut>", lambda _e: self.after(60, self._left))
        self.list.bind("<<TreeviewSelect>>", lambda _e: self._say())
        self.list.bind("<ButtonRelease-1>", self._clicked)
        self.list.bind("<Motion>", self._over)
        side = icons.size_of(self.list, 14)
        self._blank = tk.PhotoImage(master=self, width=side, height=side)      # so the names stand under each other
        self.fill()
        self.entry.focus_set()

    # ---- place and content
    def _where(self) -> None:
        """In the middle of the window, near its top; as wide as half of it, at least what a row needs."""
        w, h = self.host.winfo_width(), self.host.winfo_height()
        wide = min(w - px(24), max(px(680), int(w * 0.55)))
        y = min(px(84), max(px(8), h // 9))
        row = int(ttk.Style(self).lookup("Treeview", "rowheight") or 26)
        rest = self.entry.winfo_reqheight() + self.foot.winfo_reqheight() + px(26)      # the line to write in and the line below
        rows = max(3, min(12, len(self.hits), (h - y - rest - px(20)) // row))
        self.place(relx=0.5, y=y, anchor="n", width=wide, height=rest + rows * row)
        self.bar.pack(side="right", fill="y", before=self.list) if len(self.hits) > rows else self.bar.pack_forget()
        key = px(110)
        where = int((wide - key) * 0.46)
        self.list.column("#0", width=wide - key - where - px(30), stretch=True)
        self.list.column("where", width=where, stretch=False)
        self.list.column("key", width=key, stretch=False, anchor="e")
        self.lift()

    def fill(self) -> None:
        said, app = self.said.get(), self.app
        self.hint.place(x=0, rely=0.5, anchor="w") if not said else self.hint.place_forget()
        self.hits = find(said, self.all, self.used if self.used or said else STARTER)
        told = sentence(app, said)
        if told is not None:                                    # first, unless the name of a command was typed
            self.hits.insert(1 if self.hits and exact(said, self.hits[0]) and len(app.commands.parse(said)) < 2 else 0, told)
        k = 0 if app.lang == "tr" else 1
        self.list.delete(*self.list.get_children())
        for i, e in enumerate(self.hits):
            pic = icons.row(self.list, e.icon, "muted") if e.icon else {"image": self._blank}
            name = app.t("pl_do", s=e.names[k]) if e.kind == "say" else e.names[k]
            self.list.insert("", "end", iid=str(i), text="  " + name, values=(e.why_not or e.path[k], e.accel), tags=("off",) if e.why_not else (), **pic)
        if self.hits:
            self.list.selection_set("0")
            self.list.see("0")
        self._say()
        self._where()

    def current(self):
        sel = self.list.selection()
        return self.hits[int(sel[0])] if sel and int(sel[0]) < len(self.hits) else None

    def _say(self) -> None:
        e, t = self.current(), self.app.t
        if e is None:
            self.foot.configure(text=t("bad_cmd", t=self.said.get().strip()), fg=self.pal["warn"])
        elif e.why_not:
            self.foot.configure(text=e.why_not, fg=self.pal["warn"])
        else:
            self.foot.configure(text=e.path[0] if e.kind == "say" else t("pl_keys"), fg=self.pal["muted"])

    # ---- keys and mouse
    def move(self, step: int) -> str:
        if self.hits:
            sel = self.list.selection()
            here = int(sel[0]) if sel else 0
            to = (here + step) % len(self.hits) if abs(step) == 1 else max(0, min(len(self.hits) - 1, here + step))
            self.list.selection_set(str(to))
            self.list.see(str(to))
        return "break"

    def _over(self, event) -> None:
        row = self.list.identify_row(event.y)
        if row and row not in self.list.selection():
            self.list.selection_set(row)

    def _clicked(self, event) -> None:
        row = self.list.identify_row(event.y)
        if row:
            self.list.selection_set(row)
            self.go()

    def go(self) -> str:
        e = self.current()
        if e is None or e.why_not:                              # the reason is in the line below the list
            self.entry.focus_set()
            return "break"
        if e.kind != "say":
            write_settings(palette_used=[e.key, *(k for k in self.used if k != e.key)][:USED_MAX])
        self.close()
        self.app.root.after_idle(e.run)
        return "break"

    def _left(self) -> None:
        """The keyboard went elsewhere: the palette is not needed any more."""
        try:
            w = self.focus_get()
        except (KeyError, tk.TclError):                         # a popdown list
            w = None
        if self.winfo_exists() and w is not None and w is not self.entry and not str(w).startswith(str(self)):
            self.close(back=False)

    def close(self, back: bool = True) -> str:
        if self.app.palette is self:
            self.app.palette = None
        if back:
            try:
                (self.back if self.back is not None and self.back.winfo_exists() else self.host).focus_set()
            except tk.TclError:
                pass
        self.destroy()
        return "break"


def show(app):
    """Opens the palette; a second call closes it."""
    old = app.palette
    if old is not None and old.winfo_exists():
        old.close()
        return None
    app.root.lift()
    app.palette = Palette(app)
    return app.palette


def install(app) -> None:
    """Ctrl+K and Ctrl+Shift+P in every window of the laboratory, also in its text boxes, where Tk uses Ctrl+K to delete."""
    root = app.root

    def key(event):
        try:
            if event.widget.grab_current() is not None:         # a question is open
                return "break"
        except (AttributeError, KeyError, tk.TclError):
            return None
        show(app)
        return "break"

    def alive():
        return app.palette is not None and app.palette.winfo_exists()

    def outside(event):
        if alive() and not str(event.widget).startswith(str(app.palette)):
            app.palette.close(back=False)
    for seq in KEYS:
        for cls in _TEXT_CLASSES:
            root.bind_class(cls, seq, key)
        root.bind_all(seq, key)
    root.bind("<Button-1>", outside, add="+")
    root.bind("<Configure>", lambda e: app.palette._where() if e.widget is root and alive() else None, add="+")
