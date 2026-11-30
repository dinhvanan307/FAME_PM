"""Build the three front-matter indexes from headings and captions in the final report."""

import hashlib
import re
from collections import defaultdict
from copy import deepcopy

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt
from docx.text.paragraph import Paragraph
from docx.text.run import Run
from pypdf import PdfReader


def _index_groups(paragraphs):
    groups = {}
    for p in paragraphs:
        if p.style.name != "FrontHead":
            continue
        label = p.text.strip().casefold()
        if label == "mục lục":
            groups["contents"] = p
        elif label in {"danh sách bảng", "danh mục bảng", "danh mục bảng biểu"}:
            groups["tables"] = p
        elif label in {"danh sách hình vẽ", "danh mục hình", "danh mục hình vẽ"}:
            groups["figures"] = p
    if set(groups) != {"contents", "tables", "figures"}:
        raise ValueError("Missing contents, list of tables or list of figures heading")
    return groups


def _section_entries(paragraphs, part_names):
    """One entry per distinct topic; repeated headers on continued tables have one link."""
    appendix = None
    seen = set()
    indexed_parts = set()
    chapter = 0
    for p in paragraphs:
        title = " ".join(p.text.split())
        style = p.style.name
        if not title:
            continue
        if style == "FrontHead":
            yield "contents", p, title, 0
        elif style == "Caption":
            match = re.match(r"^(Bảng|Hình)\s+[\dA-Z]+\.\d+", title)
            if match:
                yield ("tables" if match[1] == "Bảng" else "figures"), p, title, 0
        elif style == "TopTag":
            match = re.match(r"Phần ([IVX]+)\b", title)
            if match and match[1] in part_names and match[1] not in indexed_parts:
                indexed_parts.add(match[1])
                yield "contents", p, part_names[match[1]], 0
        elif style == "Heading 1":
            chapter += 1
            label = title if re.match(r"Chương\s+\d+", title) else f"Chương {chapter}. {title}"
            yield "contents", p, label, 0
        elif style in {"Heading 2", "Heading 3", "Heading 4"}:
            root = next((anchor for anchor in p._p.xpath("./w:bookmarkStart/@w:name")
                         if re.fullmatch(r"FameAppendix[A-L]", anchor)), None)
            depth = int(style[-1]) - 1
            if root:
                appendix = root[-1]
                subject = re.sub(rf"^(?:Phụ lục\s+)?{appendix}[.\s]+", "", title)
                yield "contents", p, f"Phụ lục {appendix}. {subject}", 0
            elif appendix:
                subject = re.sub(rf"^(?:Phụ lục\s+)?{appendix}(?:\s+\(tiếp\))?[.·\s]+",
                                 "", title)
                if (appendix, subject) not in seen:
                    seen.add((appendix, subject))
                    yield "contents", p, subject, depth
            else:
                label = f"Kết luận chương {chapter}" if title == "Kết luận chương" else title
                yield "contents", p, label, depth
        elif title in {"Mục tiêu theo 5W1H", "Mục tiêu nghiên cứu theo 5W1H"}:
            yield "contents", p, title, 1


def rebuild_vietnamese_contents(doc):
    """Run after all body and appendix builders, before refreshing the field cache."""
    paragraphs = doc.paragraphs
    groups = _index_groups(paragraphs)
    old = [p for p in paragraphs if p.style.name == "Index"]
    model = next(p for p in old if p._p.xpath("./w:hyperlink[@w:anchor]"))
    sample = deepcopy(model._p)
    part_names = {}
    for p in old:
        label = p.text.split("\t")[0].strip()
        match = re.match(r"Phần ([IVX]+)\s*[·–—-]\s*\S", label)
        if match:
            part_names[match[1]] = label
        if p._p.xpath("./w:pPr/w:sectPr"):
            # Word stores a section's final properties on its last paragraph.
            p.clear()
            p.style = "Normal"
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = Pt(1)
        else:
            p._p.getparent().remove(p._p)
    next_id = max((int(v) for v in doc.element.xpath(".//w:bookmarkStart/@w:id")), default=-1) + 1
    cursors = {key: p._p for key, p in groups.items()}
    occurrences = defaultdict(int)
    front_matter = True
    for group, paragraph, title, depth in _section_entries(paragraphs, part_names):
        if paragraph.style.name in {"TopTag", "Heading 1"}:
            front_matter = False
        occurrences[group, title] += 1
        # The appendix landing table keeps its own independent A–L destinations.
        bookmarks = paragraph._p.xpath("./w:bookmarkStart/@w:name")
        anchor = next((name for name in bookmarks if not name.startswith(("FameAppendix", "_"))), None)
        if not anchor:
            digest = hashlib.sha1(f"{group}\0{title}\0{occurrences[group, title]}".encode()).hexdigest()[:12]
            anchor = "FameToc" + digest
            start = OxmlElement("w:bookmarkStart")
            start.set(qn("w:id"), str(next_id))
            start.set(qn("w:name"), anchor)
            paragraph._p.insert_element_before(start, "w:r", "w:hyperlink")
            end = OxmlElement("w:bookmarkEnd")
            end.set(qn("w:id"), str(next_id))
            paragraph._p.append(end)
            next_id += 1

        row = deepcopy(sample)
        cursors[group].addnext(row)
        cursors[group] = row
        p = Paragraph(row, doc._body)
        p.paragraph_format.left_indent = Pt(16 * depth)
        p.paragraph_format.first_line_indent = Pt(0)
        p.paragraph_format.page_break_before = False
        p.paragraph_format.keep_together = True
        # Prevent main headings or appendix headings from being left at the foot
        # of the page without their first item, but let the index span freely.
        is_group = group == "contents" and (title.startswith(("Phần ", "Chương ")) or
            (re.match(r"Phụ lục [F-IKL]\.", title) is not None))
        p.paragraph_format.keep_with_next = is_group
        p.paragraph_format.space_before = Pt(3 if is_group else 0)
        link = row.xpath("./w:hyperlink")[0]
        link.set(qn("w:anchor"), anchor)
        run = link.xpath("./w:r")[0]
        Run(run, p).bold = group == "contents" and depth == 0
        run.xpath("./w:t")[0].text = title
        numeral_format = r" \* roman" if front_matter else ""
        row.xpath("./w:r/w:instrText")[0].text = f" PAGEREF {anchor}{numeral_format} \\h "
        row.xpath("./w:r/w:t")[-1].text = "1"


