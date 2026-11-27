# SPDX-License-Identifier: EUPL-1.2
# Copyright (c) 2026 Csóka Dávid
"""A telepítő programcsomagja (csomag.zip): a PyInstaller-mappa + súgó + licencek.
A gépenkénti adatok (beállítások, naplók) nem kerülnek bele.
Használat: python epites/csomag.py <dist\\EingValtozas mappa> <kimenet.zip>"""
import datetime, json, sys, zipfile
from pathlib import Path

FORRAS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FORRAS))
import modulok as MOD  # noqa: E402

TILOS = ("adat_mappa.txt", MOD.ALLAPOT_FAJL, "ai_naplo.jsonl", "api_kulcs.bin",
         "modulok.json", "telepites.json")


def keszit(dist, ki):
    dist, ki = Path(dist), Path(ki)
    if not (dist / MOD.EXE).exists():
        raise SystemExit(f"Nincs {MOD.EXE}: {dist}")
    fajlok = {}
    for f in dist.rglob("*"):
        if f.is_file():
            fajlok[f.relative_to(dist).as_posix()] = f
    for rel in ["LICENSE", "LICENSE.hu.txt", "README.md", "HARMADIK_FELEK.md"]:
        fajlok[rel] = FORRAS / rel
    for rel in ("docs/HASZNALATI_UTMUTATO.md", "docs/logo.png"):      # a súgó (használati útmutató) és a jelvénye
        if (FORRAS / rel).is_file():
            fajlok[rel] = FORRAS / rel
    rossz = [r for r in fajlok if any(r == t or r.startswith(t) for t in TILOS)]
    for r in rossz:
        del fajlok[r]
    info = {"verzio": MOD.VERZIO, "datum": datetime.date.today().isoformat(), "fajlok": len(fajlok)}
    ki.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ki, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for rel, f in sorted(fajlok.items()):
            z.write(f, rel)
        z.writestr("csomag.json", json.dumps(info, ensure_ascii=False, indent=2))
    print(f"{ki}: {len(fajlok)} fájl, {ki.stat().st_size // 2**20} MB; kihagyva: {rossz or '-'}")
    return info


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    keszit(sys.argv[1], sys.argv[2])
