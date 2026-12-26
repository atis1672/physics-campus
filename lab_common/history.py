"""The runs of a laboratory, kept so that an old one can be shown again and compared (Experiment → Run history).

Every run that the user starts leaves a folder of its own under the settings folder:

    runs/<lab_key>/<job_id>/manifest.json     what was run, when, how it ended; the only file that must exist
                            graphs.json       the graphs as they were drawn (the numbers, not a picture)
                            data.csv          the table that File → Export → Data writes
                            info.txt          the text of the results box

The settings are the content of an experiment file (lab_common.experiment), unchanged, under "experiment": there is no second
format for them. The layout is meant for the job queue and the project folder of a later version too: the manifest has a schema
number, artifacts are paths relative to the folder, and a reader ignores fields it does not know. A record of a newer schema is
listed but not opened, changed or thrown away; a record that cannot be read is counted and left alone. The student's number,
measurements and predictions are not kept here (the number is never remembered on a computer; the table has its own file).

No window here (lab_common.history_window shows it) and no Tk: the job of drawing the graphs again is the caller's."""
from __future__ import annotations

import csv
import io
import json
import math
import os
import secrets
import tempfile
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

import numpy as np

from lab_common import experiment as EX
from lab_common.settings import settings_dir

FORMAT = "physics-campus-run"
SCHEMA = 1                                     # raise when an older program could misread a record of the new one
STATUSES = ("queued", "running", "done", "cancelled", "failed")
KEEP = 50                                      # runs kept for each laboratory; the oldest go first
FILES = {"graphs": "graphs.json", "data": "data.csv", "info": "info.txt"}
MANIFEST = "manifest.json"
MAX_BYTES = 60_000_000                         # a file bigger than this is not one of ours


@dataclass
class Run:
    """One run. experiment: the dictionary of lab_common.experiment.make; labels: field -> [its label, the value as shown], only
    for lists (never read back into a form)."""
    job_id: str
    lab_key: str
    page_key: str
    experiment: dict
    title: str = ""                            # "tab · experiment", in the language of the run
    status: str = "queued"
    seed: int | None = None
    created_at: str = ""
    started_at: str = ""
    finished_at: str = ""
    duration_s: float | None = None
    progress: float | None = None
    error: str = ""
    note: str = ""                             # another way the run was started, e.g. the threshold search of the Crystal tab
    lang: str = ""
    program_version: str = ""
    labels: dict = field(default_factory=dict)
    artifacts: dict = field(default_factory=dict)
    schema: int = SCHEMA
    folder: Path | None = None                 # None: the folder could not be written, the run lives in memory only
    memory: dict = field(default_factory=dict)

    @property
    def newer(self) -> bool:
        return self.schema > SCHEMA

    @property
    def kind(self):
        form = self.experiment.get("form")
        return form["value"] if isinstance(form, dict) and "value" in form else None

    @property
    def group(self) -> tuple:
        """Runs of one group have the same graphs and can be compared."""
        return self.page_key, self.kind

    def fields(self) -> dict:
        f = self.experiment.get("fields")
        return dict(f) if isinstance(f, dict) else {}

    def manifest(self) -> dict:
        return {"format": FORMAT, "schema": self.schema, "job_id": self.job_id, "lab_key": self.lab_key, "page_key": self.page_key, "title": self.title,
                "status": self.status, "seed": self.seed, "created_at": self.created_at, "started_at": self.started_at, "finished_at": self.finished_at,
                "duration_s": self.duration_s, "progress": self.progress, "error": self.error, "note": self.note, "lang": self.lang,
                "program_version": self.program_version, "experiment": self.experiment, "labels": self.labels, "artifacts": self.artifacts}


def now() -> str:
    return datetime.now().astimezone().isoformat(timespec="milliseconds")


def when(s: str) -> datetime | None:
    try:
        return datetime.fromisoformat(s)
    except (TypeError, ValueError):
        return None


def new_id() -> str:
    """Sorts by time and is a legal folder name on Windows."""
    return datetime.now().strftime("%Y%m%d-%H%M%S-") + secrets.token_hex(3)


