; Windows installer of Physics Campus (Inno Setup 6):  iscc /DMyAppVersion=1.0.0 packaging\windows\PhysicsCampus.iss
; Installs for the current user only (no administrator rights), into one folder, with Start menu entries for the start
; screen and each laboratory. The crystal page (ase) is a component that can be left out; settings in %USERPROFILE%\.physics_campus
; are kept when the program is removed.

#define MyAppName "Physics Campus"
#ifndef MyAppVersion
  #define MyAppVersion "1.0.0"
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
turkish.Main=Physics Campus (başlangıç ekranı, Parçacık ve Optik laboratuvarları)
english.Main=Physics Campus (start screen, Particle and Optics laboratories)
turkish.Crystal=Kristale çarpma sayfası (ase kütüphanesi, yaklaşık 7 MB)
english.Crystal=Crystal hit page (the ase library, about 7 MB)
turkish.DesktopIcon=Masaüstüne Physics Campus kısayolu ekle
english.DesktopIcon=Create a desktop shortcut for Physics Campus
turkish.Guides=Rehberli deneyler (öğrenci föyü ve eğitmen notu)
english.Guides=Guided experiments (student sheet and instructor note)

[Types]
Name: "full"; Description: "{code:FullName}"
Name: "custom"; Description: "{code:CustomName}"; Flags: iscustom

[Components]
Name: "main"; Description: "{cm:Main}"; Types: full custom; Flags: fixed
Name: "crystal"; Description: "{cm:Crystal}"; Types: full

[Tasks]
Name: "desktopicon"; Description: "{cm:DesktopIcon}"

[Files]
Source: "..\..\dist\PhysicsCampus\*"; DestDir: "{app}"; Excludes: "\_internal\extras\*"; Components: main; Flags: recursesubdirs createallsubdirs ignoreversion
Source: "..\..\dist\PhysicsCampus\_internal\extras\*"; DestDir: "{app}\_internal\extras"; Components: crystal; Flags: recursesubdirs createallsubdirs ignoreversion

[InstallDelete]
; a re-install without the crystal component must not keep an older ase
Type: filesandordirs; Name: "{app}\_internal\extras"

[Icons]
Name: "{autoprograms}\{#MyAppName}\{#MyAppName}"; Filename: "{app}\{#MyAppExe}"
Name: "{autoprograms}\{#MyAppName}\Particle Lab"; Filename: "{app}\Particle Lab.exe"
Name: "{autoprograms}\{#MyAppName}\Optics Lab"; Filename: "{app}\Optics Lab.exe"
Name: "{autoprograms}\{#MyAppName}\{cm:Guides}"; Filename: "{app}\_internal\docs\GUIDED_EXPERIMENTS_{code:GuideLang}.md"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExe}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExe}"; Description: "{cm:LaunchProgram,{#MyAppName}}"; Flags: nowait postinstall skipifsilent

[Code]
function FullName(Param: String): String;
begin
  if ActiveLanguage = 'turkish' then Result := 'Tam kurulum' else Result := 'Full installation';
end;

function CustomName(Param: String): String;
begin
  if ActiveLanguage = 'turkish' then Result := 'Seçerek kurulum' else Result := 'Custom installation';
end;

function GuideLang(Param: String): String;
begin
  if ActiveLanguage = 'turkish' then Result := 'TR' else Result := 'EN';
end;
