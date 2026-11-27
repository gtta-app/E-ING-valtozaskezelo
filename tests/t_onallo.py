# SPDX-License-Identifier: EUPL-1.2
# Copyright (c) 2026 Csóka Dávid
"""Az önálló alkalmazás saját részei: azonosítók, önteszt, telepítő lapjai, eltávolítás-nyilvántartás, a közös fájlok
egyezése a teljes alkalmazás forrásával (ha megvan), és hogy a teljes alkalmazás azonosítója sehol ne maradjon."""
import os as _os; PROJ = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # a projektmappa
import os, subprocess, sys, tempfile
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, PROJ)
sys.path.insert(0, os.path.join(PROJ, "epites"))
os.environ.setdefault("EZDXF_DISABLE_C_EXT", "1")
TMP = Path(tempfile.mkdtemp(prefix="t_onallo_"))
hibak = []


def ell(felt, szoveg):
    print(("ok   " if felt else "HIBA ") + szoveg)
    if not felt:
        hibak.append(szoveg)


import modulok as MOD
ell(MOD.KULCSOK == ["eing"] and MOD.betolt() == ["eing"] and MOD.ertelmez("mind") == ["eing"], "egyetlen modul: E-ING")
ell(MOD.EXE == "EingValtozas.exe" and MOD.IKON.endswith(".ico"), "azonosítók")

# ---- önteszt ablak nélkül (mint a telepített programé)
r = subprocess.run([sys.executable, os.path.join(PROJ, "eing_app.py"), "--onteszt", str(TMP / "ot")],
                   capture_output=True, timeout=300, env=dict(os.environ, EING_ALLAPOT=str(TMP / "a.json")))
ot = (TMP / "ot" / "onteszt.txt").read_text(encoding="utf-8") if (TMP / "ot" / "onteszt.txt").exists() else ""
ell(ot.startswith("OK") and "EING OK" in ot and "XLSX OK" in ot and (TMP / "ot" / "eing_vazrajz_onteszt.pdf").exists(),
    f"önteszt: GML + vázrajz + Excel ({ot.splitlines()[:2]})")

# ---- telepítő: nincs modulválasztó lap, az exe neve a sajátja
import telepito as TP
ell("modulok" not in TP.Varazslo.LAPOK and TP.Varazslo.LAPOK[-1] == "kesz", "telepítő: modulválasztás nélkül")
ell(TP.ALAP_CEL.name == "EingValtozas", f"telepítő: alapértelmezett mappa ({TP.ALAP_CEL})")
import eltavolito as EL
ell(EL.REG_KULCS.endswith("\\EingValtozas") and EL.NEV == MOD.NEV and MOD.ALLAPOT_FAJL in EL.MEGORZENDO,
    "eltávolítás: saját regisztrációs kulcs, megőrzött beállítások")

# ---- eltávolítás a Beállításokból (a gomb csak telepített példányon látszik; itt a művelet, kérdésekkel)
os.environ["EING_ALLAPOT"] = str(TMP / "b.json")
from tkinter import messagebox
import eing_app as APP
valasz = iter([True, False])                       # 1. eltávolítja? igen  2. megtartja az adatokat? nem
messagebox.askyesno = lambda *a, **k: next(valasz)
hivas = []
app = APP.App()
app.update()
APP.App.telepitett = staticmethod(lambda: True)
b = app.beallitasok()
app.update()
gomb = [w for w in b.winfo_children()[0].winfo_children()[0].winfo_children() if "text" in w.keys() and w.cget("text") == "Eltávolítás…"]
ell(len(gomb) == 1, "Beállítások › Általános: „Eltávolítás…” gomb (telepített példányon)")
ok = app.eltavolit(b, futtato=lambda arg, **kw: hivas.append(arg))
ell(ok and hivas and hivas[0][1:] == ["--eltavolitas", "--csendes", "--adatokkal"], f"eltávolító indul ({hivas[0][1:] if hivas else '-'})")
messagebox.askyesno = lambda *a, **k: False
hivas.clear()
ell(not APP.App.eltavolit(app, b, futtato=lambda arg, **kw: hivas.append(arg)) and not hivas, "Mégse: nem indul el")
try:
    app.update()
    app.destroy()
except Exception:
    pass

# ---- a teljes alkalmazás azonosítói ne maradjanak a saját fájlokban
rossz = []
for f in Path(PROJ).rglob("*"):
    if f.suffix not in (".py", ".ps1", ".md") or "tests" in f.parts or ".git" in f.parts:
        continue
    t = f.read_text(encoding="utf-8", errors="replace")
    for minta in ("GeodeziaTervezes", "geodezia_tervezes", "bemeres_app", "BEMERES_ALLAPOT"):
        if minta in t:
            rossz.append(f"{f.relative_to(PROJ)}: {minta}")
ell(not rossz, "nincs a teljes alkalmazásra utaló azonosító " + "; ".join(rossz[:6]))

# ---- a közös fájlok egyeznek a teljes alkalmazás forrásával (csak ha az megvan ezen a gépen)
FORRAS = os.environ.get("TELJES_FORRAS", r"C:\cld\app")
if os.path.isfile(os.path.join(FORRAS, "eing_lap.py")):
    import szinkron
    elt = szinkron.szinkron(FORRAS, proba=True)
    ell(not elt, "a közös fájlok egyeznek a teljes alkalmazással " + ", ".join(elt[:6]))
else:
    print("kihagyva: a teljes alkalmazás forrása nincs meg ezen a gépen")
print("HIBÁS LÉPÉSEK:", ", ".join(hibak) if hibak else "nincs")
