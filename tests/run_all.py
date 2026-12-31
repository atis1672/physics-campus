"""All tests of Physics Campus, each in its own process; prints one line per file and a summary, exit code 1 if any failed.

    python tests/run_all.py              every test file, one after the other
    python tests/run_all.py --part 2/4   only the files of part 2 of 4 (GitHub runs the parts on separate machines, at once)

The window tests need a display (on Linux without one: xvfb-run -a python tests/run_all.py)."""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTS = ["test_campus.py", "test_lab_independence.py", "test_particle_lab.py", "test_optics_lab.py", "test_no_ase.py", "test_experiment_file.py", "test_guided.py", "test_packaging.py", "test_file_menu.py", "test_catalog.py", "test_readout.py", "test_measure.py", "test_decay.py", "test_gammaspec.py", "test_neutrino.py", "test_scatter.py", "test_design.py", "test_view_fit.py", "test_plotview.py", "test_plotview_2.py", "test_enlarge.py", "test_window.py", "test_form.py", "test_layout_rest.py", "test_layout_rest_2.py", "test_instructor.py", "test_history.py", "test_history_2.py", "test_timers.py", "test_stat_lab.py", "test_research.py", "test_walk.py", "test_qstat.py", "test_heat.py", "test_ideal.py", "test_linac.py", "test_quantum.py", "test_solid.py", "test_plasma.py", "test_fluka.py", "test_help.py", "test_studies.py", "test_every_widget.py", "test_every_widget_2.py", "test_language.py", "test_decimals.py"]

# The parts that GitHub runs side by side (tests.yml: operating system x part). Balanced by the time each file takes there
# (test_measure and test_view_fit about 6 to 7 minutes each, test_every_widget_2 9 on Windows, test_guided 3); every file of TESTS is in exactly one part.
PARTS = [
    ["test_measure.py", "test_layout_rest_2.py", "test_history_2.py", "test_catalog.py", "test_research.py", "test_readout.py", "test_gammaspec.py"],
    ["test_view_fit.py", "test_history.py", "test_file_menu.py", "test_scatter.py", "test_neutrino.py", "test_ideal.py", "test_decay.py", "test_campus.py", "test_solid.py",
     "test_every_widget.py", "test_every_widget_2.py", "test_language.py", "test_decimals.py"],
    ["test_guided.py", "test_layout_rest.py", "test_plotview.py", "test_experiment_file.py", "test_stat_lab.py", "test_quantum.py", "test_walk.py", "test_heat.py", "test_design.py", "test_timers.py", "test_studies.py"],
    ["test_optics_lab.py", "test_plotview_2.py", "test_particle_lab.py", "test_plasma.py", "test_linac.py", "test_qstat.py", "test_lab_independence.py",
     "test_fluka.py", "test_no_ase.py", "test_packaging.py", "test_help.py", "test_enlarge.py", "test_window.py", "test_form.py", "test_instructor.py"],
]


def parts_problems() -> list[str]:
    """What is wrong with PARTS: a file in no part, in two, or not in TESTS."""
    seen = [t for p in PARTS for t in p]
    out = [f"{t} is in no part" for t in TESTS if t not in seen]
    out += [f"{t} is in {seen.count(t)} parts" for t in sorted(set(seen)) if seen.count(t) > 1]
    out += [f"{t} is in a part but not in TESTS" for t in sorted(set(seen) - set(TESTS))]
    return out


LIMIT = 1200                                   # seconds for one test file (the slowest takes about 4 minutes on a laptop)
def main(argv) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    chosen = TESTS
    bad = 0
    for problem in parts_problems():
        print("FAILED " + problem)
        bad += 1
    if "--part" in argv:
        k, n = (int(x) for x in argv[argv.index("--part") + 1].split("/"))
        if n != len(PARTS) or not 1 <= k <= n:
            print(f"--part k/{len(PARTS)} with 1 <= k <= {len(PARTS)}")
            return 2
        chosen = [t for t in TESTS if t in PARTS[k - 1]]
        print(f"part {k} of {n}: {len(chosen)} files")
    rows = []
    for name in chosen:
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
            for ln in r.stdout.strip().splitlines()[-3:]:       # how far it came
                print("       " + ln[:160])
            print("       " + (r.stderr.strip()[-600:] or "no output"))
    missing = sorted(p.name for p in (ROOT / "tests").glob("test_*.py") if p.name not in TESTS)
    if missing:
        print(f"FAILED not in run_all.py: {', '.join(missing)}")
        bad += 1
    print("\nALL TESTS PASSED" if not bad else f"\n{bad} FAILED")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
