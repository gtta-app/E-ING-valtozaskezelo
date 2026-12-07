# -*- coding: utf-8 -*-
# SPDX-License-Identifier: EUPL-1.2
# Copyright (c) 2026 Csóka Dávid
"""
eing_app.py – az E-ING változáskezelő önálló alkalmazás: E-ING (FTTR) változási állomány szerkesztése CAD-rajzlapon.

Indítás:  python eing_app.py [adatszolgaltatas.gml]

Az ablak tetején keskeny sáv (súgó, beállítások, frissítés, téma), alatta a teljes E-ING felület (eing_lap.py).
AI nem kötelező (Beállítások › AI-kapcsolatok); nélküle minden működik.
"""
import contextlib, datetime, json, os, queue, sys, threading, webbrowser
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

import hibauzenet
hibauzenet.telepit()                       # érthető hibaüzenetek (pl. „a fájl nyitva van egy másik programban”)

import ai_beallitas as AI
import eing_lap
import modulok
import tema as T

if getattr(sys, "frozen", False):
    # Telepített alkalmazás (.exe): PROG = a program mappája; HERE = az adatmappa (beállítások, naplók). Külön adatmappa
    # az adat_mappa.txt-ben adható meg; ha nincs, a program mappája.
    PROG = Path(sys.executable).resolve().parent
    _m = PROG / "adat_mappa.txt"
    HERE = Path(_m.read_text(encoding="utf-8-sig").strip()) if _m.exists() else PROG
    if not HERE.is_dir():
        HERE = PROG
else:
    PROG = HERE = Path(__file__).resolve().parent
IKON = PROG / modulok.IKON
ALLAPOT = Path(os.environ.get("EING_ALLAPOT") or HERE / modulok.ALLAPOT_FAJL)   # a tesztek ideiglenes másolatot adnak meg


