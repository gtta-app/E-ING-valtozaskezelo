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

Használati útmutató: a programban a **Súgó** gomb, illetve [docs/HASZNALATI_UTMUTATO.md](docs/HASZNALATI_UTMUTATO.md).

## Futtatás forrásból (fejlesztőknek)

> Ez a szakasz csak annak szól, aki a forráskódból szeretné futtatni vagy fejleszteni.

```powershell
python eing_app.py
```

A forrásból futtatáshoz szükséges Python-csomagok (mind ingyenes, nyílt forrású): `lxml`, `shapely`, `ezdxf`
(és ezek függőségei). Tesztek: `python tests/futtat.py`. Építés: `epites/epit.ps1`, telepítő: `epites/telepito_epit.ps1`.

## Licenc

EUPL-1.2 (Európai Unió nyílt forráskódú licence) – lásd `LICENSE` és `LICENSE.hu.txt`. A felhasznált nyílt forrású
összetevők: [HARMADIK_FELEK.md](HARMADIK_FELEK.md).
