# E-ING változáskezelő – használati útmutató

Az E-ING változáskezelő önálló, ingyenes Windows-program az E-ING (FTTR) változási állomány elkészítéséhez:
földrészlet-felosztás és -összevonás, határrendezés, épület, alrészlet, ellenőrzés a szabvány szerint, változási vázrajz
területkimutatással, adatigénylés és CAD-csere – CAD-jellegű rajzlapon.

## Telepítés és indítás

1. Töltse le a legújabb telepítőt (`EingValtozas_telepito_<verzió>.exe`) a program kiadási oldaláról, és futtassa.
   Rendszergazdai jog nem kell; a program alapból a `%LOCALAPPDATA%\Programs\EingValtozas` mappába kerül.
2. A telepítő parancsikont tesz az Asztalra és a Start menübe („E-ING változáskezelő”).
3. A programhoz semmit nem kell külön letölteni vagy telepíteni.

Indításkor rögtön az E-ING munkafelület nyílik meg. Egy adatszolgáltatás (GML) közvetlenül is megnyitható:
húzza a fájlt a program ikonjára, vagy parancssorból: `EingValtozas.exe adatszolgaltatas.gml`.

### SmartScreen-figyelmeztetés

A telepítő nincs kódaláírással ellátva, ezért a böngészőből letöltött telepítő első indításakor a Windows SmartScreen
figyelmeztethet („A Windows megvédte a számítógépet”). Ez nem hibát jelent, csak azt, hogy a fájlnak nincs aláírása.
Ilyenkor:

1. Kattintson a „További információ” feliratra.
2. Ellenőrizze, hogy a fájl neve `EingValtozas_telepito_<verzió>.exe`.
3. Kattintson a „Futtatás mindenképp” gombra.

A fájl sértetlensége ellenőrizhető: a kiadási oldalon a telepítő mellett ott az ellenőrzőösszeg
(`…exe.sha256`). PowerShellben:

```powershell
Get-FileHash .\EingValtozas_telepito_<verzió>.exe -Algorithm SHA256
```

A kiírt érték egyezzen a `.sha256` fájlban lévővel.

A programon belüli frissítés (Frissítés most) ezt a figyelmeztetést nem váltja ki: a program maga tölti le és
ellenőrzi a telepítőt (ellenőrzőösszeggel), majd elindítja.

Ha a gépen be van kapcsolva az **Intelligens alkalmazásvezérlés** (Windows-biztonság › Alkalmazás- és
böngészővezérlés), az aláírás nélküli programot a Windows nem engedi elindítani, és ezt a figyelmeztetésből sem lehet
megkerülni. Ilyenkor a gép kezelőjével kell egyeztetni.

> **Tipp:** Csak megbízható helyről (a hivatalos kiadási oldalról vagy a munkahelyi rendszergazdától) kapott telepítőt
> futtasson.

### Eltávolítás

A programban: **Beállítások › Általános › Eltávolítás…** (két kérdés után a program bezárul, és törlődik), vagy
Windows Gépház › Alkalmazások › Telepített alkalmazások › „E-ING változáskezelő” › Eltávolítás. A
beállítások alapból megmaradnak, és egy későbbi telepítés visszaveszi őket.

## Az ablak felső sávja

- **Súgó** – ez az útmutató, a böngészőben.
- **Beállítások** – frissítéskeresés, adatmappa, AI-kapcsolatok (nem kötelező), névjegy.
- **Téma** – világos / sötét megjelenés.
- Ha új változat érhető el, a sávban **„Új változat … – frissítés”** gomb jelenik meg. A frissítés csak jóváhagyás
  után töltődik le; a letöltött telepítő ellenőrzőösszegét a program ellenőrzi, a saját beállítások megmaradnak.

## Beállítások

- **Általános:** új változat keresése minden induláskor és futás közben 6 óránként (sikertelen keresés után egy óra
  múlva újra; kikapcsolható), az utolsó keresés ideje és eredménye, „Frissítés keresése most”, az adatmappa (beállítások, naplók) megnyitása, a program eltávolítása („Eltávolítás…”).
- **AI-kapcsolatok (nem kötelező):** helyi modell (a gépen fut, semmi nem megy ki) vagy saját API-kulcsos felhős
  modell. AI nélkül a program minden funkciója működik; az AI csak javaslatot ad, a geometria és minden irat
  determinisztikus számítás.
- **Névjegy:** verzió, licenc, kiadási oldal.

A program semmilyen adatot nem küld ki a gépről, kivéve a frissítéskeresést (a kiadási oldal lekérdezése) és – ha Ön
kifejezetten bekapcsolja – a felhős AI-t.

## Az E-ING munkafelület

### Mire való?

Az E-ING változáskezelő az ingatlan-nyilvántartás új informatikai rendszeréhez (E-ING, földmérési szakmodul: FTTR)
készít változási állományt (GML) és változási vázrajzot területkimutatással. A kiindulás az FTTR-ből kapott
adatszolgáltatás (GML). A kimenet a változási GML, amelyet az E-ING felületén kell feltölteni.

> **Figyelem – felelősség:** A program a földmérő munkáját segíti. A változási állomány és a vázrajz szakmai
> tartalmáért, valamint a jogszabályoknak való megfelelésért **a vázrajzot aláíró földmérő felel**. A vizsgálat és a
> záradékolás az ingatlanügyi hatóság feladata. A végső ellenőrzést az FTTR végzi; a program ellenőrzései a hibák
> többségét már leadás előtt jelzik, de nem helyettesítik ezt.

### A képernyő

- **Fent:** a menüsor, a fájlsor („Nincs megnyitott állomány – Fájl › Megnyitás (Ctrl+O)”, illetve a fájl neve, a
  földrészletek és objektumok száma, a munkaterület) és a munkafolyamat lépései.
- **Bal oldal:** „VÁLTOZÁS” – a változástípus választógombjai, a típus rövid súgója, a típushoz tartozó mezők, alul a
  „Végrehajtás”, „Visszavonás” és „Ellenőrzés” gomb, legalul a kijelölés („Kijelölve: 102, 103 …”).
- **Jobb oldal fent:** a rajzlap (CAD-szerű szerkesztő).
- **Jobb oldal lent:** fülek:
  - „Ellenőrzés” – Szint (HIBA / figyelmeztetés / megjegyzés), Kód, Üzenet; a fül címe a hibák számát mutatja
    („Ellenőrzés (N hiba, M figyelm.)” vagy „Ellenőrzés (rendben)”). Egy sorra kattintva a rajz a hibás helyre ugrik.
  - „Változások” – Állapot (új / módosított / törölt), Objektum, Hrsz, Felirat, Terület (m²).
  - „Területszámítás” – Hrsz, Számított (m²), Előzetes (E), Javítás (J), Végleges (V).
  - „Napló” – a műveletek, lekérdezések és szöveges eredmények.

### A munkafolyamat lépései

A jobb felső sávon: **1 Megnyitás › 2 Változás › 3 Ellenőrzés › 4 Mentés**. A kész lépés zöld pipát (✓) kap, az aktuális
ki van emelve. A lépésre kattintva: „Megnyitás” – fájl megnyitása, „Ellenőrzés” – ellenőrzés futtatása, „Mentés” –
változási GML mentése. A „Mentés” akkor lesz aktuális, ha volt változás, az ellenőrzés a legutóbbi változás után futott,
és nincs hiba szintű tétel.

### Menük

