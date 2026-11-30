"""Connect the course questions to source selection, control methods and findings."""

import json
from pathlib import Path

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, RGBColor

from report.kpi_appendix import source_link

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/dinhvanan307/FAME_PM/blob/main/"


def chapter_end(doc, section):
    paragraphs = iter(doc.paragraphs)
    next(p for p in paragraphs if p.style.name == "Heading 2" and p.text.startswith(section))
    return next(p for p in paragraphs if p.style.name == "Heading 2" and p.text == "Kết luận chương")


def add_subsection(before, title, text):
    heading = before.insert_paragraph_before(style="Heading 3")
    heading.alignment = WD_ALIGN_PARAGRAPH.LEFT
    fmt = heading.paragraph_format
    fmt.first_line_indent = Pt(0)
    fmt.space_before, fmt.space_after = Pt(4), Pt(2)
    fmt.keep_with_next = True
    run = heading.add_run(title)
    run.font.name = "Times New Roman"
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor.from_string("000000")
    run.bold = True
    return before.insert_paragraph_before(text, style="Normal")


def add_study_framework(doc, data):
    method = next(p for p in doc.paragraphs if p.text.startswith("Cách lựa chọn phương pháp."))
    method.clear()
    method.add_run("Cách lựa chọn phương pháp.  ").bold = True
    method.add_run(
        "Để tìm sản phẩm cần rà soát, người viết đối chiếu hạn và ngày giao cùng phiên bản. "
        "Để xét nghiệm thu điểm ESG, người viết tính lại kết quả từ dữ liệu mà nhóm Pilot 5 "
        "đã phát hành. Để biết checklist có giúp người duyệt ra quyết định chính xác hơn hay "
        "không, hai người chấm cùng sáu KPI và kết quả được đối chiếu với tiêu chí có nguồn. "
        "[5, Bảng 43] [6, Bảng 5] [9] [Phụ lục L]"
    )
    for p in doc.paragraphs:
        if p.text.startswith("Cách đọc sổ.") and "INTERLINK" in p.text:
            p.clear()
            p.add_run("Cách đọc sổ.  ").bold = True
            p.add_run(
                "Mỗi rủi ro dùng một mã RR xuyên suốt Bảng 5.1–5.4. Từ tình huống ở Bảng 5.1, "
                "người đọc theo mã để tìm sự việc đã ghi nhận trong nhật ký, mức ưu tiên và "
                "bằng chứng cần bổ sung. Mục 5.4 trình bày cách áp dụng cho ca RR-04."
            )
    end = chapter_end(doc, "1.3 ")
    end.insert_paragraph_before("1.4  Đường cơ sở và quy tắc kiểm soát", style="Heading 2")
    add_subsection(
        end, "1.4.1  Phạm vi và chất lượng",
        "Với mỗi KPI, ghi đích cần đạt, đơn vị, đối tượng và kỳ đo theo đặc tả D6.4. Sau đó "
        "tìm số đo cùng định nghĩa trong D6.3. Chẳng hạn, chỉ tiêu P4-02 yêu cầu tỷ lệ nhập "
        "bản ghi theo từng nguồn, trong khi báo cáo đánh giá cho số bản ghi. Muốn ký nghiệm "
        "thu theo yêu cầu gốc, người duyệt cần tổng số bản ghi của từng nguồn hoặc quyết định "
        "phê duyệt thay đổi chỉ tiêu. [5, Bảng 35] [6, Bảng 4] [Phụ lục G, P4-02]",
    )
    add_subsection(
        end, "1.4.2  Tiến độ và nguồn lực",
        "Mỗi phiên bản bàn giao có một cặp ngày đối chiếu. Lấy ngày giao trừ hạn ghi trên "
        "bìa theo ngày lịch. Giá trị dương là số ngày trễ. Hạn trên bìa là mốc so sánh có "
        "thể truy nguồn. Muốn quy chậm trễ cho một khâu hoặc xác định độ trễ toàn dự án cần "
        "thêm quan hệ tiền nhiệm, lịch cập nhật và biên bản phê duyệt đổi hạn. Trong thử "
        "nghiệm tải QA, người viết giữ nguyên danh sách hồ sơ, khối lượng và lịch làm việc "
        "khi thay đổi số người kiểm tra. [14, thực hành 9–10] [mục 3.1, 3.5]",
    )
    end.insert_paragraph_before("1.5  Nguồn dữ liệu và cách kiểm chứng", style="Heading 2")
    p = add_subsection(
        end, "1.5.1  Nguồn của từng phép đo",
        "Phụ lục L dẫn đến đúng bìa cho từng mốc. Phụ lục G ghi riêng trang của mục tiêu "
        "và trang của kết quả. Với dữ liệu ESG, Phụ lục K nêu phiên bản tải, dấu kiểm tra tệp, "
        "dòng dùng để chọn quy tắc và những dòng dùng để kiểm lại. Chỉ ghép tín hiệu với ESG "
        "khi cùng xác định được mã và ngày. Hai bảng có cùng số dòng chưa đủ để gán ngày. ",
    )
    source_link(p, "Danh mục bằng chứng và tệp đầu vào", REPO + "evidence/README.md")
    p = add_subsection(
        end, "1.5.2  Kiểm tra từ kho thực hành",
        "Từ thư mục gốc đã cài các thư viện theo README, chạy python -m fame_pm --check "
        "để đối chiếu kết quả đã lưu. Chạy python -m fame_pm.kpi_matrix để kiểm sự nhất "
        "quán giữa ma trận KPI và sổ Excel. Lệnh python -m fame_pm.qa_capacity --check "
        "đối chiếu tải theo ngày và lịch giao của hai phương án với các tệp CSV/XML đã phát hành. ",
    )
    source_link(p, "Các lệnh tải và kiểm lại dữ liệu Zenodo", REPO + "Pilot5_nghiem_thu/README.md")

    end = chapter_end(doc, "7.3 ")
    end.insert_paragraph_before("7.5  Trả lời câu hỏi nghiên cứu", style="Heading 2")
    schedule = data["schedule"]
    add_subsection(
        end, "7.5.1  Các sản phẩm có giao đúng hạn?",
        f"Trong {len(schedule['deliverables'])} bản có đủ hai ngày, {schedule['late']} bản "
        f"giao sau hạn ghi trên bìa, {schedule['early']} bản giao sớm và {schedule['on_deadline']} "
        "bản giao đúng hạn. PM có thể chọn những hồ sơ chậm để kiểm lịch sử sửa và phản biện. "
        "Để lượng hóa chi phí do chậm, cần giờ công và số thực chi của đúng các công việc "
        "trong kỳ. CORDIS công bố tổng chi phí và phần đóng góp của EU ở cấp toàn dự án, "
        "đồng thời ghi chi phí và phần đóng góp ròng của EU theo đối tác. Các khoản này bao "
        "quát toàn bộ phần việc của mỗi bên. Muốn quy chi phí cho riêng Pilot 5 cần sổ phân bổ. "
        "[Bảng 3.1, 4.1–4.3 và Phụ lục L]",
    )
    confirmed = json.loads((ROOT / "Pilot5_nghiem_thu/phep_do.json").read_text(encoding="utf-8"))
    add_subsection(
        end, "7.5.2  Tái tạo được điểm ESG đến đâu?",
        f"Lượt đầu kiểm được {data['esg']['tickers']} mã. Sau khi chốt cách xử lý ngoại lệ, "
        f"lượt xác nhận khớp điểm của {confirmed['tickers']} mã với bản xuất công khai. "
        "Vì hai lượt dùng lại cùng bản phát hành, bằng chứng chỉ đủ xác nhận quy tắc tái tạo "
        "các giá trị đã xuất. Muốn nghiệm thu lợi suất MS020 cần chuỗi đầu vào có ngày, cấu "
        "hình giao dịch, phí và kết quả danh mục của cùng lần chạy. [9] [Phụ lục D, K]",
    )
    review = data["independent_review"]
    a, b = review["A"], review["B"]
    add_subsection(
        end, "7.5.3  Checklist cải thiện được gì?",
        "Trong đối chiếu hồi cứu, biểu mẫu giúp ghi đầu mối xử lý hồ sơ mở. Trong buổi chấm "
        f"độc lập, cách A khớp tham chiếu {a['matches']}/{a['n']} lần, cách B khớp "
        f"{b['matches']}/{b['n']} lần. Thời gian từ lúc hiển thị đến lúc bấm chỉ đo thao tác "
        "trên phiếu. Muốn biết thời gian thẩm định thực sự thay đổi ra sao, lần sau phải "
        "ghi cả lúc mở bằng chứng, lúc chốt căn cứ và kết thúc chấm. [Bảng 6.3–6.4]",
    )
    add_subsection(
        end, "7.5.4  Kết quả học phần và giới hạn áp dụng",
        "Người viết dựng WBS và ma trận trách nhiệm, lập lịch ProjectLibre, kiểm số liệu "
        "bằng Excel và Python, rồi nối quyết định nghiệm thu với sổ rủi ro. Bảng 7.2 chỉ ra "
        "hồ sơ minh chứng cho từng miền tri thức. Khi áp dụng vào dự án khác, có thể dùng "
        "lại cách lập hồ sơ và tách dữ liệu quan sát khỏi kịch bản. Cần đo lại năng lực QA, "
        "độ khó của hồ sơ và kinh nghiệm người chấm trước khi dự báo hiệu quả.",
    )
    reference = next(p for p in doc.paragraphs if p.style.name == "Entry" and p.text.startswith("[17]"))
    entry = doc.add_paragraph(
        "[18]  Phạm Quang Vinh. Quản lý dự án hệ thống thông tin FBI Sentinel: Tái dựng kế "
        "hoạch, kiểm soát và đánh giá các kỹ thuật cải tiến. Báo cáo bài tập lớn, Trường Đại "
        "học Công nghệ, Đại học Quốc gia Hà Nội, 2026. Mục lục ở trang PDF 5–9, đối chiếu "
        "câu hỏi và giới hạn nghiên cứu ở trang PDF 70–74, hồ sơ tái lập ở trang PDF 78–104.",
        style="Entry",
    )
    reference._p.addnext(entry._p)
