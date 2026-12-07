# -*- coding: utf-8 -*-
# SPDX-License-Identifier: EUPL-1.2
# Copyright (c) 2026 Csóka Dávid
"""A tesztek futtatója.

    python tests\\futtat.py              – az alap tesztek (önállóan futnak, ablakot nyitnak, de beavatkozás nem kell)
    python tests\\futtat.py mind         – minden
    python tests\\futtat.py t_eing t_cad – a megnevezett tesztek

Minden teszt külön folyamatban, ideiglenes állapotfájllal fut (EING_ALLAPOT): a felhasználó beállításait nem
módosítja. A valódi FTTR-exportot igénylő rész (tests/eing_valodi/, nincs a tárolóban) hiányában kimarad."""
import json, os, re, shutil, subprocess, sys, tempfile, time

sys.stdout.reconfigure(encoding="utf-8")
TESZT = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(TESZT)
TESZTEK = {
    # E-ING változási állomány, rajzlap, vázrajz, felület
    "t_eing": ("alap", []), "t_eing_csomag": ("alap", []), "t_eing_szalag": ("alap", []), "t_eing_pontok": ("alap", []), "t_eing_vazlat": ("alap", []), "t_eing_vezetekjog": ("alap", []), "t_eing_beadas": ("alap", []), "t_eing_javaslatok": ("alap", []), "t_eing_gui": ("alap", []), "t_eing_eszkozok": ("alap", []), "t_rajzlap": ("alap", []),
    "t_cad": ("alap", []), "t_eing_menu": ("alap", []), "t_eing_extra": ("alap", []), "t_eing_kapcsolat": ("alap", []),
    # közös segédmodulok, frissítés, telepítő, súgó
    "t_koordinata_olvaso": ("alap", []), "t_hibauzenet": ("alap", []), "t_frissites": ("alap", []), "t_sugo": ("alap", []),
    "t_onallo": ("alap", []),
}
HIBA_MINTA = re.compile(r"^(HIBA\b|VAN HIBA|VAN ELTÉRÉS|Traceback)|HIBÁS LÉPÉSEK: (?!nincs)", re.M)


def _hatter_inditas():
    """Windows: az első ablak se aktiválódjon (SW_SHOWNOACTIVATE), és ne nyíljon konzolablak."""
    if os.name != "nt" or os.environ.get("TESZT_LATHATO") == "1":
        return {}
    si = subprocess.STARTUPINFO()
    si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    si.wShowWindow = 4
    return {"startupinfo": si, "creationflags": subprocess.CREATE_NO_WINDOW}


def futtat(nevek):
    allapot = os.path.join(PROJ, "eing_app.json")
    eredmeny = []
    with tempfile.TemporaryDirectory() as tmp:
        for nev in nevek:
            kat, kell = TESZTEK[nev]
            hiany = [k for k in kell if not os.path.exists(k)]
            if hiany:
                eredmeny.append((nev, "KIHAGYVA", 0, "hiányzó minta: " + ", ".join(os.path.relpath(h, PROJ) for h in hiany)))
                print(f"– {nev:<18} kihagyva (hiányzó minta)", flush=True)
                continue
            sajat = os.path.join(tmp, f"{nev}_allapot.json")          # ideiglenes állapotfájl, a valódi másolata
            if os.path.isfile(allapot):
                shutil.copy(allapot, sajat)
            env = dict(os.environ, EING_ALLAPOT=sajat, EZDXF_DISABLE_C_EXT="1", PYTHONIOENCODING="utf-8",
                       PYTHONWARNINGS="ignore", TESZT_HATTER="1",          # ablakok láthatatlanul, fókusz nélkül
                       PYTHONPATH=os.pathsep.join(x for x in (os.path.join(TESZT, "_hatter"),
                                                              os.environ.get("PYTHONPATH")) if x))
            t = time.time()
            try:
                r = subprocess.run([sys.executable, os.path.join(TESZT, nev + ".py")], cwd=TESZT, env=env,
                                   capture_output=True, timeout=1200, **_hatter_inditas())
                ki = (r.stdout or b"").decode("utf-8", "replace") + (r.stderr or b"").decode("utf-8", "replace")
                jo = r.returncode == 0 and not HIBA_MINTA.search(ki)
                ok = "" if jo else (next((s for s in ki.splitlines() if HIBA_MINTA.search(s)), "") or f"kilépési kód {r.returncode}")
            except subprocess.TimeoutExpired:
                jo, ok, ki = False, "időtúllépés", ""
            mp = time.time() - t
            with open(os.path.join(TESZT, nev + ".kimenet.txt"), "w", encoding="utf-8") as f:
                f.write(ki)
            eredmeny.append((nev, "OK" if jo else "HIBA", mp, ok[:160]))
            print(f"{'✓' if jo else '✗'} {nev:<18} {mp:6.1f} s  {'' if jo else ok[:120]}", flush=True)
            if not jo and os.environ.get("CI"):           # a GitHub-építésben a hiba részletei a naplóba
                for x in ki.splitlines()[-25:]:
                    print("    | " + x, flush=True)
    db = {k: sum(1 for e in eredmeny if e[1] == k) for k in ("OK", "HIBA", "KIHAGYVA")}
    print(f"\nÖsszesen: {db['OK']} rendben, {db['HIBA']} hibás, {db['KIHAGYVA']} kihagyva "
          f"(a kimenetek: tests\\<név>.kimenet.txt)")
    with open(os.path.join(TESZT, "utolso_futas.json"), "w", encoding="utf-8") as f:
        json.dump(eredmeny, f, ensure_ascii=False, indent=1)
    return db["HIBA"] == 0


if __name__ == "__main__":
    arg = sys.argv[1:] or ["alap"]
    if arg[0] in ("alap", "ai", "kezi", "diag", "mind"):
        nevek = [n for n, (k, _) in TESZTEK.items() if arg[0] == "mind" or k == arg[0]]
    else:
        nevek = [a[:-3] if a.endswith(".py") else a for a in arg]
        ismeretlen = [n for n in nevek if n not in TESZTEK]
        if ismeretlen:
            sys.exit("Ismeretlen teszt: " + ", ".join(ismeretlen))
    sys.exit(0 if futtat(nevek) else 1)
