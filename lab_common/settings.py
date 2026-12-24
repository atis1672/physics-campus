"""Language and theme of Physics Campus (start screen and every laboratory): ``~/.physics_campus/settings.json``, or
``$PHYSICS_CAMPUS_SETTINGS_DIR/settings.json``, keys ``language`` (tr, en) and ``theme`` (light, dark, system). With no
stored theme the windows follow the Windows light/dark switch (system). Two languages: Turkish and English; anything
else counts as English. Nothing here raises: a settings file that cannot be read or written never stops a window."""
from __future__ import annotations

import json
import locale
import os
from pathlib import Path

SETTINGS_ENV = "PHYSICS_CAMPUS_SETTINGS_DIR"     # a folder for the settings file (tests use a temporary one)
SETTINGS_DIR = ".physics_campus"                 # under the home folder when SETTINGS_ENV is not set
LANG_ENV = "PHYSICS_CAMPUS_LANG"                 # tr or en, before anything stored
THEMES = ("light", "dark", "system")
SUPPORTED = ("tr", "en")


def settings_path() -> Path:
    root = os.environ.get(SETTINGS_ENV)
    base = Path(root).expanduser() if root else Path.home() / SETTINGS_DIR
    return base / "settings.json"


def read_settings() -> dict:
    try:
        data = json.loads(settings_path().read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def write_settings(**changes) -> None:
    try:
        data = read_settings()
        data.update(changes)
        p = settings_path()
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def _system_language() -> str:
    for getter in (lambda: locale.getlocale()[0], lambda: os.environ.get("LANG", "")):
        try:
            val = (getter() or "").lower()
        except Exception:
            val = ""
        if val.startswith("tr") or "turkish" in val:
            return "tr"
    try:  # Windows UI language
        import ctypes  # noqa: PLC0415

        if ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF == 0x1F:  # type: ignore[attr-defined]  LANG_TURKISH
            return "tr"
    except Exception:
        pass
    return "en"


def _initial_language() -> str:
    env = os.environ.get(LANG_ENV, "").lower()
    if env in SUPPORTED:
        return env
    stored = str(read_settings().get("language", "")).lower()
    if stored in SUPPORTED:
        return stored
    return _system_language()


_LANG = _initial_language()


def get_language() -> str:
    return _LANG


def set_language(lang: str, persist: bool = True) -> str:
    global _LANG
    lang = "tr" if str(lang).lower() == "tr" else "en"
    _LANG = lang
    if persist:
        write_settings(language=lang)
    return lang


def shared_language() -> str:
    """'tr' or 'en' for a laboratory window that opens."""
    return "tr" if get_language() == "tr" else "en"


def save_language(lang: str) -> None:
    """The choice of a laboratory window, kept for the next start. Never raises."""
    set_language(lang)


def settings_dir() -> Path:
    return settings_path().parent


def theme_mode() -> str:
    """The stored theme: 'light', 'dark' or 'system' (the default: follow Windows)."""
    val = str(read_settings().get("theme", "system")).lower()
    return val if val in THEMES else "system"


def set_theme_mode(mode: str) -> str:
    mode = str(mode or "").lower()
    if mode in THEMES:
        write_settings(theme=mode)
        return mode
    return theme_mode()
