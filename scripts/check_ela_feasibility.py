#!/usr/bin/env python3
"""Sprawdza klucze i dostępność dwóch wskaźników w agregatach ELA."""
import argparse
import csv
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path

from audit_ela import metadata


def number(value):
    try:
        n = Decimal(value.strip().replace(",", "."))
        return n if n.is_finite() else None
    except (InvalidOperation, AttributeError):
        return None


def inspect(path, year, level):
    needed = ("U_ROKDYP", "U_UCZELNIA_ID", "U_POZIOM", "U_N", "U_N_WZUS",
              "U_WWZ_P1", "U_WWB_P1")
    keys = Counter()
    groups = Counter()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, delimiter=";")
        if not set(needed).issubset(reader.fieldnames or []):
            raise ValueError("Brak wymaganych kolumn; sprawdź wersję i format")
        for row in reader:
            if None in row:
                raise ValueError(f"Nadmiarowe pola w wierszu {reader.line_num}")
            key = (row["U_ROKDYP"], row["U_UCZELNIA_ID"], row["U_POZIOM"])
            keys[key] += 1
            if row["U_ROKDYP"] != year or row["U_POZIOM"] != level:
                continue
            groups["wiersze"] += 1
            wwz, wwb = number(row["U_WWZ_P1"]), number(row["U_WWB_P1"])
            if wwz is not None:
                groups["wwz_liczbowe"] += 1
            if wwb is not None:
                groups["wwb_liczbowe"] += 1
            if wwz is not None and wwb is not None:
                groups["para_liczbowa"] += 1
            if wwb == 0:
                groups["wwb_zero"] += 1
    return {
        "plik": metadata(path), "rok": year, "poziom": level,
        "wszystkie_wiersze": sum(keys.values()), "rozne_klucze": len(keys),
        "powtorzone_klucze": sum(count > 1 for count in keys.values()),
        "przekroj": dict(groups),
        "uwaga": "Zera to wartości źródłowe. Liczebność i mianownik wskaźnika nie są tożsame.",
    }


def main():
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument("--year", default="2023")
    parser.add_argument("--level", default="2")
    args = parser.parse_args()
    try:
        report = inspect(args.csv, args.year, args.level)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        parser.exit(1, f"Błąd: {exc}\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
