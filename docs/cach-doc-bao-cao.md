# FAME_PM · Đọc từng phần để hiểu bài báo cáo

Em dùng dự án FAME để trả lời hai câu hỏi. Khi một sản phẩm giao trễ, em dựa vào đâu để tìm khâu cần can thiệp? Khi một thí điểm báo cáo đã đạt mục tiêu, em cần bằng chứng gì trước khi đề xuất nghiệm thu? Có thể theo câu hỏi thứ nhất qua hồ sơ **D6.4** ở Chương 2–3 và câu hỏi thứ hai qua **Pilot 5** ở Chương 5–7. [Bản PDF](../FAME_Bao_cao_cuoi_ky.pdf) · [Bản Word](../FAME_Bao_cao_cuoi_ky.docx)

Các số trang bên dưới là số in ở chân trang của báo cáo.

## Phần đầu · Vì sao em chọn FAME?

**Lời nói đầu** giải thích vì sao từ mối quan tâm về AI và dữ liệu tài chính, em chọn tìm hiểu việc bàn giao sản phẩm giữa nhiều đơn vị. **Tóm tắt** cho giảng viên biết em dùng hồ sơ nào, đã thử biện pháp gì và rút ra kết quả nào. **Lời cảm ơn** ghi nhận giảng viên, bên công bố dữ liệu và hai bạn tham gia chấm. **Lời cam đoan** nêu trách nhiệm của em đối với số liệu, nhận định và việc sử dụng công cụ AI. Muốn tra lại một con số, em mở danh mục bảng hoặc đi thẳng đến phụ lục tương ứng.

## Chương 1 (tr. 1–3) · Em định trả lời điều gì và đo bằng cách nào?

Mục **1.1–1.2** đặt em vào tình huống của một chuyên viên tài chính cần hiểu vì sao một mã cổ phiếu xếp trên mã khác theo ba tiêu chí môi trường, xã hội và quản trị (ESG). Mục **1.3** xác định ba cặp cần so sánh, gồm hạn và ngày giao, điểm ESG tính lại và bản xuất của tác giả, quyết định của người chấm và kết quả tham chiếu. Mục **1.4–1.5** quy định nguồn và đơn vị của từng phép đo.

Ví dụ, để biết tài liệu có giao đúng hạn hay không, em so hai ngày trên cùng bìa của cùng phiên bản. Để kiểm một tỷ lệ sử dụng, em phải biết cả số người đã dùng và số người đủ điều kiện trong cùng kỳ. Chọn đúng đơn vị ngay từ đầu giúp em tránh lấy số người dùng thay cho tỷ lệ sử dụng. [Sổ bằng chứng và cách đọc nguồn](../evidence/README.md)

## Chương 2 (tr. 4–7) · Cần bàn giao cái gì và ai chịu trách nhiệm?

Ở **2.1–2.2**, em dùng cấu trúc phân rã công việc (WBS) để tách nền tảng, công cụ phân tích và sản phẩm thí điểm. Với Pilot 5, tệp điểm ESG và dịch vụ trả về danh mục đầu tư là hai đầu ra cần kiểm riêng. Ở **2.3–2.5**, em lần theo vai trò trên bìa và lịch sử phiên bản của D6.4. UNP chủ trì, ATOS và JRC phản biện, UPRC phụ trách bảo đảm chất lượng.

Từ đó, khi một tài liệu chưa xong, em có thể xác định cần hỏi bên đang soạn, bên phản biện hay bên kiểm tra chất lượng. Muốn biết họ thực sự quá tải vào ngày nào, em còn cần lịch nhận việc và giờ công. [Hồ sơ 32 sản phẩm và liên kết đến từng bìa](../evidence/deliverables.csv)

## Chương 3 (tr. 8–13) · Sản phẩm trễ bao lâu và điều phối lại có ích gì?

Mục **3.1–3.3** dùng dữ liệu thật để dựng lịch trên ProjectLibre. Trong 32 báo cáo công khai, 22 bản giao sau hạn ghi trên bìa. D6.4 ghi hạn 30/09/2024 và ngày giao 20/02/2025, chênh **143 ngày lịch**. Em dùng lịch sử phiên bản để tìm những đầu việc còn diễn ra sau hạn. Muốn suy ra chúng làm chậm toàn dự án bao lâu, em cần thêm lịch phụ thuộc đã phê duyệt. [Lịch ProjectLibre](../FAME_Lich_ProjectLibre.pod) · [Sổ ngày giao](../evidence/deliverables.csv)

