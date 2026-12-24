@echo off
rem Physics Campus - kurulum / installation (Windows).
rem Python 3.10 ya da yenisi gerekir / needs Python 3.10 or newer: https://www.python.org/downloads/
setlocal
cd /d "%~dp0"
set "ENV=%LOCALAPPDATA%\PhysicsCampus\env"
set "PY="
where py >nul 2>nul && (py -3.12 -c "import sys" >nul 2>nul && set "PY=py -3.12")
if not defined PY where python >nul 2>nul && set "PY=python"
if not defined PY where py >nul 2>nul && set "PY=py -3"
if not defined PY (
    echo Python bulunamadi / Python was not found. https://www.python.org/downloads/
    pause
    exit /b 1
)
%PY% -c "import sys, tkinter; sys.exit(0 if sys.version_info >= (3, 10) else 1)" || (
    echo Python 3.10+ ve Tkinter gerekir / Python 3.10+ with Tkinter is needed.
    pause
    exit /b 1
)
if not exist "%ENV%\Scripts\python.exe" %PY% -m venv "%ENV%" || (echo venv olusturulamadi / could not create the environment & pause & exit /b 1)
"%ENV%\Scripts\python.exe" -m pip install --upgrade pip >nul
"%ENV%\Scripts\python.exe" -m pip install -r requirements.txt || (echo Kurulum basarisiz / installation failed & pause & exit /b 1)
choice /c EH /m "Kristal sayfasi icin ase kurulsun mu? / Install ase for the crystal page? (E=evet/yes, H=hayir/no)"
if errorlevel 2 goto voice
"%ENV%\Scripts\python.exe" -m pip install -r requirements-crystal.txt
:voice
choice /c EH /m "Sesli komut paketleri kurulsun mu? / Install the voice command packages? (E/H)"
if errorlevel 2 goto done
"%ENV%\Scripts\python.exe" -m pip install -r requirements-voice.txt
:done
echo.
echo Hazir / Ready. Physics_Campus.bat ile acin / start with Physics_Campus.bat
pause
