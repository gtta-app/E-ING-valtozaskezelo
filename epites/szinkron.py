# SPDX-License-Identifier: EUPL-1.2
# Copyright (c) 2026 Csóka Dávid
"""A közös programrészek átvétele a teljes (Geodézia és Tervezés) alkalmazás forrásából.

Az E-ING változáskezelő a teljes alkalmazás E-ING modulja önálló kerettel. Az E-ING-motor, a felület és a közös
segédmodulok mindkét programban ugyanazok; ez a szkript a megadott forrásmappából változatlanul átmásolja őket, és
kiírja, mi változott. A saját részek (eing_app.py, modulok.py, eltavolito.py, epites/, docs/, tests/) nem változnak.

Használat:  python epites/szinkron.py <a teljes alkalmazás forrásmappája> [--proba]"""
import filecmp, shutil, sys
from pathlib import Path

CEL = Path(__file__).resolve().parent.parent
KOZOS = ["eing_lap.py", "urlap.py", "tema.py", "koordinata_olvaso.py", "hibauzenet.py", "logo.py", "frissites.py",
         "sugo.py", "ai_beallitas.py", "sablonok.py", "LICENSE", "LICENSE.hu.txt", "docs/logo.png",
         "eing_forras/kodlista_keszit.py"]
KOZOS_MAPPA = ["eing"]


def fajlok(forras):
    ki = [Path(f) for f in KOZOS]
    for m in KOZOS_MAPPA:
        ki += [p.relative_to(forras) for p in (forras / m).rglob("*")
               if p.is_file() and "__pycache__" not in p.parts]
    return ki


def szinkron(forras, proba=False):
    forras = Path(forras).resolve()
    if not (forras / "eing_lap.py").is_file():
        raise SystemExit(f"Nem a teljes alkalmazás forrásmappája: {forras}")
    valtozott = []
    for rel in fajlok(forras):
        f, c = forras / rel, CEL / rel
        if c.is_file() and filecmp.cmp(f, c, shallow=False):
            continue
        valtozott.append(rel.as_posix())
        if not proba:
            c.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, c)
    for m in KOZOS_MAPPA:                               # a forrásból törölt fájlok itt is törlődjenek
        for c in list((CEL / m).rglob("*")):
            if c.is_file() and "__pycache__" not in c.parts and not (forras / c.relative_to(CEL)).exists():
                valtozott.append(f"(törölve) {c.relative_to(CEL).as_posix()}")
                if not proba:
                    c.unlink()
    return valtozott


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    v = szinkron(sys.argv[1], "--proba" in sys.argv)
    print("\n".join(v) if v else "Nincs változás.")