def settings_only(d: dict) -> dict:
    """The experiment without what belongs to the student."""
    d = {k: v for k, v in d.items() if k not in ("measurements", "predictions", "student")}
    d["format_version"] = EX.PLAIN
    return d


def _write(path: Path, text: str) -> None:
    """Through a temporary file, so that a power cut leaves the old file or none, never half of one."""
    fd, tmp = tempfile.mkstemp(prefix=".run_", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


# ------------------------------------------------------------------------------------------------------- the graphs
def _numbers(v) -> list:
    """A list for JSON: a missing or infinite value becomes null."""
    return [float(x) if math.isfinite(x) else None for x in np.asarray(v, float).ravel().tolist()]


def _array(v) -> np.ndarray:
    return np.array([math.nan if x is None else float(x) for x in v], float)


def graphs_to_dict(specs, names: dict | None = None) -> dict:
    """The graphs (Plot.spec, or None for an empty one) as JSON; names: colour -> its name in the theme, so that black ink of
    the light theme does not end up on the dark one."""
    names = {str(k).lower(): v for k, v in (names or {}).items()}

    def colour(c):
        return "@" + names[str(c).lower()] if str(c).lower() in names else str(c)
    out = []
    for s in specs:
        if s is None:
            out.append(None)
            continue
        ser = []
        for q in s["series"]:
            d = {"kind": q[0], "x": _numbers(q[1]), "y": _numbers(q[2]), "color": colour(q[3]), "name": str(q[4])}
            if len(q) > 5:
                d["err"] = _numbers(q[5])
            ser.append(d)
        out.append({"title": str(s["title"]), "xlabel": str(s["xlabel"]), "ylabel": str(s["ylabel"]), "logx": bool(s["logx"]), "logy": bool(s["logy"]),
                    "xlim": None if s["xlim"] is None else [float(v) for v in s["xlim"]], "ylim": None if s["ylim"] is None else [float(v) for v in s["ylim"]],
                    "marks": [[float(v), colour(c), str(t)] for v, c, t in s["marks"]], "note": str(s["note"]),
                    "xticks": None if not s["xticks"] else [[float(v), str(t)] for v, t in s["xticks"]], "series": ser})
    return {"schema": SCHEMA, "graphs": out}


def graphs_from_dict(d, colours: dict | None = None) -> list:
    """Back to the arguments of Plot.show (or None); raises ValueError on anything that is not a list of graphs."""
    colours = colours or {}

    def colour(c):
        c = str(c)
        return colours.get(c[1:], "#888888") if c.startswith("@") else c
    try:
        out = []
        for g in d["graphs"]:
            if g is None:
                out.append(None)
                continue
            ser = []
            for q in g["series"]:
                t = (str(q["kind"]), _array(q["x"]), _array(q["y"]), colour(q["color"]), str(q["name"]))
                ser.append(t + ((_array(q["err"]),) if "err" in q else ()))
            out.append({"title": str(g["title"]), "series": ser, "xlabel": str(g["xlabel"]), "ylabel": str(g["ylabel"]), "logx": bool(g["logx"]),
                        "logy": bool(g["logy"]), "xlim": None if g["xlim"] is None else tuple(float(v) for v in g["xlim"]),
                        "ylim": None if g["ylim"] is None else tuple(float(v) for v in g["ylim"]), "marks": [(float(v), colour(c), str(t)) for v, c, t in g["marks"]],
                        "note": str(g["note"]), "xticks": None if not g["xticks"] else [(float(v), str(t)) for v, t in g["xticks"]]})
        return out
    except (KeyError, TypeError, IndexError) as exc:
        raise ValueError(f"not the graphs of a run: {exc}") from None


def table_text(name: str, tab, seed=None) -> str:
    """The CSV of a page's table (File → Export → Data writes the same)."""
    fh = io.StringIO()
    fh.write(f"# {name}: {tab[2]}\n")
    if seed is not None:
        fh.write(f"# seed: {seed}\n")
    w = csv.writer(fh)
    w.writerow(tab[0])
    w.writerows([[f"{v:.8g}" if isinstance(v, float) else v for v in r] for r in tab[1]])
    return fh.getvalue()


# -------------------------------------------------------------------------------------------------------- the store
class History:
    def __init__(self, lab: str, root: Path | None = None, keep: int = KEEP):
        self.lab, self.keep = lab, keep
        self._root = root
        self.unsaved: list[Run] = []           # runs whose folder could not be written
        self.unreadable = 0                    # records that the last runs() could not read
        self.problem = ""                      # why the last writing failed
        self._cache: dict = {}

    @property
    def folder(self) -> Path:
        return (self._root or settings_dir() / "runs") / self.lab

    # ----------------------------------------------------------------- writing
    def begin(self, page_key: str, experiment: dict, *, title="", seed=None, note="", lang="", version="", labels=None) -> Run:
        t = now()
        r = Run(new_id(), self.lab, page_key, settings_only(experiment), title=title, status="running", seed=seed, created_at=t, started_at=t, note=note, lang=lang,
                program_version=version, labels=labels or {})
        try:
            f = self.folder / r.job_id
            f.mkdir(parents=True)
            r.folder = f
            self._save(r)
        except OSError as exc:
            self.problem = str(exc)
            r.folder = None
            self.unsaved.append(r)
        return r

    def _save(self, r: Run) -> None:
        _write(r.folder / MANIFEST, json.dumps(r.manifest(), ensure_ascii=False, indent=1, allow_nan=False))

    def finish(self, r: Run, status: str, *, graphs: dict | None = None, data: str | None = None, info: str = "", error: str = "") -> Run:
        """The end of a run with what it left. A run that repeats an older one exactly (same settings, seed and graphs) replaces it."""
        r.status, r.error, r.finished_at = status, error, now()
        a, b = when(r.started_at), when(r.finished_at)
        r.duration_s = round((b - a).total_seconds(), 3) if a and b else None
        r.progress = 1.0 if status == "done" else r.progress
        got = {"graphs": None if graphs is None else json.dumps(graphs, ensure_ascii=False, separators=(",", ":"), allow_nan=False), "data": data, "info": info or None}
        got = {k: v for k, v in got.items() if v is not None}
        if r.folder is not None:
            try:
                for k, text in got.items():    # the manifest last: it never names a file that is not there
                    _write(r.folder / FILES[k], text)
                r.artifacts = {k: FILES[k] for k in got}
                self._save(r)
            except OSError as exc:
                self.problem = str(exc)
                r.folder = None
                self.unsaved.append(r)
        if r.folder is None:
            r.memory, r.artifacts = got, {}
        if status == "done" and "graphs" in got:
            for old in self.runs():
                if old.job_id != r.job_id and self._same(old, r) and self.text(old, "graphs") == got["graphs"]:
                    self.delete(old)
        self.prune()
        return r

    @staticmethod
    def _same(a: Run, b: Run) -> bool:
        key = lambda r: (r.status, r.newer, r.group, r.fields(), r.seed, r.note, r.lang, r.program_version)  # noqa: E731
        return key(a) == key(b)

    def prune(self) -> None:
        """Only what this program understands goes, the oldest first."""
        own = [r for r in self.runs() if not r.newer]
        for r in own[self.keep:]:
            self.delete(r)

    def delete(self, r: Run) -> bool:
        """The files of the run that this program wrote; anything else in its folder stays, and then the folder too."""
        if r in self.unsaved:
            self.unsaved.remove(r)
            return True
        if r.folder is None or r.newer or r.folder.parent != self.folder:
            return False
        try:
            for name in (MANIFEST, *FILES.values()):
                (r.folder / name).unlink(missing_ok=True)
            r.folder.rmdir()
        except OSError as exc:
            self.problem = str(exc)
        self._cache.pop(r.folder.name, None)
        return not (r.folder / MANIFEST).exists()

    # ----------------------------------------------------------------- reading
    def runs(self) -> list[Run]:
        """Newest first. Folders without a manifest are not ours; manifests that cannot be read are counted."""
        out, seen, bad = [], set(), 0
        try:
            folders = [p for p in self.folder.iterdir() if p.is_dir()]
        except OSError:
            folders = []
        for f in folders:
            m = f / MANIFEST
            try:
                st = m.stat()
            except OSError:
                continue
            seen.add(f.name)
            stamp = (st.st_mtime_ns, st.st_size)
            if self._cache.get(f.name, (None,))[0] != stamp:
                self._cache[f.name] = (stamp, read_manifest(m, self.lab))
            r = self._cache[f.name][1]
            if r is None:
                bad += 1
            else:
                out.append(r)
        self._cache = {k: v for k, v in self._cache.items() if k in seen}
        self.unreadable = bad
        return sorted(out + self.unsaved, key=lambda r: (r.created_at, r.job_id), reverse=True)

    def text(self, r: Run, what: str) -> str | None:
        """An artifact as text, or None. The path in a manifest is followed only inside the folder of its run."""
        if r.folder is None:
            return r.memory.get(what)
        name = r.artifacts.get(what)
        if not isinstance(name, str) or not name:
            return None
        try:
            base = r.folder.resolve()
            p = (base / name).resolve()
            if base not in p.parents or p.stat().st_size > MAX_BYTES:
                return None
            with open(p, encoding="utf-8", newline="") as fh:
                return fh.read()
        except (OSError, ValueError):
            return None

    def graphs(self, r: Run, colours: dict | None = None) -> list | None:
        """The graphs of a run (arguments of Plot.show), or None when it left none that can be read."""
        text = self.text(r, "graphs")
        if text is None:
            return None
        try:
            return graphs_from_dict(json.loads(text), colours)
        except ValueError:
            return None


def read_manifest(path: Path, lab: str) -> Run | None:
    """A run from its manifest, or None when it is not one that can be shown. Fields it does not know are ignored; fields that
    are missing or of a wrong type get their default; nothing here raises."""
    try:
        if path.stat().st_size > MAX_BYTES:
            return None
        d = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError, RecursionError):
        return None
    if not isinstance(d, dict) or d.get("format") != FORMAT:
        return None
    schema = d.get("schema")
    if not isinstance(schema, int) or isinstance(schema, bool) or schema < 1:
        return None

    def text(k):
        return d[k] if isinstance(d.get(k), str) else ""

    def num(k):
        v = d.get(k)
        return v if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) else None
    exp = d.get("experiment") if isinstance(d.get("experiment"), dict) else {}
    page = text("page_key")
    if d.get("lab_key") != lab or not page:
        return None
    seed = d.get("seed")
    labels = d.get("labels") if isinstance(d.get("labels"), dict) else {}
    arts = d.get("artifacts") if isinstance(d.get("artifacts"), dict) else {}
    return Run(path.parent.name, lab, page, exp, title=text("title") or page, status=text("status") or "?", seed=seed if isinstance(seed, int) and not isinstance(seed, bool) else None,
               created_at=text("created_at"), started_at=text("started_at"), finished_at=text("finished_at"), duration_s=num("duration_s"), progress=num("progress"),
               error=text("error"), note=text("note"), lang=text("lang"), program_version=text("program_version"),
               labels={k: v for k, v in labels.items() if isinstance(v, list) and len(v) == 2 and all(isinstance(q, str) for q in v)}, artifacts=arts, schema=schema,
               folder=path.parent)


