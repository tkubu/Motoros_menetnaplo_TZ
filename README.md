# Motoros menetnapló – Python projektfeladat

**Hallgató:** Takács Zoltán  
**Tantárgy:** Szkript nyelvek – Python  
**Tagozat:** levelező

## Feladat leírása

Grafikus Python-alkalmazás motoros utak rögzítésére. Az egyes utakhoz dátum, távolság, felhasznált üzemanyag és literár adható meg. A program kiszámítja az utak fogyasztását (l/100 km) és költségét (Ft), összesítő statisztikát készít, valamint oszlopdiagramon mutatja az utolsó 12 út fogyasztását. A bejegyzéseket CSV-fájlba menti, majd a következő indításkor betölti.

**Fontos:** Az egyes utakhoz ténylegesen felhasznált üzemanyagot kell megadni, nem pusztán a tankoláskor betöltött mennyiséget. A statisztikában az utak fogyasztási értékeinek számtani átlaga szerepel.

## Indítás

1. Telepíts Python 3.9-es vagy újabb verziót a számítógépre.
2. A projekt mappájában indítsd el a programot:

   ```bash
   python main.py
   ```

   Windows alatt az alábbi is használható: `py main.py`.
3. Írd be az út adatait, majd kattints az **Út hozzáadása** gombra.
4. Törléshez jelölj ki egy vagy több sort, majd kattints a **Kijelölt út törlése** gombra.

A mentés automatikus hozzáadáskor és törléskor. A fájl helye: `data/menetek.csv`. Az alkalmazás internetkapcsolat nélkül használható.

## Szükséges modulok

A program kizárólag a Python szabványkönyvtárát használja, tehát **nem szükséges `pip install`**.

| Modul | Szerepe | Használt elemek |
| --- | --- | --- |
| `csv` | **Tanult modul:** adatok fájlba írása és beolvasása | `DictReader()`, `DictWriter()`, `writerow()`, `writeheader()` |
| `statistics` | **Bemutatandó modul:** három statisztikai függvény | `mean()`, `median()`, `pstdev()` |
| `tz_modul` | **Saját modul (TZ monogram):** számítás, ellenőrzés, mentés | `tz_fogyasztas()`, `tz_osszesites()`, `tz_ellenorzes()`, `tz_betoltes()`, `tz_mentes()` |
| `tkinter`, `tkinter.ttk` | Grafikus ablak, táblázat, grafikon, eseménykezelés | `Tk()`, `Canvas()`, `bind()`, `Treeview()`, `Button()` |
| `datetime` | Dátum alapértéke és ellenőrzése | `date.today()`, `datetime.strptime()` |
| `pathlib` | Fájlok elérési útja | `Path()`, `mkdir()`, `open()` |
| `math` | Érvényes, véges számok ellenőrzése | `isfinite()` |
| `dataclasses` | Út adatainak tárolása | `dataclass` |

## Saját függvények és osztályok

- `tz_fogyasztas(tav_km, uzemanyag_l)`: fogyasztás kiszámítása.
- `tz_osszesites(menetek)`: összesített távolság, költség és statisztika.
- `tz_ellenorzes(datum, tav, uzemanyag, literar)`: adatellenőrzés és menet létrehozása.
- `tz_betoltes(fajl)` / `tz_mentes(fajl, menetek)`: CSV-kezelés.
- `TZMenet`: **saját osztály** egy út adatainak tárolására.
- `TZMenetnaploApp`: **saját osztály** a grafikus felület kezelésére.

A saját modul, függvények és osztályok neve mind tartalmazza a **TZ** monogramot.

## Eseménykezelés

- Az **Út hozzáadása** gomb kattintásra adatot ellenőriz és rögzít.
- A **Kijelölt út törlése** gomb kattintásra megerősítés után töröl.
- Az **Enter** gombbal rögzíthető az új út.
- A táblázatban a **Delete** billentyűvel törölhető a kijelölt út.
- Ablakátméretezéskor a diagram újrarajzolódik.
- Bezáráskor a program ment.

## A statistics modul három függvényének magyarázata

- `statistics.mean()`: az egyes utak fogyasztási értékeinek számtani átlaga.
- `statistics.median()`: a sorba rendezett fogyasztási értékek középső értéke (páros elemszámnál a két középső átlaga).
- `statistics.pstdev()`: az összes rögzített út fogyasztási értékeinek populációs szórása, amely az értékek szóródását mutatja.

Például ha két út fogyasztása 4,0 és 6,0 l/100 km, akkor az átlag 5,0, a medián 5,0 és a populációs szórás 1,0.

## Projektfájlok

- `main.py`: belépési pont; az alapablak változója `root`, az alkalmazásé `app`.
- `tz_modul.py`: saját modul az adatokhoz és a számításokhoz.
- `data/menetek.csv`: futáskor létrejövő, tartós adattároló fájl.
- `tests/test_tz_modul.py`: automatikus tesztek.
- `README.md`: ez a dokumentáció.

## Tesztek futtatása

A projekt gyökérmappájában:

```bash
python -m unittest discover -s tests -v
```

## Rövid szóbeli bemutató menete

1. Mutasd meg, hogy a `main.py` létrehozza a `root` ablakot és az `app` alkalmazást.
2. Vigyél fel két utat, például 100 km / 4 liter / 600 Ft és 100 km / 6 liter / 600 Ft adatokkal.
3. Mutasd be a táblázatot, az oszlopdiagramot és az átlag–medián–szórás értékeket.
4. Magyarázd el a három `statistics` függvényt a `tz_osszesites()` résznél.
5. Mutasd meg a `TZMenet` osztályt és a `tz_fogyasztas()` saját függvényt.
6. Zárd be és nyisd újra a programot, hogy látható legyen a CSV-mentés és -betöltés.
7. Törölj egy bejegyzést, és mutasd meg, hogy a statisztika frissül.

A program Python-fájljai a feladat előírásának megfelelően nem tartalmaznak megjegyzéseket.
