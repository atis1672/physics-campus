"""Words of the start screen and its settings window (Turkish, English)."""
from __future__ import annotations

import sys

# the theme "system" follows Windows' own setting there; elsewhere it is the system's (lab_common.theme)
_SYSTEM = ("Windows'a uy", "Follow Windows") if sys.platform.startswith("win") else ("Sisteme uy", "Follow system")

TEXTS = {
    "title": ("Physics Campus", "Physics Campus"),
    "tagline": ("Fizik laboratuvarları: canlı 3B deneyler, yazılı ve sesli komut. Her laboratuvar kendi penceresinde açılır.",
                "Physics laboratories: live 3D experiments, typed and spoken commands. Each laboratory opens in its own window."),
    "open": ("Aç", "Open"),
    "settings": ("Ayarlar", "Settings"),
    "settings_tip": ("Dil, tema, yazı boyutu, eğitmen modu ve sesli komut", "Language, theme, text size, instructor mode and voice commands"),
    "opened": ("{n} açılıyor…", "Opening {n}…"),
    "open_failed": ("{n} açılamadı: {e}", "{n} could not be opened: {e}"),
    "limits": ("Öğretim ve gösterim içindir: doz ve zırh hesabı yapmaz, lazer güvenlik sınıfı vermez.",
               "For teaching and demonstration: no dose or shielding work, no laser safety class."),
    "version": ("Sürüm {v}", "Version {v}"),
    # settings window
    "s_title": ("Ayarlar", "Settings"),
    "s_lang": ("Dil", "Language"),
    "s_theme": ("Tema", "Theme"),
    "light": ("Açık", "Light"), "dark": ("Koyu", "Dark"), "system": _SYSTEM,
    "s_text": ("Yazı boyutu", "Text size"),
    "s_text-1": ("Küçük", "Small"), "s_text0": ("Normal", "Normal"), "s_text1": ("Büyük", "Large"), "s_text2": ("En büyük", "Largest"),
    "s_instructor": ("Eğitmen modu", "Instructor mode"),
    "s_voice": ("Sesli komut", "Voice commands"),
    "v_off": ("Kapalı", "Off"), "v_vosk": ("Vosk (küçük, hızlı)", "Vosk (small, quick)"), "v_whisper": ("Whisper (daha doğru, daha büyük)", "Whisper (more accurate, larger)"),
    "s_size": ("Whisper modeli", "Whisper model"),
    "s_download": ("Modeli indir ({mb} MB)", "Download the model ({mb} MB)"),
    "s_download_plain": ("Modeli indir", "Download the model"),
    "s_cancel": ("Durdur", "Stop"),
    "v_ready": ("Hazır: {d}", "Ready: {d}"),
    "v_none": ("Model yok, bir kez indirilmesi gerekir.", "No model yet; it has to be downloaded once."),
    "v_libs": ("Eksik paket: {p}. Install.bat'ı yeniden çalıştırıp sesli komut sorusuna E deyin.", "Missing packages: {p}. Run Install.bat again and answer Y to the voice question."),
    "v_frozen": ("Bu kurulumda sesli komut yok: yaklaşık 300 MB ek paket ister. Sesli komut için programı kaynaktan kurun (Install.bat).",
                 "This installation has no voice commands: they need about 300 MB of extra packages. For voice commands, install from the source (Install.bat)."),
    "v_off_note": ("Sesli komut kapalı. Açınca laboratuvarda mikrofona ya da Ctrl+Space'e basıp konuşun.", "Voice commands are off. Once they are on, press the microphone or Ctrl+Space in a laboratory and speak."),
    "v_loading": ("İndiriliyor: {a:.0f} / {b:.0f} MB", "Downloading: {a:.0f} / {b:.0f} MB"),
    "v_done": ("İndirildi.", "Downloaded."),
    "v_failed": ("İndirilemedi: {e}", "Download failed: {e}"),
    "s_note": ("Açık laboratuvarlar yeni ayarları bir sonraki açılışta alır; orada Görünüm menüsünden de değişir.", "Laboratories that are open take the new settings the next time they open; their View menu changes them too."),
    "close": ("Kapat", "Close"),
}


def text(key: str, lang: str, **kw) -> str:
    tr, en = TEXTS[key]
    s = tr if lang == "tr" else en
    if not kw:
        return s
    from lab_common.decimals import shown
    return shown(s.format(**kw), lang)
