# Változásnapló

## 1.1.2 – 2026.12.07

- **Frissítés-értesítés mindenkinek:** a program minden induláskor és futás közben 6 óránként keres (eddig naponta
  egyszer, és hiba után aznap már nem); az új változat a modulok felső sávjában is látszik, nem csak a kezdőlapon
  (aki csak egy modult használ, eddig nem látta); a Névjegy lapon az utolsó keresés ideje és eredménye.

## 1.1.1 – 2026.12.05

- **Figyelmeztetés a vezetékjognál:** az E-ING 2026. 11. 14-i tájékoztatója szerint az új miniszteri rendelet
  hatálybalépéséig az új jogot (vezetékjog, szolgalom) nem az E-ING-ben kell benyújtani; a program ezt a Vezetékjog
  ablakban, a szétosztás összesítőjében és a beadási csomagban is kiírja.
- **Jogszabály szerinti jelölések (8/2018. AM rendelet 11. melléklet, E-ING 2.8):** a méret fajtáját a betű jelzi
  (számított álló fekete, átvett dőlt kék, mért dőlt aláhúzott zöld, kitűzési álló aláhúzott piros) a zárójelek
  helyett; a vázlatokon az új pontszám piros aláhúzott, a mért zöld dőlt aláhúzott; átvett méretnél a szövegmezőben
  az „A........ sz. záradékolt munkából átvett méretek.” sor. A szolgalmi jogi terület felirata földrészletenként
  „I.”, „II.” …; a vezetékjog igénylési CSV-je az E-ING alakjában (fejléc nélkül, UTF-8 BOM-mal, településenként és
  fekvésenként külön fájl).

## 1.1.0 – 2026.12.05

- **CAD-szerű E-ING rajzfelület:** ikonos szalag (Rajzolás, Módosítás, E-ING objektumok, Pontok és méretek,
  Ellenőrzés, Lekérdezés, Nézet), a megszokott parancsrövidítések, alapból teljes képernyő, a kijelölt objektum
  adatai automatikusan a tulajdonságpanelen. Minden hibánál „Probléma” és „Megoldás”.
- **E-ING objektumok fül:** felosztás, egyesítés, határrendezés, osztás adott területre, hrsz átírása a kapcsolt
  objektumokkal, címkoordináta elhelyezése / áthelyezése (CK, CKM), töréspont-műveletek, árva pontok törlése.
- **Pontok és méretek:** mért pontok betöltése, azonosítási tábla (új ↔ mért pontszám), új pontok átszámozása (a kapott
  pontok soha), pontkódolás, méretfajták (térképi, mért, átvett, kitűzési) állítható formátummal, a pontszámok
  automatikus, ütközésmentes elhelyezése. Új ellenőrzések: egymáshoz közeli pontok, címkoordináta helye.
- **Mérési vázlat egy kattintással:** A4/A3, a legnagyobb kiférő méretarány, fejléc, jelmagyarázat, „új (mért)”
  pontszámok, a nem E-ING mért pontok; mellé zippelt DXF (az E-ING így fogadja).
- **Vezetékjog:** érintett földrészletek „Település;Fekvés;Hrsz” CSV-ben az igényléshez, áttekintő állomány több
  adatszolgáltatásból, szolgalmi jogi terület földrészletenként, szétosztás földrészletenkénti változási állományokra.
- **Beadási csomag:** egy mappába a változási GML, vázrajz, mérési vázlat (PDF + ZIP), koordinátajegyzék és műszaki
  leírás PDF-ben, 25 MB-os méretellenőrzéssel.
- **Kitűzési dokumentáció:** kitűzendő pontok CSV-ben, kitűzési vázlat méretekkel, kitűzési jegyzőkönyv.
- **Adatszolgáltatás bármilyen csomagolásban:** a letöltött ZIP (benne az FTTR hrsz-enkénti ASICE-konténerei), egy
  ASICE, egy GML vagy egy mappa közvetlenül megnyitható – nem kell kézzel kibontani. A program mindent kibont (a PDF-ek
  hrsz-enként elérhetők), a GML-eket egy állománnyá vonja össze (az átfedő objektumok egyszer), és beolvassa a
  földkönyvi adatokat (cím, művelési ág, közterület, jogosultak).
- **Import-összesítő rögtön megnyitáskor:** rétegenkénti darabszám, és a kapott térkép hibái konkrét helyen: árva
  részletpont, ismétlődő pont, töréspont részletpont nélkül, nem csatlakozó / nem illeszkedő határ, átfedés, hézag,
  címkoordináta a földrészleten kívül. Kijelölés a térképen, másolás, CSV.
- **Érthető ellenőrzési üzenetek:** kódok helyett a hiba fajtája és a konkrét objektum („Címkoordináta 12 (144/1): a
  KCR-azonosító mező üres…”); a sémahibák objektumhoz és mezőhöz kötve; jelzi, ha a hiba már a kapott adatban is
  megvolt. A kapott adatban üresen érkező, nem kötelező számmezők mentéskor elmaradnak (nem okoznak sémahibát).
- **Adatok fül:** kattintásra a kijelölt objektum (földrészlet, épület, részletpont, címkoordináta) minden adata,
  számított területe és a földkönyvi adatai; a pontok és címkoordináták is kijelölhetők.
- **Címkoordináta jelkulccsal és házszámmal** a rajzon és a DXF-exportban (nem csak egy pont).
- **DXF-export Arial betűtípussal:** minden szöveg Arial stílusú, az ékezetek minden CAD-programban jók; a
  feliratok réteg szövegei is átkerülnek.

## 1.0.2 – 2026.11.27

- Beállítások › Általános: „Eltávolítás…” gomb – a program a programból is eltávolítható (a saját adatok
  megtarthatók).

## 1.0.1 – 2026.11.27

- Javítás: az Excel-export (területkimutatás, jegyzőkönyv) a telepített programban is működik (az 1.0.0-ból
  kimaradt a hozzá szükséges összetevő).
- A kiadást a GitHub-munkafolyamat építi a nyilvános forrásból (tesztek, önteszt, telepítő, ellenőrzőösszeg).
- A program és a telepítő Windows-verzióadatai: terméknév, verzió, szerző.
- Leírás a telepítéskori Windows-figyelmeztetésről és a letöltött fájl ellenőrzéséről (README, útmutató).

## 1.0.0 – 2026.11.27

Első önálló kiadás: az E-ING változáskezelő a teljes Geodézia és Tervezés támogató alkalmazás E-ING moduljából készült
önálló programként.

- E-ING (FTTR) változási állomány szerkesztése CAD-rajzlapon: telekfelosztás, -egyesítés, határrendezés,
  telekcsoport-újraosztás, kisajátítás, osztatlan közös megszüntetése, épület, alrészlet, művelési ág.
- Ellenőrzés a 2.8-as szabvány (XSD) és a geometriai szabályok szerint; változási vázrajz PDF területkimutatással;
  adatigénylés; csere CAD-programmal (DXF).
- Saját telepítő (rendszergazdai jog nélkül), frissítés a kiadási oldalról jóváhagyás után, eltávolítás a Windows
  „Telepített alkalmazások” listájából.
- Súgó (használati útmutató a böngészőben), világos / sötét téma, AI-kapcsolatok (nem kötelező).
