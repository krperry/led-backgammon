; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{1B178FDC-37E1-5B64-B748-92FBE55AFA1B}
AppName=LED Backgammon
AppVersion={#AppVersion}
AppVerName=LED Backgammon {#AppVersion}
DefaultDirName={autopf}\LED Backgammon
DefaultGroupName=LED Backgammon
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDBackgammonSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDBackgammon.exe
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
Source: "dist\LEDBackgammon\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Backgammon"; Filename: "{app}\LEDBackgammon.exe"
Name: "{autodesktop}\LED Backgammon"; Filename: "{app}\LEDBackgammon.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDBackgammon.exe"; Description: "&Play LED Backgammon now"; Flags: nowait postinstall skipifsilent
