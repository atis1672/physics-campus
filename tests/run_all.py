"""All tests of Physics Campus, each in its own process; prints one line per file and a summary, exit code 1 if any failed.

    python tests/run_all.py

The window tests need a display (on Linux without one: xvfb-run -a python tests/run_all.py)."""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTS = ["test_campus.py", "test_lab_independence.py", "test_particle_lab.py", "test_optics_lab.py", "test_no_ase.py", "test_experiment_file.py", "test_guided.py", "test_packaging.py", "test_file_menu.py", "test_catalog.py", "test_readout.py", "test_measure.py", "test_decay.py", "test_gammaspec.py", "test_neutrino.py", "test_scatter.py", "test_design.py", "test_view_fit.py", "test_timers.py", "test_stat_lab.py", "test_research.py", "test_walk.py", "test_qstat.py", "test_heat.py", "test_ideal.py", "test_linac.py", "test_quantum.py", "test_solid.py", "test_plasma.py", "test_fluka.py"]

LIMIT = 1200                                   # seconds for one test file (the slowest takes about 4 minutes on a laptop)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
rows, bad = [], 0
for name in TESTS:
    t0 = time.time()
    try:                                      # a test that hangs fails (so that a patch is taken back) instead of waiting forever
        r = subprocess.run([sys.executable, str(ROOT / "tests" / name)], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=LIMIT)
    except subprocess.TimeoutExpired as exc:
        out = exc.stdout.decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        r = subprocess.CompletedProcess(exc.cmd, 1, out + f"\nFAIL {name} did not finish in {LIMIT} s", "")
    tail = (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or [""])[-1]
    fails = [ln for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
    ok = r.returncode == 0
    bad += not ok
    rows.append((name, "OK" if ok else "FAILED", tail, time.time() - t0))
    print(f"{'OK    ' if ok else 'FAILED'} {name:28} {tail}  ({time.time() - t0:.0f} s)", flush=True)
    for ln in fails[:10]:
        print("       " + ln[:160])
    if not ok and not fails:
        print("       " + (r.stderr.strip()[-600:] or "no output"))
missing = sorted(p.name for p in (ROOT / "tests").glob("test_*.py") if p.name not in TESTS)
if missing:
    print(f"FAILED not in run_all.py: {', '.join(missing)}")
    bad += 1
print("\nALL TESTS PASSED" if not bad else f"\n{bad} FAILED")
sys.exit(1 if bad else 0)
