#!/usr/bin/env bash
# Solid State Physics Lab - start the program (Linux, macOS). Debug: run this in a terminal to see messages.
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PHYSICS_CAMPUS_PYTHON:-$HOME/.local/share/physics_campus/env/bin/python}"
if [ ! -x "$PY" ]; then
  echo "Physics Campus is not installed yet. Run:  bash \"$HERE/install.sh\""
  exit 1
fi
cd "$HERE" || exit 1
exec "$PY" "$HERE/launch_solid_lab.py" "$@"
