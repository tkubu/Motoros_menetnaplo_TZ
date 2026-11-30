import tempfile
import unittest
from pathlib import Path

from tz_modul import TZMenet, tz_betoltes, tz_ellenorzes, tz_fogyasztas, tz_mentes, tz_osszesites


class TestTZModul(unittest.TestCase):
    def test_fogyasztas(self):
        self.assertAlmostEqual(tz_fogyasztas(200, 10), 5.0)

    def test_ellenorzes(self):
        self.assertEqual(tz_ellenorzes('2026-11-16', '200', '10', '600').koltseg, 6000)
        with self.assertRaises(ValueError):
            tz_ellenorzes('rossz', '200', '10', '600')
        with self.assertRaises(ValueError):
            tz_ellenorzes('2026-11-16', '0', '10', '600')

    def test_statisztika(self):
        utak = [TZMenet('2026-11-15', 100, 4, 600), TZMenet('2026-11-16', 100, 6, 600)]
        adat = tz_osszesites(utak)
        self.assertEqual(adat['atlag'], 5)
        self.assertEqual(adat['median'], 5)
        self.assertEqual(adat['szoras'], 1)
        self.assertEqual(adat['koltseg_ft'], 6000)

    def test_csv(self):
        with tempfile.TemporaryDirectory() as mappa:
            fajl = Path(mappa) / 'adat.csv'
            utak = [TZMenet('2026-11-16', 120, 6, 650)]
            tz_mentes(fajl, utak)
            self.assertEqual(tz_betoltes(fajl), utak)


if __name__ == '__main__':
    unittest.main()
