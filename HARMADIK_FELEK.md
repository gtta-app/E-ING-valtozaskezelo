# Harmadik féltől származó összetevők

Az E-ING változáskezelő saját kódja EUPL-1.2 licencű (lásd `LICENSE`, `README.md`). Az alábbi összetevők a saját
licencük alatt maradnak; az EUPL ezekre nem terjed ki.

A telepített csomagban (PyInstaller) a következő nyílt forrású összetevők vannak. Mind ingyenes, megengedő licencű
(MIT, BSD, Apache, PSF, Zlib), kivéve a GEOS-t (LGPL-2.1, dinamikusan csatolt, kicserélhető): kereskedelmi célra is
szabadon használható és terjeszthető; a feltétel a licencszövegek és szerzői jogi megjegyzések mellékelése.

| Összetevő | Licenc | Mire kell |
|---|---|---|
| Python 3.14 | PSF License | futtatókörnyezet |
| Tcl/Tk 8.6 | Tcl/Tk (BSD-szerű) | grafikus felület |
| lxml (libxml2, libxslt) | BSD-3-Clause (libxml2, libxslt: MIT) | E-ING GML olvasás/írás, XSD-ellenőrzés |
| Shapely | BSD-3-Clause | E-ING geometria (felosztás, egyesítés, metszetek) |
| GEOS (a Shapely része) | **LGPL-2.1** – dinamikusan csatolt DLL, kicserélhető; forrása: <https://libgeos.org> | geometriai műveletek |
| numpy | BSD-3-Clause (és 0BSD, MIT, Zlib, CC0 részek) | a Shapely és az ezdxf függősége |
| Pillow | MIT-CMU (HPND) | képek (raszteres háttér, képexport), a program ikonja |
| openpyxl, et_xmlfile | MIT | Excel-export (területkimutatás, jegyzőkönyv) |
| ezdxf | MIT | DXF olvasás és írás (CAD-csere, adatigénylés) |
| fontTools | MIT | az ezdxf függősége; betűkészlet-részhalmaz a vázrajz PDF-be |
| pyparsing, typing_extensions | MIT, PSF | az ezdxf függőségei |
| OpenSSL | Apache-2.0 | a Python HTTPS-kapcsolatai (frissítéskeresés) |
| libffi, expat | MIT | a Python része |
| zlib, bzip2, xz/lzma, zstd, mpdecimal | Zlib / BSD-szerű / közkincs | a Python része |
| Microsoft Visual C++ futtatókönyvtár | Microsoft terjesztési feltételek | futtatás |
| PyInstaller bootloader | GPL-2.0+ kivétellel (szabadon terjeszthető) | a csomagolás |

Nem része a csomagnak, de a program használhatja: a felhasználó által beállított helyi AI-modellt (a modell saját
licencével) és felhős AI-szolgáltatást (a felhasználó saját API-kulcsával, a szolgáltató feltételei szerint), valamint a
gépen telepített CAD-programot és böngészőt (a saját licencükkel).

Hivatalos adatok, amelyek a csomagban vannak: az E-ING GML 2.8 séma (`eing/sema/EING_GML_szabvany_leiras_2_8.xsd`) és
a szabványleírás mellékleteiből gépi úton kinyert kódlisták (`eing/eing_kodok.json`). Ezek a Földhivatali Portálon
közzétett hivatalos műszaki leírás részei (forrás: <https://www.foldhivatal.hu/content/view/325/20/>). A GML 3.1.1
alapséma helyett saját, egyszerűsített részhalmaz van a csomagban (`eing/sema/gml/3.1.1/base/gml.xsd`). A vázrajz a
gépen telepített Arial (vagy Segoe UI) betűkészletet ágyazza be a PDF-be részhalmazként; betűkészletet a program nem
terjeszt.
