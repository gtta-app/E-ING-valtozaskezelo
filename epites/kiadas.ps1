# Uj kiadas kozzetetele: telepito, ellenorzoosszeg, GitHub-kiadas.
# Futtatas (a tarolo mappajaban):  powershell -ExecutionPolicy Bypass -File epites\kiadas.ps1 [-ElsoKiadas] [-Proba]
#
# Elotte: a modulok.py VERZIO erteke legyen az uj verzio, es a VALTOZASOK.md tetejen legyen a hozza tartozo szakasz
# ("## <verzio> – <datum>"). A taroloban minden legyen commitolva.
#   -ElsoKiadas : a tarolo letrehozasa a GitHubon (egyszer kell).
#   -Proba      : mindent elokeszit, de semmit nem tolt fel.
param([switch]$ElsoKiadas, [switch]$Proba)
$ErrorActionPreference = "Stop"
$forras = Split-Path $PSScriptRoot -Parent
$gh = Join-Path $env:LOCALAPPDATA "Microsoft\WinGet\Packages\GitHub.cli_Microsoft.Winget.Source_8wekyb3d8bbwe\bin\gh.exe"
if (-not (Test-Path $gh)) { $gh = (Get-Command gh -ErrorAction SilentlyContinue).Source }
$env:PYTHONIOENCODING = "utf-8"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8          # a Python kimenete UTF-8
$adat = python -c "import sys; sys.path.insert(0, r'$forras'); import modulok as M; print(M.VERZIO); print(M.FRISSITES_TAROLO); print(M.NEV)"
$verzio, $tarolo, $nev = $adat[0].Trim(), $adat[1].Trim(), $adat[2].Trim()
"Kiadas: $verzio  ->  $tarolo"

# 1) ellenorzesek
$valtozatlan = git -C $forras status --porcelain
if ($valtozatlan) { throw "A taroloban commitolatlan valtozas van." }
$jegyzet = (python (Join-Path $PSScriptRoot "jegyzet.py") $verzio) -join "`n"
if (-not $jegyzet) { throw "A VALTOZASOK.md-ben nincs '## $verzio' szakasz." }

# 2) telepito es ellenorzoosszeg
& (Join-Path $PSScriptRoot "telepito_epit.ps1")
$ErrorActionPreference = "Stop"
$telepito = Join-Path $forras "kiadas\EingValtozas_telepito_$verzio.exe"
if (-not (Test-Path $telepito)) { throw "Nincs telepito: $telepito" }
$sha = (Get-FileHash $telepito -Algorithm SHA256).Hash.ToLower()
$shaFajl = "$telepito.sha256"
Set-Content -Path $shaFajl -Value "$sha  $(Split-Path $telepito -Leaf)" -Encoding ascii -NoNewline
"Telepito: $telepito`nSHA256: $sha"
$utmutato = Join-Path $forras "kiadas\Hasznalati_utmutato_$verzio.html"
python -c "import sys; sys.path.insert(0, r'$forras'); import sugo; sugo.html_keszit(r'$forras\docs\HASZNALATI_UTMUTATO.md', r'$utmutato')"
if (-not (Test-Path $utmutato)) { throw "Nem keszult el a HTML-utmutato." }
if (-not (git -C $forras tag -l "v$verzio")) { git -C $forras tag "v$verzio" }

if ($Proba) { "Proba: nincs feltoltes. Jegyzet:`n$jegyzet"; return }

# 3) feltoltes
if ($ElsoKiadas) {
    & $gh repo create $tarolo --public --description "$nev – E-ING (FTTR) változási állomány szerkesztése CAD-rajzlapon (EUPL-1.2)" --source $forras --remote origin --push
} else {
    git -C $forras push origin HEAD
}
git -C $forras push origin "v$verzio"
$jegyzetFajl = Join-Path $env:TEMP "eing_jegyzet.md"
Set-Content -Path $jegyzetFajl -Value "$jegyzet`n`nSHA256: $sha" -Encoding utf8
& $gh release create "v$verzio" $telepito $shaFajl $utmutato --repo $tarolo --title "$nev $verzio" --notes-file $jegyzetFajl
"Kesz: https://github.com/$tarolo/releases/tag/v$verzio"
