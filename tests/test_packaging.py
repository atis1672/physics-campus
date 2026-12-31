"""The Windows build and the release, checked without building: the PyInstaller spec, the Inno Setup script, the build
script and the release workflow agree with each other and with campus/labs.py; check_bundle finds what a broken build
lacks; tools/release.py writes the version and date only when asked and the workflow refuses a tag without them; the
installed program (sys.frozen) says that it has no voice commands. Since 1.1.0 nothing is optional in the build: no ase.
The real build runs on GitHub (release.yml, windows-latest)."""
import ast
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_LANG"] = "tr"

from campus.labs import LABS  # noqa: E402
from lab_common.version import AUTHORSHIP_SEAL, __version__  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{str(info)[:400]}]"), flush=True)


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


# ------------------------------------------------------------------------------------------------------------ spec
spec = read("packaging/physics_campus.spec")
try:
    ast.parse(spec)
    check("spec: is Python", True)
except SyntaxError as exc:
    check("spec: is Python", False, exc)
check("spec: one program per laboratory from campus/labs.py, plus the start screen", "for lab in LABS" in spec and '"launch_campus.py", "Physics Campus"' in spec)
check("spec: every program also with a console (for --selftest)", '" (console)"' in spec and "for console in (False, True)" in spec)
check("spec: ase is left out and nothing goes to extras/", '"ase"' in spec and "extras" not in spec.split("Build:")[1])
check("spec: no voice packages and no matplotlib", all(f'"{p}"' in spec for p in ("vosk", "faster_whisper", "ctranslate2", "matplotlib")))
for lab in LABS:
    check(f"spec: icon of {lab.key} exists", (ROOT / "assets" / "icons" / f"{lab.icon}.ico").is_file())
check("spec: icon of the start screen exists", (ROOT / "assets" / "icons" / "physics-campus.ico").is_file())
for name in re.findall(r'"([A-Z_]+\.(?:md|cff))"|"(LICENSE)"', spec):
    n = next(x for x in name if x)
    check(f"spec: {n} exists", (ROOT / n).is_file())
for launcher in ["launch_campus.py"] + [lab.launcher for lab in LABS]:
    check(f"{launcher}: no extras/ folder in the search path any more", '"extras"' not in read(launcher))

# ------------------------------------------------------------------------------------------------------------ installer
iss = read("packaging/windows/PhysicsCampus.iss")
check("installer: for the current user, no administrator rights", "PrivilegesRequired=lowest" in iss)
check("installer: file name carries the version", "OutputBaseFilename=Physics_Campus_Setup_{#MyAppVersion}" in iss)
check("installer: Turkish and English", 'Name: "turkish"' in iss and 'Name: "english"' in iss)
check("installer: one part, no crystal component", "[Components]" not in iss and "crystal" not in iss.lower())
check("installer: the ase folder of an older version is removed before installing", 'Type: filesandordirs; Name: "{app}\\_internal\\extras"' in iss)
for lab in LABS:
    check(f"installer: Start menu entry for {lab.exe}", f'Filename: "{{app}}\\{lab.exe}.exe"' in iss)
check("installer: Start menu entry for the worksheets", "GUIDED_EXPERIMENTS_{code:GuideLang}.md" in iss)
check("installer: the AppId is a fixed GUID (updates replace, not duplicate)", re.search(r"AppId=\{\{[0-9A-F-]{36}\}", iss))
for rel in ("LICENSE", "assets/icons/physics-campus.ico"):
    check(f"installer: {rel} exists", (ROOT / rel).is_file())

bat = read("packaging/build_windows.bat")
check("build script: builds, checks, packs", "physics_campus.spec" in bat and "check_bundle.py" in bat and "PhysicsCampus.iss" in bat)
check("build script: pinned PyInstaller", re.fullmatch(r"pyinstaller==\d+\.\d+\.\d+\n?", read("packaging/requirements-build.txt")) is not None)
check("build script: Windows line ends in the checkout (.gitattributes)", "*.bat" in read(".gitattributes") and "crlf" in read(".gitattributes").lower())

# ------------------------------------------------------------------------------------------------------------ workflow
wf = read(".github/workflows/release.yml")
try:
    import yaml
    jobs = yaml.safe_load(wf)["jobs"]
    check("release workflow: two jobs, the release only after the installer", list(jobs) == ["windows-installer", "release"] and jobs["release"]["needs"] == "windows-installer")
