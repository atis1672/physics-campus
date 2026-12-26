"""Experiment files: what a page of a laboratory was set to (tab, experiment, every field, random seed), saved as JSON.

A file is written by LabApp.save_experiment and read back by LabApp.open_experiment; this module only builds, writes and
checks the dictionary, so that it can be tested without a window. Every problem with a file is an ExperimentError whose key
is a text of lab_common.texts (with its values), so that the window can say it in the user's language."""
from __future__ import annotations

import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path

FORMAT = "physics-campus-experiment"
FORMAT_VERSION = 2                            # raise when a file of the new program could not be read by the old one
# Format 2 (1.1.0) adds the student's measurement table, predictions and class code and number. A file without them is still
# written as format 1, so that 1.0.0 opens it; a file with them is format 2, so that 1.0.0 says it is newer instead of
# dropping the measurements without a word.
PLAIN = 1
EXT = ".json"
MAX_BYTES = 1_000_000                         # an experiment file is a few hundred bytes; anything this big is something else
SEED_MAX = 2 ** 32 - 1
# names of the laboratories for the message about a file of another one (a laboratory may not import the start screen;
# test_campus checks that this matches campus.labs.LABS)
LAB_NAMES = {"particle": "Particle Lab", "optics": "Optics Lab", "stat": "Statistical Physics Lab", "quantum": "Quantum Physics Lab", "solid": "Solid State Physics Lab", "plasma": "Plasma Physics Lab"}


class ExperimentError(ValueError):
    """key: a text of lab_common.texts; kw: its values."""

    def __init__(self, key: str, **kw):
        super().__init__(key)
        self.key, self.kw = key, kw


def make(lab: str, page: str, fields: dict, *, form: tuple | None = None, seed: int | None = None, auto_seed: bool = True, version: str = "",
         measurements: dict | None = None, predictions: dict | None = None, student: dict | None = None) -> dict:
    """form: (name, value) of the list that decides the rest of the form (the experiment of a tab), or None.
    measurements: lab_common.measure.Table.to_dict(); predictions: guided key -> {"text", "at"}; student: {"class", "number"}."""
    extra = bool(measurements and measurements.get("rows")) or bool(predictions) or bool(student)
    d = {"format": FORMAT, "format_version": FORMAT_VERSION if extra else PLAIN, "program_version": version, "lab": lab, "page": page}
    if form is not None:
        d["form"] = {"name": form[0], "value": form[1]}
    d["fields"] = {str(k): str(v) for k, v in fields.items()}
    d["seed"] = seed
    d["auto_seed"] = bool(auto_seed)
    if measurements and measurements.get("rows"):
        d["measurements"] = measurements
    if predictions:
        d["predictions"] = {str(k): {"text": str(v.get("text", ""))[:2000], "at": str(v.get("at", ""))} for k, v in predictions.items()}
    if student:
        d["student"] = {"class": str(student["class"]), "number": str(student["number"])}
    d["saved_at"] = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    return d


def write(d: dict, path) -> None:
    """Write through a temporary file in the same folder, so that a failed write leaves no half file behind."""
    path = Path(path)
    fd, tmp = tempfile.mkstemp(prefix=".experiment_", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(d, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def read(path, lab: str, labs: dict | None = None) -> dict:
    """The checked dictionary of an experiment file of laboratory lab; labs: key -> shown name, for the message about a
    file of another laboratory. Raises ExperimentError."""
    path = Path(path)
    try:
        size = path.stat().st_size
    except OSError:
        raise ExperimentError("x_missing", f=path.name) from None
    if size > MAX_BYTES:
        raise ExperimentError("x_not_ours", f=path.name)
    try:
        raw = path.read_bytes()
    except OSError:
        raise ExperimentError("x_missing", f=path.name) from None
    try:
        d = json.loads(raw.decode("utf-8-sig"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ExperimentError("x_broken", f=path.name) from None
    return validate(d, path.name, lab, labs)


def validate(d, name: str, lab: str, labs: dict | None = None) -> dict:
    """The checked dictionary from the content of an experiment file (also kept with every run, lab_common.history); name: how
    the messages call it. Raises ExperimentError."""
    if not isinstance(d, dict) or d.get("format") != FORMAT:
        raise ExperimentError("x_not_ours", f=name)
    v = d.get("format_version")
    if not isinstance(v, int) or isinstance(v, bool) or v < 1:
        raise ExperimentError("x_old", f=name)
    if v > FORMAT_VERSION:
        raise ExperimentError("x_newer", f=name, v=v, n=FORMAT_VERSION, p=str(d.get("program_version") or "?"))
    other = d.get("lab")
    if other != lab:
        names = labs or {}
        if isinstance(other, str) and other in names:
            raise ExperimentError("x_other_lab", f=name, a=names[other], b=names.get(lab, lab))
        raise ExperimentError("x_broken", f=name)
    if not isinstance(d.get("page"), str):
        raise ExperimentError("x_broken", f=name)
    fields = d.get("fields", {})
    if not isinstance(fields, dict) or not all(isinstance(k, str) and isinstance(x, str) for k, x in fields.items()):
        raise ExperimentError("x_broken", f=name)
    form = d.get("form")
    if form is not None and not (isinstance(form, dict) and isinstance(form.get("name"), str) and isinstance(form.get("value"), str)):
        raise ExperimentError("x_broken", f=name)
    seed = d.get("seed")
    if seed is not None and (not isinstance(seed, int) or isinstance(seed, bool) or not 0 <= seed <= SEED_MAX):
        raise ExperimentError("x_broken", f=name)
    if not isinstance(d.get("auto_seed", True), bool):
        raise ExperimentError("x_broken", f=name)
    meas = d.get("measurements")
    if meas is not None:
        from lab_common.measure import MeasureError, Table
        try:
            Table.from_dict(meas)
        except MeasureError:
            raise ExperimentError("x_broken", f=name) from None
    preds = d.get("predictions", {})
    if not isinstance(preds, dict) or not all(isinstance(k, str) and isinstance(v, dict) and isinstance(v.get("text"), str) and isinstance(v.get("at", ""), str)
                                              for k, v in preds.items()):
        raise ExperimentError("x_broken", f=name)
    student = d.get("student")
    if student is not None:
        from lab_common.student import Student, StudentError
        if not isinstance(student, dict):
            raise ExperimentError("x_broken", f=name)
        try:
            Student.make(str(student.get("class", "")), str(student.get("number", "")))
        except StudentError:
            raise ExperimentError("x_broken", f=name) from None
    return {"page": d["page"], "form": None if form is None else (form["name"], form["value"]), "fields": fields, "seed": seed,
            "auto_seed": d.get("auto_seed", True), "program_version": str(d.get("program_version") or ""), "measurements": meas,
            "predictions": {k: {"text": v["text"][:2000], "at": v.get("at", "")} for k, v in preds.items()},
            "student": None if student is None else {"class": student["class"], "number": student["number"]}}


def parse_seed(s: str) -> int | None:
    """A whole number 0 … 2^32−1 typed by the user, or None when it is not one."""
    s = s.strip().replace(" ", "").replace("_", "")
    if not s.isdigit():
        return None
    n = int(s)
    return n if n <= SEED_MAX else None
