"""The parts of a laboratory window around the experiment: menus by subject, one row of buttons, the tabs and the line at the bottom.
Each function builds one part for a LabApp (lab_common.shell) and leaves its widgets there as attributes."""
from __future__ import annotations

import sys
import tkinter as tk

from lab_common import edit_actions, family, icons, instructor, textsize, theme
from lab_common.edit_actions import EditStrip
from lab_common.textsize import fnt
from lab_common.widgets import FlowFrame, Tooltip, icon_button

EDIT = ("undo", "redo", None, "cut", "copy", "paste", "delete", None, "all")
SIZES = (("larger", "Ctrl++"), ("smaller", "Ctrl+-"), ("normal", "Ctrl+0"))


# ------------------------------------------------------------------------------------------------ menus
def menus(app, before=None) -> None:
    """File, Edit, Experiment, Laboratory, View, Help: every command of the window is here, with its key."""
    t, bar = app.t, tk.Frame(app.root, bg=app.pal["bg"])
    bar.pack(fill="x", padx=8, pady=(4, 0), **({"before": before} if before is not None else {}))
    app.menu_bar = bar
    app.file_button, app.file_menu = _top(app, "file")
    fm = app.file_menu
    app.recent_menu, app.export_menu = app._menu(fm), app._menu(fm)
    app.recent_menu._recent = True                            # the palette lists recent files by itself
    _add(fm, t("f_new"), app.ask_new, "Ctrl+N")
    _add(fm, t("f_open"), app.open_experiment, "Ctrl+O")
    fm.add_cascade(label=t("f_recent"), menu=app.recent_menu)
    fm.add_separator()
    _add(fm, t("f_save"), app.save, "Ctrl+S")
    _add(fm, t("f_save_as"), app.save_experiment, "Ctrl+Shift+S")
    fm.add_separator()
    fm.add_cascade(label=t("f_export"), menu=app.export_menu)
    for k, f in (("f_report", app.save_report), ("f_picture", app.save_picture), ("f_animation", app.save_animation), ("f_data", app.save_data)):
        _add(app.export_menu, t(k), f)
    if app.FLUKA:                                             # the optional bridge to FLUKA: only where a tab can describe its setup
        from lab_common.fluka_window import tr as fk
        app.fluka_menu = app._menu(fm)
        fm.add_cascade(label=fk("fk_menu", app.lang), menu=app.fluka_menu)
        _add(app.fluka_menu, fk("fk_write", app.lang), lambda: app.open_fluka(write=True))
        _add(app.fluka_menu, fk("fk_read", app.lang), lambda: app.open_fluka(read=True))
    fm.add_separator()
    _add(fm, t("f_close"), app.ask_close)
    app.fill_recent()

    app.edit_button, m = _top(app, "edit")
    app.edit_menu = m
    for name in EDIT:
        if name is None:
            m.add_separator()
        else:
            _add(m, t("e_delete") if name == "delete" else edit_actions.t("ea_" + name), lambda n=name: edit_actions.run(app.root, n), edit_actions.KEYS[name])
    m.configure(postcommand=lambda: _look_edit(app))

    app.exp_button, m = _top(app, "exp")
    app.exp_menu = m
    _add(m, t("run_word"), app.start, "F5")
    _add(m, t("stop_word"), app.stop, "Shift+F5")
    _add(m, t("replay_word"), app.replay)
    m.add_separator()
    if app.GUIDED:
        _add(m, t("guided"), app.open_guided)
        _add(m, t("f_worksheet"), app.open_worksheet)
        m.add_separator()
    _add(m, t("m_menu"), app.open_measure, "Ctrl+M")
    _add(m, t("hs_menu"), app.open_history, "Ctrl+G")
    if app.STUDIES:
        _add(m, t("rs_menu"), app.open_research)
    if app.GUIDED:
        m.add_separator()
        _add(m, t("st_menu"), app.open_student)
        if instructor.on():
            _add(m, t("key_menu"), app.open_answer_key)

    app.lab_button, m = _top(app, "labs")
    app.lab_menu = m
    app.lab_var.set(app.KEY)
    for k in family.LABS:
        m.add_radiobutton(label=family.name(k, app.lang), variable=app.lab_var, value=k, command=lambda k=k: app.open_program(k))
    m.add_separator()
    if app.CATALOG is not None:
        _add(m, t("catalog_menu"), app.open_catalog, "Ctrl+Shift+K")
        m.add_separator()
    _add(m, family.name(family.START, app.lang), lambda: app.open_program(family.START))

    app.view_button, m = _top(app, "view")
    app.view_menu = m
    lang, look, size = app._menu(m), app._menu(m), app._menu(m)
    app.lang_menu, app.theme_menu, app.size_menu = lang, look, size
    app.lang_var.set(app.lang)
    for code, label in (("tr", "Türkçe"), ("en", "English")):
        lang.add_radiobutton(label=label, variable=app.lang_var, value=code, command=lambda c=code: app.set_language(c))
    app.theme_var.set(theme.get_mode())
    for mode in ("light", "dark", "system"):
        look.add_radiobutton(label=t("th_" + mode), variable=app.theme_var, value=mode, command=lambda c=mode: app.set_theme(c))
    for what, key in SIZES:
        _add(size, t("ts_" + what), lambda w=what: textsize.change(app.root, w), key)
    m.add_cascade(label="Dil / Language", menu=lang)
    m.add_cascade(label=t("v_theme"), menu=look)
    m.add_cascade(label=t("v_size"), menu=size)
    m.add_separator()
    from lab_common import maximize
    app.full_var.set(maximize.is_full(app.root))
    m.add_checkbutton(label=t("v_full"), accelerator="F11", variable=app.full_var, command=lambda: maximize.toggle(app.root))
    _add(m, t("v_fit"), lambda: app.view.fit())
    m.add_separator()
    m.add_checkbutton(label=t("glow"), variable=app.glow_var, command=app._glow)
    m.add_checkbutton(label=t("spin"), variable=app.spin_var)
    if sys.platform.startswith("win"):
        m.add_checkbutton(label=t("sound"), variable=app.sound_var)
    if app.GUIDED:
        m.add_separator()
        _add(m, t("in_menu"), app.open_instructor)
    m.configure(postcommand=lambda: app.full_var.set(maximize.is_full(app.root)))
    glow = m.index(t("glow"))                                 # a menu has no tooltips: the line at the bottom explains it

    def explain(_e=None):
        try:
            if m.index("active") == glow:
                app.say(t("tip_glow"))
        except tk.TclError:
            pass
    m.bind("<<MenuSelect>>", explain)

    app.help_button, m = _top(app, "help")
    app.help_menu = m
    _add(m, t("h_theory"), app.help, "F1")
    _add(m, t("h_commands"), lambda: app.help(commands=True))
    if app.GUIDED:
        _add(m, t("f_worksheet"), app.open_worksheet)
    m.add_separator()
    _add(m, t("h_cite"), app.copy_citation)