def save_pdf_render_copy(source, destination):
    """Preserve Roman front-matter references during LibreOffice's PDF export.

    Writer imports Word PAGEREF fields as decimal cross-references, even with
    a Roman number-format switch. Only in the disposable rendering copy, use
    the field's cached text as a second hyperlink to the same bookmark. The
    editable Word release keeps its live PAGEREF fields.
    """
    doc = Document(source)
    for p in doc.paragraphs:
        instruction = p._p.xpath("./w:r/w:instrText")
        if p.style.name != "Index" or not instruction or r"\* roman" not in instruction[0].text:
            continue
        field = p._p.xpath("./w:r[w:fldChar or w:instrText or w:t]")
        label = p._p.xpath("./w:hyperlink/@w:anchor")[0]
        link = OxmlElement("w:hyperlink")
        link.set(qn("w:anchor"), label)
        value = next(run for run in field if run.xpath("./w:t"))
        link.append(deepcopy(value))
        field[0].addprevious(link)
        for run in field:
            p._p.remove(run)
    doc.save(destination)


def update_index_cache(doc, pdf):
    """Synchronize Word's PAGEREF values with actual, numbered PDF destinations.

    Use the right-aligned page-number annotation rather than the title annotation.
    A long title can wrap and emit two or more links to the same destination.
    """
    reader = PdfReader(pdf)
    printed = {}
    pages = []
    for page in reader.pages:
        lines = [line.strip() for line in page.extract_text().splitlines() if line.strip()]
        pages.append((page, lines))
        if lines:
            label = next((s for s in (lines[0], lines[-1]) if
                          re.fullmatch(r"(?:[0-9]+|[ivxlcdm]+)", s, re.I)), None)
            if label:
                printed[page.indirect_reference.idnum] = label
    fields = [p for p in doc.paragraphs if p.style.name == "Index" and
              p._p.xpath("./w:r/w:instrText[contains(text(),'PAGEREF')]")]
    resolved = []
    displayed = []
    for page, lines in pages:
        labels = [m[1] for line in lines if
                  (m := re.search(r"\.{2,}\s*([0-9]+|[ivxlcdm]+)\s*$", line, re.I))]
        if not labels:
            continue
        displayed.extend(labels)
        links = []
        for ref in page.get("/Annots", []):
            annotation = ref.get_object()
            dest = annotation.get("/Dest")
            if isinstance(dest, list) and hasattr(dest[0], "idnum"):
                links.append((annotation["/Rect"], dest[0].idnum))
        if not links:
            raise ValueError("No internal PDF links on the contents page")
        # Only the page-number field is a short link aligned with the right tab.
        right_edge = max(float(rect[2]) for rect, _ in links)
        numbers = {}
        for rect, target in links:
            left, bottom, right, _ = map(float, rect)
            if abs(right - right_edge) < 1.5 and right - left < 35:
                if target not in printed:
                    raise ValueError(f"Index link points to unnumbered PDF page {target}")
                line = round(bottom, 1)
                if line in numbers and numbers[line] != printed[target]:
                    raise ValueError("Conflicting page number links on one index row")
                numbers[line] = printed[target]
        resolved.extend(numbers[y] for y in sorted(numbers, reverse=True))
    if len(resolved) != len(fields):
        raise ValueError(f"Resolved {len(resolved)} page numbers for {len(fields)} index fields")
    changed = False
    for paragraph, number in zip(fields, resolved):
        cache = paragraph._p.xpath("./w:r/w:t")[-1]
        changed |= cache.text != number
        cache.text = number
    if not changed and displayed != resolved:
        raise ValueError("Printed index page labels differ from their linked destinations")
    return changed
