# E-ING valtozaskezelo - a kesz Windows-alkalmazas (EingValtozas.exe) megepitese es (fejlesztoi) telepitese.
# Futtatas:  powershell -ExecutionPolicy Bypass -File epites\epit.ps1 [-CsakEpites]
# Eredmeny:  %LOCALAPPDATA%\Programs\EingValtozas\EingValtozas.exe  +  parancsikon az Asztalon es a Start menuben.
# -CsakEpites: csak a PyInstaller-epites (a telepitocsomaghoz, lasd telepito_epit.ps1); a kesz mappa: %TEMP%\eing_epites\dist\EingValtozas
param([switch]$CsakEpites, [string]$Munka = (Join-Path $env:TEMP "eing_epites"))
$ErrorActionPreference = "Stop"
$forras  = Split-Path $PSScriptRoot -Parent
$munka   = $Munka
$cel     = Join-Path $env:LOCALAPPDATA "Programs\EingValtozas"
$pyMappa = Split-Path (Get-Command python).Source -Parent
$env:EZDXF_DISABLE_C_EXT = "1"; $env:PYTHONIOENCODING = "utf-8"
# conda elrendezes (helyi gep): a Tcl/Tk DLL-ek a Library\bin-ben vannak, ezeket kezzel kell megadni; a python.org-os
# Pythonnal (GitHub-epites) a PyInstaller maga megtalalja oket
$tk = @()
if (Test-Path "$pyMappa\Library\bin\tk86t.dll") {
    $env:PATH = "$pyMappa\Library\bin;$env:PATH"
    $tk = @("--add-binary", "$pyMappa\Library\bin\tcl86t.dll;.", "--add-binary", "$pyMappa\Library\bin\tk86t.dll;.")
}
$ErrorActionPreference = "Continue"                             # a PyInstaller a stderr-re naploz; ez nem hiba

New-Item -ItemType Directory -Force $munka | Out-Null
python (Join-Path $PSScriptRoot "ikon.py") (Join-Path $munka "eing_valtozas.ico")
python (Join-Path $PSScriptRoot "verzio_info.py") (Join-Path $munka "verzio_program.txt") program

python -m PyInstaller --noconfirm --clean --onedir --windowed --name EingValtozas --log-level WARN `
    --icon (Join-Path $munka "eing_valtozas.ico") --version-file (Join-Path $munka "verzio_program.txt") `
    --distpath (Join-Path $munka "dist") --workpath (Join-Path $munka "build") --specpath $munka `
    --paths $forras @tk `
    --hidden-import ezdxf.xref --hidden-import lxml.etree --hidden-import lxml._elementpath `
    --collect-submodules eing --hidden-import eing_lap --hidden-import urlap --hidden-import modulok `
    --hidden-import eltavolito --hidden-import sablonok --hidden-import logo --hidden-import frissites `
    --hidden-import sugo --hidden-import hibauzenet --hidden-import koordinata_olvaso --hidden-import ai_beallitas `
    --add-data "$forras\eing\eing_kodok.json;eing" --add-data "$forras\eing\sema;eing\sema" `
    --exclude-module pymupdf --exclude-module fitz --exclude-module onnxruntime --exclude-module matplotlib `
    --exclude-module pypdfium2 --exclude-module openpyxl --exclude-module pytest --exclude-module IPython `
    (Join-Path $forras "eing_app.py")
if ($LASTEXITCODE -ne 0) { throw "A PyInstaller hibaval allt le." }
Copy-Item (Join-Path $munka "eing_valtozas.ico") (Join-Path $munka "dist\EingValtozas")
if ($CsakEpites) { return }

# fejlesztoi telepites: programmappa, sugo, ikon, parancsikonok
$futo = Get-Process EingValtozas -ErrorAction SilentlyContinue
if ($futo) { $futo | Stop-Process -Force; $futo | Wait-Process -Timeout 20 -ErrorAction SilentlyContinue }
New-Item -ItemType Directory -Force $cel | Out-Null
for ($i = 0; $i -lt 15 -and (Get-ChildItem $cel -Force); $i++) {
    Get-ChildItem $cel -Force | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
    if (Get-ChildItem $cel -Force) { Start-Sleep 2 }
}
if (Get-ChildItem $cel -Force) { throw "A regi telepites nem torolheto (valami hasznalja): $cel" }
Copy-Item (Join-Path $munka "dist\EingValtozas\*") $cel -Recurse
if (-not (Test-Path (Join-Path $cel "EingValtozas.exe"))) { throw "A telepites hianyos: nincs EingValtozas.exe a $cel mappaban." }
New-Item -ItemType Directory -Force (Join-Path $cel "docs") | Out-Null
Copy-Item (Join-Path $forras "docs\HASZNALATI_UTMUTATO.md"), (Join-Path $forras "docs\logo.png") (Join-Path $cel "docs")
foreach ($f in "LICENSE", "LICENSE.hu.txt", "README.md", "HARMADIK_FELEK.md") { Copy-Item (Join-Path $forras $f) $cel }
# (az ekezetes nev karakterkodokbol all ossze, mert a Windows PowerShell 5.1 a BOM nelkuli szkriptet ANSI-kent olvassa)
$nev = "E-ING v" + [char]0xE1 + "ltoz" + [char]0xE1 + "skezel" + [char]0x151
$sh = New-Object -ComObject WScript.Shell
foreach ($hely in [Environment]::GetFolderPath("Desktop"), [Environment]::GetFolderPath("Programs")) {
    $l = $sh.CreateShortcut((Join-Path $hely "$nev.lnk"))
    $l.TargetPath = Join-Path $cel "EingValtozas.exe"; $l.WorkingDirectory = $cel
    $l.IconLocation = (Join-Path $cel "eing_valtozas.ico"); $l.Description = $nev
    $l.Save()
}
"Telepitve: $cel  ($([math]::Round((Get-ChildItem $cel -Recurse | Measure-Object Length -Sum).Sum/1MB)) MB)"
