"""Without the optional ase: every module of the Particle Lab imports, the self-test runs (crystal skipped), and in the
window the crystal page says how to install ase while every other page works. ase is hidden here even when it is installed."""
import os
import sys
import tempfile
import time
from pathlib import Path

sys.modules["ase"] = None                      # import ase now fails, importlib.util.find_spec("ase") gives None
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


import particle_lab  # noqa: E402

failed = []
for info in pkgutil.walk_packages(particle_lab.__path__, "particle_lab."):
    try:
        importlib.import_module(info.name)
    except Exception as exc:
        failed.append(f"{info.name}: {exc}")
check("every module of the Particle Lab imports without ase", not failed, failed)
from particle_lab import crystal as X  # noqa: E402
from particle_lab.texts import text  # noqa: E402

check("ase is seen as missing", X.ase_missing())
lines = []
from particle_lab.selfcheck import run_physics_check  # noqa: E402

try:
    run_physics_check(log=lines.append)
    check("self-test runs and skips the crystal hit", any(ln.startswith("skipped: crystal") for ln in lines), lines[-3:])
except Exception as exc:
    check("self-test runs and skips the crystal hit", False, exc)
hint = text("tr", "no_ase", p=X.ASE_PIN)
check("the hint names Install.bat and the exact pip line", "Install.bat" in hint and "pip install ase==3.30.0" in hint, hint)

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
    check("crystal page opens and shows the hint", any("ase" in ln for ln in app.page.info_lines) and "ase" in app.page.note.cget("text"), app.page.info_lines)
    app.command("kristal 5 eV başlat")
    pump(0.5)
    check("starting the crystal says how to install ase, no error", "ase" in app.status.cget("text") and app.failed is None and not errors, (app.status.cget("text"), app.failed, errors))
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
