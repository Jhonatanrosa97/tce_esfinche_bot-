; Inno Setup Script para Bot TCE E-Sfinge
; Compilador: Inno Setup 6.2+
; Desenvolvido por: Jhonatan Rosa
; Email: Jhonatan.oliveira@betha.com.br | Jhonatan_btm@hotmail.com

#define MyAppName "Bot TCE E-Sfinge"
#define MyAppVersion "1.0.0"
#define MyAppExeName "BotTCE.exe"
#define MyAppPublisher "Jhonatan Rosa"
#define SourceDir "C:\Users\jhonatan.oliveira\Documents\tce_esfinche_bot"

[Setup]
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppCopyright=Copyright © 2026 Jhonatan Rosa. Todos os direitos reservados.
DefaultDirName={pf}\{#MyAppName}
DefaultGroupName={#MyAppName}
OutputDir={#SourceDir}\dist
OutputBaseFilename=BotTCE-Setup
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Files]
Source: "{#SourceDir}\dist\BotTCE.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourceDir}\config.json"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourceDir}\requirements.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourceDir}\README.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourceDir}\ABOUT.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourceDir}\GUIA_PLANILHAS.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourceDir}\README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourceDir}\GUIA_CLIENTE.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourceDir}\tcebot-*.json"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourceDir}\templates\*"; DestDir: "{app}\templates"; Flags: ignoreversion recursesubdirs
Source: "{#SourceDir}\sheets\*"; DestDir: "{app}\sheets"; Flags: ignoreversion recursesubdirs
Source: "{#SourceDir}\browser\*"; DestDir: "{app}\browser"; Flags: ignoreversion recursesubdirs

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{commondesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"

[Run]
Filename: "{app}\{#MyAppExeName}"; Flags: nowait postinstall skipifsilent