def _top(app, key: str) -> tuple:
    """A word of the menu row (flat, no arrow) with its menu; Alt and a letter of its own open it."""
    p, text = app.pal, app.t(key)
    taken = {str(b.cget("text"))[int(b.cget("underline"))].lower() for b in app.menu_bar.winfo_children() if int(b.cget("underline")) >= 0}
    at = next((i for i, c in enumerate(text) if c.isascii() and c.isalpha() and c.lower() not in taken), -1)
    b = tk.Menubutton(app.menu_bar, text=text, underline=at, relief="flat", bd=0, padx=10, pady=3, indicatoron=False, cursor="hand2", bg=p["bg"], fg=p["ink"],
                      activebackground=p["hover"], activeforeground=p["ink"], highlightthickness=0, font=fnt(theme.FONT, 9), takefocus=False)
    b.pack(side="left")
    m = app._menu(b)
    b["menu"] = m
    return b, m


def _add(m, label, command, key: str = "") -> None:
    m.add_command(label=label, accelerator=key, command=command)


def _look_edit(app) -> None:
    for i, name in enumerate(EDIT):
        if name is not None:
            app.edit_menu.entryconfigure(i, state="normal" if edit_actions.resolve(app.root, name)[0] is not None else "disabled")


# ------------------------------------------------------------------------------------------------ the row of buttons
def bar(app) -> None:
    """New, open, save | undo, redo | start, stop | measurements, history, research | voice and command search at the right."""
    t = app.t
    row = app.bar = FlowFrame(app.root, bg=app.pal["bg"])
    row.pack(fill="x", padx=8, pady=(1, 3))

    def button(icon, word, command, tip, gap=2, role="ink", **kw):
        b = icon_button(row, icon, command, text=t(word) if word else "", role=role, tip=tip)
        return row.add(b, gap=gap, **kw)
    app.btn_new = button("page", "", app.ask_new, t("f_new") + "  (Ctrl+N)", 0)
    app.btn_open = button("open", "", app.open_experiment, t("f_open") + "  (Ctrl+O)", 0)
    app.btn_save = button("save", "", app.save, t("tb_save") + "  (Ctrl+S)", 0)
    row.add_line()
    app.edit_strip = row.add(EditStrip(row, ("undo", "redo")), gap=0)
    row.add_line()
    app.btn_run = button("play", "run_word", app.start, t("tb_run") + "  (F5)", role="ok")
    app.btn_stop = button("stop", "stop_word", app.stop, lambda: t("tb_stop" if app.busy() else "tb_idle") + "  (Shift+F5)")
    row.add_line()
    app.btn_measure = button("table", "tb_measure", app.open_measure, t("tip_measure") + "  (Ctrl+M)")
    app.btn_history = button("history", "tb_history", app.open_history, t("tip_history") + "  (Ctrl+G)")
    app.btn_research = button("chart", "tb_research", app.open_research, t("tip_research")) if app.STUDIES else None
    app.mic = button("mic", "", app.listen, t("tip_mic") + "  (Ctrl+Space)", 0, push=True)
    app.btn_palette = button("search", "", app.open_palette, t("tip_palette") + "  (Ctrl+K)", 0)
    row.one_row([b for b in (app.btn_research, app.btn_history, app.btn_measure, app.btn_stop, app.btn_run) if b is not None])
    app._stop_look = None
    look_stop(app)


