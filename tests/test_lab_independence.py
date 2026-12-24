"""Each laboratory stands on its own: it imports only lab_common and its own package (never another laboratory, never the
start screen), checked in the source and in a fresh interpreter; and, with a display, its window opens with its own icon,
F11, the right-click menu, the stored language and theme, and still without any other laboratory loaded.

Each laboratory is checked in its own child process (python tests/test_lab_independence.py --child <key>)."""
import ast
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from campus.labs import LABS  # noqa: E402

PACKAGES = [lab.package for lab in LABS]
SHARED = ("lab_common",)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{info}]"), flush=True)


def foreign(own: str) -> list:
    """Modules loaded now that belong to another laboratory or to the start screen."""
    return sorted(m for m in sys.modules if m.split(".")[0] in set(PACKAGES + ["campus"]) - {own})


def imports_of(f: Path) -> list:
    tree = ast.parse(f.read_text(encoding="utf-8"), str(f))
    out = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            out += [(node.lineno, a.name) for a in node.names]
        elif isinstance(node, ast.ImportFrom) and not node.level:
            out.append((node.lineno, node.module or ""))
    return out


# ------------------------------------------------------------------------------------------------ child: one laboratory
def child(key: str) -> int:
    import importlib
    import pkgutil

    lab = next(x for x in LABS if x.key == key)
    for name in [m for m in sys.modules if m.split(".")[0] == "campus"]:     # loaded by this test file itself, not by the laboratory
        del sys.modules[name]
    for pkg in ("lab_common", lab.package):
        mod = importlib.import_module(pkg)
        for info in pkgutil.walk_packages(mod.__path__, pkg + "."):
            importlib.import_module(info.name)
    check(f"{key}: every module of lab_common and {lab.package} imports without another laboratory", not foreign(lab.package), foreign(lab.package))

    from lab_common import theme
    from lab_common.settings import get_language, read_settings
    check(f"{key}: language and theme come from the settings file", get_language() == "en" and theme.get_mode() == "dark", (get_language(), theme.get_mode()))

    try:
        import tkinter as tk
        root = tk.Tk()
    except Exception as exc:
        print(f"SKIP {key}: window ({exc})")
        return 0 if all(results) else 1

    App = importlib.import_module(lab.package + ".gui").App
    errors = []
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
    app = App(root)
    root.update()
    check(f"{key}: window opens without an error", app.failed is None and not errors, (app.failed, errors))
    check(f"{key}: window helpers installed (no hidden error)", theme.FOLLOW_ERROR is None, repr(theme.FOLLOW_ERROR))
    check(f"{key}: dark theme as stored", app.pal["bg"] == theme.DARK["bg"], app.pal.get("bg"))
    check(f"{key}: its own icon", App.ICON == lab.icon and bool(getattr(root, "_app_icon_ref", None)), App.ICON)
    check(f"{key}: Physics Campus in the title", "Physics Campus" in root.title(), root.title())
    check(f"{key}: the tabs are the ones the start screen knows", list(App.PAGES) == list(lab.pages), (list(App.PAGES), lab.pages))

    check(f"{key}: F11 is bound", bool(root.bind_all("<F11>")))
    root.geometry("900x600+0+0")
    root.update()
    app.info_box.focus_force()
    root.update()
    app.info_box.event_generate("<F11>")
    root.update()
    full = getattr(root, "_before_full", None) is not None or root.state() == "zoomed" or int(root.attributes("-fullscreen") or 0) == 1
    app.info_box.event_generate("<F11>")
    root.update()
    back = getattr(root, "_before_full", None) is None and root.state() != "zoomed"
    check(f"{key}: F11 fills the screen and gives the size back", full and back, (full, back, root.geometry()))

    check(f"{key}: right click is bound for text boxes and entries", bool(root.bind_class("Text", "<Button-3>")) and bool(root.bind_class("TEntry", "<Button-3>")))
    words, shown = {}, []
    real_popup = tk.Menu.tk_popup             # on Windows tk_popup waits until the menu is closed by hand: record it instead
    tk.Menu.tk_popup = lambda self, *a, **k: shown.append(self)
    for lang in ("en", "tr"):
        if app.lang != lang:
            app.set_language(lang)
            root.update()
        box = app.info_box
        box.configure(state="normal")
        box.delete("1.0", "end")
        box.insert("1.0", "laboratory 123")
        box.tag_add("sel", "1.0", "1.10")
        root.update()
        box.event_generate("<Button-3>", x=5, y=5, rootx=box.winfo_rootx() + 5, rooty=box.winfo_rooty() + 5)
        root.update()
        menu, labels = getattr(box, "_copy_menu", None), []
        if menu is not None:
            for i in range((menu.index("end") or 0) + 1):
                if menu.type(i) == "command":
                    labels.append(menu.entrycget(i, "label"))
            menu.unpost()
        words[lang] = labels
    tk.Menu.tk_popup = real_popup
    check(f"{key}: the menu is shown once per right click", len(shown) == 2, len(shown))
    check(f"{key}: right click opens the copy menu in English", "Copy" in words["en"] and "Select all" in words["en"], words["en"])
    check(f"{key}: and in Turkish after the language switch", "Kopyala" in words["tr"] and "Tümünü seç" in words["tr"], words["tr"])
    check(f"{key}: the choice is kept in the settings file", read_settings().get("language") == "tr")

    app.close()
    try:
        root.destroy()
    except Exception:
        pass
    check(f"{key}: still no other laboratory loaded after using the window", not foreign(lab.package), foreign(lab.package))
    check(f"{key}: no error in the window", not errors, errors)
    return 0 if all(results) else 1


