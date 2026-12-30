"""The second half of test_layout_rest.py (the settings come to rest; optics, statistical physics, quantum physics), a file of its own so
that the two run side by side."""
import runpy
import sys
from pathlib import Path

if not [a for a in sys.argv[1:] if a != "--all"]:
    sys.argv += ["optics", "stat", "quantum"]
runpy.run_path(str(Path(__file__).with_name("test_layout_rest.py")), run_name="__main__")
