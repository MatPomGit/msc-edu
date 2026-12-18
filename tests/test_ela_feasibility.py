import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_ela_feasibility.py"


class ElaFeasibilityTests(unittest.TestCase):
    def run_script(self, text):
        with tempfile.TemporaryDirectory() as folder:
            data = Path(folder) / "data.csv"
            data.write_text(text, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(SCRIPT), "--csv", str(data)],
                capture_output=True, text=True, encoding="utf-8"
            )

    def test_numeric_zero_missing_and_duplicate_keys(self):
        result = self.run_script(
            "U_ROKDYP;U_UCZELNIA_ID;U_POZIOM;U_N;U_N_WZUS;U_WWZ_P1;U_WWB_P1\n"
            "2023;A;2;10;9;1,20;0\n"
            "2023;A;2;10;9;;1,2\n"
            "2022;B;1;20;18;0,9;0,3\n"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        out = json.loads(result.stdout)
        self.assertEqual(out["powtorzone_klucze"], 1)
        self.assertEqual(out["przekroj"]["wiersze"], 2)
        self.assertEqual(out["przekroj"]["para_liczbowa"], 1)
        self.assertEqual(out["przekroj"]["wwb_zero"], 1)

    def test_missing_columns_fails(self):
        result = self.run_script("foo;bar\n1;2\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Brak wymaganych kolumn", result.stderr)


if __name__ == "__main__":
    unittest.main()