| Menü | Menüpontok |
|---|---|
| Fájl | „Megnyitás (GML, ZIP, ASICE)…” (Ctrl+O), „Adatszolgáltatás mappából…”, „Próbaállomány”, „Változási GML mentése…” (Ctrl+S), „DXF export (CAD-hez)…”, „Rajzelemek DXF-ből…”, „Koordinátajegyzék betöltése…”, „Új pontok koordinátajegyzéke…”, „Nyomtatás PDF-be…”, „Kép mentése (SVG, PNG)…”, „Rajz másolása a vágólapra” |
| Szerkesztés | „Visszavonás” (Ctrl+Z), „Újra” (Ctrl+Y), „Kijelölt objektum adatai…”, „Segédrajz törlése” |
| Nézet | „Teljes nézet”, „Rétegek…”, „Teljes képernyő” (F11), „Raszteres háttér betöltése…”, „Háttér halványítása / élesítése”, „Raszteres hátterek eltávolítása”, „Rajztípus: E-ING térkép”, „Rajztípus: változási vázrajz”, „Rajztípus: mérési vázlat” |
| Terület | a telekalakítási változástípusok, „Osztás adott területre…”, „Jogi terület: ráosztás”, „Jogi terület: községi gyűjtő”, „Területszámítás táblázat”, „Területszámítási jegyzőkönyv (koordinátákból)…”, „Munkaterület: a kijelölt földrészletek”, „Munkaterület megszüntetése” |
| Épület | „Új épület”, „Kijelölt épület törlése”, „Művelési ág, minőségi osztály”, töréspont mozgatása / beszúrása / törlése (parancssorban: TM, TB, TT), árva pontok, címkoordináta (CK, CKM), „Helyrajzi szám átírása…”, vezetékjog: áttekintő állomány, sáv a kijelölt nyomvonalra (VJ), szétosztás földrészletenként |
| Ellenőrzés | „Ellenőrzés futtatása” (F9), „Következő hiba”, „Ellenőrzési beállítások…”, „Ellenőrző mérés (betöltött koordinátákból)…”, „Hibák magyarázata (szövegesen)” |
| Vázrajz | „Változási vázrajz és területkimutatás…”, „Mérési vázlat (PDF + zippelt DXF)”, „Beadási csomag (minden beadandó egy mappába)…”, „Kitűzési dokumentáció (pontok, vázlat, jegyzőkönyv)”, „Koordinátajegyzék (új és megszűnő pontok)…”, „Aranykorona-értékek (AK/ha)…”, „Érintett szomszédok (kiértesítéshez)…”, „Új határok méretezése”, „Ortogonális méretezés (a rajzolt alapvonalra)”, „Változás leírása (szövegesen)” |
| E-ING | „Adatigénylés előkészítése…”, „E-ING megnyitása a böngészőben”, „Kapott adatszolgáltatás megnyitása (ZIP, ASICE vagy GML)…”, „Letöltések figyelése (új adatszolgáltatás)” (be/ki), „Igénylések naplója…” |
| Eszközök | „Szöveges parancs…”, „Pontok vonallá (pontszámokból)…” |

### Munkamenet röviden

1. **Megnyitás.** Fájl › „Megnyitás…” (Ctrl+O): válassza ki az FTTR-ből kapott GML-t. A program átveszi a fájl saját
   szerkezetét (névterek, koordináta-írásmód, tizedesjegyek, koordinátasorrend), a régebbi sémájú állományt a
   2.8-as sémához igazítja, és kijelöli az adatszolgáltatás tárgyát. Gyakorláshoz: Fájl › „Próbaállomány” (szintetikus,
   nem hivatalos adatokkal).
2. **Változástípus.** Válassza ki a bal oldalon.
3. **Kijelölés és rajzolás.** Jelölje ki a földrészlet(ek)et vagy épületet a rajzon, és rajzolja meg a segédrajzon a
   vágóvonalat, új határvonalat vagy épületkontúrt (lásd: Rajzlap).
4. **Végrehajtás.** Töltse ki a típus mezőit, és kattintson a „Végrehajtás” gombra. Minden lépés visszavonható.
5. **Ellenőrzés** (F9). Javítsa a hibákat; a „Következő hiba” végiglépteti őket.
6. **Mentés.** Fájl › „Változási GML mentése…” (Ctrl+S) – alapból `<név>_valtozas.gml`. Ha az ellenőrzés hibát talál, a
   program rákérdez: „Mented így is?”
7. **Vázrajz.** Vázrajz › „Változási vázrajz és területkimutatás…”.
8. A változási GML-t töltse fel az E-ING felületén.

### Változástípusok

| Változástípus | Ami kell hozzá |
|---|---|
| Telekfelosztás | pontosan egy kijelölt földrészlet és legalább egy vágóvonal (a végei lógjanak túl a határon); „Új hrsz-ek (vesszővel; üresen: javaslat)” – üresen 102 → 102/1, 102/2 … |
| Telekegyesítés | legalább két kijelölt földrészlet; az elsőként kijelölt marad meg |
| Telekhatár-rendezés | legalább két földrészlet és az új határvonal |
| Telekcsoport-újraosztás | legalább két földrészlet, az új határvonalak és kötelezően az új hrsz-ek (északról délre, nyugatról keletre sorrendben) |
| Kisajátítás (telekfelosztás-jellegű) | mint a telekfelosztás |
| Osztatlan közös tulajdon megszüntetése (telekfelosztás-jellegű) | mint a telekfelosztás |
| Fttv. 14. § (8) szerinti kitűzés (határrendezés-jellegű) | mint a telekhatár-rendezés |
| Épület felvétele / módosítása / törlése | „Épület fajtája” (legördülő lista); minden zárt segédrajz-alakzatból (sokszög, téglalap, zárt vonal, kör) egy épület lesz; „Kijelölt épület törlése” gomb |
| Művelési ág, minőségi osztály változása | egy földrészlet; „A rajzolt rész (vagy az egész)” és „A maradék rész” művelési ága és minőségi osztálya; az első zárt alakzat a részterület |

Egy változási állományban egy telekalakítási típus kezelhető. A végrehajtás után a felhasznált segédvonalak eltűnnek.
Vonalforrás: a kijelölt segédrajz-vonalak, ha van ilyen, különben minden látható vonal.

A végrehajtás a GML szerkesztési szabályai szerint jár el: az új objektum azonosító (GEOBJ_ID) nélkül jön létre, a
módosított megtartja, a törölt kimarad; az alrészletek és minőségi osztályok újraképződnek (a 0,5 m² alatti darab a
legnagyobb szomszédhoz kerül); a területek egész m²-re kerekítve, egyező összegekkel; az épületek a befogadó
földrészlethez kerülnek és újraszámozódnak; a hiányzó töréspontokba új részletpont kerül a következő szabad pontszámmal.

#### Osztás adott területre vagy egyenlő részekre

Terület › „Osztás adott területre…” (pontosan egy kijelölt földrészlettel):

1. Adja meg a „Levágandó terület (m²)” értéket, **vagy** az „egyenlő részek száma” értéket (2–50).
2. „Vágóvonal”: „párhuzamos eltolás” vagy „forgatás egy pont körül” (forgatásnál az alapoldal első pontja a forgáspont).
3. „Alapoldal”: „utcafronttal”, „északi oldallal”, „déli oldallal”, „keleti oldallal”, „nyugati oldallal” vagy „a
   rajzolt két ponttal”.
4. „Vágóvonal számítása”: a program megrajzolja a vágóvonalat, és a típust Telekfelosztásra állítja.
5. Ellenőrizze a rajzon, majd kattintson a „Végrehajtás” gombra.

### Rajzlap

A rajzlapon két rajz van:

- **az E-ING állomány objektumai** (földrészlet, alrészlet, épület, pontok) – ezeket csak a változástípusok és a
  töréspont-parancsok módosítják, az E-ING szabályai szerint;
- **a segédrajz** (vonal, törtvonal, sokszög, téglalap, kör, ív, pont, szöveg, méret) – szabadon szerkeszthető. A
  változástípusok ebből dolgoznak: a vonal a vágó- vagy határvonal, a zárt alakzat az új épület vagy részterület.

Színek: zöld az új, narancs a módosított, piros szaggatott a megszűnő objektum; a kijelölés kiemelő színnel látszik.

#### Szalag és parancsok

