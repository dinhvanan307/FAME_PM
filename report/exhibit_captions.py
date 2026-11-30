"""Name the evidence tables in the appendices for the Vietnamese list of tables."""

from collections import Counter

from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph


# Key by the first two column labels when two tables start with the same label.
EXHIBITS = {
    "Phép so sánh của người viết": (
        "E",
        "Độ nhạy của thứ hạng ESG theo cách tính điểm",
    ),
    "Pilot": ("G", "Kết quả đối chiếu 65 KPI của bảy thí điểm"),
    "Trọng số của trụ": (
        "I",
        "Thay đổi của nhóm năm mã dẫn đầu khi thay trọng số E, S hoặc G",
    ),
    "KPI và cách kiểm": ("I", "Phép kiểm và hồ sơ cần bổ sung cho 23 KPI còn mở"),
    "Mã ngoại lệ": ("K", "Đối chiếu điểm ESG của chín mã ngoại lệ"),
    ("Hồ sơ", "Quyết định"): ("K", "Kết quả tự chấm sáu hồ sơ kỹ thuật ESG"),
    ("Hồ sơ", "Bằng chứng của FAME"): (
        "K",
        "Bằng chứng về năm mức trọng số và danh mục đầu ra",
    ),
    ("Chỉ số", "A · Thông thường"): (
        "K",
        "Kết quả hai phiếu độc lập của vòng nghiệm thu kỹ thuật",
    ),
    "Tín hiệu": ("K", "Tần suất mua, giữ, bán và độ dài lời giải thích"),
    "Mã": ("K", "Đối chiếu tín hiệu và điểm ESG theo mã và ngày"),
    "Nguồn gốc": ("K", "Kết quả tìm bảng ESG có ngày trong tài liệu và bản trình diễn"),
    "Kiểm tra nguồn tác giả": (
        "K",
        "Bằng chứng về ngày của bảng xếp hạng tháng và 604 dòng ESG",
    ),
    "Bìa PDF": ("L", "Hạn trên bìa, ngày giao và chênh lệch của 32 báo cáo"),
}


def add_exhibit_captions(doc):
    """Give each logical table one caption, on its first page; keep existing bookmarks."""
    # The cover, glossary, chapter tables and appendix directory are intentionally
    # outside this region. The existing captions in B and J already have bookmarks.
    first = next(
        p._p
        for p in doc.paragraphs
        if p._p.xpath("./w:bookmarkStart[@w:name='FameAppendixE']")
    )
    counts = Counter()
    seen = set()
    for element in first.itersiblings():
        if not element.tag.endswith("}tbl"):
            continue
        cells = element.xpath("./w:tr[1]/w:tc")
        labels = ["".join(cell.xpath(".//w:t/text()")).strip() for cell in cells[:2]]
        if len(labels) < 2:
            continue
        key = labels[0]
        if key in {"Chỉ tiêu và nguồn PDF", "KPI và nguồn đối chiếu"}:
            code = element.xpath("./w:tr[2]/w:tc[1]//w:t/text()")[0].split("-")[0]
            pilot = int(code.removeprefix("P"))
            letter, title = (
                ("G", f"Mục tiêu, số đo và kết luận nghiệm thu của thí điểm {pilot}")
                if key == "Chỉ tiêu và nguồn PDF"
                else ("H", f"Rà soát căn cứ cho các KPI còn mở của thí điểm {pilot}")
            )
        elif key == "Pilot" and labels[1] != "KPI":
            continue  # The Pentagon scores already have caption J.1.
        else:
            entry = EXHIBITS.get(tuple(labels), EXHIBITS.get(key))
            if not entry:
                continue
            letter, title = entry
        if (letter, title) in seen:
            continue
        seen.add((letter, title))
        counts[letter] += 1
        label = f"Bảng {letter}.{counts[letter]}. {title}"
        previous = element.getprevious()
        if (
            previous is not None
            and previous.tag.endswith("}p")
            and Paragraph(previous, doc._body).text == label
        ):
            continue
        p = Paragraph(OxmlElement("w:p"), doc._body)
        p.style = "Caption"
        p.add_run(label)
        p.paragraph_format.keep_with_next = True
        element.addprevious(p._p)
