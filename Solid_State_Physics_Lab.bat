@echo off
rem Solid State Physics Lab - programi baslatir / starts the program.
rem Hata ayiklamak icin / for debugging: Solid_State_Physics_Lab.bat console
cd /d "%~dp0"
set "PC_PY=%LOCALAPPDATA%\PhysicsCampus\env\Scripts"
if not exist "%PC_PY%\python.exe" (
    echo Physics Campus henuz kurulmamis / not installed yet.
    choice /c EH /m "Simdi Install.bat ile kurulsun mu? / Install it now with Install.bat? (E=evet/yes, H=hayir/no)"
    if errorlevel 2 exit /b 1
    call "%~dp0Install.bat"
)
if not exist "%PC_PY%\python.exe" exit /b 1
if /i "%~1"=="console" goto console
if /i "%~1"=="konsol" goto console
start "" "%PC_PY%\pythonw.exe" "%~dp0launch_solid_lab.py" %*
exit /b
:console
rem the arguments after "console": shift does not change %*, so they are collected one by one;
rem shift /1 keeps %0, so that %~dp0 is still this folder
set "PC_ARGS="
shift /1
:args
if "%~1"=="" goto run
set PC_ARGS=%PC_ARGS% %1
shift /1
goto args
:run
"%PC_PY%\python.exe" "%~dp0launch_solid_lab.py"%PC_ARGS%
pause
