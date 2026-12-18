#!/usr/bin/env python3
"""Eksploracyjne porównanie wskaźników ELA na poziomie uczelni."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import statistics


def parse_number(value):
    try:
        number = Decimal(value.strip().replace(",", "."))
        return number if number.is_finite() else None
    except (InvalidOperation, AttributeError):
        return None


def file_hash(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def midranks(values, higher_better=True):
    """0–100: udział gorszych wyników plus pół remisów, bez samej jednostki."""
    n = len(values)
    if n < 2:
        raise ValueError("Potrzebne co najmniej dwie jednostki")
    counts = {v: values.count(v) for v in set(values)}
    sorted_values = sorted(counts, reverse=not higher_better)
    lower = 0
    rank = {}
    for value in sorted_values:
        count = counts[value]
        rank[value] = Fraction(100 * (2 * lower + count - 1), 2 * (n - 1))
        lower += count
    return [rank[value] for value in values]


def priority_ranks(scores):
    """Pozycja 1 = najwyższy wynik; remisy otrzymują średnią pozycję."""
    n = len(scores)
    ascending = midranks(scores)
    return [Fraction(1) + (100 - value) * (n - 1) / 100 for value in ascending]


def median(values):
    return float(statistics.median(values))


def summarize(rows):
    wwz = [row["wwz"] for row in rows]
    wwb = [row["wwb"] for row in rows]
    salary = midranks(wwz)
    unemployment = midranks(wwb, higher_better=False)
    salary_order = priority_ranks(salary)
    job_order = priority_ranks(unemployment)
    gaps = [abs(a - b) for a, b in zip(salary_order, job_order)]
    scenarios = {}
    ranks = {}
    for weight in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
        scores = [weight * x + (1 - weight) * y for x, y in zip(salary, unemployment)]
        positions = priority_ranks(scores)
        ranks[weight] = positions
        scenarios[str(weight)] = {
            "waga_wwz": float(weight), "waga_wwb": float(1 - weight),
            "liderzy_id": [rows[i]["id"] for i, v in enumerate(positions) if v == min(positions)],
        }
    middle = ranks[Fraction(1, 2)]
    differences = [max(abs(a - b), abs(a - c))
                   for a, b, c in zip(middle, ranks[Fraction(0)], ranks[Fraction(1)])]
    nondominated = sum(
        not any(
            other["wwz"] >= row["wwz"] and other["wwb"] <= row["wwb"]
            and (other["wwz"] > row["wwz"] or other["wwb"] < row["wwb"])
            for other in rows
        )
        for row in rows
    )
    return {
        "jednostki": len(rows),
        "wwz": {"min": float(min(wwz)), "mediana": median(wwz), "max": float(max(wwz))},
        "wwb": {"min": float(min(wwb)), "mediana": median(wwb), "max": float(max(wwb)),
                "zera": sum(x == 0 for x in wwb)},
        "roznica_pozycji_wwz_wwb": {"mediana": median(gaps), "maksimum": float(max(gaps))},
        "zmiana_od_50_50_do_skrajnej_wagi": {
            "mediana_maksymalnej_zmiany_pozycji": median(differences),
            "maksymalna_zmiana_pozycji": float(max(differences)),
            "co_najmniej_20_pozycji": sum(v >= 20 for v in differences),
        },
        "niedominowane_wwz_wwb": nondominated,
        "scenariusze": scenarios,
    }


def analyze(path, year, level, minimum):
    required = {"U_ROKDYP", "U_POZIOM", "U_UCZELNIA_ID", "U_N", "U_WWZ_P1", "U_WWB_P1"}
    rows, seen = [], set()
    counts = {"wiersze_pliku": 0, "zgodne_z_przekrojem": 0, "brak_lub_nieliczbowe": 0,
              "ponizej_minimum": 0, "pelne_pary": 0}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, delimiter=";")
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Brak wymaganych kolumn")
        for item in reader:
            if None in item:
                raise ValueError(f"Nadmiarowe pola w wierszu {reader.line_num}")
            counts["wiersze_pliku"] += 1
            if item["U_ROKDYP"] != year or item["U_POZIOM"] != level:
                continue
            counts["zgodne_z_przekrojem"] += 1
            key = item["U_UCZELNIA_ID"].strip()
            if not key or key in seen:
                raise ValueError(f"Pusty lub powtórzony identyfikator: {key!r}")
            seen.add(key)
            wwz, wwb, count = (parse_number(item[name]) for name in
                               ("U_WWZ_P1", "U_WWB_P1", "U_N"))
            if wwz is None or wwb is None or count is None:
                counts["brak_lub_nieliczbowe"] += 1
                continue
            if min(wwz, wwb, count) < 0:
                raise ValueError(f"Ujemna wartość dla {key}")
            if count < minimum:
                counts["ponizej_minimum"] += 1
                continue
            rows.append({"id": key, "wwz": wwz, "wwb": wwb})
    counts["pelne_pary"] = len(rows)
    return {
        "wejscie": {"plik": path.name, "sha256": file_hash(path),
                    "rok": year, "poziom": level, "minimum_absolwentow": minimum},
        "filtry": counts,
        "metoda": ("Udział gorszych wyników plus połowa remisów, bez danej uczelni; "
                   "WWZ wyżej lepiej, WWB niżej lepiej. Średnie pozycje dla remisów. "
                   "Rangi łączone są scenariuszem eksploracyjnym, nie oficjalnym rankingiem."),
        "wyniki": summarize(rows),
        "zastrzezenie": ("Dane zagregowane; dobór i wagi eksploracyjne. "
                         "Brak wniosków przyczynowych i oceny ogólnej jakości kształcenia."),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument("--year", default="2023")
    parser.add_argument("--level", default="2")
    parser.add_argument("--minimum", type=int, default=0)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.minimum < 0:
        parser.error("minimum musi być nieujemne")
    if args.output.resolve() == args.csv.resolve():
        parser.error("Wynik nie może zastąpić danych wejściowych")
    try:
        result = analyze(args.csv, args.year, args.level, args.minimum)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        parser.exit(1, f"Błąd: {exc}\n")
    print(f"Zapisano {args.output}")


if __name__ == "__main__":
    main()
