"""Instructor mode (pls-43): the answer key is in no menu, no palette entry, no typed or spoken sentence and cannot be written while the mode is
off; it is off when a program starts; the PIN is kept as a salted hash only; laboratories opened from here share the mode."""
import json
import os
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
TMP = Path(tempfile.mkdtemp())
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = str(TMP)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


def finish():
    print(f"\n{sum(results)}/{len(results)} passed")
    sys.exit(0 if all(results) else 1)


from lab_common import instructor as I  # noqa: E402
from lab_common import answer_key  # noqa: E402
from lab_common.texts import COMMON  # noqa: E402

FILE = TMP / "settings.json"


def fails(f, *a):
    try:
        f(*a)
    except I.InstructorError as exc:
        return exc.key
    return None


check("off at first, no PIN", not I.on() and not I.has_pin())
check("the key cannot be built while the mode is off", fails(answer_key.build, None, "X", [1]) == "in_off", fails(answer_key.build, None, "X", [1]))
check("a PIN can only be set while it is on", fails(I.set_pin, "1234") == "in_off")
I.turn_on()
check("without a PIN it simply opens", I.on())
check("a PIN has 4 to 32 characters", fails(I.set_pin, "123") == "in_length" and fails(I.set_pin, "1" * 33) == "in_length")
I.set_pin("48-ab ğ")
kept = json.loads(FILE.read_text(encoding="utf-8"))["instructor_pin"]
check("only the salted hash is stored", set(kept) == {"salt", "rounds", "hash"} and "48-ab" not in FILE.read_text(encoding="utf-8") and kept["rounds"] >= 100000 and len(kept["hash"]) == 64)
one = kept["hash"]
I.set_pin("48-ab ğ")
check("the same PIN gives another hash each time (salt)", json.loads(FILE.read_text(encoding="utf-8"))["instructor_pin"]["hash"] != one)
I.turn_off()
check("a wrong PIN is refused, the right one opens", fails(I.turn_on, "0000") == "in_wrong" and not I.on() and fails(I.turn_on, "48-ab ğ") is None and I.on())
I.turn_off()
said = [fails(I.turn_on, "x") for _ in range(6)]
check("after five wrong ones the next one waits, the right one too", said[:5] == ["in_wrong"] * 5 and said[5] == "in_wait" and fails(I.turn_on, "48-ab ğ") == "in_wait", said)
I._wrong[:] = [0, 0.0]
d = json.loads(FILE.read_text(encoding="utf-8")); d.pop("instructor_pin"); FILE.write_text(json.dumps(d), encoding="utf-8")
check("a forgotten PIN: with the entry deleted from settings.json it opens without one", fails(I.turn_on) is None and I.on())
import subprocess  # noqa: E402
code = "from lab_common import instructor as I; print(I.on())"
env = {k: v for k, v in os.environ.items() if k != I.ENV}
check("a program started by hand has it off, one started from here has it on", subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=env, capture_output=True, text=True).stdout.strip() == "False"
      and subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True).stdout.strip() == "True")
I.turn_off()
from lab_common.help_program import SECTIONS  # noqa: E402
check("the help says how to reset a forgotten PIN and that it is no real protection", all(any("instructor_pin" in s[i] and w in s[i] for s in SECTIONS) for i, w in enumerate(("gerçek bir koruma değildir", "no real protection"))))
from campus.labs import LABS  # noqa: E402

import tkinter as tk
try:
    tk.Tk().destroy()
except tk.TclError as exc:                         # no screen: the rest needs a window
    print("SKIP the windows:", exc)
    finish()

def pump(s=0.05):
    end = time.time() + s
    while time.time() < end:
        root.update()
        time.sleep(0.005)


def labels(m):
    return [m.entrycget(i, "label") for i in range((m.index("end") or 0) + 1) if m.type(i) != "separator"]


def open_lab(key, lang="tr", mode="light", scaling=None, size="1320x740", **more):
    global root, app, errors
    (TMP / "settings.json").write_text(json.dumps({"theme": mode, "language": lang, **more}), encoding="utf-8")
    from lab_common import settings, textsize
    settings.set_language(lang)
    textsize._step = None
    root, errors = tk.Tk(), []
    if scaling:
        root.tk.call("tk", "scaling", scaling)
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
    app = __import__(f"{key}_lab.gui", fromlist=["App"]).App(root)
    root.geometry(size + "+0+0")
    pump(0.3)
    return app


from lab_common import palette as P  # noqa: E402
from lab_common.instructor_box import InstructorBox  # noqa: E402


def boxes(w):
    out = []
    for c in w.winfo_children():
        out += ([c] if isinstance(c, InstructorBox) else []) + boxes(c)
    return out


for lab in LABS:
    key = lab.key
    for lang in ("tr", "en"):
        I.turn_off()
        open_lab(key, lang)
        i = 0 if lang == "tr" else 1
        want = COMMON["key_menu"][i]
        names = lambda: [n for e in P.entries(app) for n in e.names]
        check(f"{key}/{lang}: off: no answer key in the menu or the palette, student data stays", want not in labels(app.exp_menu) and COMMON["st_menu"][i] in labels(app.exp_menu)
              and not any(want.rstrip("…") in n for n in names()) and not app.badge.cget("text"))
        check(f"{key}/{lang}: off: neither the command nor a sentence opens it", app.open_answer_key() is None and P.sentence(app, want.rstrip("…")) is None)
        app.open_instructor(); pump(0.1)
        b = boxes(root)[0]
        b.toggle_for_test = [w for w in b.winfo_children() if w.winfo_class() == "TButton"][0]
        b.toggle_for_test.invoke(); pump(0.1)
        check(f"{key}/{lang}: switched on in the window of the mode: menu, palette and the badge show it", I.on() and want in labels(app.exp_menu)
              and any(want.rstrip("…") in n for n in names()) and app.badge.cget("text") == COMMON["in_badge"][i], labels(app.exp_menu))
        kd = app.open_answer_key(); pump(0.05)
        check(f"{key}/{lang}: on: the key opens", kd is not None)
        app.set_language("en" if lang == "tr" else "tr"); pump(0.1)
        check(f"{key}/{lang}: the menu keeps it after a change of language", COMMON["key_menu"][1 - i] in labels(app.exp_menu))
        I.turn_off(); app.instructor_changed(); pump(0.05)
        check(f"{key}/{lang}: off again: gone at once", COMMON["key_menu"][1 - i] not in labels(app.exp_menu) and not app.badge.cget("text"), labels(app.exp_menu))
        check(f"{key}/{lang}: no error", not errors, errors)
        app.close()
finish()