# ------------------------------------------------------------------------------------------------------- comparing
class CompareError(ValueError):
    """key: a text of lab_common.texts (with its values)."""

    def __init__(self, key: str, **kw):
        super().__init__(key)
        self.key, self.kw = key, kw


@dataclass
class Difference:
    x: np.ndarray
    d: np.ndarray                              # other minus reference
    err: np.ndarray | None                     # both uncertainties in quadrature; only when the points are the same
    interpolated: bool
    lo: float
    hi: float


def differing(runs) -> list:
    """The settings that are not the same in all runs: [(label, [value of each run as shown])], the seed last."""
    keys = list(dict.fromkeys(k for r in runs for k in r.fields()))
    out = []
    for k in keys:
        raw = [r.fields().get(k) for r in runs]
        if len(set(raw)) > 1:
            lab = next((r.labels[k][0] for r in runs if k in r.labels), k)
            out.append((lab, [r.labels[k][1] if k in r.labels else ("–" if v is None else v) for r, v in zip(runs, raw)]))
    seeds = [r.seed for r in runs]
    if len(set(seeds)) > 1:
        out.append(("@seed", ["–" if s is None else str(s) for s in seeds]))
    return out


def outline(q):
    """The bars of a histogram as the line of their tops (bars of several runs would hide each other); other series as they are."""
    if q[0] != "bars":
        return q
    x, y = np.asarray(q[1], float).ravel(), np.asarray(q[2], float).ravel()
    if len(x) != len(y) + 1:
        return ("line", x, y, *q[3:5])
    return ("line", np.repeat(x, 2)[1:-1], np.repeat(y, 2), *q[3:5])