def look_stop(app) -> None:
    """Stop is red while something runs and pale otherwise."""
    busy = app.busy()
    if busy != app._stop_look:
        app._stop_look = busy
        icons.put(app.btn_stop, "stop", "err" if busy else "ink")
        app.btn_stop.state(["!disabled" if busy else "disabled"])


# ------------------------------------------------------------------------------------------------ tabs
def tabs(app) -> None:
    """Flat tabs in one row, the open one underlined; groups in front of them where a laboratory has many tabs."""
    p, t = app.pal, app.t
    top = tk.Frame(app.root, bg=p["surface"], highlightbackground=p["line"], highlightthickness=1, padx=6, pady=0)
    top.pack(fill="x", padx=8, pady=(0, 6))
    app.tab_bar = top
    app.tabs, app.group_buttons, app.group = {}, {}, None

    def button(key, command, size, padx):
        return tk.Button(top, text=t(key), relief="flat", bd=0, padx=padx, pady=6, cursor="hand2", highlightthickness=0, takefocus=False, overrelief="flat",
                         bg=p["surface"], fg=p["muted"], activebackground=p["hover"], activeforeground=p["ink"], font=fnt(theme.FONT, size), command=command)
    for g, keys in app.GROUPS:
        b = app.group_buttons[g] = button(g, lambda keys=keys: app.show_page(app.last_in.get(keys, keys[0])), 9, 8)
        b.pack(side="left", padx=(0, 2), pady=3)
    if app.GROUPS:
        app.group_line = tk.Frame(top, bg=p["line"], width=1)
        app.group_line.pack(side="left", fill="y", padx=(6, 8), pady=5)
    for k in app.PAGES:
        b = app.tabs[k] = button(k, lambda k=k: app.show_page(k), 10, 10)
        if not app.GROUPS:
            b.pack(side="left", padx=(0, 4), fill="y")
    app.tab_mark = tk.Frame(top, bg=p["accent"], height=app.px(2))


