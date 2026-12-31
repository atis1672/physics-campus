"""Physics Campus as a package: the list of laboratories, starting them in their own processes, the start screen in both
themes and both languages (one card per laboratory, nothing cut off at 1536 x 864 with 125 % scaling), the settings window,
voice models (own folder first, MLIP Workbench's read only), and the release files (version, licence, citation, pinned
requirements)."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
SETTINGS = tempfile.mkdtemp()
os.environ["PHYSICS_CAMPUS_SETTINGS_DIR"] = SETTINGS
os.environ.pop("PHYSICS_CAMPUS_LANG", None)
WORKBENCH = tempfile.mkdtemp()
os.environ["MLIP_STUDIO_SETTINGS_DIR"] = WORKBENCH

from campus import labs  # noqa: E402
from lab_common import icon, settings  # noqa: E402
from lab_common.version import __version__  # noqa: E402
from lab_common.voice import models as VM  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{info}]"), flush=True)


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


# ---- the list of laboratories -------------------------------------------------------------------------------------
keys = [lab.key for lab in labs.LABS]
check("six laboratories, unique keys", keys == ["particle", "optics", "stat", "quantum", "solid", "plasma"] and len(set(keys)) == len(keys), keys)
for lab in labs.LABS:
    check(f"{lab.key}: package, launcher and Windows starter are there", (ROOT / lab.package / "__init__.py").exists() and (ROOT / lab.launcher).exists()
          and (ROOT / f"{lab.exe.replace(' ', '_')}.bat").exists(), lab)
    miss = [p.name for p in [icon.icon_png(lab.icon, s) for s in (32, 48, 128, 256)] + [icon.icon_ico(lab.icon)] if not p.exists()]
    check(f"{lab.key}: icons (32, 48, 128, 256 px and .ico)", not miss, miss)
    check(f"{lab.key}: names and card text in both languages", all(lab.name) and all(lab.desc) and lab.name[0] != lab.name[1])
    cmd = labs.command(lab.key)
    check(f"{lab.key}: started from source as python + its launcher", Path(cmd[-1]) == ROOT / lab.launcher and "python" in Path(cmd[0]).name.lower(), cmd)
    check(f"{lab.key}: a page can be asked for", labs.command(lab.key, lab.pages[-1])[-2:] == ["--page", lab.pages[-1]])
try:
    labs.command("optics", "nope")
    check("an unknown page is refused", False)
except ValueError:
    check("an unknown page is refused", True)
try:
    labs.by_key("radar")
    check("an unknown laboratory is refused", False)
except KeyError:
    check("an unknown laboratory is refused", True)
miss = [p.name for p in [icon.icon_png("physics-campus", s) for s in (32, 48, 128, 256)] + [icon.icon_ico("physics-campus")] if not p.exists()]
check("start screen icons", not miss, miss)

# ---- the Windows taskbar: the program's own icon, not Python's ------------------------------------------------------
ids = [icon.app_id(n) for n in ["physics-campus"] + [lab.icon for lab in labs.LABS]]
check("taskbar: the start screen and every laboratory have an identity of their own, as Windows wants it (no spaces, at most 128 letters)",
      len(set(ids)) == 7 and all(re.fullmatch(r"PhysicsCampus\.[A-Za-z]+", i) and len(i) <= 128 for i in ids), ids)
for rel, first, want in (("campus/start.py", "def main():", "set_taskbar_identity()"), ("lab_common/shell.py", "def run(lab", "set_taskbar_identity(lab.ICON)")):
    src = (ROOT / rel).read_text(encoding="utf-8")
    src = src[src.index(first):]
    check(f"taskbar: {rel} takes the identity before the first window", 0 < src.find(want) < src.find("tk.Tk()"))
took = icon.set_taskbar_identity()
check("taskbar: Windows accepts the identity, other systems are left alone", took == sys.platform.startswith("win"), took)
if took:
    import ctypes
    _id = ctypes.c_wchar_p()
    ctypes.windll.shell32.GetCurrentProcessExplicitAppUserModelID(ctypes.byref(_id))
    check("taskbar: the identity is the program's, not Python's", _id.value == icon.app_id(), _id.value)

calls = []
labs.open_lab("optics", popen=lambda cmd, **kw: calls.append((cmd, kw)))
check("open_lab: its own process, no console streams, from the program folder", calls and calls[0][0] == labs.command("optics")
      and Path(calls[0][1]["cwd"]) == ROOT and calls[0][1]["stdin"] == subprocess.DEVNULL, calls)
sys.frozen = True
_exe = sys.executable
try:
    try:
        labs.command("particle")
        check("installed build: a missing program is said by name", False)
    except FileNotFoundError as exc:
        check("installed build: a missing program is said by name", "Particle Lab" in str(exc))
finally:
    del sys.frozen

# ---- settings and voice models ------------------------------------------------------------------------------------
check("settings: own folder (PHYSICS_CAMPUS_SETTINGS_DIR)", settings.settings_path() == Path(SETTINGS) / "settings.json")
check("theme: nothing stored follows Windows (system)", settings.theme_mode() == "system")
settings.set_theme_mode("dark")
check("theme: stored", settings.theme_mode() == "dark" and json.loads(read_text := (Path(SETTINGS) / "settings.json").read_text(encoding="utf-8"))["theme"] == "dark")
settings.set_theme_mode("pink")
check("theme: an unknown value is ignored", settings.theme_mode() == "dark")
settings.write_settings(theme="light")

wb = Path(WORKBENCH) / "voice_models" / "faster-whisper-tiny"
wb.mkdir(parents=True)
for f in VM.WHISPER_FILES:
    (wb / f).write_bytes(b"x")
check("voice: a complete Workbench model is used, read only", VM.model_ready("whisper", "tr", "tiny") and VM.model_dir("whisper", "tr", "tiny") == wb)
check("voice: downloads always go to the own folder", VM.own_model_dir("whisper", "tr", "tiny") == Path(SETTINGS) / "voice_models" / "faster-whisper-tiny")
own = VM.own_model_dir("whisper", "tr", "tiny")
own.mkdir(parents=True)
for f in VM.WHISPER_FILES:
    (own / f).write_bytes(b"y")
check("voice: the own model comes first", VM.model_dir("whisper", "tr", "tiny") == own)
check("voice: settings in the own folder", VM.settings_path() == Path(SETTINGS) / "voice.json")
check("voice: no Workbench model for another size", not VM.model_ready("whisper", "tr", "small"))

# ---- release files ------------------------------------------------------------------------------------------------
pyproject, cff, lic, third, readme, changelog = (read(n) for n in ("pyproject.toml", "CITATION.cff", "LICENSE", "THIRD_PARTY_LICENSES.md", "README.md", "CHANGELOG.md"))
check("version is x.y.z", re.fullmatch(r"\d+\.\d+\.\d+", __version__) is not None, __version__)
check("pyproject and CHANGELOG have the same version", f'version = "{__version__}"' in pyproject and f"## {__version__}" in changelog)
head = next((ln for ln in changelog.splitlines() if ln.startswith(f"## {__version__}")), "")
if "in preparation" in head:
    check("CITATION.cff claims no release before it exists (no version, no date-released)", "date-released:" not in cff and "\nversion:" not in cff, cff[:400])
else:
    import re
    m = re.search(r'^date-released: "(\d{4}-\d{2}-\d{2})"$', cff, re.M)
    check("released: CITATION.cff has this version and the date of the release", f'\nversion: "{__version__}"' in cff and m and m.group(1) in head, head)
from lab_common.experiment import LAB_NAMES  # noqa: E402
check("experiment files name the laboratories as the start screen does", LAB_NAMES == {lab.key: lab.exe for lab in labs.LABS}, LAB_NAMES)
check("launch_campus.py --version", subprocess.run([sys.executable, str(ROOT / "launch_campus.py"), "--version"], capture_output=True, text=True, encoding="utf-8",
                                                     timeout=120).stdout.strip() == __version__)
check("LICENSE: MIT, Copyright (c) 2026 Serdar Önen and no one else", lic.startswith("MIT License") and "Copyright (c) 2026 Serdar Önen\n" in lic and lic.count("Copyright") == 1)
check("CITATION.cff: Physics Campus by Serdar Önen and Emre Genc", "title: \"Physics Campus\"" in cff and "Onen" in cff and "Genc" in cff and "license: MIT" in cff)
check("no .zenodo.json (Zenodo would ignore CITATION.cff)", not (ROOT / ".zenodo.json").exists())
need = ["NUBASE2020", "CC BY 3.0", "NIST", "Particle Data Group", "ASE 3.30.0", "not read from the paper itself", "Schott", "Malitson", "Kato", "Zelmon", "Kirby", "Corning SMF-28", "MPB", "Outfit"]
check("THIRD_PARTY_LICENSES: data sources of the laboratories and the libraries", all(n in third for n in need), [n for n in need if n not in third])
# every laboratory of campus.labs in the documents that list them, so that a new one is not forgotten
docs = {lab.key: lab.package.split("_")[0].upper() + "_LAB.md" for lab in labs.LABS}
check("every laboratory has its methods document", all((ROOT / d).is_file() for d in docs.values()), docs)
for fname in ("THIRD_PARTY_LICENSES.md", "README.md"):
    body = read(fname)
    check(f"{fname} names the methods document of every laboratory", all(d in body for d in docs.values()), [d for d in docs.values() if d not in body])
check("THIRD_PARTY_LICENSES names the FLUKA bridge document", "FLUKA_BRIDGE.md" in third)
for lab in labs.LABS:                                   # pls-33: the lettered logo of every laboratory, for light and dark ground
    for th_ in ("light", "dark"):
        f_ = ROOT / "docs" / "logo" / f"{lab.icon}-wordmark-{th_}.svg"
        body_ = f_.read_text(encoding="utf-8") if f_.is_file() else ""
        check(f"docs/logo: {f_.name}", body_.startswith("<svg") and "<title>" in body_ and "<text" not in body_ and body_.count("<path") >= 2 and len(body_) > 2000, f_.name)
logo_part = third.split("## Logos and fonts")[1] if "## Logos and fonts" in third else ""
check("THIRD_PARTY_LICENSES: the logos of every laboratory", all(lab.name[1].replace(" Laboratory", "") in logo_part.replace("\n", " ") for lab in labs.LABS),
      [lab.name[1] for lab in labs.LABS if lab.name[1].replace(" Laboratory", "") not in logo_part.replace("\n", " ")])
launch_doc = read("launch_campus.py").split('"""')[1]
check("launch_campus.py names every laboratory in its help", all(lab.key in launch_doc for lab in labs.LABS), launch_doc[:300])
spec = read("packaging/physics_campus.spec")
check("no document speaks of two laboratories", not any(w in spec + third + read("launch_campus.py") for w in ("both laboratories", "two laboratories", "particle|optics ")))
for bat_name in sorted(p.name for p in ROOT.glob("*.bat") if p.name != "Install.bat"):
    bat = read(bat_name)
    check(f"{bat_name} console passes the other arguments, not the word console itself", "PC_ARGS" in bat and bat.count("\nshift /1\n") == 2
          and "\nshift\n" not in bat and re.search(r'%~dp0\w+\.py"%PC_ARGS%', bat) is not None)
