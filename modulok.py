# SPDX-License-Identifier: EUPL-1.2
# Copyright (c) 2026 Csóka Dávid
"""A program azonosító adatai (név, verzió, kiadási tároló) – a telepítő, a frissítés és az eltávolítás közös forrása.

Az önálló E-ING alkalmazásnak egyetlen modulja van; a modulválasztás (betolt/ment) a telepítővel és a frissítéssel
való összhang miatt maradt meg, mindig az egyetlen modult adja vissza."""
import json, os, sys
from pathlib import Path

VERZIO = "1.1.2"
NEV = "E-ING változáskezelő"                       # a program neve
NEV_SOROK = ("E-ING", "változáskezelő")             # két sorban (telepítő)
AZONOSITO = "EingValtozas"                          # fájl- és mappanevekben (ékezet nélkül)
EXE = f"{AZONOSITO}.exe"
IKON = "eing_valtozas.ico"
ALLAPOT_FAJL = "eing_app.json"                      # a beállítások és az utolsó munkamenet adatai
FRISSITES_TAROLO = "gtta-app/E-ING-valtozaskezelo"   # a hivatalos kiadások tárolója
TAROLO_LEIRAS = f"{NEV} – E-ING (FTTR) változási állomány szerkesztése CAD-rajzlapon (EUPL-1.2)"
LEIRAS = ("E-ING (FTTR) változási állomány szerkesztése CAD-rajzlapon: földrészlet-felosztás és -összevonás, "
          "épület, alrészlet, ellenőrzés a szabvány szerint, változási vázrajz, adatigénylés, CAD-csere.")

MODULOK = [("eing", 8, "E-ING változás", LEIRAS)]
KULCSOK = [m[0] for m in MODULOK]
CSOMAGOK = []
KOZOS = []


def program_mappa():
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def fajl():
    return program_mappa() / "modulok.json"


def betolt(ut=None):
    return list(KULCSOK)


def ment(kulcsok, ut=None):
    ut = Path(ut or fajl())
    try:
        ut.write_text(json.dumps({"modulok": list(KULCSOK)}, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass
    return list(KULCSOK)


def ertelmez(szoveg):
    return list(KULCSOK)