except ImportError:
    check("release workflow: two jobs (text)", "windows-installer:" in wf and "needs: windows-installer" in wf)
check("release workflow: builds on every push to main and on v* tags", "branches: [main]" in wf and 'tags: ["v*"]' in wf)
check("release workflow: tests the built programs, every laboratory", all(s in wf for s in ("--version", "--selftest", "--guitest", "Particle Lab", "Optics Lab", "Statistical Physics Lab", "Quantum Physics Lab", "Solid State Physics Lab", "Plasma Physics Lab")))
check("release workflow: the steps that run the programs have a time limit", wf.count("timeout-minutes:") >= 3)
_tw = read(".github/workflows/tests.yml")
check("test workflow: every step that runs tests has a time limit, the window test runs, and the start screen on a 1024 x 768 screen",
      _tw.count("timeout-minutes:") >= 6 and "--guitest" in _tw and "1024x768" in _tw)
sys.path.insert(0, str(ROOT / "tests"))
import run_all  # noqa: E402
check("run_all: every test file is in exactly one part", run_all.parts_problems() == [], run_all.parts_problems())
check("test workflow: one job per operating system and part, each part runs only its files",
      "part: [" + ", ".join(str(i + 1) for i in range(len(run_all.PARTS))) + "]" in _tw and f"--part ${{{{ matrix.part }}}}/{len(run_all.PARTS)}" in _tw)
check("release workflow: installs and checks that the installed program runs the crystal hit", "/COMPONENTS" not in wf and "ok: energy drift of a crystal hit" in wf)
check("release workflow: refuses a tag that is not the version or not ready", 'test "v$VER" = "${GITHUB_REF_NAME}"' in wf and "tools/release.py --check" in wf)
check("release workflow: checksum in the release text", "Get-FileHash" in wf and "SHA-256" in wf)

# ------------------------------------------------------------------------------------------------- English without Turkish
# Every (Turkish, English) pair of strings in the program and the English documents: the English half must not carry Turkish
# letters (ğ ı ş İ Ş Ğ) or common Turkish words left over from a translation.
import ast as _ast  # noqa: E402
_TRL = re.compile(r"[ğışĞİŞ]")
_TRW = re.compile(r"\b(ve|ile|için|bir|değil|olarak|gibi|çok|olan|kadar|boyunca|arasında|sonra|önce|ölçülür|irisden|iristen|hesap|gösterim|deney|sekme)\b", re.I)


def _english_halves(tree):
    for node in _ast.walk(tree):
        if isinstance(node, _ast.Tuple) and len(node.elts) == 2 and all(isinstance(e, _ast.Constant) and isinstance(e.value, str) for e in node.elts):
            if node.elts[0].value != node.elts[1].value:
                yield node.elts[1].value, node.lineno


_left = []
for _p in sorted(ROOT.glob("*/*.py")) + sorted(ROOT.glob("*/pages/*.py")):
    if _p.parts[-2] in ("tests", "packaging", "tools") or _p.name.startswith("."):
        continue
    for _en, _ln in _english_halves(_ast.parse(_p.read_text(encoding="utf-8"))):
        _m = _TRL.search(_en) or _TRW.search(_en)
        if _m:
            _left.append(f"{_p.relative_to(ROOT)}:{_ln}: {_m.group(0)!r} in {_en[:70]!r}")
for _doc in sorted(ROOT.glob("docs/*_EN.md")):
    for _i, _line in enumerate(_doc.read_text(encoding="utf-8").splitlines(), 1):
        _m = _TRL.search(_line) or _TRW.search(_line)
        if _m:
            _left.append(f"{_doc.relative_to(ROOT)}:{_i}: {_m.group(0)!r}")
check("English texts carry no Turkish left over from a translation (program and English documents)", not _left, _left[:12])

# ------------------------------------------------------------------------------------------------------------ check_bundle
sys.path.insert(0, str(ROOT / "packaging"))
import check_bundle as CB
import bundle_licenses as BL  # noqa: E402