A parancsok a szalag füleiről (Rajzolás, Módosítás, E-ING objektumok, Pontok és méretek, Ellenőrzés,
Lekérdezés, Nézet) vagy a parancssorból indíthatók, magyar névvel vagy a CAD-programokban megszokott rövidítéssel (kis- és nagybetű mindegy).
A szalagon minden gombnak ikonja van; ha az egeret a gomb fölött tartod, megjelenik, mit csinál.

Az **E-ING objektumok** fül csoportjai:

- **Változás:** Felosztás, Egyesítés, Határrendezés (a bal oldali sávban a lépések), Osztás adott területre.
- **Földrészlet:** Művelési ág / minőségi osztály, Hrsz (a kijelölt földrészlet helyrajzi számának átírása – a
  kapcsolt épület, alrészlet, címkoordináta is átíródik), Adatok (adatlap).
- **Épület:** Új épület, a kijelölt épület törlése.
- **Címkoordináta:** Új (`CK`) – kattints a földrészletre; a hely egész méterre kerül, a sorszám a földrészlet
  következő száma, az 1-es mindig a földrészlet címe, a további számok az épületé, ha az épületen belülre kattintasz.
  Áthelyez (`CKM`) – a kijelölt (vagy rákattintott) címkoordináta új helye; másik földrészletre téve a hrsz és a
  sorszám is igazodik. Töröl – a kijelölt címkoordináta.
- **Töréspontok:** Mozgat (`TM`), Beszúr (`TB`), Töröl (`TT`), Árva pont (az ebben a változásban felvett, sehol nem
  használt részletpontok törlése; a kapott adatszolgáltatás árva pontjait az Import-összesítő mutatja).
- **Vezetékjog:** Áttekintő, Sáv (`VJ`), Szétosztás – lásd a „Vezetékjog több földrészleten át” részt.

A **Pontok és méretek** fül:

- **Mért pontok:** a terepi koordinátajegyzék betöltése (txt, csv). Ebből jön a mért pontszám.
- **Azonosítás:** az új részletpontok táblája: új pontszám ↔ mért pontszám (2 cm-en belüli koordináta-egyezés),
  eltérés, szerep. Amelyik pontnak nincs mért párja, az szerkesztett pont. Másolható, CSV-be menthető.
- **Átszámoz:** csak az új (a változásban felvett) részletpontokat számozza át, a kezdő számtól, északról délre /
  nyugatról keletre / a mostani sorrendben. A kapott pontokhoz nem nyúl, és az új számok kikerülik az ő számaikat.
  Kérésre a mért pont a mért pontszámát kapja (ha az szám és szabad). Visszavonható.
- **Pontkód:** az új pontok objektumféleségét és pontkódját a szerepük szerint adja meg (földrészlethatár-, épület-,
  közös vagy egyéb pont). A javaslat a kapott adatszolgáltatás azonos szerepű pontjainak leggyakoribb kódja; a
  pontkód jelentése feladatonként eltérhet, ezért ellenőrizd. Bekapcsolható, hogy az ezután felvett új pontok is így
  kódolódjanak.
- **Méretek:** Térképi (koordinátákból számított), Mért (a méretvonal után beírod a terepen mért értéket; Enter: a
  számított), Átvett (korábbi munkarészből), Kitűzési. Mindegyik saját rétegre kerül (MERET, MERET_MERT,
  MERET_ATVETT, MERET_KITUZESI – a DXF-ben is), így a vázrajzon és a mérési vázlaton külön kapcsolható. A méret
  fajtáját a 8/2018. (VI. 29.) AM rendelet 11. melléklete szerint a betű jelzi (a képernyőn, a PDF-ben és a DXF-ben
  is): számított (térképi) álló, fekete; átvett dőlt, kék; mért dőlt, aláhúzott, zöld; kitűzési álló, aláhúzott,
  piros. A zárójel a rendelet szerint mást jelent: „(12.34)” végméret, „[12.34]” a kihosszabbítás végmérete – ezek a
  **Formátum** gombbal írhatók be. Ha a lapon átvett méret van, a szövegmezőbe kerül az „A........ sz. záradékolt
  munkából átvett méretek.” sor (a munkaszámot kézzel kell beírni). Új határok: az új határszakaszok térképi
  méretei; Ortogonális: méretezés a rajzolt alapvonalra.
- **Auto-felirat:** a pontszámok ütközésmentes elhelyezése a képernyőn és a nyomtatásban (a felirat a pont körüli
  nyolc hely közül oda kerül, ahol nem takar másik feliratot, pontot vagy vonalat). Kikapcsolva a pontszám a pont
  jobb felső oldalán áll.

A koordinátajegyzék (Vázrajz › Koordinátajegyzék) a pontszám mellett a mért pontszámot is tartalmazza (ha be van
töltve a terepi koordinátajegyzék), pontszám szerinti sorrendben, cm élességgel; az új címkoordináták külön
csoportban, méter élességgel.

Az **Ellenőrzés** fül: Ellenőriz (F9), Következő hiba, Import-összesítő; rajztípus (E-ING térkép, változási vázrajz,
mérési vázlat); kimenet (vázrajz PDF, mérési vázlat, beadási csomag, kitűzési dokumentáció, koordinátajegyzék, változási GML, DXF).

Ha egy művelet nem végezhető el (pl. a címkoordináta nem esik földrészletre), a program megírja a problémát és a
megoldást; a rajz ilyenkor nem változik.

| Parancs | Rövidítések | Használat |
|---|---|---|
| Vonal | `L`, `LINE`, `VONAL` | pontok egymás után; `c` / `z` / `zár`: zárás, `u` / `vissza` (vagy Backspace): utolsó pont vissza |
| Törtvonal | `PL`, `PLINE`, `TÖRTVONAL` | mint a vonal |
| Sokszög | `POL`, `POLYGON`, `SOKSZÖG` | pontok, Enter: zárás |
| Téglalap | `REC`, `RECTANG`, `TÉGLALAP` | két sarokpont |
| Kör | `C`, `CIRCLE`, `KÖR` | középpont, majd sugár vagy pont; `3p`: három ponton át |
| Ív | `A`, `ARC`, `ÍV` | három pont |
| Pont | `PO`, `POINT`, `PONT` | S1, S2… néven jön létre; ez a név pontszámként is használható |
| Szöveg | `T`, `DT`, `TEXT`, `MTEXT`, `SZÖVEG` | beszúrási pont, betűmagasság (alapból 1 m) vagy irányt adó pont, majd a felirat |
| Méret | `DIM`, `DAL`, `MÉRET` | két pont, majd a méretvonal helye (MERET rétegre) |
| Töröl | `E`, `ERASE`, `TÖRÖL` (Del) | segédrajz-elem vagy épület; földrészlet nem törölhető |
| Mozgat | `M`, `MOVE`, `MOZGAT` | alappont, célpont |
| Másol | `CO`, `CP`, `COPY`, `MÁSOL` | az E-ING objektum körvonalát is a segédrajzba másolja |
| Forgat | `RO`, `ROTATE`, `FORGAT` | középpont, majd szög (+ az óramutatóval ellentétes; fok-perc-mperc is) vagy pont |
| Tükröz | `MI`, `MIRROR`, `TÜKRÖZ` | két tengelypont; Enter: az eredeti marad, `t`: törlés |
| Lépték | `SC`, `SCALE`, `LÉPTÉK` | alappont, tényező |
| Eltol (párhuzamos) | `O`, `OFFSET`, `ELTOL` | távolság, objektum, oldal |
| Vág | `TR`, `TRIM`, `VÁG` | kattintás a levágandó részre (vágóél minden objektum és az E-ING határok) |
| Hosszabbít | `EX`, `EXTEND`, `HOSSZABBÍT` | kattintás a vonal végéhez |
| Letör (sarok) | `F`, `FILLET`, `LETÖR` | két vonal |
| Felbont | `X`, `EXPLODE`, `FELBONT` | törtvonal szakaszokra |
| Töréspont mozgatása | `TM` | a közös töréspont minden érintett földrészletben együtt változik (meglévő földrészletnél ez határrendezés) |
| Töréspont beszúrása | `TB` | kattintás a határra |
| Töréspont törlése | `TT` | kattintás a töréspontra |
| Címkoordináta | `CK` | kattintás a földrészleten (épületen) belül |
| Címkoordináta áthelyezése | `CKM` | a címkoordináta, majd az új hely |
| Vezetékjog a kijelölt nyomvonalra | `VJ` | (előtte a nyomvonal kijelölése), sávszélesség |
| Mért / átvett / kitűzési méret | `DIMM`, `DIMA`, `DIMK` | két pont, méretvonal, majd az érték (Enter: a számított) |
| Ellenőrzés | `ELL` (F9) | |
| Távolság | `DI`, `DIST`, `TÁVOLSÁG` | hossz, irányszög (fok-perc-mperc), dY, dX |
| Terület | `AA`, `AREA`, `TERÜLET` | pontok körbe, Enter: eredmény; `o`: egy objektum területe |
| Pont azonosítása | `ID` | „Y = … X = …” |
| Lista | `LI`, `LIST`, `LISTA` | a részletek a Napló fülre kerülnek |
| Ablakos nagyítás | `Z`, `ZOOM`, `ABLAK` | keret |
| Teljes nézet | `ZE`, `TELJES` (Home) | |
| Előző nézet | `ZP`, `ELŐZŐ` | legfeljebb 30 nézet vissza |
| Rétegek | `LA`, `LAYER`, `RÉTEGEK` | |
| Tulajdonságok | `PR`, `PROPERTIES` (Ctrl+1) | |
| Nyomtatás PDF-be | `PLOT`, `PRINT`, `NYOMTAT` | lásd lent |
| Visszavonás / újra | `U`, `UNDO` / `REDO`, `ÚJRA` | Ctrl+Z / Ctrl+Y |
| Mind kijelölése | `ALL`, `MIND` | Ctrl+A |

