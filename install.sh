#!/usr/bin/env bash
# Physics Campus - installation (Linux, macOS): a Python environment in ~/.local/share/physics_campus/env.
# Needs Python 3.10+ with Tkinter (Ubuntu: sudo apt install python3-venv python3-tk; macOS: python.org installer).
set -e
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV="${PHYSICS_CAMPUS_ENV:-$HOME/.local/share/physics_campus/env}"
PY="${PYTHON:-python3}"
"$PY" -c "import sys, tkinter; sys.exit(0 if sys.version_info >= (3, 10) else 1)" || { echo "Python 3.10+ with Tkinter is needed."; exit 1; }
[ -x "$ENV/bin/python" ] || "$PY" -m venv "$ENV"
"$ENV/bin/python" -m pip install --upgrade pip >/dev/null
"$ENV/bin/python" -m pip install -r "$HERE/requirements.txt"
read -r -p "Install ase for the crystal page? [y/N] " a
case "$a" in [yYeE]*) "$ENV/bin/python" -m pip install -r "$HERE/requirements-crystal.txt" ;; esac
read -r -p "Install the voice command packages? [y/N] " a
case "$a" in [yYeE]*) "$ENV/bin/python" -m pip install -r "$HERE/requirements-voice.txt" ;; esac
chmod +x "$HERE"/*.sh "$HERE"/*.command 2>/dev/null || true
echo "Ready. Start with:  $HERE/Physics_Campus.sh"
