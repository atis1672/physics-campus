"""Mouse, wheel and keys over every widget of the laboratories, their tabs and the windows of their menus (pls-44).

Errors would open a message window or be lost; here they are counted. Needs a display.
The buttons are pressed in one language (Turkish; with "en" in English), the rest runs in both.
    python tests/test_every_widget.py            nuclear and particle physics, solid state (the others: test_every_widget_2.py)
    python tests/test_every_widget.py optics en  one laboratory, one language"""
import os
import subprocess
import sys
import tempfile
import threading
import tkinter as tk
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tests")]
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
import webbrowser  # noqa: E402
from tkinter import colorchooser, filedialog, messagebox, simpledialog  # noqa: E402

import widget_sweep as ws  # noqa: E402
from campus.labs import LABS  # noqa: E402
from lab_common import shell  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:2500]}]"), flush=True)


for mod, names, answer in ((messagebox, ("showinfo", "showwarning", "showerror"), "ok"), (messagebox, ("askyesno", "askokcancel", "askretrycancel"), False), (messagebox, ("askyesnocancel",), None),
                           (filedialog, ("askopenfilename", "asksaveasfilename", "askdirectory"), ""), (filedialog, ("askopenfilenames",), ()),
                           (simpledialog, ("askstring", "askinteger", "askfloat"), None), (colorchooser, ("askcolor",), (None, None))):
    for n in names:
        setattr(mod, n, lambda *a, answer=answer, **k: answer)
webbrowser.open = lambda *a, **k: True
shell._open_file = lambda p: None
errors, where = [], [""]


def report(exc_type, exc, tb):
    own = [x for x in traceback.extract_tb(tb) if "tkinter" not in x.filename] or traceback.extract_tb(tb)
    errors.append(f"{where[0]}: {exc_type.__name__}: {exc} ({Path(own[-1].filename).name}:{own[-1].lineno})")


threading.excepthook = lambda a: report(a.exc_type, a.exc_value, a.exc_traceback)
try:
    root = tk.Tk()
except tk.TclError as exc:
    print(f"SKIP: no display ({exc})")
    sys.exit(0)


def wait_window(self, window=None):
    w = window or self
    if w.winfo_exists():
        ws.pump(root, 0.1)
        ws.sweep(w)
    if w.winfo_exists():
        w.destroy()


tk.Misc.wait_window = wait_window
if str(root.tk.call("tk", "windowingsystem")) == "win32":
    tk.Menu.tk_popup = lambda self, *a, **k: None                           # on Windows it waits until the menu is closed by hand
# commands that leave the laboratory, start another program or change what this test sets itself
SKIP = ("Kapat", "Close", "Çıkış", "Exit", "Türkçe", "English", "F11", "Tam ekran", "Full screen")
# buttons that start another program or a download, or close the window
PRESS_SKIP = ("Kapat", "Close", "Türkçe", "English", "İndir", "Download")


def no_program(*a, **k):
    raise OSError("no other program is started by this test")


subprocess.Popen = no_program


def note(text: str) -> None:
    where[0] = text


want = sys.argv[1:] or ["particle", "solid"]                             # the others: test_every_widget_2.py
for lab in LABS:
    for lang in ("tr", "en"):
        if lab.key not in want or ({"tr", "en"} & set(want) and lang not in want):
            continue
        root.destroy() if root else None
        root = tk.Tk()
        root.geometry("1536x864+0+0")
        os.environ["PHYSICS_CAMPUS_LANG"] = lang
        app = __import__(f"{lab.key}_lab.gui", fromlist=["App"]).App(root)
        app.open_program = lambda key: None                                 # another laboratory is another program
        root.report_callback_exception = report
        root.tk.createcommand("bgerror", lambda *a: errors.append(f"{where[0]}: Tk: {str(root.tk.eval('set ::errorInfo'))[:300]}"))
        start, seen, n = len(errors), [], 0
        for key in app.PAGES:
            where[0] = f"{lab.key} {lang} {key}"
            app.show_page(key)
            ws.pump(root, 0.3)
            n += ws.sweep(root, seen)
            n += ws.press(root, PRESS_SKIP, note) if lang == "tr" or "en" in want else 0
        check(f"{lab.key} [{lang}] {len(app.PAGES)} tabs, {n} widgets: no error", len(errors) == start and n > 20 * len(app.PAGES), sorted(set(errors[start:]))[:12])
        start, opened = len(errors), 0
        for name, i in [(m, i) for m in ("file_menu", "exp_menu", "view_menu", "help_menu") for i in range(40)]:
            menu = getattr(app, name)                                   # a change of text size or theme builds the menus again
            if i > (menu.index("end") or -1):
                continue
            if menu.type(i) != "command" or str(menu.entrycget(i, "state")) == "disabled" or any(s in str(menu.entrycget(i, "label")) for s in SKIP):
                continue
            old = {str(w) for w in root.winfo_children() if isinstance(w, tk.Toplevel)}
            where[0] = f"{lab.key} {lang} {menu.entrycget(i, 'label')}"
            try:
                menu.invoke(i)
                ws.pump(root, 0.3)
            except Exception:
                report(*sys.exc_info())
            for w in [w for w in root.winfo_children() if isinstance(w, tk.Toplevel) and str(w) not in old]:
                if w.winfo_exists() and not w.overrideredirect():
                    opened += 1
                    ws.sweep(w)
                    if w.winfo_exists() and (lang == "tr" or "en" in want):
                        ws.press(w, PRESS_SKIP, note)
                if w.winfo_exists():
                    w.destroy()
        ws.pump(root, 0.3)
        check(f"{lab.key} [{lang}] {opened} windows of the menus: no error", len(errors) == start and opened >= 4, (opened, sorted(set(errors[start:]))[:12]))
        app.stop_flag.set()
print(f"\n{sum(results)}/{len(results)} passed")
sys.stdout.flush()
os._exit(0 if all(results) else 1)
