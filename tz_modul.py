import csv
import statistics
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


@dataclass
class TZMenet:
    datum: str
    tav_km: float
    uzemanyag_l: float
    literar_ft: float

    @property
    def fogyasztas(self):
        return tz_fogyasztas(self.tav_km, self.uzemanyag_l)

    @property
    def koltseg(self):
        return round(self.uzemanyag_l * self.literar_ft)


def tz_fogyasztas(tav_km, uzemanyag_l):
    if tav_km <= 0 or uzemanyag_l <= 0:
        raise ValueError('A távolság és az üzemanyag mennyisége pozitív legyen.')
    return uzemanyag_l / tav_km * 100


def tz_osszesites(menetek):
    if not menetek:
        return {'utak': 0, 'tav_km': 0, 'koltseg_ft': 0, 'atlag': None, 'median': None, 'szoras': None}
    fogyasztasok = [m.fogyasztas for m in menetek]
    return {
        'utak': len(menetek),
        'tav_km': sum(m.tav_km for m in menetek),
        'koltseg_ft': sum(m.koltseg for m in menetek),
        'atlag': statistics.mean(fogyasztasok),
        'median': statistics.median(fogyasztasok),
        'szoras': statistics.pstdev(fogyasztasok),
    }


def tz_ellenorzes(datum, tav, uzemanyag, literar):
    try:
        datetime.strptime(datum.strip(), '%Y-%m-%d')
    except ValueError as hiba:
        raise ValueError('A dátum formátuma ÉÉÉÉ-HH-NN legyen.') from hiba
    try:
        tav_szam = float(tav.strip().replace(',', '.'))
        uzemanyag_szam = float(uzemanyag.strip().replace(',', '.'))
        literar_szam = float(literar.strip().replace(',', '.'))
    except ValueError as hiba:
        raise ValueError('A számos mezőkbe érvényes számokat írj.') from hiba
    import math
    if not all(math.isfinite(ertek) for ertek in (tav_szam, uzemanyag_szam, literar_szam)):
        raise ValueError('Csak véges számokat lehet megadni.')
    if tav_szam <= 0 or uzemanyag_szam <= 0 or literar_szam < 0:
        raise ValueError('A távolság és az üzemanyag legyen pozitív, a literár nem lehet negatív.')
    return TZMenet(datum.strip(), tav_szam, uzemanyag_szam, literar_szam)


def tz_betoltes(fajl):
    fajl = Path(fajl)
    if not fajl.exists():
        return []
    menetek = []
    with fajl.open('r', encoding='utf-8-sig', newline='') as forras:
        for sorszam, sor in enumerate(csv.DictReader(forras), start=2):
            try:
                menet = tz_ellenorzes(sor['datum'], sor['tav_km'], sor['uzemanyag_l'], sor['literar_ft'])
            except (ValueError, KeyError, TypeError) as hiba:
                raise ValueError(f'Hibás CSV adat a(z) {sorszam}. sorban: {hiba}') from hiba
            menetek.append(menet)
    return menetek


def tz_mentes(fajl, menetek):
    fajl = Path(fajl)
    fajl.parent.mkdir(parents=True, exist_ok=True)
    ideiglenes = fajl.with_suffix('.tmp')
    with ideiglenes.open('w', encoding='utf-8', newline='') as cel:
        iro = csv.DictWriter(cel, fieldnames=['datum', 'tav_km', 'uzemanyag_l', 'literar_ft'])
        iro.writeheader()
        for m in menetek:
            iro.writerow({'datum': m.datum, 'tav_km': m.tav_km, 'uzemanyag_l': m.uzemanyag_l, 'literar_ft': m.literar_ft})
    ideiglenes.replace(fajl)