if len(sys.argv) > 2 and sys.argv[1] == "--child":
    sys.exit(child(sys.argv[2]))

# ------------------------------------------------------------------------------------------------ source
bad = []
everyone = set(PACKAGES + ["campus"])
for lab in LABS:
    allowed = set(SHARED) | {lab.package}
    for f in sorted((ROOT / lab.package).rglob("*.py")) + [ROOT / lab.launcher]:
        bad += [f"{f.relative_to(ROOT)}:{n} {m}" for n, m in imports_of(f) if m.split(".")[0] in everyone - allowed]
for f in sorted((ROOT / "lab_common").rglob("*.py")):
    bad += [f"{f.relative_to(ROOT)}:{n} {m}" for n, m in imports_of(f) if m.split(".")[0] in everyone]
check("source: no laboratory imports another laboratory or the start screen; lab_common imports none of them", not bad, bad)

# ------------------------------------------------------------------------------------------------ the launchers
from lab_common.version import __version__ as version  # noqa: E402

for lab in LABS:
    out = subprocess.run([sys.executable, str(ROOT / lab.launcher), "--version"], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8",
                         errors="replace", timeout=120)
    check(f"{lab.launcher} --version gives the program's version", out.returncode == 0 and out.stdout.strip().splitlines()[-1:] == [version],
          (out.returncode, out.stdout, out.stderr[-300:]))

# ------------------------------------------------------------------------------------------------ each laboratory alone
settings_dir = tempfile.mkdtemp()
env = dict(os.environ, PHYSICS_CAMPUS_SETTINGS_DIR=settings_dir, PYTHONIOENCODING="utf-8")
env.pop("PHYSICS_CAMPUS_LANG", None)
for lab in LABS:
    Path(settings_dir, "settings.json").write_text(json.dumps({"language": "en", "theme": "dark"}), encoding="utf-8")
    p = subprocess.run([sys.executable, __file__, "--child", lab.key], cwd=str(ROOT), env=env, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=600)
    lines = [ln for ln in p.stdout.splitlines() if ln.startswith(("PASS ", "FAIL ", "SKIP "))]
    for ln in lines:
        print(ln)
        if ln.startswith(("PASS ", "FAIL ")):
            results.append(ln.startswith("PASS "))
    check(f"{lab.key}: child process ended cleanly", p.returncode == 0 and lines, (p.returncode, p.stderr[-800:]))

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
