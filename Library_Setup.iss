#define MyAppName "Library"
#define MyAppVersion "1.0"
#define MyAppPublisher "Library Management System"
#define MyAppExeName "Library.exe"

[Setup]
AppId={{21E91CC7-1AE2-4F04-B50E-1FD7FFE72DB0}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}

DefaultDirName={localappdata}\{#MyAppName}
DefaultGroupName={#MyAppName}

OutputDir=.
OutputBaseFilename=Library_Setup

UninstallDisplayIcon={app}\{#MyAppExeName}

Compression=lzma
SolidCompression=yes

WizardStyle=modern

PrivilegesRequired=lowest

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; Flags: unchecked

[Files]
Source: "C:\Users\power\OneDrive\Documents\Library_Management_System\dist\Library\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch Library"; Flags: nowait postinstall skipifsilent