Az üres Enter, a szóköz és a (mozdulatlan) jobb kattintás befejezi a parancsot, illetve ha nincs futó parancs,
megismétli az előzőt. Az Esc megszakítja a parancsot, parancs nélkül törli a kijelölést. A ↑ és ↓ nyíl a korábbi
bevitelek között lapoz. A rajzlapon gépelt szöveg a parancssorba kerül.

> **Tipp:** Ha egy beírt szó egyben pontnév is, parancs közben a pont élvez elsőbbséget.

#### Pontbevitel a parancssorban

| Bevitel | Jelentés |
|---|---|
| kattintás | pont az illesztéssel |
| `102` vagy `p102` | pontszám: a betöltött koordinátajegyzék, a segédrajz S-pontjai és az állomány részletpontjai közül |
| `Y X` | abszolút EOV-koordináta (X Y sorrendben is felismeri) |
| `@dY dX` | relatív eltolás az előző ponthoz képest |
| `@távolság<irányszög` | poláris: az irányszög északtól, az óramutató járásával; pl. `@25<45-30-15`, `@25<45 30 15` vagy `@25<45.5` |
| `t5`, `5.0` vagy `5` | 5 m a kurzor irányában az előző ponttól |

Tizedesvessző is elfogadott. Parancs nélkül beírt koordinátára a nézet odaugrik.

#### Kijelölés

- Kattintás: egy objektum (előbb a segédrajz, aztán épület, aztán földrészlet); Shift + kattintás: hozzáadás.
- Keret balról jobbra: csak a teljesen benne lévők; jobbról balra (szaggatott keret): minden, amit érint.
- Ctrl+A: minden látható segédrajz-elem; Esc: kijelölés törlése.
- A kijelölés történhet a parancs előtt vagy után (utóbbinál Enter indítja a parancsot).
- **Fogók:** a kijelölt segédrajz-elem négyzeteire kattintva a pont áthelyezhető (kattintással vagy beírt `@dY dX`,
  koordináta). Zárolt rétegen nem működik.
- Dupla kattintás: segédrajz-elemen a Tulajdonságok paletta, E-ING objektumon az adatlap („<TÍPUS> – adatok”,
  kódlistás választókkal; a `*` a kötelező mező).
- Ctrl+C és Ctrl+V: másolás és beillesztés a kurzorhoz.

#### Illesztés és kapcsolók

Az alsó sáv kapcsolói: „Módok ▴”, „Illesztés”, „Derékszög”, „Poláris”, „Rács”, „Rétegek”, „Tulajd.”, „Képernyő”.

| Billentyű | Kapcsoló |
|---|---|
| F3 | Illesztés be/ki |
| F7 | Rács |
| F8 | Derékszög (az előző szakaszhoz igazodik) |
| F10 | Poláris követés |
| F11 | Teljes képernyő |
| Home | Teljes nézet |

Illesztési módok („Módok ▴” menü): „Végpont, töréspont, pont”, „Felezőpont”, „Középpont”, „Negyedpont”,
„Metszéspont”, „Merőleges talppont”, „Vonalra (legközelebbi)”. Ugyanitt állítható a poláris lépés: 5°, 10°, 15°
(alapértelmezés), 30°, 45° vagy 90°.

Nagyítás: egérgörgő a kurzor körül; mozgatás: jobb vagy középső gombbal húzva. A bal alsó sarokban léptékvonal, az
állapotsorban a kurzor Y, X koordinátája látszik.

#### Rétegek és tulajdonságok

- **„Rétegek”** ablak: az „E-ING ÁLLOMÁNY” részben csoportonként kapcsolható a láthatóság (Földrészletek, Alrészletek,
  Minőségi osztályok, Épületek, Megszűnő határok, Részletpontok, Pontszámok, Hrsz-feliratok, Címkoordináták, „Külső és
  Geodéziai számítások pontjai”). A „SEGÉDRAJZ” részben saját rétegek hozhatók létre („Új réteg”), láthatók/rejtettek,
  zárolhatók (a zárolt nem módosul), és színük van. A kijelölt réteg az aktuális: oda kerülnek az új objektumok.
  Alaprétegek: SEGED és MERET.
- **Rajztípus** (Nézet menü): „E-ING térkép”, „változási vázrajz” vagy „mérési vázlat” – egy kattintással beállítja a
  hozzá illő rétegkészletet.
- **„TULAJDONSÁGOK”** paletta: a kijelölt objektum adatai. Segédrajznál a réteg, a koordináták, a sugár, a név és a
  szöveg szerkeszthető („Alkalmaz”); E-ING objektumnál a típus, hrsz, felirat, GEOBJ_ID, állapot, jogi és számított
  terület látszik, az „Adatok szerkesztése…” gomb a mezőket nyitja meg.

#### Adatcsere a CAD-programmal

- Fájl › „DXF export (CAD-hez)…”: `<név>_eing.dxf` az E-ING rétegekkel, az új/módosult objektumok külön rétegen, a
  teljes segédrajz, és üres szerkesztőrétegek (EING_VAGO, EING_EPULET_UJ, EING_RESZ). Minden szöveg Arial
  betűtípusú (az ékezetes betűk minden CAD-programban jól jelennek meg); a címkoordináta jelkulcsként (blokk: kör
  ponttal) és a házszámmal kerül át, a feliratok réteg szövegei is.
- Fájl › „Rajzelemek DXF-ből…”: a DXF vonalai, törtvonalai, körei, ívei, pontjai és szövegei a segédrajzba kerülnek. Az
  EING_* állományrétegek tartalmát nem hozza be; az EING_VAGO / EING_EPULET_UJ / EING_RESZ réteg tartalma a SEGED rétegre
  kerül. Így a vágóvonal a CAD-programban is megrajzolható.

### Jogi terület

A Terület menüben választható, hogyan kezelje a program a kerekítésből adódó kis területi eltérést:

- **„Jogi terület: ráosztás”** (alapértelmezés): az eltérés a kiinduló földrészletek összegére osztódik rá (ha kisebb,
  mint a földrészletek száma m²-ben), így az új területek összege megegyezik a régiekével.
