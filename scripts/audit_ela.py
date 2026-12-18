#!/usr/bin/env python3
"""Audyt lokalnego CSV ELA i słownika XLSX; nie interpretuje wyników naukowo."""
import argparse
import csv
import codecs
import hashlib
import json
from pathlib import Path


def metadata(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return {"nazwa": path.name, "bajty": path.stat().st_size, "sha256": digest.hexdigest()}


def inspect_csv(path):
    with path.open("rb") as stream:
        sample = stream.read(65536)
    encoding = None
    for candidate in ("utf-8-sig", "cp1250"):
        try:
            sample_text = codecs.getincrementaldecoder(candidate)().decode(sample, final=False)
        except UnicodeDecodeError:
            continue
        encoding = candidate
        break
    if encoding is None:
        raise ValueError("Nie rozpoznano kodowania UTF-8 ani CP1250")
    try:
        dialect = csv.Sniffer().sniff(sample_text, delimiters=";,\t|")
    except csv.Error as exc:
        raise ValueError("Nie rozpoznano separatora CSV") from exc

    rows = 0
    missing = {}
    with path.open(encoding=encoding, newline="") as stream:
        reader = csv.DictReader(stream, dialect=dialect)
        names = reader.fieldnames or []
        if not names or len(set(names)) != len(names):
            raise ValueError("Brak nagłówka lub powtórzone nazwy kolumn")
        missing = dict.fromkeys(names, 0)
        for row in reader:
            if None in row:
                raise ValueError(f"Nadmiarowe pola w wierszu {reader.line_num}")
            rows += 1
            for name in names:
                if row[name] is None or not row[name].strip():
                    missing[name] += 1
    return {
        **metadata(path), "kodowanie": encoding, "separator": dialect.delimiter,
        "wiersze": rows, "kolumny": names, "puste_pola": missing,
        "uwaga": "Puste pola nie obejmują innych kodów braków; ustal je ze słownika.",
    }


def inspect_xlsx(path):
    try:
        import openpyxl
    except ImportError as exc:
        raise RuntimeError("Zainstaluj openpyxl: py -m pip install openpyxl") from exc
    workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
    sheets = []
    terms = ("wwz", "wwb", "wskaźnik zarob", "wskaźnik bezrob",
             "wskaznik zarob", "wskaznik bezrob")
    try:
        for sheet in workbook.worksheets:
            matches = []
            for row in sheet.iter_rows(values_only=True):
                values = [str(value) for value in row if value is not None]
                if any(term in " ".join(values).lower() for term in terms):
                    matches.append(values)
            sheets.append({"arkusz": sheet.title, "dopasowania_wwz_wwb": matches})
    finally:
        workbook.close()
    return {**metadata(path), "arkusze": sheets}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", required=True, type=Path)
    parser.add_argument("--dictionary", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    input_paths = {args.csv.resolve(), args.dictionary.resolve()}
    if args.output.resolve() in input_paths:
        parser.error("Plik raportu nie może zastąpić pliku wejściowego")
    try:
        result = {
            "status": "inwentaryzacja", "csv": inspect_csv(args.csv),
            "slownik": inspect_xlsx(args.dictionary),
            "interpretacja": (
                "Dopasowania tekstowe są wskazówką do ręcznego sprawdzenia, "
                "nie potwierdzają definicji, mianowników, kluczy ani licencji."
            ),
        }
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                               encoding="utf-8")
    except (OSError, ValueError, RuntimeError, csv.Error) as exc:
        parser.exit(1, f"Błąd audytu: {exc}\n")
    print(f"Zapisano {args.output}; sprawdź słownik i warunki wykorzystania.")


if __name__ == "__main__":
    main()