Mục **3.4** thử phương án có người phản biện dự phòng. Nếu người dự phòng nhận việc sau hai ngày thay vì phải chờ bảy ngày, mô hình cho ngày giao sớm hơn năm ngày. Mục **3.5** xét ba hồ sơ khác cùng cần một ca kiểm tra tám giờ. Khi thêm một người hỗ trợ, phần nhu cầu vượt năng lực ngày đầu giảm **từ 16 còn 8 giờ**. Sau khi dàn lịch theo năng lực, hồ sơ cuối chuyển từ 04/08 sang 01/08. Đây là kết quả mô phỏng để quyết định có nên điều người. [Ba kịch bản D6.4](../results/d64_review_scenarios.csv) · [Lịch và khối lượng từng hồ sơ QA](../results/qa/)

## Chương 4 (tr. 14–16) · Số tiền công bố cho phép em quyết định đến đâu?

Mục **4.1–4.2** dùng hồ sơ CORDIS để phân tích nguồn vốn toàn dự án và các đối tác. Tổng chi phí công bố khoảng **16,62 triệu EUR**, trong đó EU đóng góp khoảng **12,89 triệu EUR**. Ở **4.3**, em quay lại đề xuất tăng người ở Chương 3. Để quyết định có cấp tiền cho một ca QA, em cần đơn giá, số giờ tính phí, gói công việc chịu phí và ngân sách còn có thể sử dụng. Số tiền dự án được tài trợ chưa trả lời được câu hỏi chi phí cụ thể đó. [Số liệu tài trợ gốc](../evidence/cordis.json) · [Bảng tính lại](../results/ket-qua.md)

## Chương 5 (tr. 17–20) · Khi một rủi ro xảy ra, em theo dõi thế nào?

**5.1** lập sổ rủi ro với dấu hiệu, người phụ trách và cách ứng phó. **5.2** ghi sự việc đã quan sát. **5.3** xếp thứ tự ưu tiên và **5.4** kiểm tra kết quả một biện pháp. Có thể đọc cả chương bằng cách lần theo mã **RR-04**, rủi ro duyệt KPI khi thiếu bằng chứng.

Trong buổi chấm, cả cách A và B đều duyệt ba hồ sơ còn thiếu số đo. Ở lần rà lại trên bảng tính, em ghi được đầu mối cần liên hệ cho cả ba. Vì vậy, em đề xuất người duyệt phải ghi số đo và nguồn trước khi ký, rồi kiểm tra lại biện pháp này trong lần chấm sau. Trạng thái “đã ghi đầu mối” mới xác định ai cần trả lời. [Sổ rủi ro](../evidence/risk_register.csv) · [Nhật ký vấn đề](../evidence/risk_issues.csv)

## Chương 6 (tr. 21–27) · Bằng chứng nào đủ để em đề xuất nghiệm thu Pilot 5?

| Mục | Em làm gì? | Kết quả hiểu như thế nào? |
|---|---|---|
| **6.1–6.2** | Nối yêu cầu nghiệp vụ với đầu ra và theo dõi các góp ý từ người dùng. | FAME ghi nhận điều chỉnh cách thể hiện điểm và trọng số sau các vòng góp ý. Khó tách riêng tác động của một thay đổi giao diện khi nhiều phần của công cụ cùng được chỉnh. [Chuỗi phản hồi và nguồn](../evidence/pilot5_feedback.json) |
| **6.3** | Đặt mục tiêu, số đo và quyết định cạnh nhau cho sáu KPI được chọn. | FAME báo cáo thời gian trung bình lập báo cáo ESG giảm từ hơn hai giờ xuống dưới 45 phút, đạt mục tiêu một giờ. Với KPI tỷ lệ sử dụng, còn thiếu mẫu số để so với ngưỡng 70%. [Ma trận KPI và trang nguồn](../evidence/kpi_matrix.csv) |
| **6.4** | Dùng mã tính trên dữ liệu tác giả phát hành, đối chiếu điểm E/S/G và thử thay trọng số xếp hạng. | Lượt đầu em kiểm được 91 mã. Phụ lục K ghi lượt xác nhận trên đủ 100 mã sau khi xử lý chín ngoại lệ, khớp 180.900 giá trị. Kết quả này xác nhận phép tính trên bản xuất. Để kiểm lợi suất đầu tư còn cần dữ liệu có ngày và cấu hình giao dịch. [Biên bản phép kiểm](../Pilot5_nghiem_thu/phep_do.json) |
| **6.5–6.6** | Ở 6.5, em rà lại sáu hồ sơ bằng hai biểu mẫu. Ở 6.6, hai bạn chấm độc lập, mỗi KPI có một lượt A và một lượt B. | Trong hồi cứu, số hồ sơ mở có đầu mối đề xuất tăng từ **0/3 lên 3/3**. Trong buổi chấm, mỗi cách khớp tham chiếu **3/6**. Bài ghi nhận lợi ích ở việc theo dõi hồ sơ. Phép thử chưa cho thấy tăng độ chính xác. [Excel hồi cứu](../FAME_Nghiem_thu_6_KPI.xlsx) · [Excel tổng hợp A/B](../Cham_doc_lap/Ket_qua/Tong_hop_A_B.xlsx) |