- **„Jogi terület: községi gyűjtő”**: minden földrészlet a saját számított (kerekített) területét kapja, a különbözet a
  területszámítási tábla „községi gyűjtő” sorába kerül. A napló kiírja: „területi eltérés a községi gyűjtőbe: ±d m²”.

### Munkaterület (változásvezetési mód)

1. Jelölje ki a munkába bevont földrészleteket.
2. Terület › „Munkaterület: a kijelölt földrészletek”.
3. Ezután csak a munkaterület objektumai jelölhetők ki és szerkeszthetők; a többi halványan látszik, a munkaterület
   határa szaggatott vonallal.
4. Töréspont sem mozdítható el, ha munkaterületen kívüli objektum is használja.
5. Kikapcsolás: Terület › „Munkaterület megszüntetése”.

A mentett GML-ben a szomszédos objektumok változatlanok maradnak; ha mégis módosulna egy kívüli objektum, az ellenőrzés
figyelmeztet (MUNKATERULET).

### Aranykorona

A kataszteri tiszta jövedelem nincs benne a GML-ben, ezért meg kell adni:

1. Vázrajz › „Aranykorona-értékek (AK/ha)…”.
2. A változásban előforduló minden művelési ág – minőségi osztály párhoz írja be az AK/ha értéket a település
   osztályozási táblája szerint.
3. „Mentés”. A program településenként megjegyzi az értékeket.

A területkimutatás (PDF és táblázat) AK-oszlopába a terület (ha) × AK/ha kerül, földrészletenként és mindösszesen. Ha a
változásban nincs minőségi osztályba sorolt termőföld, a program jelzi (kivett területnek nincs aranykorona-értéke).

### Beépítettség

Külön menüpont nincs: a területkimutatás „változás utáni” részében földrészletenként, az összesítő sor Megjegyzés
oszlopában szerepel (például „beépítettség 14,0 %”) – az épületek területe a földrészlet területéhez képest.

### Ellenőrzés

Ellenőrzés › „Ellenőrzés futtatása” (F9). Az eredmény az „Ellenőrzés” fülön jelenik meg; egy sorra kattintva a rajz a
hibás helyre ugrik. A „Következő hiba” sorban végiglépteti a tételeket. Minden sor megmondja a hiba fajtáját és a
konkrét objektumot (pl. „Címkoordináta 12 (144/1): a KCR-azonosító mező üres, pedig egész számot vár”); ha a hiba már a
kapott adatszolgáltatásban is így volt, ezt is jelzi. A kapott adatban üresen érkező, nem kötelező számmezőket (pl.
KCR-azonosító) a program mentéskor elhagyja – a szabvány szerint ez ugyanazt jelenti.

Az ellenőrzések (zárójelben a beállításokban látható név):

| Kód | Mit vizsgál |
|---|---|
| SEMA | séma (XSD, az E-ING GML 2.8 séma) |
| OBJ_FELS, RETEG, RETEG_NEV | objektumféleség rétegenként, réteg, rétegnév |
| KOTELEZO | kötelező mezők |
| MUVEL_AG, MIN_OSZT | művelési ág, minőségi osztály (kódlisták) |
| TELEPULES, FEKVES, MINOSEG | település, fekvés, minőség |
| GEOMETRIA, KORULJARAS | geometria, körüljárás |
| KIS_TERULET, TERULET, TERULET_OSSZEG | kis terület; jogi és számított terület egyezése (1 m²-en belül); területösszegek |
| HRSZ | helyrajzi szám |
| ATFEDES, LEFEDES, ALRESZLET, ALATORES | átfedés, lefedés, alrészletek, alátörés-szabályok |
| EPULET_SZAM, EPULET_FELIRAT, EPULET_HATAR | épület sorszáma, felirata, épület a földrészleten |
| FRSZ_ID, ALR_ID | kapcsolati mezők |
| VALTOZAS, PONTSZAM | változás, pontszám-egyediség |
| RESZLETPONT | részletpont minden töréspontban (0,01 m tűréssel) |
| PONT_KOZEL | két részletpont 2 cm-en belül, eltérő pontszámmal (1 mm-en belül hiba, fölötte figyelmeztetés) |
| CIMKOORD | a címkoordináta a saját földrészletére esik, és nem töréspontban van |
| EGYENES | majdnem egyenes töréspont (figyelmeztetés, csak a változó földrészleteken és épületeken): a pont 8 mm – 2 cm-re van a két szomszédját összekötő, legalább 10 m-es egyenestől. Ha a határ valójában egyenes, ez területeltérést okoz (az üzenet megírja, kb. hány m²-t), és az E-ING kifogásolhatja. Dupla kattintás a soron: „Igen” – a program az egyenesre vetíti a pontot (minden földrészletben és épületben együtt); „Nem” – törli (csak ha itt más határ nem törik meg); „Mégse” – marad. 8 mm alatt az eltérés a cm-es koordinátakerekítés zaja, 2 cm fölött szándékos törés. |
| MUNKATERULET | munkaterületen kívüli módosítás |

**„Ellenőrzési beállítások…”:** jelölőnégyzetekkel kapcsolható, mely ellenőrzések fussanak („Mind be”, „Mentés”,
„Mégse”). A program megjegyzi. A kikapcsolt ellenőrzések üzenetei nem jelennek meg – leadás előtt ajánlott mindet
bekapcsolni.

> **Figyelem:** A beállítás mindenhol érvényes: az ellenőrzésnél, mentéskor („Mented így is?”), a vázrajz
> készítésekor és a hibák magyarázatánál is.

**„Hibák magyarázata (szövegesen)”:** a hibák közérthető magyarázata és teendői a Napló fülre. Beállított AI esetén az AI
fogalmaz, AI nélkül a beépített teendőlista jelenik meg.

**„Ellenőrző mérés (betöltött koordinátákból)…”:**

1. Töltse be a mért pontok koordinátajegyzékét (Fájl › „Koordinátajegyzék betöltése…”; ha még nincs, a program felajánlja).
2. Adja meg a hibahatárt méterben (alapból 0,10).
3. A program pontszám szerint összeveti a mért pontokat az állomány részletpontjaival, a naplóba írja a hibahatáron
   kívülieket, és táblázatba menti a jegyzőkönyvet (`<név>_ellenorzo_meres.xlsx`: Pontszám, ΔY, ΔX, Eltérés, Megfelel).

### Vázrajz és területkimutatás

1. Vázrajz › „Változási vázrajz és területkimutatás…”.
2. Töltse ki a „Változási vázrajz adatai” űrlapot: „Készítő (cég) neve”, „Székhelye”, „Földmérő neve”, „Földmérő
   igazolvány száma”, „Minősítési szám”, „Minőségtanúsító (ha kell)”, „Készítés helye”, „Munkaszám”, „Adatszolgáltatás
   iktatószáma”, „A változás jellege” (előre kitöltve), „Méretarány” (automatikus, vagy 1:100 … 1:10000). A céges
   adatokat a program megjegyzi.
3. Ha az ellenőrzés hibát talált, a program megkérdezi, elkészítse-e így is (munkapéldánynak).
4. Elkészül a `<név>_vazrajz.pdf` (automatikusan megnyílik) és a `<név>_teruletkimutatas.xlsx`.

A vázrajz tartalma a 8/2018. (VI. 29.) AM rendelet szerint: fejléc (készítő, munkaszám, település és fekvés,
iktatószám, a változás jellege, méretarány); előtte–utána állapot a szomszédos határokkal; új határ vastag vonallal,
megszűnő határ áthúzással, régi hrsz áthúzva; északjel és „A vázrajz méretek levételére nem alkalmas.”; jelmagyarázat;
címkoordináták; lábrész a záradék és az aláírás helyével; „A változási vázrajz a területkimutatással együtt érvényes!”.
A területkimutatás „A változás előtti állapot” és „A változás utáni állapot” lapja: Hrsz, Alrészlet, Művelési ág, Min.
o., Terület (m²), Kat. tiszta jöv. (AK), Megjegyzés, összesítő sorokkal.