from campus.texts import TEXTS as _CT  # noqa: E402
check("the theme that follows the system is called after the system it runs on", _CT["system"] == (("Windows'a uy", "Follow Windows") if sys.platform.startswith("win") else ("Sisteme uy", "Follow system")))
check("README in Turkish and English, with the limits of use", "Türkçe" in readme and "English" in readme and "doz" in readme and "dose" in readme and "lazer güvenlik" in readme)
for name in ("requirements.txt", "requirements-voice.txt"):
    lines = [ln.strip() for ln in read(name).splitlines() if ln.strip() and not ln.startswith("#")]
    check(f"{name}: every package pinned with ==", lines and all(re.fullmatch(r"[A-Za-z0-9_.\-]+==[0-9][\w.]*", ln) for ln in lines), lines)
check("no ase: no crystal list, nothing in requirements.txt", not (ROOT / "requirements-crystal.txt").exists() and "ase" not in read("requirements.txt").lower())
check("pyproject: only the voice extra", not re.search(r"crystal\s*=\s*\[", pyproject) and re.search(r"voice\s*=\s*\[", pyproject) and "ase==" not in pyproject)
check("Windows install and start files", all((ROOT / n).exists() for n in ("Install.bat", "Physics_Campus.bat", "install.sh", "Physics_Campus.sh")))
_git = subprocess.run(["git", "ls-files", "-s", "*.sh"], cwd=ROOT, capture_output=True, text=True) if shutil.which("git") and (ROOT / ".git").exists() else None
if _git is not None and _git.returncode == 0 and _git.stdout.strip():
    _modes = {ln.split()[3]: ln.split()[0] for ln in _git.stdout.splitlines()}
    check("Linux and macOS start scripts are executable in git (100755), also after an upload through the web",
          all(m == "100755" for m in _modes.values()), {k: v for k, v in _modes.items() if v != "100755"})
