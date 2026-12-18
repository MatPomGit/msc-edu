from decimal import Decimal
from fractions import Fraction
from pathlib import Path
import tempfile
import unittest

from scripts.analyze_ela_indicators import analyze, midranks, priority_ranks


class ElaIndicatorTests(unittest.TestCase):
    def test_midrank_handles_ties_and_reverses_direction(self):
        values = [Decimal("3"), Decimal("1"), Decimal("1")]
        self.assertEqual(midranks(values), [100, 25, 25])
        self.assertEqual(midranks(values, higher_better=False), [0, 75, 75])
        self.assertEqual(priority_ranks(midranks(values)), [1, Fraction(5, 2), Fraction(5, 2)])

    def test_complete_pairs_and_zero_are_preserved(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "data.csv"
            file.write_text(
                "U_ROKDYP;U_POZIOM;U_UCZELNIA_ID;U_N;U_WWZ_P1;U_WWB_P1\n"
                "2023;2;A;100;1,20;0\n"
                "2023;2;B;100;0,90;0,40\n"
                "2023;2;C;100;;0,20\n"
                "2022;2;D;100;0,80;0,50\n", encoding="utf-8"
            )
            result = analyze(file, "2023", "2", 0)
            self.assertEqual(result["filtry"]["zgodne_z_przekrojem"], 3)
            self.assertEqual(result["filtry"]["brak_lub_nieliczbowe"], 1)
            self.assertEqual(result["filtry"]["pelne_pary"], 2)
            self.assertEqual(result["wyniki"]["wwb"]["zera"], 1)
            self.assertEqual(result["wyniki"]["niedominowane_wwz_wwb"], 1)

    def test_duplicate_unit_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "data.csv"
            file.write_text(
                "U_ROKDYP;U_POZIOM;U_UCZELNIA_ID;U_N;U_WWZ_P1;U_WWB_P1\n"
                "2023;2;A;100;1,20;0\n2023;2;A;100;0,90;0,40\n", encoding="utf-8"
            )
            with self.assertRaises(ValueError):
                analyze(file, "2023", "2", 0)


if __name__ == "__main__":
    unittest.main()