def show_tab(app, key: str) -> None:
    """The colours of the tab row for the open tab, and the tabs of its group."""
    p = app.pal
    group = next(((g, keys) for g, keys in app.GROUPS if key in keys), None)
    if group is not None:
        app.last_in[group[1]] = key
        if group[0] != app.group:
            app.group = group[0]
            for b in app.tabs.values():
                b.pack_forget()
            for k in group[1]:
                app.tabs[k].pack(side="left", padx=(0, 4), fill="y")
        for g, b in app.group_buttons.items():
            on = g == app.group
            b.configure(bg=p["hover"] if on else p["surface"], fg=p["ink"] if on else p["muted"], activebackground=p["hover"], activeforeground=p["ink"])
    for k, b in app.tabs.items():
        on = k == key
        b.configure(fg=p["ink"] if on else p["muted"], bg=p["surface"], activebackground=p["hover"], activeforeground=p["ink"], font=fnt(theme.FONT, 10, "bold" if on else ""))
    app.tab_mark.configure(bg=p["accent"])
    app.tab_mark.place(in_=app.tabs[key], relx=0, rely=1.0, anchor="sw", relwidth=1.0, height=app.px(2))
    app.tab_mark.lift()


# ------------------------------------------------------------------------------------------------ the line at the bottom
def status_line(app) -> None:
    """What the program says at the left; the random seed and the language at the right."""
    p = app.pal
    line = tk.Frame(app.root, bg=p["bg"])
    line.pack(side="bottom", fill="x", padx=8, pady=(4, 5))
    app.status_bar = line
    app.lang_words = {}
    for code in ("en", "tr"):
        w = tk.Label(line, text=code.upper(), bg=p["bg"], cursor="hand2", padx=4, font=fnt(theme.FONT, 9))
        w.pack(side="right")
        w.bind("<Button-1>", lambda _e, c=code: app.set_language(c) if c != app.lang else None)
        Tooltip(w, "Türkçe" if code == "tr" else "English")
        app.lang_words[code] = w
        if code == "en":
            app.lang_bar = tk.Label(line, text="|", bg=p["bg"], fg=p["line"], font=fnt(theme.FONT, 9))
            app.lang_bar.pack(side="right")
    app.seed_word = tk.Label(line, bg=p["bg"], fg=p["muted"], padx=12, font=fnt(theme.FONT, 9))
    app.seed_word.pack(side="right")
    Tooltip(app.seed_word, lambda: app.t("tip_seed"))
    app.badge = tk.Label(line, bg=p["bg"], fg=p["warn"], padx=8, font=fnt(theme.FONT, 9, "bold"))
    app.badge.pack(side="right")
    app.status = tk.Label(line, text=app.t("hint_start", e=app.t("cmd_hint")), bg=p["bg"], fg=p["muted"], anchor="w", padx=2, font=fnt(theme.FONT, 9))
    app.status.pack(side="left", fill="x", expand=True)
    Tooltip(app.status, lambda: app.status.cget("text") if app.status.winfo_reqwidth() > app.status.winfo_width() + 1 else "")
    look_status(app)


def look_status(app) -> None:
    p = app.pal
    for code, w in app.lang_words.items():
        on = code == app.lang
        w.configure(fg=p["ink"] if on else p["muted"], bg=p["bg"], font=fnt(theme.FONT, 9, "bold" if on else ""))
    app.badge.configure(text=app.t("in_badge") if instructor.on() else "", bg=p["bg"], fg=p["warn"])
    seen = bool(app.USES_SEED and app.page is not None and app.page.uses_seed())
    s = app.seed_var.get().strip()
    app.seed_word.configure(text=app.t("seed_word", s=s if s else app.t("seed_free")) if seen else "", fg=p["muted"], bg=p["bg"])
