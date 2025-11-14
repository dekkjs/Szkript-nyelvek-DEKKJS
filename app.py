import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from kb_models import KBTransaction
from kb_data import kb_szamol_osszeg, kb_szur_kategoria_szerint, kb_ment_csv, kb_betolt_csv


class KBApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Költségfigyelő - KB")
        self.tranzakciok = []
        self.szurt_tranzakciok = []
        self.aktualis_lista = "osszes"

        self.fo_frame = ttk.Frame(master, padding=10)
        self.fo_frame.grid(row=0, column=0, sticky="nsew")

        self.datum_label = ttk.Label(self.fo_frame, text="Dátum (YYYY-MM-DD):")
        self.datum_label.grid(row=0, column=0, sticky="w")
        self.datum_entry = ttk.Entry(self.fo_frame)
        self.datum_entry.grid(row=0, column=1, sticky="ew")

        self.kategoria_label = ttk.Label(self.fo_frame, text="Kategória:")
        self.kategoria_label.grid(row=1, column=0, sticky="w")
        self.kategoria_entry = ttk.Entry(self.fo_frame)
        self.kategoria_entry.grid(row=1, column=1, sticky="ew")

        self.osszeg_label = ttk.Label(self.fo_frame, text="Összeg (Ft):")
        self.osszeg_label.grid(row=2, column=0, sticky="w")
        self.osszeg_entry = ttk.Entry(self.fo_frame)
        self.osszeg_entry.grid(row=2, column=1, sticky="ew")

        self.hozzaad_button = ttk.Button(self.fo_frame, text="Hozzáadás", command=self.kb_hozzaad_tranzakcio)
        self.hozzaad_button.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(5, 5))

        self.kategoria_szures_label = ttk.Label(self.fo_frame, text="Szűrés kategória szerint:")
        self.kategoria_szures_label.grid(row=4, column=0, sticky="w")
        self.kategoria_szures_entry = ttk.Entry(self.fo_frame)
        self.kategoria_szures_entry.grid(row=4, column=1, sticky="ew")

        self.szures_button = ttk.Button(self.fo_frame, text="Szűrés", command=self.kb_szures_kategoria)
        self.szures_button.grid(row=5, column=0, sticky="ew", pady=(5, 0))

        self.szures_torles_button = ttk.Button(self.fo_frame, text="Szűrés törlése", command=self.kb_szures_torlese)
        self.szures_torles_button.grid(row=5, column=1, sticky="ew", pady=(5, 0))

        self.lista = tk.Listbox(self.fo_frame, width=50, height=10)
        self.lista.grid(row=6, column=0, columnspan=2, sticky="nsew", pady=(10, 0))

        self.torol_button = ttk.Button(self.fo_frame, text="Kijelölt törlése", command=self.kb_torol_kijelolt)
        self.torol_button.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(5, 5))

        self.osszeg_label2 = ttk.Label(self.fo_frame, text="Összesen: 0 Ft")
        self.osszeg_label2.grid(row=8, column=0, columnspan=2, sticky="w")

        self.mentes_button = ttk.Button(self.fo_frame, text="Mentés CSV-be", command=self.kb_mentes_csv)
        self.mentes_button.grid(row=9, column=0, sticky="ew", pady=(10, 0))

        self.betoltes_button = ttk.Button(self.fo_frame, text="Betöltés CSV-ből", command=self.kb_betoltes_csv)
        self.betoltes_button.grid(row=9, column=1, sticky="ew", pady=(10, 0))

        self.fo_frame.columnconfigure(0, weight=0)
        self.fo_frame.columnconfigure(1, weight=1)
        self.fo_frame.rowconfigure(6, weight=1)

        self.kb_frissit_osszeg()

    def kb_hozzaad_tranzakcio(self):
        datum = self.datum_entry.get().strip()
        kategoria = self.kategoria_entry.get().strip()
        osszeg_szoveg = self.osszeg_entry.get().strip()
        if not datum or not kategoria or not osszeg_szoveg:
            messagebox.showwarning("Hiányzó adat", "Minden mezőt ki kell tölteni.")
            return
        try:
            osszeg = int(osszeg_szoveg)
        except ValueError:
            messagebox.showerror("Hiba", "Az összegnek egész számnak kell lennie.")
            return
        t = KBTransaction(datum, kategoria, osszeg)
        self.tranzakciok.append(t)
        self.aktualis_lista = "osszes"
        self.kb_megjelenit_lista(self.tranzakciok)
        self.kb_frissit_osszeg()
        self.datum_entry.delete(0, tk.END)
        self.kategoria_entry.delete(0, tk.END)
        self.osszeg_entry.delete(0, tk.END)

    def kb_megjelenit_lista(self, lista_forras):
        self.lista.delete(0, tk.END)
        for t in lista_forras:
            self.lista.insert(tk.END, t.kb_formazott_sor())

    def kb_frissit_osszeg(self):
        total = kb_szamol_osszeg(self.tranzakciok)
        self.osszeg_label2.config(text=f"Összesen: {total} Ft")

    def kb_torol_kijelolt(self):
        valasztott_indexek = self.lista.curselection()
        if not valasztott_indexek:
            messagebox.showinfo("Nincs kijelölés", "Nincs kijelölt tétel.")
            return
        index = valasztott_indexek[0]
        if self.aktualis_lista == "szurt":
            aktualis_lista = self.szurt_tranzakciok
        else:
            aktualis_lista = self.tranzakciok
        if index < 0 or index >= len(aktualis_lista):
            return
        elem = aktualis_lista[index]
        if elem in self.tranzakciok:
            self.tranzakciok.remove(elem)
        if self.aktualis_lista == "szurt":
            if elem in self.szurt_tranzakciok:
                self.szurt_tranzakciok.remove(elem)
            self.kb_megjelenit_lista(self.szurt_tranzakciok)
        else:
            self.kb_megjelenit_lista(self.tranzakciok)
        self.kb_frissit_osszeg()

    def kb_szures_kategoria(self):
        kategoria = self.kategoria_szures_entry.get().strip()
        if not kategoria:
            messagebox.showinfo("Nincs kategória", "Adj meg egy kategóriát a szűréshez.")
            return
        self.szurt_tranzakciok = kb_szur_kategoria_szerint(self.tranzakciok, kategoria)
        self.aktualis_lista = "szurt"
        self.kb_megjelenit_lista(self.szurt_tranzakciok)

    def kb_szures_torlese(self):
        self.aktualis_lista = "osszes"
        self.kb_megjelenit_lista(self.tranzakciok)

    def kb_mentes_csv(self):
        fajlnev = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV fájl", "*.csv")])
        if not fajlnev:
            return
        kb_ment_csv(fajlnev, self.tranzakciok)
        messagebox.showinfo("Mentés", "A mentés sikeres volt.")

    def kb_betoltes_csv(self):
        fajlnev = filedialog.askopenfilename(filetypes=[("CSV fájl", "*.csv")])
        if not fajlnev:
            return
        self.tranzakciok = kb_betolt_csv(fajlnev)
        self.aktualis_lista = "osszes"
        self.kb_megjelenit_lista(self.tranzakciok)
        self.kb_frissit_osszeg()
