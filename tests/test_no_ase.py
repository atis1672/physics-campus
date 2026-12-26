"""Neither ase nor matplotlib is needed: they are hidden here even when installed, every module of every laboratory imports,
the self-test runs the crystal hit, the crystal page runs a hit in the window, and no file of the program imports them
(ase was optional before 1.1.0; the crystal page now has its own EMT code, particle_lab/emt.py)."""
import os
import sys
import tempfile
import time
from pathlib import Path

sys.modules["ase"] = None                      # import ase now fails
sys.modules["matplotlib"] = None
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

import importlib  # noqa: E402
import pkgutil  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{info}]"), flush=True)


import re  # noqa: E402

failed = []
for pkg in ("campus", "lab_common", "particle_lab", "optics_lab", "stat_lab", "quantum_lab", "solid_lab", "plasma_lab"):
    mod = importlib.import_module(pkg)
    for info in pkgutil.walk_packages(mod.__path__, pkg + "."):
        try:
            importlib.import_module(info.name)
        except Exception as exc:
            failed.append(f"{info.name}: {exc}")
check("every module of every laboratory imports without ase and matplotlib", not failed, failed)
used = [str(p.relative_to(ROOT)) for d in ("campus", "lab_common", "particle_lab", "optics_lab", "stat_lab", "quantum_lab", "solid_lab", "plasma_lab") for p in (ROOT / d).rglob("*.py")
        if re.search(r"^\s*(import|from)\s+(ase|matplotlib)\b", p.read_text(encoding="utf-8"), re.M)]
used += [n for n in ("launch_campus.py", "launch_particle_lab.py", "launch_optics_lab.py", "launch_stat_lab.py", "launch_quantum_lab.py", "launch_solid_lab.py", "launch_plasma_lab.py")
         if re.search(r"^\s*(import|from)\s+(ase|matplotlib)\b", (ROOT / n).read_text(encoding="utf-8"), re.M)]
check("no file of the program imports ase or matplotlib", not used, used)
deps = " ".join((ROOT / n).read_text(encoding="utf-8").lower() for n in ("requirements.txt", "requirements-voice.txt", "pyproject.toml"))
check("ase and matplotlib are in no requirements list", "ase" not in re.findall(r"[a-z_-]+(?===)", deps) and "matplotlib" not in deps)
check("requirements-crystal.txt is gone", not (ROOT / "requirements-crystal.txt").exists())
from particle_lab import crystal as X  # noqa: E402

lines = []
from particle_lab.selfcheck import run_physics_check  # noqa: E402

try:
    run_physics_check(log=lines.append)
    check("self-test runs the crystal hit", any(ln.startswith("ok: energy drift of a crystal hit") for ln in lines), lines[-3:])
except Exception as exc:
    check("self-test runs the crystal hit", False, exc)

try:
    import tkinter as tk
    root = tk.Tk()
except Exception as exc:
    root = None
    print(f"SKIP window ({exc})")
if root is not None:
    from particle_lab.gui import App
    errors = []
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
    app = App(root)
    root.update()

    def pump(s=1.0):
        end = time.time() + s
        while time.time() < end:
            root.update()
            time.sleep(0.01)
    app.show_page("crystal")
    pump(0.3)
    app.page.put("size", 4)
    app.page.put("time_ps", 0.05)
    app.command("kristal 5 eV başlat")
    end = time.time() + 60
    while time.time() < end and app.page.result is None and app.failed is None and not errors:
        pump(0.2)
    r = app.page.result
    check("the crystal page runs a hit, no error", r is not None and app.failed is None and not errors and r.drift_ev < 0.2, (r, app.failed, errors))
    app.command("Z bozonu başlat")
    pump(1.5)
    check("another page still runs", app.page.key == "events" and app.failed is None and not errors, (app.page.key, app.failed, errors))
    app.close()
    try:
        root.destroy()
    except Exception:
        pass

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
