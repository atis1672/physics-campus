"""Make the repository ready for a release, on the day of the release:

    python tools/release.py 1.0.0 2027-01-05      write the version and the date into CHANGELOG.md and CITATION.cff
    python tools/release.py --check 1.0.0         exit code 0 only if both files are ready for v1.0.0 (the release workflow runs it)
    python tools/release.py --notes 1.0.0         print the CHANGELOG section of that version (the text of the GitHub release)

The version itself is lab_common/version.py; this script never changes it. A CITATION.cff that names a version and a date
before the release would tell Zenodo and readers of the paper that a release exists, so both are written only here."""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREPARING = "(hazırlanıyor / in preparation)"
PLACE = "# version and date-released are written here on the day of the release (see CHANGELOG.md), not before.\n"


def program_version(root: Path = ROOT) -> str:
    text = (root / "lab_common" / "version.py").read_text(encoding="utf-8")
    return re.search(r'__version__ = "([^"]+)"', text).group(1)


def prepare(version: str, day: str, root: Path = ROOT) -> None:
    if program_version(root) != version:
        raise SystemExit(f"lab_common/version.py says {program_version(root)}, not {version}")
    date.fromisoformat(day)
    changelog, cff = root / "CHANGELOG.md", root / "CITATION.cff"
    c, f = changelog.read_text(encoding="utf-8"), cff.read_text(encoding="utf-8")
    head = f"## {version} {PREPARING}"
    if head not in c:
        raise SystemExit(f"CHANGELOG.md has no heading '{head}'")
    if PLACE not in f:
        raise SystemExit("CITATION.cff has no place for the version (it may be released already)")
    changelog.write_text(c.replace(head, f"## {version} ({day})", 1), encoding="utf-8", newline="\n")
    cff.write_text(f.replace(PLACE, f'version: "{version}"\ndate-released: "{day}"\n', 1), encoding="utf-8", newline="\n")


def ready(version: str, root: Path = ROOT) -> list[str]:
    """What still stops a release of version; empty when it can go out."""
    c, f = (root / "CHANGELOG.md").read_text(encoding="utf-8"), (root / "CITATION.cff").read_text(encoding="utf-8")
    out = []
    if program_version(root) != version:
        out.append(f"lab_common/version.py says {program_version(root)}")
    m = re.search(rf"^## {re.escape(version)} \((\d{{4}}-\d{{2}}-\d{{2}})\)$", c, re.M)
    if not m:
        out.append(f"CHANGELOG.md has no dated heading for {version}")
    if f'\nversion: "{version}"\n' not in f:
        out.append(f"CITATION.cff does not name version {version}")
    d = re.search(r'^date-released: "(\d{4}-\d{2}-\d{2})"$', f, re.M)
    if not d:
        out.append("CITATION.cff has no date-released")
    elif m and d.group(1) != m.group(1):
        out.append(f"CITATION.cff date {d.group(1)} is not the CHANGELOG date {m.group(1)}")
    return out


def notes(version: str, root: Path = ROOT) -> str:
    c = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    m = re.search(rf"^## {re.escape(version)}\b.*?$\n(.*?)(?=^## |\Z)", c, re.M | re.S)
    return m.group(1).strip() if m else ""


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    if argv[:1] == ["--check"] and len(argv) == 2:
        left = ready(argv[1])
        for line in left:
            print("not ready: " + line)
        print(f"v{argv[1]} ready" if not left else f"v{argv[1]} is not ready")
        return 1 if left else 0
    if argv[:1] == ["--notes"] and len(argv) == 2:
        print(notes(argv[1]))
        return 0
    if len(argv) == 2:
        prepare(argv[0], argv[1])
        print(f"CHANGELOG.md and CITATION.cff now say {argv[0]} ({argv[1]})")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
