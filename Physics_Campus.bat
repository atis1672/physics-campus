@echo off
rem Physics Campus - programi baslatir / starts the program.
rem Hata ayiklamak icin / for debugging: Physics_Campus.bat console
cd /d "%~dp0"
set "PC_PY=%LOCALAPPDATA%\PhysicsCampus\env\Scripts"
if not exist "%PC_PY%\python.exe" (
    echo Physics Campus henuz kurulmamis / not installed yet. Once Install.bat / run Install.bat first.
    pause
    exit /b 1
)
if /i "%~1"=="console" goto console
if /i "%~1"=="konsol" goto console
start "" "%PC_PY%\pythonw.exe" "%~dp0launch_campus.py" %*
exit /b
:console
"%PC_PY%\python.exe" "%~dp0launch_campus.py"
pause
