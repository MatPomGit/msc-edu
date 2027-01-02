"""Regression checks for the tracked EDUKACJA submission package."""
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile

PAPER = Path(__file__).resolve().parents[1] / "manuscripts" / "P01"
SUBMISSION = PAPER / "submission"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
      "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
      "dc": "http://purl.org/dc/elements/1.1/"}


def normalized(text):
    return " ".join(text.split())


def paragraphs(root):
    return [normalized("".join(p.itertext())) for p in root.findall(".//w:p", NS)]


class EdukacjaExportTests(unittest.TestCase):
    def setUp(self):
        self.source = (PAPER / "main.tex").read_text(encoding="utf-8")
        self.title = normalized(re.search(r"\\title\{([^{}]+)\}", self.source).group(1))
        with ZipFile(SUBMISSION / "MSC-EDU-P01-Edukacja.docx") as archive:
            self.manuscript = ET.fromstring(archive.read("word/document.xml"))
            self.core = ET.fromstring(archive.read("docProps/core.xml"))
        with ZipFile(SUBMISSION / "MSC-EDU-P01-Autor.docx") as archive:
            self.author = ET.fromstring(archive.read("word/document.xml"))

    def test_title_consistent(self):
        self.assertIn(self.title, paragraphs(self.manuscript))
        self.assertEqual(self.core.findtext("dc:title", namespaces=NS), self.title)
        self.assertIn("Artykuł: " + self.title, paragraphs(self.author))
        self.assertIn(self.title, (SUBMISSION / "edukacja-ibe-cover-letter-pl.md").read_text(encoding="utf-8"))

    def test_figure_caption_from_latex(self):
        figure = (PAPER / "figures" / "study-workflow.tex").read_text(encoding="utf-8")
        caption = normalized(re.search(r"\\caption\{([^{}]+)\}", figure).group(1))
        self.assertIn("Rysunek 1. " + caption, paragraphs(self.manuscript))

    def test_equations_and_anonymization(self):
        expected = len(re.findall(r"\\begin\{equation\}", self.source))
        self.assertEqual(expected, len(self.manuscript.findall(".//m:oMathPara", NS)))
        self.assertEqual(self.core.findtext("dc:creator", "", namespaces=NS), "")
        self.assertNotIn("Mateusz Pomianek", " ".join(paragraphs(self.manuscript)))


if __name__ == "__main__":
    unittest.main()
