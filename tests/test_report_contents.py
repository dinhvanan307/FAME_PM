"""Validate the released Word contents without requiring the authoring dependencies."""

import re
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
W = "{" + NS["w"] + "}"


class ReportContentsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with ZipFile(ROOT / "FAME_Bao_cao_cuoi_ky.docx") as archive:
            document = ET.fromstring(archive.read("word/document.xml"))
        cls.body = document.findall("w:body/w:p", NS)
        cls.fields = {}
        for p in cls.body:
            if cls.style(p) != "Index":
                continue
            link = p.find("w:hyperlink", NS)
            assert link is not None
            anchor = link.get(W + "anchor")
            field = p.find("w:r/w:instrText", NS)
            assert field is not None and field.text.strip() in {
                f"PAGEREF {anchor} \\h", f"PAGEREF {anchor} \\* roman \\h"
            }
            value = p.findall("w:r/w:t", NS)[-1].text
            cls.fields[anchor] = (cls.label(link), value)

    @staticmethod
    def style(p):
        style = p.find("w:pPr/w:pStyle", NS)
        return style.get(W + "val") if style is not None else None

    @staticmethod
    def label(p):
        return "".join(t.text or "" for t in p.iter(W + "t"))

    def test_page_fields_reference_unique_bookmarks(self):
        anchors = Counter(b.get(W + "name") for p in self.body for b in p.findall("w:bookmarkStart", NS))
        for name in self.fields:
            self.assertEqual(anchors[name], 1, name)
        for letter in "ABCDEFGHIJKL":
            entries = [a for a, (title, _) in self.fields.items()
                       if title.startswith(f"Phụ lục {letter}.")]
            self.assertEqual(len(entries), 1, letter)

    def test_research_objective_and_chapter_structure_are_visible(self):
        entries = [title for title, _ in self.fields.values()]
        self.assertIn("Mục tiêu nghiên cứu theo 5W1H", entries)
        self.assertEqual([t.split()[1] for t in entries if t.startswith("Phần ")],
                         ["I", "II", "III", "IV"])
        self.assertEqual([t for t in entries if t.startswith("Kết luận chương ")],
                         [f"Kết luận chương {i}" for i in range(1, 8)])

    def test_paginated_front_matter_numbered_sections_and_captions_are_indexed(self):
        in_body = False
        for p in self.body:
            style, title = self.style(p), self.label(p)
            if style == "Heading1":
                in_body = True
            section = style in {"Heading1", "FrontHead"} or bool(
                style in {"Heading2", "Heading3", "Heading4"} and re.match(r"^\d+\.\d+", title)
            )
            caption = style == "Caption" and re.match(r"^(Hình|Bảng)\s+[\dA-Z]+\.\d+", title)
            if not section and not caption:
                continue
            bookmarks = [b.get(W + "name") for b in p.findall("w:bookmarkStart", NS)]
            matched = [self.fields[b] for b in bookmarks if b in self.fields]
            self.assertEqual(len(matched), 1, title)
            _, page = matched[0]
            self.assertRegex(page, r"^[1-9]\d*$" if in_body else r"^[ivxlcdm]+$", title)
