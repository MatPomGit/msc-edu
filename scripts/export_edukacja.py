#!/usr/bin/env python3
"""Build the editable EDUKACJA manuscript and author sheet (Pandoc + python-docx)."""
import argparse
from datetime import date
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "manuscripts/P01"
NAME = "MSC-EDU-P01"
NUMBERS = {"tab:construct-map": "1", "fig:study-workflow": "1"}
MONTHS = ("stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca",
          "lipca", "sierpnia", "września", "października", "listopada", "grudnia")


def render(paper, figure, csl, out):
    src = (paper / "main.tex").read_text(encoding="utf-8")
    numbers = dict(NUMBERS)
    for i, label in enumerate(re.findall(r"\\begin\{equation\}(?:\s*\\label\{([^}]+)\})?", src), 1):
        if label:
            numbers[label] = str(i)
    ast = json.loads(subprocess.check_output(
        ["pandoc", "-f", "latex", "-t", "json", "main.tex"], cwd=paper))
    abstract = ast["meta"].pop("abstract")["c"]
    ast["meta"].pop("author", None)
    ast["meta"].pop("date", None)
    ast["meta"].pop("bibliography", None)
    ast["meta"]["lang"] = {"t": "MetaString", "c": "pl-PL"}
    ast["blocks"] = [{"t": "Para", "c": [{"t": "Strong", "c": [{"t": "Str", "c": "Streszczenie"}]}]}] + abstract + ast["blocks"]
    count = 0

    def walk(v):
        nonlocal count
        if isinstance(v, list):
            return [walk(x) for x in v]
        if not isinstance(v, dict):
            return v
        if v.get("t") == "Math" and v["c"][0]["t"] == "DisplayMath":
            count += 1
            r = re.sub(r"\\label\{[^}]+\}", "", v["c"][1]).strip()
            # An extra alignment ampersand creates an empty OMML column.
            r = r.replace("&&", r"&\quad ")
            v["c"][1] = r + rf"\qquad ({count})"
        elif v.get("t") == "Link":
            ident = v["c"][2][0].removeprefix("#")
            if ident in numbers:
                label = numbers[ident]
                if ident.startswith("eq:"):
                    label = f"({label})"
                return {"t": "Str", "c": label}
        elif v.get("t") == "Table":
            v["c"][2] = [[{"t": "AlignLeft"}, {"t": "ColWidth", "c": w}]
                        for w in (0.18, 0.26, 0.27, 0.29)]
            v["c"][1][1][0]["c"][0:0] = [{"t":"Str","c":"Tabela 1."},{"t":"Space"}]
        elif v.get("t") == "Figure" and v["c"][0][0] == "fig:study-workflow":
            v["c"][1][1][0]["c"][0:0] = [{"t":"Str","c":"Rysunek 1."},{"t":"Space"}]
            v["c"][1][1][0]["c"] = [
                {"t":"Str","c":"Rysunek 1. Schemat planowanego porównania reguł z niezależnym odniesieniem."}]
            img = {"t": "Image", "c": [["", [], [["width", "85%"]]], [],
                                        [str(figure.resolve()), "Schemat procedury"]]}
            v["c"][2] = [{"t": "Plain", "c": [img]}]
        return {key: walk(x) for key, x in v.items()}

    ast = walk(ast)
    if count != len(re.findall(r"\\begin\{equation\}", src)):
        raise ValueError(f"Niezgodna liczba równań: {count}")
    with tempfile.TemporaryDirectory() as work:
        ref = Path(work) / "reference.docx"
        ref.write_bytes(subprocess.check_output(["pandoc", "--print-default-data-file=reference.docx"]))
        doc = Document(ref)
        set_styles(doc)
        doc.save(ref)
        subprocess.run(["pandoc","-f","json","--citeproc",f"--bibliography={paper / 'references.bib'}",
                        f"--csl={csl}", "-M","reference-section-title=Bibliografia",
                        f"--reference-doc={ref}","-o",str(out / f"{NAME}-Edukacja.docx")],
                       input=json.dumps(ast, ensure_ascii=False).encode(), check=True)
    file = out / f"{NAME}-Edukacja.docx"
    doc = Document(file)
    set_styles(doc)
    normalize_export(doc, paper / "references.bib")
    for p in doc.paragraphs:
        if p.style and p.style.name == "Caption":
            p.paragraph_format.keep_with_next = True
    for table in doc.tables:
        first = table.rows[0]
        first._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
        for row in table.rows:
            row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.line_spacing = 1.15
                    p.paragraph_format.space_after = Pt(3)
                    for run in p.runs:
                        run.font.size = Pt(10)
    doc.core_properties.author = ""
    doc.core_properties.last_modified_by = ""
    doc.core_properties.title = doc.paragraphs[0].text
    doc.core_properties.comments = ""
    doc.save(file)