class App(tk.Tk):
    def __init__(self):
        T.dpi_tudatos()                             # éles megjelenés: a Windows ne nagyítsa fel (homályosan)
        super().__init__()
        T.skala_beallit(self)
        self.title(modulok.NEV)
        import logo
        logo.ablak_ikon(self, IKON)                 # minden ablakon (párbeszédablakok is) a program ikonja
        w, h = min(T.P(1320), self.winfo_screenwidth() - 60), min(T.P(840), self.winfo_screenheight() - 90)
        self.geometry(f"{w}x{h}+20+10")
        if not os.environ.get("EING_ALLAPOT"):                  # alapból teljes képernyő (a tesztek ablakméretét nem bántja)
            self.after(0, lambda: self.state("zoomed"))
        self.minsize(T.P(1000), T.P(620))
        try:
            self.allapot = json.loads(ALLAPOT.read_text(encoding="utf-8-sig")) if ALLAPOT.exists() else {}
        except (OSError, ValueError):
            self.allapot = {}
        AI.betolt(self.allapot, lambda: self._ment())
        self.adatmappa = HERE
        self.sor = queue.Queue()                    # háttérszálak -> fő szál (a tkinter nem szálbiztos)
        self._kesz = False
        self._felulet()
        self._kesz = True
        self.protocol("WM_DELETE_WINDOW", self._bezar)
        self._sor_figyelo()
        self.after(4000, lambda: self.frissites_keres(kezi=False, indulas=True))
        self.after(15 * 60 * 1000, self._frissites_idozito)

    # ---------------------------------------------------------------- felület
    def _felulet(self):
        sotet = self.allapot.get("tema") == "sotet"
        T.stilus(self, sotet)
        T.cimsor(self, sotet)
        sav = ttk.Frame(self, padding=(T.P(12), T.P(6), T.P(12), T.P(4)))
        sav.pack(side="top", fill="x")
        self.logo = tk.Canvas(sav, width=T.P(30), height=T.P(30), highlightthickness=0, bd=0)
        self.logo.pack(side="left")
        T.ujrarajzolo(self._logo_rajz)
        self._logo_rajz()
        ttk.Label(sav, text=modulok.NEV, style="Fej.TLabel").pack(side="left", padx=(T.P(8), 0))
        ttk.Label(sav, text=f"  {modulok.VERZIO}", style="Muted.TLabel").pack(side="left")
        self.friss_gomb = ttk.Button(sav, text="", style="Accent.TButton")       # csak új változatnál látszik
        for szoveg, fn in (("Téma", self.tema_valt), ("Beállítások", self.beallitasok), ("Súgó", self.sugo)):
            ttk.Button(sav, text=szoveg, command=fn).pack(side="right", padx=(T.P(6), 0))
        vonal = ttk.Separator(self)
        vonal.pack(side="top", fill="x")
        self.teljes_kepernyon_rejtett = [sav, vonal]  # az E-ING lap teljes képernyős módja ezeket is elrejti
        self.eing = eing_lap.EingLap(self, self, str(HERE))
        self.eing.pack(side="top", fill="both", expand=True, padx=T.P(8), pady=T.P(8))

    def _logo_rajz(self):
        import logo
        self.logo.delete("all")
        self.logo.configure(bg=T.SZ["hatter"])
        logo.vaszonra(self.logo, 0, 0, T.P(30))

    def tema_valt(self):
        sotet = not T.sotet_e
        self.allapot["tema"] = "sotet" if sotet else "vilagos"
        T.stilus(self, sotet)
        T.cimsor(self, sotet)
        self._ment()

    def sugo(self):
        import sugo
        sugo.megnyit(self)

    # ---------------------------------------------------------------- beállítások
    def beallitasok(self):
        w = tk.Toplevel(self)
        w.title(f"{modulok.NEV} – beállítások")
        w.transient(self)
        T.cimsor(w, T.sotet_e)
        w.configure(bg=T.SZ["hatter"])
        nb = ttk.Notebook(w)
        nb.pack(fill="both", expand=True, padx=T.P(10), pady=T.P(10))
        alt = ttk.Frame(nb, padding=T.P(14))
        nb.add(alt, text="Általános")
        fr = self.allapot.setdefault("frissites", {"auto": True})
        v_auto = tk.BooleanVar(value=fr.get("auto", True))

        def auto_valt():
            fr["auto"] = bool(v_auto.get())
            self._ment()
        ttk.Checkbutton(alt, text="Új változat keresése induláskor és futás közben 6 óránként", variable=v_auto,
                        command=auto_valt).pack(anchor="w")
        import frissites as FR_
        allapot = ttk.Label(alt, style="Muted.TLabel", wraplength=T.P(460), justify="left", text=FR_.leiras(fr))
        g = ttk.Frame(alt)
        g.pack(anchor="w", pady=(T.P(8), 0))

        def kesz(r):
            if isinstance(r, dict):
                allapot.config(text=f"Új változat érhető el: {r['verzio']}")
                self.frissites_ablak(r)
            elif isinstance(r, Exception):
                allapot.config(text=f"A keresés nem sikerült: {r}")
            else:
                allapot.config(text=f"A program naprakész ({modulok.VERZIO}).")

        def keres():
            allapot.config(text="Keresés…")
            self.frissites_keres(kezi=True, kesz=kesz)
        ttk.Button(g, text="Frissítés keresése most", command=keres).pack(side="left")
        allapot.pack(anchor="w", pady=(T.P(6), 0))
        ttk.Label(alt, text="Adatmappa (beállítások, naplók):", style="Muted.TLabel").pack(anchor="w", pady=(T.P(16), 0))
        g2 = ttk.Frame(alt)
        g2.pack(anchor="w", fill="x")
        ttk.Label(g2, text=str(HERE)).pack(side="left")
        ttk.Button(g2, text="Megnyitás", command=lambda: os.startfile(str(HERE)) if os.name == "nt" else None).pack(
            side="left", padx=T.P(8))
        if self.telepitett():                            # csak a telepítővel feltett példány távolítható el innen
            ttk.Label(alt, text="A program eltávolítása erről a gépről (a Windows „Telepített alkalmazások” listájából "
                                "is elérhető):", style="Muted.TLabel", wraplength=T.P(460), justify="left").pack(
                anchor="w", pady=(T.P(16), 0))
            ttk.Button(alt, text="Eltávolítás…", command=lambda: self.eltavolit(w)).pack(anchor="w", pady=(T.P(4), 0))
        ai = ttk.Frame(nb, padding=T.P(10))
        nb.add(ai, text="AI-kapcsolatok (nem kötelező)")
        AI.AiLap(ai, self).pack(fill="both", expand=True)
        nevjegy = ttk.Frame(nb, padding=T.P(14))
        nb.add(nevjegy, text="Névjegy")
        ttk.Label(nevjegy, text=modulok.NEV, style="Fej.TLabel").pack(anchor="w")
        ttk.Label(nevjegy, text=f"Verzió: {modulok.VERZIO}").pack(anchor="w", pady=(T.P(4), 0))
        ttk.Label(nevjegy, text=modulok.LEIRAS, wraplength=T.P(460), justify="left").pack(anchor="w", pady=(T.P(8), 0))
        ttk.Label(nevjegy, text="Licenc: EUPL-1.2 (Európai Unió nyílt forráskódú licence). Ingyenes; a program semmilyen "
                                "adatot nem küld ki a gépről, kivéve, ha Ön kifejezetten bekapcsolja a felhős AI-t.",
                  style="Muted.TLabel", wraplength=T.P(460), justify="left").pack(anchor="w", pady=(T.P(8), 0))
        oldal = f"https://github.com/{modulok.FRISSITES_TAROLO}"
        ttk.Button(nevjegy, text="Kiadási oldal", command=lambda: webbrowser.open(oldal)).pack(anchor="w", pady=(T.P(10), 0))
        ttk.Button(w, text="Bezárás", command=w.destroy).pack(anchor="e", padx=T.P(10), pady=(0, T.P(10)))
        w.update_idletasks()
        sz = min(w.winfo_reqwidth(), self.winfo_screenwidth() - 80)       # a természetes méret, a képernyőn belül
        ma = min(w.winfo_reqheight(), self.winfo_screenheight() - 100)
        w.geometry(f"{sz}x{ma}+{max(0, self.winfo_rootx() + 40)}+{max(0, self.winfo_rooty() + 20)}")
        return w

    # ---------------------------------------------------------------- eltávolítás
    @staticmethod
    def telepitett():
        return getattr(sys, "frozen", False) and (PROG / "telepites.json").exists()

    def eltavolit(self, szulo=None, futtato=None):
        """Előbb itt kérdez (Mégse esetén a program nyitva marad), majd a program bezárul, és az eltávolító (ugyanez
        az exe --eltavolitas kapcsolóval) a kilépés után töröl. Vissza: elindult-e."""
        szulo = szulo or self
        if not messagebox.askyesno("Eltávolítás", f"Eltávolítja a programot erről a gépről?\n\n{modulok.NEV}",
                                   icon="warning", parent=szulo):
            return False
        tart = messagebox.askyesno("Eltávolítás", "Megtartja a saját adatait (beállítások, naplók, kulcsok)?\n"
                                   "Egy későbbi telepítés visszaveszi őket.", parent=szulo)
        import subprocess
        (futtato or subprocess.Popen)([sys.executable, "--eltavolitas", "--csendes"] + ([] if tart else ["--adatokkal"]),
                                      close_fds=True)
        self._ment()
        self.after(200, self.destroy)
        return True

    # ---------------------------------------------------------------- frissítés
    def _frissites_idozito(self):
        """Futás közben negyedóránként megnézi, esedékes-e a keresés (GYAKORISAG_ORA óránként)."""
        self.frissites_keres(kezi=False)
        self.after(15 * 60 * 1000, self._frissites_idozito)

    def frissites_keres(self, kezi=True, kesz=None, indulas=False):
        """Új változat keresése a háttérben. Automatikusan (ha be van kapcsolva) minden induláskor és futás közben
        időnként; kérésre mindig. kesz(kiadás | None | kivétel): a fő szálon hívódik."""
        import frissites
        all_ = self.allapot.setdefault("frissites", {"auto": True})
        if not kezi and (os.environ.get("EING_ALLAPOT") or getattr(self, "_friss_fut", False)
                         or not frissites.esedekes(all_, indulas=indulas)):
            return
        self._friss_fut = True

        def munka():
            try:
                k = frissites.legujabb()
                r = k if k and frissites.ujabb(k["verzio"]) else None
            except Exception as e:                      # bármilyen hiba: üzenet, ne álljon le csendben a szál
                r = e if isinstance(e, OSError) else OSError(f"váratlan hiba: {e}")

            def vissza():
                self._friss_fut = False
                frissites.rogzit(all_, r)
                if isinstance(r, Exception) and not kezi:
                    frissites.naplo(HERE / "eing_app_hiba.log", f"az automatikus keresés nem sikerült: {r}")
                try:
                    self._ment()
                except Exception as e:                  # a mentés hibája ne akadályozza az értesítést
                    frissites.naplo(HERE / "eing_app_hiba.log", f"az állapot mentése nem sikerült: {e}")
                if isinstance(r, dict):
                    self.frissites_jelez(r)
                if kesz:
                    kesz(r)
            self.sor.put(vissza)
        threading.Thread(target=munka, daemon=True).start()

    def frissites_jelez(self, kiadas):
        """A fejlécben gomb: új változat érhető el."""
        self.friss_gomb.configure(text=f"Új változat: {kiadas['verzio']} – frissítés",
                                  command=lambda: self.frissites_ablak(kiadas))
        if not self.friss_gomb.winfo_ismapped():
            self.friss_gomb.pack(side="right", padx=(T.P(6), 0))

    def frissites_ablak(self, kiadas):
        """A kiadás leírása, jóváhagyás után letöltés (haladásjelzővel) és telepítés."""
        import frissites
        w = tk.Toplevel(self)
        w.title("Frissítés")
        w.transient(self)
        f = ttk.Frame(w, padding=14)
        f.pack(fill="both", expand=True)
        ttk.Label(f, text=f"Új változat: {kiadas['verzio']}  (most: {modulok.VERZIO})", style="Fej.TLabel").pack(anchor="w")
        tx = tk.Text(f, width=70, height=12, wrap="word", font=T.BETU["alap"])
        tx.pack(fill="both", expand=True, pady=(8, 0))
        tx.insert("1.0", kiadas.get("leiras") or "A kiadáshoz nincs leírás.")
        tx.configure(state="disabled")
        pb = ttk.Progressbar(f, maximum=1000)
        allapot = ttk.Label(f, style="Muted.TLabel", wraplength=520, justify="left",
                            text="A frissítés a saját adatokat (beállítások) megtartja; a program a telepítés után "
                                 "újraindul." if frissites.telepitett() else
                            "Ez a példány nem a telepítővel került fel, ezért helyben nem frissíthető: a kiadási oldal "
                            "nyílik meg.")
        allapot.pack(anchor="w", pady=(8, 0))
        g = ttk.Frame(f)
        g.pack(anchor="w", pady=(10, 0))

        def indit():
            if not frissites.telepitett():
                webbrowser.open(kiadas.get("oldal") or "")
                w.destroy()
                return
            bt.state(["disabled"])
            pb.pack(fill="x", pady=(8, 0), before=allapot)
            allapot.config(text="Letöltés…")

            def munka():
                try:
                    ut = frissites.letolt(kiadas, haladas=lambda x: self.sor.put(lambda x=x: pb.configure(value=x * 1000)))

                    def tovabb():
                        try:
                            frissites.telepit(ut)
                        except OSError as e:
                            allapot.config(text=f"A telepítő nem indult el: {e}")
                            bt.state(["!disabled"])
                            return
                        allapot.config(text="Telepítés indul – a program bezárul, majd újraindul.")
                        self.after(800, self._bezar)
                    self.sor.put(tovabb)
                except Exception as e:                  # bármilyen hiba: üzenet, a gomb újra használható
                    self.sor.put(lambda e=e: (allapot.config(text=f"Nem sikerült: {e}"), bt.state(["!disabled"])))
            threading.Thread(target=munka, daemon=True).start()
        bt = ttk.Button(g, text="Frissítés most" if frissites.telepitett() else "Kiadási oldal megnyitása",
                        style="Accent.TButton", command=indit)
        bt.pack(side="left")
        ttk.Button(g, text="Később", command=w.destroy).pack(side="left", padx=6)
        return w

    # ---------------------------------------------------------------- háttér, mentés
    def _sor_figyelo(self):
        try:
            while True:
                fn = self.sor.get_nowait()
                try:
                    fn()
                except Exception:                   # egy hibás visszahívás ne állítsa le a sor figyelését
                    import traceback
                    with contextlib.suppress(OSError):
                        (HERE / "eing_app_hiba.log").write_text(traceback.format_exc(), encoding="utf-8")
        except queue.Empty:
            pass
        self.after(80, self._sor_figyelo)

    def _ment(self):
        """Az állapot mentése (az E-ING lap és az AI-beállítás kulcsai megmaradnak)."""
        if not self._kesz:
            return                                  # a felület még épül
        self.allapot.update({"tema": self.allapot.get("tema", "vilagos"), "ai": dict(AI.CFG)})
        with contextlib.suppress(OSError):
            ALLAPOT.write_text(json.dumps(self.allapot, ensure_ascii=False, indent=2), encoding="utf-8")

    def _bezar(self):
        self._ment()
        self.destroy()


