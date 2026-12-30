"""Undo and redo of the settings of an experiment (Edit → Undo, Ctrl+Z).

Each tab has steps of its own: a value typed, a list chosen, another experiment of the tab, a file opened, a command that set several
fields at once. A step brings the settings back and nothing else. The measurement table, the predictions, the runs kept and every
file stay as they are, and a calculation that is running goes on with the settings it was started with."""
from __future__ import annotations

from lab_common.edit_actions import History, HistoryProvider, t as word, touch


class FormUndo:
    """What Undo acts on when the keyboard is not in a text of its own: the form of the open tab (a provider of edit_actions)."""

    def __init__(self, app):
        self.app = app
        self.steps: dict[str, History] = {}
        self.keep: dict = {}                       # settings to bring back when the window is built again (another language)
        self._job = None

    # ---------------------------------------------------------------- settings of a tab
    def state(self, pg) -> dict:
        form = pg.form_choice()
        d = {"form": form[1] if form is not None else None}
        d.update({k: pg.get(k) for k in pg.vars if form is None or k != form[0]})
        if pg is self.app.page and self.app.USES_SEED and pg.uses_seed():
            auto = bool(self.app.seed_auto.get())
            d["seed_auto"] = auto
            d["seed"] = None if auto else self.app.seed_var.get()
        return d

    def put(self, pg, d: dict) -> None:
        form = pg.form_choice()
        other = form is not None and form[1] != d.get("form") and pg.can_choose(d["form"])
        if other:
            pg.choose(d["form"])                   # stops what runs, as choosing it in the list does
        for k, v in d.items():
            if k in pg.vars and (form is None or k != form[0]) and pg.get(k) != v:
                pg.put(k, v)
        if "seed_auto" in d:
            self.app.seed_auto.set(d["seed_auto"])
            if d["seed"] is not None:
                self.app.seed_var.set(d["seed"])
        if other:
            pg.reset()
            pg.restored()
            self.app.seed_shown()
            self.app.view.draw()

    # ---------------------------------------------------------------- steps
    def opened(self, key: str) -> None:
        """The tab is shown: its steps go on, or begin with the settings it has now."""
        pg = self.app.pages[key]
        if key not in self.steps:
            self.steps[key] = History(lambda: self.state(pg), lambda d: self.put(pg, d), typed=lambda k: k == "seed" or k in pg.vars and k not in pg.maps,
                                      on_change=lambda: touch(self.app.root))
        else:
            self.steps[key].note()
        touch(self.app.root)

    def built(self) -> None:
        """The pages are new (the window was built again): their steps too, with the settings they had."""
        self.steps.clear()
        for k, d in self.keep.items():
            pg = self.app.pages[k]
            if self.state(pg) != d:
                self.put_quietly(pg, d)
        self.keep = {}

    def put_quietly(self, pg, d: dict) -> None:
        form = pg.form_choice()
        if form is not None and form[1] != d.get("form") and pg.can_choose(d["form"]):
            pg.choose(d["form"])
        for k, v in d.items():
            if k in pg.vars and (form is None or k != form[0]) and pg.get(k) != v:
                pg.put(k, v)

    def look(self, *_a) -> None:
        """A field changed: once the program is idle, make it a step (all that changed together is one)."""
        if self._job is None:
            self._job = self.app.root.after_idle(self._note)

    def _note(self) -> None:
        self._job = None
        pg = self.app.page
        h = self.steps.get(pg.key) if pg is not None else None
        if h is not None and self.app.pages.get(pg.key) is pg:
            h.note()

    # ---------------------------------------------------------------- what the icons and keys ask
    def owns_text(self, w) -> bool:
        """Typing in a field of the form, or in the seed, is a step of the tab."""
        return w is self.app.seed_entry or str(w).startswith(str(self.app.left) + ".")

    def name(self, what: tuple) -> str:
        pg, out = self.app.page, []
        if "form" in what:
            return self.app.t("un_form")
        for k in what:
            lab = self.app.t("seed").rstrip(":") if k in ("seed", "seed_auto") else pg.label_of(k)
            if lab not in out:
                out.append(lab)
        return ", ".join(out[:2]) + (" …" if len(out) > 2 else "")

    def say(self, text: str) -> None:
        self.app.say(text)

    def action(self, name: str) -> tuple:
        self._note()
        h = self.steps.get(self.app.page.key) if self.app.page is not None else None
        if h is None or name not in ("undo", "redo"):
            return None, "", word("ea_no_" + name) if name in ("undo", "redo") else ""
        return HistoryProvider(h, self.name, self.app.say).action(name)
