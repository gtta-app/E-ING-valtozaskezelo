# E-ING változáskezelő

Önálló, ingyenes Windows-program az ingatlan-nyilvántartás új informatikai rendszeréhez (E-ING, földmérési szakmodul:
FTTR) szükséges **változási állomány (GML)** és **változási vázrajz** elkészítéséhez – CAD-jellegű rajzlapon.

- Az FTTR-ből kapott adatszolgáltatás (GML) megnyitása, megjelenítése rétegenként.
- Változások: telekfelosztás, telekegyesítés, telekhatár-rendezés, telekcsoport-újraosztás, kisajátítás, osztatlan
  közös megszüntetése, épület, alrészlet / művelési ág, minőségi osztály.
- Rajzolás és szerkesztés parancssorral és szalaggal (vonal, törtvonal, illesztés, derékszög, poláris, rács, méretezés).
- Ellenőrzés a 2.8-as szabvány (XSD) és a geometriai szabályok szerint, még leadás előtt.
- Változási vázrajz PDF területkimutatással; adatigénylés; csere CAD-programmal (DXF).
- AI nem kötelező: nélküle minden működik.

> A program a földmérő munkáját segíti. A változási állomány és a vázrajz szakmai tartalmáért **a vázrajzot aláíró
> földmérő felel**; a végső ellenőrzést az FTTR végzi.

## Telepítés

Töltse le a legújabb telepítőt a [Kiadások](../../releases) oldalról (`EingValtozas_telepito_<verzió>.exe`), és
futtassa. Rendszergazdai jog nem kell, és **semmit nem kell külön letölteni vagy telepíteni**: a telepítő mindent
tartalmaz, a program Python nélkül fut. A program a kiadási oldalról frissíteni is tudja magát (jóváhagyás után).

A kiadások digitális aláírása a [Code signing policy](#code-signing-policy) szerint történik. Aláírás nélküli
kiadásoknál első indításkor a Windows SmartScreen figyelmeztethet („A Windows megvédte a számítógépet”): „További információ” →
„Futtatás mindenképp”. A letöltött fájl a kiadás mellett lévő
`.sha256` ellenőrzőösszeggel ellenőrizhető (`Get-FileHash <fájl> -Algorithm SHA256`). A programon belüli frissítésnél
ez a figyelmeztetés nem jelenik meg.

Használati útmutató: a programban a **Súgó** gomb, illetve [docs/HASZNALATI_UTMUTATO.md](docs/HASZNALATI_UTMUTATO.md).

## Futtatás forrásból (fejlesztőknek)

> Ez a szakasz csak annak szól, aki a forráskódból szeretné futtatni vagy fejleszteni.

```powershell
python eing_app.py
```

A forrásból futtatáshoz szükséges Python-csomagok (mind ingyenes, nyílt forrású): `lxml`, `shapely`, `ezdxf`,
`pillow`, `openpyxl` (és ezek függőségei; pontos verziók: `epites/kovetelmenyek.txt`). Tesztek: `python tests/futtat.py`. Építés:
`epites/epit.ps1`, telepítő: `epites/telepito_epit.ps1`; a kiadásokat a GitHub-munkafolyamat építi
(`.github/workflows/kiadas.yml`).

## Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by
[SignPath Foundation](https://signpath.org/).

A kiadott telepítő és program aláírását a SignPath Foundation tanúsítványa adja; a Windows ezért kiadóként a
„SignPath Foundation” nevet mutatja. A program szerzője és a forráskód tulajdonosa változatlanul Csóka Dávid; a licenc
EUPL-1.2.

- Csak a tároló forrásából, a GitHub saját gépein, automatikusan épített fájl kerül aláírásra
  (`.github/workflows/kiadas.yml`); minden kiadás aláírását külön, kézzel kell jóváhagyni.
- Szerzők (committers) és ellenőrzők (reviewers): [Csóka Dávid](https://github.com/gtta-app)
- Jóváhagyók (approvers): [Csóka Dávid](https://github.com/gtta-app)

### Adatvédelem (privacy policy)

Ez a program semmilyen adatot nem küld más számítógépes rendszerbe, kivéve: a frissítéskeresést (a program kiadási oldalának lekérdezése; kikapcsolható), és – ha a felhasználó kifejezetten bekapcsolja – a felhasználó által megadott felhős AI-szolgáltatást, a felhasználó saját API-kulcsával.

## Licenc

EUPL-1.2 (Európai Unió nyílt forráskódú licence) – lásd `LICENSE` és `LICENSE.hu.txt`. A felhasznált nyílt forrású
összetevők: [HARMADIK_FELEK.md](HARMADIK_FELEK.md).