## Chương 7 và kết luận (tr. 28–33) · Nếu là PM, em quyết định thế nào?

Mục **7.1–7.2** đi từ kết quả bàn giao đến điều kiện xem xét mở rộng. **7.3** nối các quyết định với những miền tri thức đã học. **7.4** dùng hai trường hợp để chọn biện pháp. Nếu thiếu người kiểm tra, em xét lịch phân công. Nếu hồ sơ thiếu số đo, em yêu cầu bổ sung bằng chứng. **7.5** trả lời lần lượt ba câu hỏi đã đặt ở Chương 1.

Ví dụ, với tỷ lệ sử dụng của Pilot 5, em đề xuất giữ mở KPI cho đến khi đếm được người dùng thực tế trong đúng nhóm mục tiêu. Gọi T là buổi xét nhân rộng. Trước T năm ngày làm việc, đầu mối vận hành chốt nhóm người đủ điều kiện. Trước T hai ngày, bên kiểm tra chất lượng đối soát tỷ lệ. Đến T, trưởng pilot xem bằng chứng và ghi quyết định. Đây là quy trình em đề xuất để biết khi nào có thể xét lại hồ sơ. [Các quyết định và điều kiện đối chiếu](phan-tich-quan-ly.md#7-quyết-định-cuối-kỳ-và-điều-kiện-xem-xét-lại)

## Phụ lục · Khi giảng viên hỏi “Em lấy căn cứ ở đâu?”

Ba chỗ dễ cần khi trình bày là Phụ lục G (tr. 43) để tra KPI, K (tr. 79) để xem phép tái kiểm ESG và L (tr. 86) để mở bìa có hạn và ngày giao.

| Muốn kiểm lại | Mở phụ lục |
|---|---|
| Vai trò, ngày giao, nguồn tiền và điều kiện mở rộng | **A** nối sản phẩm với người chịu trách nhiệm. **B** chỉ phép tính ngày và tỷ lệ tài trợ. **C** nêu mẫu số và quy tắc đo trước khi xét nhân rộng. |
| Dữ liệu và mã cho phép tính ESG | **D** hướng dẫn chạy lại. **E** so sánh thứ hạng khi đổi trọng số trên toàn bộ bản xuất. |
| Kết quả và hồ sơ KPI của từng thí điểm | **F** tóm tắt bảy thí điểm. **G** ghi 65 KPI và từng trang nguồn. **H** giải thích vì sao đóng thêm hai trong 25 hồ sơ ban đầu. **I** ghi các phép kiểm công khai và dữ liệu còn cần cho 23 hồ sơ. [Excel tra từng KPI](../FAME_Ma_tran_65_KPI.xlsx) |
| Cách FAME đánh giá và các lần em kiểm tra thêm | **J** đối chiếu năm chiều đánh giá Innovation Pentagon. **K** ghi vòng tái kiểm 100 mã, bằng chứng về trọng số và cách ghép tín hiệu theo mã và ngày. Hai người đã chấm **K01–K06** ở mục 6.6. Vòng kỹ thuật **R1–R6** có một lượt tự kiểm. Tại thời điểm nộp báo cáo, vòng này đang chờ hai phiếu độc lập. [Theo dõi vòng kỹ thuật](../results/pilot5_review.json) |
| Hạn, ngày giao và phiên bản của một báo cáo cụ thể | **L** dẫn trực tiếp tới bìa của 32 báo cáo. Dùng phụ lục này khi cần tính lại số ngày chênh lệch ở Chương 3. |

## Đối chiếu với khung 12 câu hỏi quản lý

- **1–5 · Bối cảnh, mục tiêu, các bên, phạm vi và yêu cầu.** Đọc Chương 1–2, rồi xem mục 6.1 và 6.3 để nối một yêu cầu với tiêu chí đo.
- **6–8 · Phương án, nguồn lực, ngân sách và lịch.** Đọc Chương 3–4. Phần so sánh có số liệu tập trung vào phương án điều phối nhân lực. Muốn quyết định tự xây, mua hay tích hợp toàn bộ giải pháp, còn cần một đánh giá riêng về chi phí và khả năng vận hành.
- **9–11 · Rủi ro, nghiệm thu, vận hành và thay đổi.** Đọc Chương 5–6, mục 3.3 và 7.2. Bài theo được lịch sử phiên bản và một số thay đổi sau phản hồi. Quyền duyệt thay đổi và việc tiếp nhận hỗ trợ sau bàn giao mới có bằng chứng ở từng trường hợp.
- **12 · Quyết định đề xuất.** Đọc mục 7.4–7.5 và phần Kết luận. Khi giải thích một quyết định, em nêu hồ sơ nào đủ căn cứ, hồ sơ nào cần bổ sung, ai có thể cung cấp và khi nào xét lại.
