"""The second half of test_plotview.py (interactive graphs in the optics and the particle laboratory), a file of its own so that
the two run side by side."""
import runpy
import sys
from pathlib import Path

sys.argv = [sys.argv[0], *(sys.argv[1:] or ["optics", "particle"])]
runpy.run_path(str(Path(__file__).with_name("test_plotview.py")), run_name="__main__")