### Vezetékjog több földrészleten át

Vezetékjog (szolgalmi jog területe) esetén a sáv sok földrészletet érint, és a beadáshoz földrészletenként külön
változási állomány kell. A program menete (E-ING objektumok › Vezetékjog, vagy az Épület menü végén):

1. **Érintett földrészletek az igényléshez.** Nyiss meg egy, a területet lefedő állományt, rajzold meg a vezeték
   tengelyét vonallal (`VONAL` / `PVONAL`, vagy töltsd be DXF-ből), jelöld ki, majd **Sáv** (`VJ`). Add meg a sáv
   szélességét a tengelytől balra és jobbra (méter), és kattints az „Érintett földrészletek (CSV)” gombra. Elkészül a
   `<név>_vezetekjog_igenyles.csv` – az E-ING tájékoztatója szerinti alakban: soronként település; fekvés
   (Belterület / Külterület / Zártkert); hrsz, pontosvesszővel, fejléc nélkül, UTF-8 (BOM-mal). Egy állományba csak
   egy település és fekvés kerülhet, ezért ha a sáv több településen vagy fekvésen halad át, csoportonként külön fájl
   készül (`<név>_vezetekjog_igenyles_<település>_<fekvés>.csv`). Ezzel igényelhető az adatszolgáltatás. Az 1 m²-nél
   kisebb érintettség (a sáv csak súrolja a határt) nem kerül be.
2. **Áttekintő állomány.** A kapott adatszolgáltatásokat (GML, ZIP, ASICE – több is kijelölhető) az **Áttekintő**
   egy állományba vonja (`<első>_attekinto.gml`), a közös objektumok egyszer szerepelnek. A program megjegyzi, melyik
   földrészlet melyik adatszolgáltatásból jött.
3. **Szolgalmi jogi terület.** Jelöld ki a nyomvonalat, **Sáv**, majd „Szolgalmi jogi terület létrehozása”: minden
   érintett földrészletre a sáv és a földrészlet metszete kerül szolgalmi jogi területként (Szolgalmi joggal érintett
   területek réteg, BH01, a földrészlet hrsz-ével, a jogi terület a számított terület egész m²-re kerekítve), a
   töréspontokban új részletponttal. A felirat alapból üres: ekkor földrészletenként római szám kerül rá („I.”,
   „II.” …, az E-ING 2.8 attribútumtáblájának példája szerint), a földrészlet meglévő szolgalmi jogi területeinek
   feliratát kihagyva; ha beírsz valamit, az kerül minden területre.

> **Figyelem – beadás.** Az E-ING 2026. november 14-i tájékoztatója („Jogszabályváltozással összefüggő tájékoztatás
> földmérők számára”, landing.eing.foldhivatal.hu › Hírek) szerint az új miniszteri rendelet hatálybalépéséig az
> újonnan bejegyzendő jogot (vezetékjog, szolgalmi jog) **nem az E-ING-ben**, hanem a régi módon (postán, e-papíron,
> ügyfélszolgálaton) kell benyújtani, a 8/2018. AM rendelet szerinti munkarészekkel; feltétel, hogy az
> adatszolgáltatás az E-ING-ből történjen. Az érintett földrészletek CSV-je és az áttekintő most is használható; a
> szolgalmi jogi terület GML-je a rendelet hatálybalépése után adható be. A program ezt a Vezetékjog ablakban, a
> szétosztás összesítőjében és a beadási csomag megjegyzései között is kiírja. Visszavonható (Ctrl+Z). Ugyanabba a változási állományba
   telekalakítás nem tehető.
4. **Szétosztás.** A **Szétosztás** földrészletenként külön változási állományt készít a választott mappába
   (`<név>_<hrsz>.gml`): mindegyik a földrészlet saját adatszolgáltatására épül, és csak a saját szolgalmi jogi
   területét és a hozzá tartozó új részletpontokat tartalmazza. Ha az áttekintőben más változás is van (pl. épület),
   a program szól, és nem bont.

Ha csak egy adatszolgáltatásod van, a 2. lépés kimarad; a szétosztás ekkor a megnyitott állományra épül.

### Beadási csomag

Ellenőrzés › „Beadási csomag” (vagy Vázrajz › „Beadási csomag (minden beadandó egy mappába)…”). A program lefuttatja
az ellenőrzést (hibánál megkérdezi, elkészítse-e munkapéldánynak), bekéri a vázrajz adatait (a céges adatokat, a
munkaszámot, az iktatószámot, a mérési módszert és a műszert megjegyzi), és a GML mellé, a `<név>_beadas` mappába
elkészíti:

| Fájl | Tartalom |
|---|---|
| `<név>_valtozas.gml` | a változási állomány – csak ha van változás (nem változtató munkánál nem kell) |
| `<név>_vazrajz.pdf` | változási vázrajz területkimutatással |
| `<név>_meresi_vazlat.pdf`, `<név>_meresi_vazlat_dxf.zip` | mérési vázlat és DXF-je tömörítve |
| `<név>_koordinatajegyzek.pdf` | alappontok, új és megszűnő részletpontok pontszám szerint, cm élességgel (mért pontszámmal); új címkoordináták méter élességgel |
| `<név>_muszaki_leiras.pdf` | általános adatok, a változás (előtte–utána területek), felhasznált adatok és EOV, mérési módszer és műszer (ha megadtad), pontok, az ellenőrzés eredménye, keltezés és aláírás helye |

A műszaki leírásba csak az állományból kiolvasott és a megadott adatok kerülnek; ami nincs megadva, az kimarad.
A naplóba a program kiírja a változó objektumok darabszámát fajtánként (pl. „Lakóépület: 1 új; Terasz: 1 új;
Alrészlet: 2 új, 1 törölt”). Ez tájékoztató a vizsgálati díjhoz, mert az épületelemek (terasz, lépcső, pillér stb.)
külön tételként számíthatnak. A díjat a földhivatal állapítja meg, a program nem számol díjat.

Az adatok között a **„Régi rendszerben (E-ING előtt) már záradékolt vázrajz újrazáradékolása”** jelölő (a program
állományonként megjegyzi): bejelölve a csomag figyelmeztet, hogy az E-ING 2026. 11. 14-i tájékoztatása szerint az
előzetesen nyilvántartásba vett vázrajz újrazáradékolását az új miniszteri rendelet hatálybalépéséig nem az E-ING-ben,
hanem a régi módon (postán, e-papíron, ügyfélszolgálaton) kell benyújtani.
A program ellenőrzi a fájlok méretét (az E-ING legfeljebb 25 MB-ot fogad); ha valami nagyobb, vagy valami nem
készült el (pl. vázrajz földrészlet-változás nélkül), megírja a problémát és a megoldást.

### Kitűzési dokumentáció

Ellenőrzés › „Kitűzés” (vagy Vázrajz › „Kitűzési dokumentáció…”) – telekalakítás, határrendezés vagy kitűzés után,
az új határpontokból, a GML mellé:

- `<név>_kituzes_pontok.csv` – „Pontszám;Y;X;Kód”, a terepi kézivezérlőbe tölthető;
- `<név>_kituzesi_vazlat.pdf` – a változás környéke kitűzési méretekkel (a változott földrészletek azon
  határszakaszai, amelyeknek legalább egyik vége új pont); a méretek csak a vázlatra kerülnek, a rajzon nem maradnak;
- `<név>_kituzesi_jegyzokonyv.pdf` – a kitűzött pontok (pontszám, Y, X) kitöltendő rovatokkal: a kitűzés helye és
  ideje, az állandósítás módja, a jelenlévők (név, minőség, aláírás), észrevételek, a földmérő aláírása.

Ha nincs új határpont, a program megírja, mi a teendő.

### Mérési vázlat egy kattintással

Ellenőrzés › „Mérési vázlat” (vagy Vázrajz › „Mérési vázlat (PDF + zippelt DXF)”). A program kérdés nélkül elkészíti
a GML mellé:

