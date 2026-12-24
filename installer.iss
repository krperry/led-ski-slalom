; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{92201863-5D39-5429-B3AA-AEC3803B00AE}
AppName=LED Ski Slalom
AppVersion={#AppVersion}
AppVerName=LED Ski Slalom {#AppVersion}
DefaultDirName={autopf}\LED Ski Slalom
DefaultGroupName=LED Ski Slalom
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDSkiSlalomSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDSkiSlalom.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDSkiSlalom\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Ski Slalom"; Filename: "{app}\LEDSkiSlalom.exe"
Name: "{autodesktop}\LED Ski Slalom"; Filename: "{app}\LEDSkiSlalom.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDSkiSlalom.exe"; Description: "&Play LED Ski Slalom now"; Flags: nowait postinstall skipifsilent