fake = Path(tempfile.mkdtemp()) / "PhysicsCampus"
for name in CB.PROGRAMS:
    for n in (name, name + " (console)"):
        (fake / (n + ".exe")).parent.mkdir(parents=True, exist_ok=True)
        (fake / (n + ".exe")).write_bytes(b"MZ")
for rel in CB.DATA:
    p = fake / "_internal" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("x", encoding="utf-8")
for lic in BL.REQUIRED:
    (fake / "_internal" / "licenses" / f"{lic}-1.0").mkdir(parents=True)
    (fake / "_internal" / "licenses" / f"{lic}-1.0" / "LICENSE.txt").write_text("x", encoding="utf-8")
(fake / "_internal" / "licenses" / "Python").mkdir(parents=True)
(fake / "_internal" / "licenses" / "Python" / "LICENSE.txt").write_text("x", encoding="utf-8")
check("check_bundle: a complete folder passes", CB.problems(fake, True) == [], CB.problems(fake, True))
(fake / "_internal" / "licenses" / "scipy-1.0" / "LICENSE.txt").unlink()
check("check_bundle: a missing licence text (SciPy) is reported", [b for b in CB.problems(fake, True) if "licence" in b] == ["licence text not in the package: scipy"],
      CB.problems(fake, True))
(fake / "_internal" / "licenses" / "scipy-1.0" / "LICENSE.txt").write_text("x", encoding="utf-8")
(fake / "_internal" / "licenses" / "Python" / "LICENSE.txt").unlink()
check("check_bundle: on Windows the licence of Python is required too", [b for b in CB.problems(fake, True) if "licence" in b] == ["licence text not in the package: Python"]
      and not [b for b in CB.problems(fake, False) if "licence" in b])
(fake / "_internal" / "licenses" / "Python" / "LICENSE.txt").write_text("x", encoding="utf-8")
_found = BL.licence_datas()
from importlib import metadata as _md  # noqa: E402
_installed = []
for _n in BL.PACKAGES:
    try:
        _md.distribution(_n)
        _installed.append(_n)
    except _md.PackageNotFoundError:
        pass
check("the licence files of NumPy, SciPy and Pillow (those installed here) are found in their installed metadata",
      _installed and all(any(d.startswith(f"licenses/{n}-") for _s, d in _found) for n in _installed), (_installed, sorted({d for _s, d in _found})[:6]))
check("spec: the licence texts go into the package", "datas += licence_datas()" in read("packaging/physics_campus.spec"))
(fake / "Optics Lab (console).exe").unlink()
(fake / "_internal" / "matplotlib").mkdir()
(fake / "_internal" / "extras" / "ase").mkdir(parents=True)
bad = CB.problems(fake, True)
check("check_bundle: finds a missing program, a package that should not be there and an extras folder",
      any("Optics Lab (console)" in b for b in bad) and any("matplotlib" in b for b in bad) and any("extras" in b for b in bad), bad)

# ------------------------------------------------------------------------------------------------------------ release
sys.path.insert(0, str(ROOT / "tools"))
import release as R  # noqa: E402

# Before the release both files say "in preparation", after it both carry the date; a repository between the two is wrong.
before = (read("CHANGELOG.md"), read("CITATION.cff"))
released = R.PREPARING not in before[0]
check("release: CHANGELOG.md and CITATION.cff agree on whether this version is released",
      (R.ready(__version__) == []) == released and ("\ndate-released:" in before[1]) == released, R.ready(__version__))
check("the authors' seal is a SHA-256, the same in the program and the README", re.fullmatch(r"[0-9a-f]{64}", AUTHORSHIP_SEAL) is not None and f"`{AUTHORSHIP_SEAL}`" in read("README.md"))
check("release: pyproject.toml gives the version of lab_common/version.py", re.search(r'^version = "([^"]+)"', read("pyproject.toml"), re.M).group(1) == __version__)
abstract = re.search(r'^abstract: "(.*)"$', before[1], re.M).group(1).lower()
check("release: the abstract in CITATION.cff names every laboratory (Zenodo shows it)", all(w in abstract for w in
      ("particle", "optics", "statistical", "quantum", "solid state", "plasma")), abstract)
check("release: the notes of this version open with a summary (for 1.1.0 naming the v1.0.0 photon error)",
      R.notes(__version__).startswith("**Özet / Summary.**") and (__version__ != "1.1.0" or "v1.0.0" in R.notes(__version__).split("\n\n")[0]))