def main():
    with contextlib.suppress(Exception):            # saját ikon és csoport a tálcán (ne a Pythoné látsszon)
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(f"{modulok.AZONOSITO}.Alkalmazas")
    if len(sys.argv) >= 2 and sys.argv[1] == "--eltavolitas":    # a Windows „Telepített alkalmazások” listájából
        import eltavolito
        sys.exit(eltavolito.fut(sys.argv[2:]))
    if len(sys.argv) >= 3 and sys.argv[1] == "--onteszt":
        # Önteszt ablak nélkül: EingValtozas.exe --onteszt <kimeneti mappa> – a telepített program próbaállományt
        # készít, feloszt egy földrészletet, ellenőriz, ment és vázrajzot készít; az eredmény az onteszt.txt-be kerül.
        ki = Path(sys.argv[2])
        ki.mkdir(parents=True, exist_ok=True)
        try:
            from eing import allomany as EA, ellenor as EC, minta as EM, valtozas as EV, vazrajz as EZ
            ea = EA.Allomany.bajtokbol(EM.keszit())
            EV.Szerkeszto(ea).felosztas(ea.foldreszlet("102"), [[(553030.0, 185999.0), (553030.0, 186051.0)]])
            eh = [x for x in EC.ellenoriz(ea) if x.szint == "hiba"]
            ea.ment(str(ki / "eing_onteszt.gml"))
            EZ.keszit(ea, str(ki / "eing_vazrajz_onteszt.pdf"), {"keszito": "Önteszt", "valtozas": "Telekfelosztás"})
            EZ.kimutatas_xlsx(ea, str(ki / "eing_kimutatas_onteszt.xlsx"), {"keszito": "Önteszt"})   # Excel-export
            xl = (ki / "eing_kimutatas_onteszt.xlsx").stat().st_size
            uzenet = f"OK\nEING {'OK' if not eh else 'HIBA'} ({len(ea.objektumok)} objektum, {len(eh)} hiba, " \
                     f"XSD {EA.S.VERZIO})\nXLSX {'OK' if xl > 1000 else 'HIBA'} ({xl} bájt)"
        except Exception:
            import traceback
            uzenet = "HIBA\n" + traceback.format_exc()
        (ki / "onteszt.txt").write_text(uzenet + f"\nadatmappa: {HERE}\n", encoding="utf-8")
        return
    try:
        app = App()
        gml = [a for a in sys.argv[1:] if not a.startswith("--")]
        if gml:                                     # EingValtozas.exe [adatszolgaltatas.gml]
            app.after(300, lambda: app.eing.megnyit(gml[0]))
        app.mainloop()
    except Exception:
        # ablakos módban nincs konzol: a hibát naplóba írjuk és ablakban is megmutatjuk
        import traceback
        naplo = HERE / "eing_app_hiba.log"
        with contextlib.suppress(OSError):
            naplo.write_text(traceback.format_exc(), encoding="utf-8")
        with contextlib.suppress(Exception):
            messagebox.showerror(f"{modulok.NEV} – hiba",
                                 f"Az alkalmazás hibával leállt.\nRészletek: {naplo}\n\n{traceback.format_exc()[-600:]}")
        raise


if __name__ == "__main__":
    main()
