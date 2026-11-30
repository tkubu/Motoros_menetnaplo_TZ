import tkinter as tk
from datetime import date
from pathlib import Path
from tkinter import messagebox, ttk

from tz_modul import tz_betoltes, tz_ellenorzes, tz_mentes, tz_osszesites


FAJL = Path(__file__).resolve().parent / 'data' / 'menetek.csv'


class TZMenetnaploApp:
    def __init__(self, root):
        self.root = root
        self.root.title('Motoros menetnapló – TZ')
        self.root.geometry('1030x750')
        self.root.minsize(790, 620)
        self.root.configure(bg='#eff3f7')
        self.menetek = []
        self.mezok = {}
        self._felulet()
        try:
            self.menetek = tz_betoltes(FAJL)
        except (OSError, ValueError) as hiba:
            messagebox.showerror('Betöltési hiba', str(hiba))
        self.frissites()

    def _felulet(self):
        stilus = ttk.Style()
        stilus.theme_use('clam')
        stilus.configure('Treeview', rowheight=30, font=('Segoe UI', 10))
        stilus.configure('Treeview.Heading', font=('Segoe UI', 10, 'bold'))
        stilus.configure('TButton', font=('Segoe UI', 10), padding=7)

        tk.Label(self.root, text='MOTOROS MENETNAPLÓ', font=('Segoe UI', 21, 'bold'),
                 fg='#17324d', bg='#eff3f7').pack(anchor='w', padx=23, pady=(20, 1))
        tk.Label(self.root, text='Útvonalak, fogyasztás és üzemanyagköltség egyszerű nyilvántartása',
                 font=('Segoe UI', 10), fg='#536477', bg='#eff3f7').pack(anchor='w', padx=25, pady=(0, 17))

        bevitel = ttk.LabelFrame(self.root, text=' Új út rögzítése ', padding=13)
        bevitel.pack(fill='x', padx=23)
        oszlopok = [('Dátum (ÉÉÉÉ-HH-NN)', date.today().isoformat()),
                    ('Távolság (km)', ''), ('Üzemanyag (liter)', ''), ('Literár (Ft)', '')]
        for i, (cim, alap) in enumerate(oszlopok):
            ttk.Label(bevitel, text=cim).grid(row=0, column=i, sticky='w', padx=(0, 10), pady=(0, 6))
            mezo = ttk.Entry(bevitel, width=20)
            mezo.insert(0, alap)
            mezo.grid(row=1, column=i, sticky='ew', padx=(0, 11))
            bevitel.columnconfigure(i, weight=1)
            self.mezok[cim] = mezo
        ttk.Button(bevitel, text='Út hozzáadása', command=self.hozzaadas).grid(
            row=1, column=4, sticky='ew')
        self.root.bind('<Return>', lambda _esemeny: self.hozzaadas())

        kozep = ttk.Frame(self.root)
        kozep.pack(fill='both', expand=True, padx=23, pady=(16, 9))
        ttk.Label(kozep, text='Rögzített utak', font=('Segoe UI', 12, 'bold')).pack(anchor='w', pady=(0, 7))
        oszlopnevek = ('datum', 'tav', 'liter', 'ar', 'fogy', 'koltseg')
        self.tabla = ttk.Treeview(kozep, columns=oszlopnevek, show='headings', height=8, selectmode='extended')
        for azonosito, cim, szelesseg in [
            ('datum', 'Dátum', 120), ('tav', 'Táv (km)', 115),
            ('liter', 'Üzemanyag (l)', 125), ('ar', 'Literár (Ft)', 120),
            ('fogy', 'Fogyasztás (l/100 km)', 185), ('koltseg', 'Költség (Ft)', 130)]:
            self.tabla.heading(azonosito, text=cim)
            self.tabla.column(azonosito, width=szelesseg, minwidth=80, anchor='center')
        self.tabla.pack(side='left', fill='both', expand=True)
        gorgeto = ttk.Scrollbar(kozep, orient='vertical', command=self.tabla.yview)
        gorgeto.pack(side='right', fill='y')
        self.tabla.configure(yscrollcommand=gorgeto.set)
        self.tabla.bind('<Delete>', lambda _esemeny: self.torles())

        gombsor = ttk.Frame(self.root)
        gombsor.pack(fill='x', padx=23)
        ttk.Button(gombsor, text='Kijelölt út törlése', command=self.torles).pack(side='left')
        ttk.Button(gombsor, text='Adatok mentése', command=self.mentes).pack(side='left', padx=9)
        ttk.Label(gombsor, text='Enter: hozzáadás   |   Delete: törlés',
                  foreground='#69788a').pack(side='right')

        self.osszegzes = tk.Label(self.root, text='', bg='#eff3f7', fg='#17324d',
                                 font=('Segoe UI', 10, 'bold'), justify='left', anchor='w')
        self.osszegzes.pack(fill='x', padx=23, pady=(15, 9))
        ttk.Label(self.root, text='Fogyasztás az utolsó 12 úton (l/100 km)',
                  font=('Segoe UI', 12, 'bold')).pack(anchor='w', padx=23)
        self.grafikon = tk.Canvas(self.root, height=155, bg='white', highlightthickness=1,
                                 highlightbackground='#dce5ec')
        self.grafikon.pack(fill='x', padx=23, pady=(7, 18))
        self.grafikon.bind('<Configure>', lambda _esemeny: self.grafikon_rajz())
        self.root.protocol('WM_DELETE_WINDOW', self.bezaras)

    def hozzaadas(self):
        try:
            m = tz_ellenorzes(*(mezo.get() for mezo in self.mezok.values()))
        except ValueError as hiba:
            messagebox.showwarning('Hibás adat', str(hiba))
            return
        self.menetek.append(m)
        if not self.mentes():
            self.menetek.pop()
            return
        for mezo in list(self.mezok.values())[1:]:
            mezo.delete(0, tk.END)
        self.frissites()

    def torles(self):
        kivalasztott = self.tabla.selection()
        if not kivalasztott:
            messagebox.showinfo('Nincs kijelölés', 'Először jelölj ki legalább egy utat.')
            return
        if not messagebox.askyesno('Törlés', f'Törlöd a kijelölt {len(kivalasztott)} utat?'):
            return
        regi = self.menetek[:]
        indexek = {int(azonosito) for azonosito in kivalasztott}
        self.menetek = [m for i, m in enumerate(self.menetek) if i not in indexek]
        if not self.mentes():
            self.menetek = regi
            return
        self.frissites()

    def mentes(self):
        try:
            tz_mentes(FAJL, self.menetek)
            return True
        except OSError as hiba:
            messagebox.showerror('Mentési hiba', str(hiba))
            return False

    def frissites(self):
        for sor in self.tabla.get_children():
            self.tabla.delete(sor)
        for i, m in enumerate(self.menetek):
            self.tabla.insert('', 'end', iid=str(i), values=(
                m.datum, f'{m.tav_km:.1f}', f'{m.uzemanyag_l:.2f}',
                f'{m.literar_ft:.0f}', f'{m.fogyasztas:.2f}', f'{m.koltseg:,}'.replace(',', ' ')))
        s = tz_osszesites(self.menetek)
        if s['utak']:
            self.osszegzes.config(text=(
                f"Utak: {s['utak']}    |    Összes táv: {s['tav_km']:.1f} km    |    "
                f"Összes költség: {s['koltseg_ft']:,} Ft\n".replace(',', ' ') +
                f"Átlag: {s['atlag']:.2f}    |    Medián: {s['median']:.2f}    |    "
                f"Szórás: {s['szoras']:.2f} l/100 km"))
        else:
            self.osszegzes.config(text='Még nincs rögzített út. Adj hozzá egyet a fenti mezőkkel.')
        self.grafikon_rajz()

    def grafikon_rajz(self):
        self.grafikon.delete('all')
        szelesseg = max(self.grafikon.winfo_width(), 300)
        magassag = 155
        elemek = self.menetek[-12:]
        if not elemek:
            self.grafikon.create_text(szelesseg / 2, magassag / 2, text='A diagram az első rögzített út után jelenik meg.',
                                      fill='#748398', font=('Segoe UI', 10))
            return
        ertekek = [m.fogyasztas for m in elemek]
        legnagyobb = max(max(ertekek) * 1.15, 1)
        bal, jobb, fent, lent = 45, 15, 16, 130
        self.grafikon.create_line(bal, lent, szelesseg - jobb, lent, fill='#aebac5')
        for mertek in range(1, 5):
            y = lent - (lent - fent) * mertek / 4
            ertek = legnagyobb * mertek / 4
            self.grafikon.create_line(bal, y, szelesseg - jobb, y, fill='#edf1f5')
            self.grafikon.create_text(bal - 7, y, text=f'{ertek:.1f}', anchor='e',
                                      font=('Segoe UI', 8), fill='#6b7b8b')
        hely = (szelesseg - bal - jobb) / len(elemek)
        for i, ertek in enumerate(ertekek):
            x = bal + i * hely + hely / 2
            y = lent - ertek / legnagyobb * (lent - fent)
            fel = min(40, hely * 0.65)
            self.grafikon.create_rectangle(x - fel / 2, y, x + fel / 2, lent,
                                           fill='#287eb5', outline='')
            self.grafikon.create_text(x, max(y - 9, 8), text=f'{ertek:.1f}',
                                      font=('Segoe UI', 8), fill='#17324d')
            self.grafikon.create_text(x, lent + 12, text=str(len(self.menetek) - len(elemek) + i + 1),
                                      font=('Segoe UI', 8), fill='#67798b')

    def bezaras(self):
        if self.mentes():
            self.root.destroy()


if __name__ == '__main__':
    root = tk.Tk()
    app = TZMenetnaploApp(root)
    root.mainloop()
