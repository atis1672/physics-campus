; Windows installer of Physics Campus (Inno Setup 6):  iscc /DMyAppVersion=1.0.0 packaging\windows\PhysicsCampus.iss
; Installs for the current user only (no administrator rights), into one folder, with Start menu entries for the start
; screen and each laboratory; settings in %USERPROFILE%\.physics_campus are kept when the program is removed.

#define MyAppName "Physics Campus"
#ifndef MyAppVersion
  #define MyAppVersion "1.1.0"
#endif
#define MyAppExe "Physics Campus.exe"
#define MyAppUrl "https://github.com/atis1672/physics-campus"

[Setup]
AppId={{30596A2E-02C9-4B30-8F63-1763E1D1F79F}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher=Serdar Önen
AppPublisherURL={#MyAppUrl}
AppSupportURL={#MyAppUrl}/issues
AppUpdatesURL={#MyAppUrl}/releases
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
LicenseFile=..\..\LICENSE
OutputDir=..\..\dist_installer
OutputBaseFilename=Physics_Campus_Setup_{#MyAppVersion}
SetupIconFile=..\..\assets\icons\physics-campus.ico
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
UninstallDisplayName={#MyAppName}
UninstallDisplayIcon={app}\{#MyAppExe}
VersionInfoVersion={#MyAppVersion}
CloseApplications=yes

[Languages]
Name: "turkish"; MessagesFile: "compiler:Languages\Turkish.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[CustomMessages]
turkish.DesktopIcon=Masaüstüne Physics Campus kısayolu ekle
english.DesktopIcon=Create a desktop shortcut for Physics Campus
turkish.Guides=Rehberli deneyler (öğrenci föyü ve eğitmen notu)
english.Guides=Guided experiments (student sheet and instructor note)

[Tasks]
Name: "desktopicon"; Description: "{cm:DesktopIcon}"

[Files]
Source: "..\..\dist\PhysicsCampus\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion

[InstallDelete]
; versions before 1.1.0 put the ase library here; it is no longer used
Type: filesandordirs; Name: "{app}\_internal\extras"

[Icons]
Name: "{autoprograms}\{#MyAppName}\{#MyAppName}"; Filename: "{app}\{#MyAppExe}"
Name: "{autoprograms}\{#MyAppName}\Particle Lab"; Filename: "{app}\Particle Lab.exe"
Name: "{autoprograms}\{#MyAppName}\Optics Lab"; Filename: "{app}\Optics Lab.exe"
Name: "{autoprograms}\{#MyAppName}\Statistical Physics Lab"; Filename: "{app}\Statistical Physics Lab.exe"
Name: "{autoprograms}\{#MyAppName}\Quantum Physics Lab"; Filename: "{app}\Quantum Physics Lab.exe"
Name: "{autoprograms}\{#MyAppName}\Solid State Physics Lab"; Filename: "{app}\Solid State Physics Lab.exe"
Name: "{autoprograms}\{#MyAppName}\Plasma Physics Lab"; Filename: "{app}\Plasma Physics Lab.exe"
Name: "{autoprograms}\{#MyAppName}\{cm:Guides}"; Filename: "{app}\_internal\docs\GUIDED_EXPERIMENTS_{code:GuideLang}.md"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExe}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExe}"; Description: "{cm:LaunchProgram,{#MyAppName}}"; Flags: nowait postinstall skipifsilent

[Code]
function GuideLang(Param: String): String;
begin
  if ActiveLanguage = 'turkish' then Result := 'TR' else Result := 'EN';
end;
