"""Insert the course author's comparative management decision at the end of chapter 7."""

from fame_pm.qa_capacity import HOURS, make_jobs, metrics
from report.kpi_appendix import source_link

REPO = "https://github.com/dinhvanan307/FAME_PM/blob/main/"


def add_management_synthesis(doc, data):
    paragraphs = iter(doc.paragraphs)
    next(
        p
        for p in paragraphs
        if p.style.name == "Heading 2" and p.text.startswith("7.3")
    )
    end = next(
        p
        for p in paragraphs
        if p.style.name == "Heading 2" and p.text.strip() == "Kết luận chương"
    )
    end.insert_paragraph_before(
        "7.4  Lựa chọn biện pháp theo nguyên nhân chậm nghiệm thu", style="Heading 2"
    )

    def paragraph(lead, text):
        p = end.insert_paragraph_before(style="Normal")
        p.add_run(lead + "  ").bold = True
        p.add_run(text)
        return p

    jobs = make_jobs()
    covers = [j for j in jobs if j.plan == "A"]
    runs = metrics(jobs)
    a, b = runs["A"], runs["B"]
    source = paragraph(
        "Dữ liệu FAME.",
        f"Bìa của {', '.join(j.code for j in covers)} cùng ghi ngày giao "
        f"{covers[0].target:%d/%m/%Y}. Ba bìa xác định mốc cần đối chiếu. Muốn biết "
        "FAME đã bố trí bao nhiêu người để giao cùng ngày, cần lịch phân công hoặc bảng giờ thực tế. ",
    )
    for index, job in enumerate(covers):
        if index:
            source.add_run(", ")
        source_link(source, job.code + ", tr. 1", job.source)
    source.add_run(".")

    schedule = paragraph(
        "Nếu thiếu người kiểm tra.",
        f"Mô hình giả định mỗi hồ sơ cần một ca {HOURS} giờ và chỉ được xử lý từ ngày giao "
        f"ghi trên bìa. Trong mô phỏng ProjectLibre, thêm một người hỗ trợ làm số giờ "
        f"vượt năng lực nếu cùng giao ngày đầu giảm từ {a['request_excess']} xuống {b['request_excess']} giờ. "
        f"Sau khi dàn việc theo năng lực, số hồ sơ kịp mốc tăng từ {a['on_target']} lên "
        f"{b['on_target']} trong {len(covers)} hồ sơ. Hồ sơ cuối chuyển từ ngày "
        f"{a['last']:%d/%m} sang {b['last']:%d/%m}, sớm {(a['last'] - b['last']).days} "
        f"ngày lịch. Sau khi dàn việc, mỗi người làm trong giới hạn một ca mỗi ngày. "
        f"Tổng nhu cầu vẫn là {len(covers) * HOURS} giờ công. Để phê duyệt "
        "kinh phí hỗ trợ, người quản lý cần biết đơn giá và công việc người hỗ trợ phải tạm dừng. ",
    )
    source_link(schedule, "Lịch giao và phân công", REPO + "results/qa/lich_giao.csv")
    schedule.add_run(".")

    review = data["independent_review"]
    retro = data["retrospective"]
    quality = paragraph(
        "Nếu thiếu số đo để ký.",
        f"Trong lần chấm độc lập sáu KPI, cách A và cách B lần lượt duyệt nhầm "
        f"{review['A']['false_approvals']}/{review['A']['missing_evidence_cases']} và "
        f"{review['B']['false_approvals']}/{review['B']['missing_evidence_cases']} hồ sơ "
        "thiếu căn cứ. Trong lần đối chiếu hồi cứu, số hồ sơ mở có ghi đầu mối đề xuất "
        f"tăng từ {retro['A']['with_owner']}/{retro['A']['open']} lên "
        f"{retro['B']['with_owner']}/{retro['B']['open']}. Mỗi hồ sơ mở đã có đầu mối đề xuất để liên hệ. "
        "Muốn xác nhận hồ sơ được xử lý, cần có phản hồi nhận việc và bằng chứng trả về. ",
    )
    source_link(
        quality,
        "Phiếu tổng hợp hai cách chấm",
        REPO + "Cham_doc_lap/Ket_qua/Tong_hop_A_B.xlsx",
    )
    quality.add_run(". ")
    source_link(quality, "Kết quả hồi cứu", REPO + "FAME_Nghiem_thu_6_KPI.xlsx")
    quality.add_run(".")

    usage = next(k for k in data["kpis"] if k["id"] == "K04")
    decision = paragraph(
        "Đề xuất.",
        f"Với K04, ngưỡng sử dụng là {usage['threshold']:.0%}. Phản hồi tích cực trong "
        "báo cáo đánh giá chưa cho biết bao nhiêu người đủ điều kiện đã sử dụng công cụ. "
        "K04 cần tiếp tục chờ bằng chứng về mức sử dụng. Đầu mối vận hành Pilot 5 cần xác nhận kỳ đo, tổng số người "
        "đủ điều kiện và số người trong nhóm đó đã dùng công cụ. Khi nhận đủ căn cứ, người "
        "chấm tính lại tỷ lệ và so với ngưỡng. Mục 3.5 mô phỏng thời gian xử lý hồ sơ khi tăng nhân sự. "
        "Điều kiện ký của ca này được theo dõi dưới mã RR-04 ở Chương 5. ",
    )
    source_link(decision, "D6.4, tr. PDF 70", usage["target_source"])
    decision.add_run(". ")
    source_link(decision, "D6.3, tr. PDF 52", usage["observation_source"])
    decision.add_run(".")
