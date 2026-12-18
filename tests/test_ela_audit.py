import csv
import hashlib
from pathlib import Path
import tempfile
import unittest

from scripts.audit_ela import inspect_csv, inspect_xlsx


class ElaAuditTests(unittest.TestCase):
    def test_csv_counts_empty_values_and_preserves_zero(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.csv"
            path.write_text("id;WWZ;WWB\nA;0;1\nB;;0\n", encoding="utf-8")
            result = inspect_csv(path)
            self.assertEqual(result["wiersze"], 2)
            self.assertEqual(result["kolumny"], ["id", "WWZ", "WWB"])
            self.assertEqual(result["puste_pola"]["WWZ"], 1)
            self.assertEqual(result["puste_pola"]["WWB"], 0)
            self.assertEqual(result["sha256"], hashlib.sha256(path.read_bytes()).hexdigest())

    def test_csv_rejects_duplicate_headers_and_malformed_rows(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.csv"
            path.write_text("id;id\n1;2\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                inspect_csv(path)
            path.write_text("id;WWZ\n1;2;3\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                inspect_csv(path)

    def test_dictionary_finds_abbreviations(self):
        try:
            from openpyxl import Workbook
        except ImportError:
            self.skipTest("openpyxl not installed")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "dictionary.xlsx"
            workbook = Workbook()
            workbook.active.title = "Definicje"
            workbook.active.append(["symbol", "opis"])
            workbook.active.append(["WWZ", "wskaźnik zarobków"])
            workbook.save(path)
            workbook.close()
            result = inspect_xlsx(path)
            self.assertEqual(result["arkusze"][0]["arkusz"], "Definicje")
            self.assertEqual(result["arkusze"][0]["dopasowania_wwz_wwb"][0][0], "WWZ")


if __name__ == "__main__":
    unittest.main()