check("Windows batch files keep CRLF in git, shell scripts LF", "*.bat text eol=crlf" in read(".gitattributes") and "*.sh text eol=lf" in read(".gitattributes"))

# ---- the start screen ---------------------------------------------------------------------------------------------
# First in its own process with a time limit: a window that never settles (wrap lengths and window size feeding each other)
# must fail here, not hang the test. The window may change its size only a few times and must then be still; it is also
# tried with a maximum size below what it asks for, as Windows does on a small screen.
PROBE = r"""
import json, os, sys, time, tkinter as tk
sys.path.insert(0, sys.argv[1])
scale, maxw, lang = float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
os.environ["PHYSICS_CAMPUS_LANG"] = lang
root = tk.Tk()
root.tk.call("tk", "scaling", scale)
if maxw:
    root.maxsize(maxw, 4000)
n, last, log, t0 = [0], [time.time()], [], time.time()
def seen(e):
    if e.widget is root:
        n[0] += 1
        last[0] = time.time()
        log.append([round(last[0] - t0, 2), e.width, e.height])
root.bind("<Configure>", seen, add="+")
from campus.start import StartWindow
w = StartWindow(root, popen=lambda *a, **k: None)
start = time.time()                                # at least 2.5 s; a busy computer gets up to 20 s to become still (a loop never does)
while time.time() - start < 2.5 or (time.time() - last[0] < 1.0 and time.time() - start < 20):
    root.update()
    time.sleep(0.005)
print(json.dumps({"events": n[0], "quiet": time.time() - last[0], "w": root.winfo_width(), "sw": root.winfo_screenwidth(), "cards": len(w.cards), "log": log[-12:]}))
"""
start_ok = True
for scale, maxw, lang in ((96 / 72, 0, "en"), (96 * 1.25 / 72, 0, "tr"), (96 / 72, 900, "en"), (96 * 1.25 / 72, 760, "tr")):
    tag = f"{scale * 72 / 96:.0%}" + (f", at most {maxw} px wide" if maxw else "")
    r = None
    try:
        r = subprocess.run([sys.executable, "-c", PROBE, str(ROOT), str(scale), str(maxw), lang], capture_output=True, text=True, timeout=60,
                           encoding="utf-8", env=dict(os.environ))
        out = json.loads(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 and r.stdout.strip() else None
    except subprocess.TimeoutExpired:
        out = None
    except (ValueError, IndexError):
        out = None
    if out is None and r is not None and "no display" in (r.stderr or "").lower():
        print(f"SKIP start screen in its own process ({tag}): no display")
        continue
    ok = out is not None and out["cards"] == len(labs.LABS) and out["events"] <= 30 and out["quiet"] >= 1.0 and out["w"] <= max(out["sw"], 1)
    check(f"start screen ({tag}): settles in its own process, a few size changes and then still, not wider than the screen", ok,
          out if out is not None else "no answer in 60 s (or an error)")
    start_ok = start_ok and ok

try:
    import tkinter as tk
    root = tk.Tk() if start_ok else None              # a start screen that does not settle would hang the checks below
    if root is None:
        print("SKIP start screen checks in this process: the window did not settle in its own process")
except Exception as exc:
    root = None
    print(f"SKIP start screen ({exc})")

if root is not None:
    from campus.start import StartWindow
    from lab_common import theme
    errors = []
    root.report_callback_exception = lambda *e: errors.append(repr(e[1]))
    started = []
    w = StartWindow(root, popen=lambda cmd, **kw: started.append(cmd))
    root.update()

    def inside(widget, frame) -> bool:
        x0, y0 = frame.winfo_rootx(), frame.winfo_rooty()
        x, y = widget.winfo_rootx(), widget.winfo_rooty()
        return x >= x0 - 1 and y >= y0 - 1 and x + widget.winfo_width() <= x0 + frame.winfo_width() + 1 and y + widget.winfo_height() <= y0 + frame.winfo_height() + 1

    for scale, label in ((None, "100 %"), (96 * 1.25 / 72, "125 %")):
        if scale:
            root.tk.call("tk", "scaling", scale)
        for mode in ("light", "dark"):
            for lang in ("tr", "en"):
                settings.write_settings(theme=mode, language=lang)
                settings.set_language(lang, persist=False)
                w.changed()
                root.geometry("")
                for _ in range(6):
                    root.update()
                    time.sleep(0.02)
                tag = f"{label}, {mode}, {lang}"
                check(f"start screen {tag}: one card per laboratory", sorted(w.cards) == sorted(keys))
                check(f"start screen {tag}: theme colours", w.pal["bg"] == (theme.DARK if mode == "dark" else theme.LIGHT)["bg"])
                fits = root.winfo_width() <= 1536 and root.winfo_height() <= 864 - 48
                check(f"start screen {tag}: the window fits a 1536 x 864 screen above the taskbar", fits, (root.winfo_width(), root.winfo_height()))
                cut = [f"{k}.{n}" for k, c in w.cards.items() for n, part in c._parts.items() if not inside(part, c)]
                cut += [n for n, x in (("tagline", w.tagline), ("limits", w.limits), ("settings", w.settings_btn)) if not inside(x, root)]
                check(f"start screen {tag}: nothing cut off (cards, texts, buttons)", not cut, cut)
                from campus.start import room  # noqa: E402
                rw, rh = room(root)
                check(f"start screen {tag}: all six cards and the footer fit this {root.winfo_screenwidth()} x {root.winfo_screenheight()} screen above the "
                      "taskbar with the title bar, without scrolling", root.winfo_reqwidth() <= rw and root.winfo_reqheight() <= rh
                      and root.winfo_width() <= rw and root.winfo_height() <= rh, (root.winfo_reqwidth(), root.winfo_reqheight(), rw, rh, w.level))
                check(f"start screen {tag}: cards in rows of three", sorted({int(c.grid_info()["column"]) for c in w.cards.values()}) == list(range(min(3, len(w.cards)))))
                names = [c._parts["name"].cget("text") for c in w.cards.values()]
                check(f"start screen {tag}: laboratory names in the language", names == [lab.name[0 if lang == "tr" else 1] for lab in labs.LABS], names)
    root.tk.call("tk", "scaling", 96 / 72)
    w.cards["particle"]._parts["button"].invoke()
    w.cards["optics"]._parts["desc"].event_generate("<Button-1>")
    root.update()
    check("start screen: the button and a click on the card start their laboratory", started == [labs.command("particle"), labs.command("optics")], started)
    card = w.cards["stat"]
    btn = card._parts["button"]
    btn.focus_force()
    root.update()
    lit = str(card.cget("highlightbackground")).lower() == w.pal["accent"].lower()
    btn.event_generate("<Return>")
    root.update()
    check("start screen: a card is reached with Tab, shows it by its frame and opens with Enter", lit and str(btn.cget("takefocus")) != "0" and started[-1:] == [labs.command("stat")], (lit, started[-1:]))
    card = w.cards["quantum"]
    word = card._parts["desc"]
    colour = lambda: str(card.cget("highlightbackground")).lower()  # noqa: E731
    seen = []
    old_substitute = tk.Misc._substitute

    def older_python(self, *args):                       # Event.detail is in the newest Python versions only
        out = old_substitute(self, *args)
        for e in out:
            if isinstance(e, tk.Event):
                e.__dict__.pop("detail", None)
        return out

    tk.Misc._substitute = older_python
    try:
        card.event_generate("<Enter>"); seen.append(colour())
        at = (word.winfo_rootx() + 5, word.winfo_rooty() + 5)
        if root.winfo_containing(*at) is word:            # not behind another window
            card.event_generate("<Leave>", rootx=at[0], rooty=at[1]); seen.append(colour())
        card.event_generate("<Leave>", rootx=root.winfo_rootx() + 2, rooty=root.winfo_rooty() + 2); seen.append(colour())
    finally:
        tk.Misc._substitute = old_substitute
    check("start screen: the frame of a card is lit while the pointer is on the card or its words, and goes out after it",
          set(seen[:-1]) == {w.pal["accent"].lower()} and seen[-1] == w.pal["line"].lower(), (seen, w.pal["accent"], w.pal["line"]))
    w.cards["optics"]._parts["desc"].event_generate("<Button-1>")
    root.update()
    check("start screen: says what it opened", "Optics" in w.status.cget("text") or "Optik" in w.status.cget("text"), w.status.cget("text"))

    settings.write_settings(theme="light", language="tr")
    settings.set_language("tr", persist=False)
    w.changed()
    s = w.open_settings()
    root.update()
    s.theme_var.set("dark")
    s.set_theme()
    root.update()
    check("settings: dark theme stored and the start screen follows", settings.theme_mode() == "dark" and w.pal["bg"] == theme.DARK["bg"])
    s.lang_var.set("en")
    s.set_language()
    root.update()
    check("settings: English stored and the start screen follows", settings.read_settings().get("language") == "en" and w.settings_btn.cget("text") == "Settings")
    s.engine_var.set("whisper")
    s.size_var.set("tiny")
    s.set_voice()
    root.update()
    check("settings: voice engine stored in voice.json", VM.load_settings()["engine"] == "whisper" and VM.load_settings()["whisper_size"] == "tiny")
    check("settings: a ready model is shown as ready", "Ready" in s.voice_status.cget("text"), s.voice_status.cget("text"))
    s.engine_var.set("off")
    s.set_voice()
    s.close()
    root.update()
    check("start screen and settings: no error", not errors, errors)
    root.destroy()

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