- `<név>_meresi_vazlat.pdf` – a változás környéke (az érintett és új objektumok, a közeli mért pontok, tartalékkal)
  A4-en vagy A3-on, álló vagy fekvő lapon, a legnagyobb méretarányban, amelyben kifér (1:200, 1:250, 1:500,
  1:1000 …). A lapon: földrészletek, épületek, részletpontok pontszámmal, új határ zölden, megszűnő határ piros
  szaggatottal, segédrajz és méretek, északjel, léptékvonal, jelmagyarázat, fejléc (település, hrsz, munkaszám,
  adatszolgáltatás iktatószáma, készítő, dátum). Ha be van töltve a terepi koordinátajegyzék (Pontok és méretek ›
  „Mért pontok”), az új pontoknál a mért pontszám is ott áll, és a nem E-ING mért pontok (pl. kerítés, ellenőrző
  pont) narancs kereszttel kerülnek a lapra. A pontszámok a 11. melléklet szerint: az új pontszám piros, aláhúzott,
  mellette az eltérő mért pontszám zöld, dőlt, aláhúzott. A jelmagyarázatba a lapon lévő méretfajták is bekerülnek.
- `<név>_meresi_vazlat_dxf.zip` – ugyanez vektorosan, DXF-ben, tömörítve: az E-ING a mérési vázlatot zippelt DXF-ként
  fogadja (a tömörítetlen DXF-et elutasítja). A nem E-ING mért pontok a MERT_PONTOK rétegen vannak.

A munkaszámot és az iktatószámot a „Változási vázrajz adatai” űrlapról veszi (állományonként megjegyzi); ha még
hiányzik, az állapotsor szól. A PDF elkészülte után automatikusan megnyílik. A rajz rétegeinek állapota nem változik.

### Koordinátajegyzék, szomszédok, jegyzőkönyvek

| Menüpont | Kimenet |
|---|---|
| Vázrajz › „Koordinátajegyzék (új és megszűnő pontok)…” | `<név>_koordinatajegyzek.xlsx`: új és megszűnő pontok külön (Pontszám, Y, X, Pontkód), területszámítás lappal |
| Fájl › „Új pontok koordinátajegyzéke…” | CSV (`pontszám;Y (EOV);X (EOV);pontkód`) |
| Vázrajz › „Érintett szomszédok (kiértesítéshez)…” | lista a Napló fülre és `<név>_szomszedok.xlsx`: Hrsz, Közös határ (m), Érintett földrészlet, valamint kitöltendő oszlopok: Tulajdonos(ok), Értesítés módja, Megjegyzés |
| Terület › „Területszámítási jegyzőkönyv (koordinátákból)…” | `<név>_teruletszamitas.xlsx`: a változott földrészletek töréspontjai, számított és jogi terület, eltérés |
| Ellenőrzés › „Ellenőrző mérés…” | `<név>_ellenorzo_meres.xlsx` |
| Vázrajz › „Változás leírása (szövegesen)” | a változás szöveges leírása a Napló fülre (AI-val vagy sablonból – ellenőrizze!) |

### Méretezés

- Vázrajz › **„Új határok méretezése”**: méret kerül az új és a módosult földrészletek minden új határszakaszára
  (a kettévágott régi határok darabjaira is).
- Vázrajz › **„Ortogonális méretezés (a rajzolt alapvonalra)”**: előbb rajzoljon egy alapvonalat (Vonal) – vagy jelölje
  ki –, majd indítsa a parancsot. Az új részletpontok abszcisszája és ordinátája („pontszám: abszcissza / ±ordináta”)
  kerül a rajzra, a talppontig húzott merőlegessel.

Mindkettő a segédrajz MERET rétegére kerül: szerkeszthető, nyomtatható, és DXF-be is kimegy.

### Raszteres háttér

1. Nézet › „Raszteres háttér betöltése…”.
2. Válasszon georeferált képet: TIFF/GeoTIFF, JPG, PNG vagy BMP, világfájllal (.tfw, .jgw, .pgw, .bpw, .wld) vagy
   GeoTIFF-címkékkel (pl. ortofotó, szkennelt térkép). Több háttér is betölthető.
3. Nézet › „Háttér halványítása / élesítése” vált a halvány és az éles megjelenés között.
4. Nézet › „Raszteres hátterek eltávolítása”.

Ha a képhez nincs georeferálás: „A képhez nem található georeferálás (világfájl vagy GeoTIFF-címke).” Elforgatást
tartalmazó világfájlnál a kép elforgatás nélkül jelenik meg.

### Nyomtatás és képexport

- **Nyomtatás PDF-be** (Fájl menü vagy `PLOT`): először a lapméret és tájolás („A3 fekvő”; A4–A0, álló vagy fekvő) és
  szükség esetén a méretarány (pl. `1:500`; üresen a nézethez igazodik), majd a szövegmező címe (nem kötelező). A lapra
  a rajz, keret, északjel, léptékvonal és a méretarány kerül. Kimenet: `<név>_rajz.pdf`, automatikusan megnyílik.
- **Kép mentése (SVG, PNG)…**: a jelenlegi nézet vektoros SVG-ként vagy PNG-ként.
- **Rajz másolása a vágólapra**: PNG-kép, amely beilleszthető egy iratba.

### Eszközök

- **„Szöveges parancs…”**: magyar mondattal adható utasítás, pl. „a 103-at oszd fel 3 egyenlő részre az utcával
  párhuzamosan”. Előbb a beépített, szabályalapú értelmező fut; ha az nem egyértelmű, a beállított AI. Végrehajtás előtt
  a program megmutatja az értelmezést, és megkérdezi: „Végrehajtod? (Visszavonható.)”. Felismert minták: egyesítés,
  átnevezés („nevezd át … legyen …”), osztás egyenlő részekre vagy adott területtel (párhuzamos vagy forgó, utca / észak
  / dél / kelet / nyugat irány), határrendezés a rajzolt vonallal, művelési ág és minőségi osztály, ellenőrzés,
  kijelölés.
- **„Pontok vonallá (pontszámokból)…”**: pontszámok szóközzel; ha az utolsó egyezik az elsővel, zárt alakzat lesz.

### E-ING adatigénylés

A földmérési adatszolgáltatást az E-ING felületén a földmérő a saját ügyfélkapus belépésével és érvényes földmérő
igazolvánnyal igényli. A program ezt előkészíti, de **a belépési adatokat nem kéri, nem tárolja, és Ön helyett semmit
nem küld be**.

#### Előkészítés

1. Jelölje ki a munkába bevont földrészleteket, vagy rajzoljon zárt alakzatot a munkaterület köré.
2. E-ING › „Adatigénylés előkészítése…”.
3. Ellenőrizze a kitöltött mezőket – mindegyik mellett „Másol” gomb van (a böngészős űrlapba illesztéshez):
   „Település”, „Fekvés”, „Helyrajzi szám(ok)” (a kijelölésből), „A munka jellege” (Telekalakítás, Épület feltüntetése
   / változás, Művelési ág változása, Határkitűzés, Kisajátítás, Szolgalmi jog / vezetékjog, Telekhatár-rendezés, Egyéb
   változás – szabadon is írható), „Munkaszám”, „Megbízó” (a legutóbbit megjegyzi), „Megjegyzés”.
4. „Munkaterület”: „kijelölt földrészletek”, „a rajzolt zárt alakzat(ok)”, „kijelölt + rajzolt” vagy „nincs
   munkaterület”; „Ráhagyás (m)”: a munkaterület körüli sáv (alapból 0).
5. Szükség esetén a „Megbízólevél…” gombbal csatolja a megbízólevelet / meghatalmazást (PDF).
6. „Csomag elkészítése és E-ING megnyitása” vagy „Csak a csomag”. A program megkérdezi, hová kerüljön a csomag.