def normalize_export(doc, bibliography):
    """Preserve Polish access dates and remove Pandoc longtable/OMML artifacts."""
    access = {}
    for entry in re.split(r"(?m)^@", bibliography.read_text(encoding="utf-8")):
        url = re.search(r"url\s*=\s*\{([^}]+)\}", entry)
        day = re.search(r"urldate\s*=\s*\{(\d{4}-\d{2}-\d{2})\}", entry)
        if url and day:
            access[url.group(1)] = date.fromisoformat(day.group(1))
    for para in doc.paragraphs:
        for run in para.runs:
            if "b.d" in run.text:
                run.text = re.sub(r"\bb\.d([a-z])?\b(?!\.)", lambda m: "b.d." + ("-" + m[1] if m[1] else ""), run.text)
        if para.style.name == "Bibliography":
            for link in para._p.xpath("./w:hyperlink"):
                rel = link.get(qn("r:id"))
                url = doc.part.rels[rel].target_ref if rel else None
                if url in access:
                    day = access[url]
                    run = para.add_run(f"Pobrane {day.day} {MONTHS[day.month - 1]} {day.year} r. z: ")
                    link.addprevious(run._r)
    for table in doc.tables:
        header = [cell.text for cell in table.rows[0].cells]
        for row in list(table.rows)[1:]:
            values = [cell.text for cell in row.cells]
            if not any(values) or values == header:
                row._tr.getparent().remove(row._tr)


def set_styles(doc):
    for sec in doc.sections:
        sec.page_width, sec.page_height = Cm(21), Cm(29.7)
        sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Cm(2.54)
    for style in doc.styles:
        if not hasattr(style, "paragraph_format"):
            continue
        if style.name in ("Normal", "Body Text", "First Paragraph", "Bibliography", "Compact") or style.name.startswith("Heading"):
            style.font.name = "Times New Roman"
            style.font.size = Pt(12)
            style.font.color.rgb = RGBColor.from_string("000000")
            style.paragraph_format.line_spacing = 2
            style.paragraph_format.space_after = Pt(0)
    doc.styles["Normal"].paragraph_format.widow_control = True
    rpr = doc.styles["Normal"].element.get_or_add_rPr()
    lang = OxmlElement("w:lang"); lang.set(qn("w:val"), "pl-PL"); rpr.append(lang)
    margins = doc.styles["Bibliography"].paragraph_format if "Bibliography" in doc.styles else None
    if margins:
        margins.left_indent = Cm(1.27)
        margins.first_line_indent = Cm(-1.27)
    for name in ("Title", "Subtitle"):
        doc.styles[name].font.name = "Times New Roman"
        doc.styles[name].font.color.rgb = RGBColor.from_string("000000")


def author(out):
    doc = Document()
    set_styles(doc)
    doc.add_heading("Dane autora i nota biograficzna", 0)
    doc.add_paragraph("Artykuł: Kiedy miernik zastępuje cel? Metrologiczny model oceny kształcenia akademickiego")
    doc.add_paragraph("Autor i adresat korespondencji: dr inż. Mateusz Pomianek")
    doc.add_paragraph("Afiliacja: Katedra Informatyki i Automatyki, Politechnika Rzeszowska im. Ignacego Łukasiewicza")
    doc.add_paragraph("Adres instytucji: al. Powstańców Warszawy 12, 35-959 Rzeszów, Polska")
    doc.add_paragraph("E-mail: m.pomianek@prz.edu.pl")
    doc.add_paragraph("ORCID: https://orcid.org/0000-0001-7769-8919")
    doc.add_paragraph("Mateusz Pomianek jest adiunktem w Katedrze Informatyki i Automatyki Politechniki Rzeszowskiej. Jego zainteresowania badawcze obejmują interakcję człowieka z komputerem, śledzenie wzroku i metody pomiaru w badaniach nad funkcjonowaniem poznawczym.")
    doc.core_properties.author = "Mateusz Pomianek"
    doc.save(out / f"{NAME}-Autor.docx")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csl", type=Path, required=True)
    parser.add_argument("--figure", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    render(PAPER, args.figure.resolve(), args.csl.resolve(), args.out.resolve())
    author(args.out)
    figure_out = args.out / "Rysunek-1.png"
    if args.figure.resolve() != figure_out.resolve():
        shutil.copyfile(args.figure, figure_out)


if __name__ == "__main__":
    main()
