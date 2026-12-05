# SPDX-License-Identifier: EUPL-1.2
# Copyright (c) 2026 Csóka Dávid
"""Emberi nyelvű megnevezések: objektumtípus, objektum (hrsz, pontszám, felirat), mező, ellenőrzési hibafajta.
Az ellenőrzés, az import-összesítő és az adatpanel ugyanezeket használja, hogy mindenhol egyformán szóljon."""

TIPUS_NEV = {
    "FOLDRESZLETEK": "Földrészlet", "ALRESZLETEK": "Alrészlet", "TERMOFOLD_MINOSEGI_OSZTALYOK": "Minőségi osztály",
    "EPULETEK": "Épület", "EPULET_TARTOZEKAI_FELULETSZERU": "Épülettartozék", "EPULET_TARTOZEKAI_PONTSZERU":
    "Épülettartozék (pont)", "EPULET_TARTOZEKAI_VONALSZERU": "Épülettartozék (vonal)",
    "KERITESEK_TAMFALAK_FOLDMUVEK_FELULETSZERU": "Kerítés, támfal, földmű", "KERITESEK_TAMFALAK_FOLDMUVEK_VONALSZERU":
    "Kerítés, támfal, földmű (vonal)", "TEREPTARGYAK_EGYEDI_EPITMENYEK_FELULETSZERU": "Tereptárgy, építmény",
    "TEREPTARGYAK_EGYEDI_EPITMENYEK_PONTSZERU": "Tereptárgy (pont)", "TEREPTARGYAK_EGYEDI_EPITMENYEK_VONALSZERU":
    "Tereptárgy (vonal)", "EGYEB_ONALLO_INGATLANOK_PONTSZERU": "Egyéb önálló ingatlan (pont)",
    "EGYEB_ONALLO_INGATLANOK_FELULETSZERU": "Egyéb önálló ingatlan", "SZOLGALMI_JOG_TERULET": "Szolgalmi jog területe",
    "KOZIGAZGATASI_EGYSEG": "Közigazgatási egység", "KOZIGAZGATASI_ALEGYSEG": "Közigazgatási alegység",
    "FOLDMINOSITESI_MINTATEREK": "Földminősítési mintatér", "EGYEB_OBJEKTUMOK_PONTSZERU": "Egyéb objektum (pont)",
    "EGYEB_OBJEKTUMOK_VONALSZERU": "Egyéb objektum (vonal)", "EGYEB_OBJEKTUMOK_FELULETSZERU": "Egyéb objektum",
    "INGATLAN_RESZERE_BEJEGYZETT_JOG": "Ingatlanrészre bejegyzett jog", "CIMKOORDINATA": "Címkoordináta",
    "EGYEB_ONALLO_INGATLANOK_NEM_ALAPSZINTEN_PONTSZERU": "Nem alapszintű EÖI (pont)",
    "EGYEB_ONALLO_INGATLANOK_NEM_ALAPSZINTEN_FELULETSZERU": "Nem alapszintű EÖI", "RESZLETPONTOK": "Részletpont",
    "VIZSZINTES_ALAPPONTOK": "Vízszintes alappont", "MAGASSAGI_ALAPPONTOK": "Magassági alappont",
    "FELIRATOK": "Felirat", "SZIMBOLUMOK": "Szimbólum",
}

MEZO_NEV = {
    "GEOBJ_ID": "objektumazonosító (GEOBJ_ID)", "HRSZ": "helyrajzi szám", "TELEPULES_ID": "település",
    "FEKVES": "fekvés", "PONTSZAM": "pontszám", "FELIRAT": "felirat", "JELKULCS": "jelkulcs", "OBJ_FELS":
    "objektumféleség", "JOGI_TERULET": "jogi terület", "MUVELESI_AG": "művelési ág", "MINOSEGI_OSZTALY":
    "minőségi osztály", "KCR_ID": "KCR-azonosító (címregiszter)", "FRSZ_ID": "földrészlet-azonosító (FRSZ_ID)",
    "ALR_ID": "alrészlet-azonosító", "ALATORES": "alrészlet betűjele", "RETEG_ID": "réteg", "RETEG_NEV": "rétegnév",
    "JOGI_STATUSZ": "jogi státusz", "MODOSITAS_DATUM": "módosítás dátuma", "SZINT": "szint", "EOI_ID": "EÖI-azonosító",
}

HIBA_CIM = {
    "SEMA": "Formai hiba (szabvány szerinti szerkezet)", "OBJ_FELS": "Nem használható objektumféleség",
    "RESZLETPONT": "Töréspontban hiányzó részletpont", "LEFEDES": "Hiányos vagy kilógó lefedés",
    "TERULET": "Területeltérés", "FRSZ_ID": "Hiányzó kapcsolat a földrészlettel", "EPULET_HATAR": "Épület a telekhatáron",
    "HRSZ": "Helyrajzi szám", "TOPOLOGIA": "Geometriai hiba", "KOTELEZO": "Hiányzó kötelező adat",
    "VALTOZAS": "Változási keret", "MUNKATERULET": "Munkaterületen kívüli változás", "KOD": "Érvénytelen kód",
}


def tipus(t):
    return TIPUS_NEV.get(t, (t or "").replace("_", " ").capitalize())


def mezo(nev):
    return MEZO_NEV.get(nev, nev)


def objektum(o):
    """„Földrészlet 144/1”, „Épület (144/1) A”, „Részletpont 19”, „Címkoordináta 12 (144/1)”."""
    if o is None:
        return ""
    t = tipus(o.tipus)
    h, ps, f = o.get("HRSZ") or "", o.get("PONTSZAM") or "", o.get("FELIRAT") or ""
    if o.tipus == "FOLDRESZLETEK":
        return f"{t} {h}".strip()
    if o.tipus in ("RESZLETPONTOK", "VIZSZINTES_ALAPPONTOK", "MAGASSAGI_ALAPPONTOK"):
        return f"{t} {ps}".strip()
    if o.tipus == "CIMKOORDINATA":
        return f"{t} {f}{f' ({h})' if h else ''}".strip()
    if o.tipus == "FELIRATOK":
        return f"{t} „{f}”" if f else t
    reszek = [t]
    if h:
        reszek.append(f"({h})")
    if f or o.get("ALATORES"):
        reszek.append(o.get("ALATORES") or f)
    return " ".join(reszek)


def hiba_cim(kod):
    return HIBA_CIM.get(kod, kod.replace("_", " ").capitalize() if kod else "")
