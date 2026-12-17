; Inno Setup script – builds BloomGames-Setup.exe from the published app
#define AppVer GetEnv("APP_VERSION")
#if AppVer == ""
  #define AppVer "1.0.0"
#endif

[Setup]
AppId={{6E0B5F7C-3C1E-4A57-9C2B-B100A9E5A001}
AppName=Bloom Games
AppVersion={#AppVer}
AppPublisher=Khalil saadawy
DefaultDirName={autopf}\Bloom Games
DefaultGroupName=Bloom Games
OutputDir=..\dist
OutputBaseFilename=BloomGames-Setup
SetupIconFile=app.ico
UninstallDisplayIcon={app}\BloomGames.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "ar"; MessagesFile: "compiler:Languages\Arabic.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"

[Files]
Source: "..\dist\publish\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{group}\Bloom Games"; Filename: "{app}\BloomGames.exe"
Name: "{autodesktop}\Bloom Games"; Filename: "{app}\BloomGames.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\BloomGames.exe"; Description: "{cm:LaunchProgram,Bloom Games}"; Flags: nowait postinstall skipifsilent