A csomag egy `igenyles_<munkaszám>` (munkaszám nélkül `igenyles_ÉÉÉÉHHNN`) mappába kerül: `osszefoglalo.txt`,
`igenyles.json`, `munkaterulet.gml` (EOV), `munkaterulet.dxf` (MUNKATERULET réteg) és a megbízólevél másolata. Az
összefoglaló a vágólapra is kerül, a mappa megnyílik, és (az első gombnál) a böngészőben megnyílik az E-ING belépési
oldala. A letöltések figyelése automatikusan bekapcsol.

#### Az adatszolgáltatás átvétele

Az FTTR az adatszolgáltatást hrsz-enként egy-egy aláírt konténerben (`.asice`) adja, gyakran több konténert egy ZIP-be
csomagolva. Egy konténerben van a térképi kivágat (GML), a földkönyv (XML és PDF), a szomszédos földrészletek földkönyve,
a kísérőbizonylat és a metaadatok. **Semmit nem kell kézzel kibontani**: a program elfogadja

- a letöltött **ZIP**-et (benne ASICE-konténerek, GML vagy további ZIP);
- egy **ASICE**-konténert;
- egy **GML**-t;
- egy **mappát** (Fájl › „Adatszolgáltatás mappából…”), amelyben ezek vannak.

Megnyitáskor a program
1. mindent kibont a ZIP mellé, egy `<név>_kibontva` mappába, konténerenként külön almappába – a PDF-ek (földkönyv,
   kísérőbizonylat, záradék) ott kézzel is elérhetők;
2. a GML-eket **egy állománnyá vonja össze**: az átfedő objektumok (azonos objektumazonosító) egyszer szerepelnek; az
   összevont állomány `<név>_osszevont.gml` néven a kibontási mappába kerül, a munka ebből folyik;
3. beolvassa a **földkönyvi adatokat** (cím, terület, művelési ág, kivett / közterület, a jogosultak neve és hányada) –
   ezek kijelöléskor az **Adatok** fülön látszanak;
4. megmutatja az **import-összesítőt** (lásd lent).

Hogyan nyitható meg:
- **Letöltés-figyelés** (E-ING › „Letöltések figyelése (új adatszolgáltatás)”): a program 3 másodpercenként nézi a
  Letöltések mappát; ha új, teljesen letöltött ZIP, ASICE vagy GML érkezik, amely E-ING-adatszolgáltatás, felajánlja a
  megnyitását.
- **Kézzel:** Fájl › „Megnyitás (GML, ZIP, ASICE)…” (Ctrl+O), vagy E-ING › „Kapott adatszolgáltatás megnyitása (ZIP,
  ASICE vagy GML)…”.
- **„E-ING megnyitása a böngészőben”**: az E-ING belépési oldala (ügyfélkapus azonosítással).

#### Import-összesítő

Megnyitás után rögtön megjelenik (később: Ellenőrzés › „Import-összesítő…”). Két füle van:
- **Rétegek:** rétegenként az objektumok száma.
- **Hibák, figyelmeztetések:** a kapott térkép hibái, amelyek miatt a szerkesztés vagy a leadás elakadhat – mindegyik
  konkrét helyen, EOV-koordinátával:
  - *árva részletpont* – egyetlen határ vagy épület töréspontja sem;
  - *ismétlődő pont* – ugyanazon a helyen két részletpont; *ugyanaz a pontszám két helyen* (5 m-en belül);
  - *töréspont részletpont nélkül*;
  - *nem csatlakozó határ* – egy földrészlet töréspontja a szomszéd határára esik, de a szomszédnak ott nincs
    töréspontja; *nem illeszkedő töréspont* – két földrészlet töréspontja 1–20 cm-re van egymástól;
  - *majdnem egyenes töréspont* – egy földrészlet vagy épület töréspontja 8 mm – 2 cm-re van a két szomszédját
    összekötő, legalább 10 m-es egyenestől (a becsült területhatással); javítani az Ellenőrzés lapon lehet (EGYENES);
  - *földrészletek átfedése*, *hézag a földrészletek között*;
  - *címkoordináta a földrészleten kívül*, *geometria nélküli objektum*.

A „Tételek” listával fajtánként szűrhető; egy sor dupla kattintásra vagy a „Kijelölés a térképen” gombbal a rajzon
megjelenik (piros célkereszt, a hozzá tartozó objektum kijelölve). A lista másolható (táblázatba illeszthető) és
CSV-be menthető.

#### Adatok fül – a kijelölt objektum adatai

Ha egy objektumra kattintasz (földrészlet, épület, részletpont, címkoordináta), az alsó részen az **Adatok** fül
mutatja minden adatát érthető néven (a kódok mellett a jelentésük, pl. település neve, művelési ág), a számított
területet és kerületet, pontnál a koordinátát, és ha az adatszolgáltatásban volt földkönyv, a földkönyvi adatokat is
(cím, földkönyvi terület, művelési ág, kivett, közterület, jogosultak és hányaduk). A kijelölt objektum a rajzon kék;
a címkoordináta jelkulccsal (kör, a közepén ponttal) és a házszámmal látszik.

#### Igénylések naplója

E-ING › „Igénylések naplója…”: Dátum, Munkaszám, Település, Hrsz, Munka jellege, Állapot („előkészítve”, illetve
„megérkezett (dátum)”).

> **Tipp:** A megérkezett adatszolgáltatást a program a helyrajzi számok (és a település) alapján kapcsolja a
> megfelelő igényléshez, így párhuzamos igényléseknél sem keveredik.

### Ismert korlátok

- A rendelet területi hibahatár-képletei még nincsenek beépítve; a program a jogi és a számított terület egyezését
  (1 m²-en belül) ellenőrzi.
- Az új részletpontok jelkulcsa az állomány meglévő részletpontjaitól öröklődik.
- Az EÖI-k, a jogok és tények területei csak megjelennek és ellenőrződnek; szerkesztésük kézi munka.
- A koordinátajegyzék betöltésekor a program megkérdezi az oszlopelválasztót és a tizedesjelet (előnézettel,
  felismert alapértékkel); a választást megjegyzi.
- Az első éles munkánál érdemes a kimenetet az FTTR ellenőrzésével összevetni.

### Gyakori üzenetek

| Üzenet | Teendő |
|---|---|
| „Előbb nyisd meg az adatszolgáltatási GML-t (vagy a próbaállományt).” | Fájl › Megnyitás |
| „Jelölj ki pontosan egy földrészletet, és rajzolj legalább egy vágóvonalat.” | jelöljön ki egy földrészletet, rajzoljon vonalat |
| „A vágóvonal nem osztja ketté a földrészletet…” | a vonal végei lógjanak túl a határon |
| „N új földrészlet keletkezik, de M helyrajzi szám van megadva.” | igazítsa az új hrsz-ek számát |
| „Az egyesítendő földrészletek nem alkotnak egybefüggő területet.” | csak szomszédos földrészletek egyesíthetők |
| „Egy változási állományban egy telekalakítási típus kezelhető…” | külön állományban készítse a másik változást |
| „A munkaterületen kívüli objektum nem szerkeszthető…” | bővítse vagy szüntesse meg a munkaterületet |
| „Nem értelmezhető: „…” (parancs, pontszám, Y X, @dY dX, @táv<irányszög, t5)” | ellenőrizze a beírt pontot |
| „Ez nem földrészlet- vagy épület-töréspont…” | a töréspont-parancshoz töréspontra kattintson (az illesztés jele mutatja) |

## Források

- Földhivatali Portál, E-ING GML XSD verziók (2.8 kiegészítés, érvényes 2026.09.25-től):
  <https://www.foldhivatal.hu/content/view/325/20/> – a csomag: XSD, szabványleírás, attribútumtáblák,
  településazonosítók, *GML szerkesztési szabályok – szakmai útmutató*.
- 8/2018. (VI. 29.) AM rendelet (Nemzeti Jogszabálytár: <https://njt.hu>)

## Licenc

A program az Európai Unió nyílt forráskódú licence (EUPL-1.2) alatt érhető el, ingyenesen. A felhasznált nyílt
forrású összetevők listája: HARMADIK_FELEK.md.
