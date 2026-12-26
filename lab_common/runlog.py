"""Which run is going on in a laboratory window, and what it leaves for the history (lab_common.history).

A run begins when the user presses Start (or a page starts another calculation at the user's wish) and ends when its
calculation is finished, stopped or failed. This is kept here and not where threads are started, because many tabs calculate at
once, without a thread. What a tab shows by itself when it is opened is not a run.

Only graphs drawn since the run began are kept: after a run that was stopped early the window still shows the graphs of the
run before, and these must not be taken for its result."""
from __future__ import annotations

from lab_common import history as H


class RunLog:
    def __init__(self, app):
        self.app = app
        self.history = H.History(app.KEY)
        self.run = None                        # the run that goes on, or None
        self._stamps: list[int] = []

    def mark(self) -> None:
        """Before a run starts: what the graphs show now is not its result."""
        self._stamps = [g.stamp for g in self.app.plots]

    def begin(self, note: str = "") -> None:
        """The page has started: its settings (with the seed it took) are the run."""
        from lab_common.version import __version__
        app = self.app
        pg = app.page
        form = pg.form_choice()
        title = app.t(pg.key) + (f" · {pg.vars[form[0]].get()}" if form is not None and form[0] in pg.vars else "") + (f" · {note}" if note else "")
        labels = {k: [pg.label_of(k), v.get()] for k, v in pg.vars.items() if form is None or k != form[0]}
        d = app.experiment()
        self.run = self.history.begin(pg.key, d, title=title, seed=d.get("seed"), note=note, lang=app.lang, version=__version__, labels=labels)
        if app.worker is None and not pg.live():
            self.close("done")
        else:
            self.tell()

    def close(self, status: str | None = None, error: str = "") -> None:
        """The run ended; status None: something else follows (Stop, another run or tab), so a calculation that was still going
        on was cancelled."""
        app, run = self.app, self.run
        if run is None:
            return
        pg = app.page
        if status == "done" and pg.live():     # its thread is finished, the tab itself goes on
            return
        self.run = None
        if status is None:
            status = "cancelled" if app.worker is not None or pg.live() else "done"
        graphs, data, info = self.result(pg)
        if status == "done" and graphs is None and data is None:
            status, error = "failed", error or app.status.cget("text")
        self.history.finish(run, status, graphs=graphs, data=data, info=info, error=error)
        self.tell()

    def result(self, pg):
        """(graphs, table, text) of the run that is on the screen. A tab whose graphs move with the animation is read at its
        end, so that runs can be compared, and put back where it was."""
        app = self.app
        if not app.has_result():
            return None, None, ""
        was, playing = pg.progress(), getattr(pg, "playing", None)
        if was is not None and not pg.live():
            draw = app.view.draw
            app.view.draw = lambda: None       # the 3D picture does not have to follow there and back
            try:
                pg.seek(1.0)
                pg.tick(0)
                graphs = self.graphs()
                pg.seek(was)
                pg.tick(0)
            finally:
                app.view.draw = draw
                if playing is not None:
                    pg.playing = playing
        else:
            graphs = self.graphs()
        tab = pg.table()
        seed = app.last_seed if app.USES_SEED and pg.uses_seed() else None
        return graphs, None if tab is None else H.table_text(app.NAME, tab, seed), app.info_text().strip()

    def graphs(self):
        app = self.app
        specs = [g.spec if g.spec is not None and g.spec["series"] and g.stamp != old else None for g, old in zip(app.plots, self._stamps)]
        return H.graphs_to_dict(specs, {app.pal["ink"]: "ink", app.pal["muted"]: "muted"}) if any(s is not None for s in specs) else None

    def colours(self) -> dict:
        return {k: self.app.pal[k] for k in ("ink", "muted")}

    def tell(self) -> None:
        """The open history window lists what changed."""
        w = self.app.runs_window
        if w is not None and w.alive():
            w.refresh()

    def show(self, run) -> str:
        """Set the tab up as the run was and show its graphs and its text again, without calculating. Returns the message."""
        from lab_common import experiment as EX
        app = self.app
        name = run.title
        if run.newer:
            msg = app.t("hs_newer", v=run.schema, n=H.SCHEMA)
            app.say(msg, error=True)
            return msg
        try:
            d = EX.validate(run.experiment, name, app.KEY, app._lab_names())
            said = app._restore(d, name, keep=True)
        except EX.ExperimentError as exc:
            msg = app.t(exc.key, **exc.kw)
            app.say(msg, error=True)
            return msg
        app.stop(quiet=True)                   # the tab began to draw its example: what follows is the stored result
        graphs = self.history.graphs(run, self.colours())
        when = H.when(run.created_at)
        head = app.t("hs_shown", d=when.strftime("%d.%m.%Y %H:%M:%S") if when else "?", s=app.t("hs_s_" + run.status) if run.status in H.STATUSES else run.status,
                     v=run.program_version or "?")
        text = self.history.text(run, "info")
        if graphs is None and text is None:
            msg = app.t("hs_only_settings", n=name)
            app.say(msg)
            return msg
        for g, q in zip(app.plots, (graphs or []) + [None] * 3):
            if q is None:
                g.blank()
            else:
                g.show(**q)
        v = app.view
        if v.image is None and v.lines is None and v.dots is None and not v.frames and not v.faces:
            v.caption = [app.t("hs_no_picture")]             # a picture that only a calculation can draw
            v.draw()
        app.set_info(head + "\n\n" + (text or ""))
        app.page.info_lines = [head, "", *(text or "").splitlines()]
        app.current_file = None                # File → Save must not write this set-up over the file opened before
        app.show_title()
        msg = app.t("hs_back_seed", n=name, s=run.seed) if run.seed is not None and d["seed"] is not None else app.t("hs_back", n=name)
        for opened in (app.t("exp_opened_seed", f=name, s=d["seed"]), app.t("exp_opened", f=name)):
            if said.startswith(opened):
                msg += said[len(opened):]      # fields of another version that were skipped or missing
                break
        app.say(msg)
        return msg
