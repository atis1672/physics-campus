"""The second half of test_every_widget.py (optics, statistical physics, quantum physics, plasma), a file of its own so that the two run side by side."""
import runpy
import sys
from pathlib import Path

if not sys.argv[1:]:
    sys.argv += ["optics", "stat", "quantum", "plasma"]
runpy.run_path(str(Path(__file__).with_name("test_every_widget.py")), run_name="__main__")