def difference(ref, other) -> Difference:
    """other − ref for two series of a graph. The same x: point by point. Different x: other is interpolated linearly at the x of
    ref, over the range that both have. Bars need the same edges, because a count depends on the width of its bar; a curve that
    is no function of x (a loop, a cloud of points) has no difference. Raises CompareError."""
    if ref[0] != other[0]:
        raise CompareError("hs_no_kind")
    xa, ya, xb, yb = (np.asarray(v, float).ravel() for v in (ref[1], ref[2], other[1], other[2]))
    if ref[0] == "bars":
        if len(xa) != len(xb) or not np.allclose(xa, xb, rtol=1e-9, atol=1e-12 * max(np.ptp(xa), 1e-300)):
            raise CompareError("hs_no_bars")
        c = 0.5 * (xa[1:] + xa[:-1]) if len(xa) == len(ya) + 1 else xa
        return Difference(c, yb - ya, None, False, float(xa[0]), float(xa[-1]))
    if ref[0] == "scatter":
        raise CompareError("hs_no_function")
    ea, eb = (np.asarray(q[5], float).ravel() if len(q) > 5 else None for q in (ref, other))

    def clean(x, y, e, kind):
        k = np.isfinite(x) & np.isfinite(y)
        x, y, e = x[k], y[k], None if e is None or len(e) != len(k) else e[k]
        if len(x) > 1 and kind == "line" and np.all(np.diff(x) < 0) or kind != "line":
            o = np.argsort(x, kind="stable")
            x, y, e = x[o], y[o], None if e is None else e[o]
        if len(x) == 0 or np.any(np.diff(x) <= 0):
            raise CompareError("hs_no_function")
        return x, y, e
    xa, ya, ea = clean(xa, ya, ea, ref[0])
    xb, yb, eb = clean(xb, yb, eb, other[0])
    if len(xa) == len(xb) and np.allclose(xa, xb, rtol=1e-9, atol=1e-12 * max(np.ptp(xa), 1e-300)):
        err = None if ea is None or eb is None or not (np.any(ea > 0) or np.any(eb > 0)) else np.hypot(ea, eb)
        return Difference(xa, yb - ya, err, False, float(xa[0]), float(xa[-1]))
    lo, hi = max(xa[0], xb[0]), min(xa[-1], xb[-1])
    k = (xa >= lo) & (xa <= hi)
    if k.sum() < 2 or len(xb) < 2:
        raise CompareError("hs_no_overlap")
    return Difference(xa[k], np.interp(xa[k], xb, yb) - ya[k], None, True, float(lo), float(hi))


def comparable(graphs, index: int) -> None:
    """Raises CompareError when graph index is missing in a run or its axes are not the same quantity and unit."""
    got = [g[index] if g is not None and index < len(g) else None for g in graphs]
    if any(g is None or not g["series"] for g in got):
        raise CompareError("hs_no_graph")
    for k in ("xlabel", "ylabel"):
        names = [g[k] for g in got]
        if len(set(names)) > 1:
            raise CompareError("hs_no_units", a=" / ".join(n or "–" for n in names))
    if len({repr(g["xticks"]) for g in got}) > 1:
        raise CompareError("hs_no_names")
