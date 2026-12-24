@echo off
rem Builds the Windows installer of Physics Campus:  packaging\build_windows.bat
rem Needs Python 3.12 with Tk and Inno Setup 6 (iscc.exe on PATH or in its default folder).
setlocal
cd /d "%~dp0\.."
python -m pip install --upgrade pip || exit /b 1
python -m pip install -r requirements.txt -r requirements-crystal.txt -r packaging\requirements-build.txt || exit /b 1
for /f %%v in ('python -c "from lab_common.version import __version__; print(__version__)"') do set VER=%%v
echo Building Physics Campus %VER% ...
python -m PyInstaller --noconfirm --clean packaging\physics_campus.spec || exit /b 1
python packaging\check_bundle.py dist\PhysicsCampus || exit /b 1
set ISCC=iscc
where iscc >nul 2>nul || set "ISCC=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
"%ISCC%" /DMyAppVersion=%VER% packaging\windows\PhysicsCampus.iss || exit /b 1
echo.
echo Done: dist_installer\Physics_Campus_Setup_%VER%.exe
certutil -hashfile "dist_installer\Physics_Campus_Setup_%VER%.exe" SHA256