check("release: the steps of a release are written down", "tools/release.py" in read("docs/RELEASING.md"))
copy = Path(tempfile.mkdtemp())
for rel in ("CHANGELOG.md", "CITATION.cff", "lab_common/version.py"):
    (copy / rel).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / rel, copy / rel)
if released:                                   # the steps below start from the state before the release
    (copy / "CHANGELOG.md").write_text(re.sub(rf"^## {re.escape(__version__)} \(.*\)$", f"## {__version__} {R.PREPARING}", before[0], count=1, flags=re.M), encoding="utf-8")
    (copy / "CITATION.cff").write_text(re.sub(r'^version: .*\ndate-released: .*\n', R.PLACE, before[1], count=1, flags=re.M), encoding="utf-8")
check("release: --check refuses files that are still in preparation", R.ready(__version__, copy) != [])
try:
    R.prepare("9.9.9", "2027-01-05", copy)
    check("release: refuses a version that lab_common/version.py does not have", False)
except SystemExit:
    check("release: refuses a version that lab_common/version.py does not have", True)
R.prepare(__version__, "2027-01-05", copy)
c, f = (copy / "CHANGELOG.md").read_text(encoding="utf-8"), (copy / "CITATION.cff").read_text(encoding="utf-8")
check("release: writes the date into CHANGELOG.md and CITATION.cff", f"## {__version__} (2027-01-05)" in c and f'version: "{__version__}"' in f and 'date-released: "2027-01-05"' in f)
check("release: then --check passes", R.ready(__version__, copy) == [], R.ready(__version__, copy))
_first = re.search(r"\((pls-\d+[a-z]?)\)", R.notes(__version__, copy))
check("release: the release text is the CHANGELOG section of this version", _first is not None and "## " not in R.notes(__version__, copy)
      and _first.group(1) not in R.notes("0.0.0", copy), R.notes(__version__, copy)[:200])
try:
    R.prepare(__version__, "2027-01-06", copy)
    check("release: cannot be written twice", False)
except SystemExit:
    check("release: cannot be written twice", True)
check("release: the repository itself was not changed", before == (read("CHANGELOG.md"), read("CITATION.cff")))
out = subprocess.run([sys.executable, str(ROOT / "tools" / "release.py"), "--check", __version__], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8",
                     errors="replace")
check("release: --check on the command line says the same about the repository", out.returncode == (0 if released else 1) and ("not ready" in out.stdout) != released, out.stdout)

# ------------------------------------------------------------------------------------------------------------ frozen
try:
    import tkinter as tk
    tk.Tk().destroy()
    window = True
except Exception as exc:
    window = False
    print(f"SKIP windows ({exc})")
if window:
    sys.frozen = True                         # what PyInstaller sets in the installed program
    try:
        from campus import labs
        real, folder = sys.executable, Path(tempfile.mkdtemp())
        ext = ".exe" if sys.platform.startswith("win") else ""
        for name in ["Physics Campus"] + [lab.exe for lab in LABS]:
            (folder / (name + ext)).write_bytes(b"MZ")
        sys.executable = str(folder / ("Physics Campus" + ext))
        try:
            cmd = labs.command("optics", "laser")
            check("frozen: a laboratory is started as its own program beside the start screen", cmd == [str((folder / ("Optics Lab" + ext)).resolve()), "--page", "laser"], cmd)
        finally:
            sys.executable = real
        from campus.start import StartWindow
        from campus.settings_window import SettingsWindow
        from campus.texts import TEXTS
        root = tk.Tk()
        start = StartWindow(root, popen=lambda *a, **k: None)
        w = SettingsWindow(start)
        root.update()
        check("frozen: Settings says that this installation has no voice commands", w.voice_status.cget("text") == TEXTS["v_frozen"][0], w.voice_status.cget("text"))
        w.close()
        root.destroy()
        root = tk.Tk()
        from particle_lab.gui import App
        app = App(root)
        root.update()
        app.listen()
        check("frozen: the microphone button says the same in a laboratory", app.status.cget("text").startswith("Bu kurulumda sesli komut yok"), app.status.cget("text"))
        app.close()
    finally:
        del sys.frozen

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
