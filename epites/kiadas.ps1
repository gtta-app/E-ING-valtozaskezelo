# Uj kiadas kozzetetele.
# Futtatas (a tarolo mappajaban):  powershell -ExecutionPolicy Bypass -File epites\kiadas.ps1 [-Helyi] [-Proba]
#
# Elotte: a modulok.py VERZIO erteke legyen az uj verzio, es a VALTOZASOK.md tetejen legyen a hozza tartozo szakasz
# ("## <verzio> - <datum>"). A taroloban minden legyen commitolva.
# Alapbol: ellenorzes, a "v<verzio>" cimke es a feltoltes; a programot, a telepitot (alairva, ha be van allitva) es a
# GitHub-kiadast a tarolo munkafolyamata (.github/workflows/kiadas.yml) kesziti a GitHub gepen.
#   -Helyi : a regi mod - a telepito ezen a gepen epul (alairas nelkul), es innen toltodik fel a kiadas.
#   -Proba : mindent ellenoriz / elokeszit, de semmit nem tolt fel.
param([switch]$Helyi, [switch]$Proba)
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
$ErrorActionPreference = "Continue"                             # a gh a stderr-re ir, ha nincs ilyen kiadas
& $gh release view "v$verzio" --repo $tarolo *> $null
$vanKiadas = ($LASTEXITCODE -eq 0)
$ErrorActionPreference = "Stop"
if ($vanKiadas) { throw "Mar van ilyen kiadas: v$verzio" }

if (-not $Helyi) {
    if (-not (git -C $forras tag -l "v$verzio")) { git -C $forras tag "v$verzio" }
    if ($Proba) { "Proba: nincs feltoltes. Jegyzet:`n$jegyzet"; return }
    git -C $forras push origin HEAD
    if ($LASTEXITCODE -ne 0) { throw "A feltoltes nem sikerult (lasd fent). Ha a hiba szerint hianyzik a workflow jog: gh auth refresh -s workflow" }
    git -C $forras push origin "v$verzio"
    if ($LASTEXITCODE -ne 0) { throw "A feltoltes nem sikerult (lasd fent). Ha a hiba szerint hianyzik a workflow jog: gh auth refresh -s workflow" }
    "A kiadast a GitHub munkafolyamata kesziti: https://github.com/$tarolo/actions"
    "Alairas eseten a SignPath-on jova kell hagyni a keresest; utana: https://github.com/$tarolo/releases/tag/v$verzio"
    return
}

# --- helyi mod: telepito es ellenorzoosszeg ezen a gepen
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
git -C $forras push origin HEAD
if ($LASTEXITCODE -ne 0) { throw "A feltoltes nem sikerult (lasd fent). Ha a hiba szerint hianyzik a workflow jog: gh auth refresh -s workflow" }
git -C $forras push origin "v$verzio"
if ($LASTEXITCODE -ne 0) { throw "A feltoltes nem sikerult (lasd fent). Ha a hiba szerint hianyzik a workflow jog: gh auth refresh -s workflow" }
$jegyzetFajl = Join-Path $env:TEMP "eing_jegyzet.md"
[IO.File]::WriteAllText($jegyzetFajl, "$jegyzet`n`nSHA256: $sha")
& $gh release create "v$verzio" $telepito $shaFajl $utmutato --repo $tarolo --title "$nev $verzio" --notes-file $jegyzetFajl
"Kesz: https://github.com/$tarolo/releases/tag/v$verzio"
