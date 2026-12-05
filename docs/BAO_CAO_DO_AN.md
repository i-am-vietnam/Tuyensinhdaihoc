---
title: "EduRadar: Thu thập, phân tích mạng và ứng dụng tra cứu điểm chuẩn đại học Việt Nam 2022–2026"
subtitle: "BÁO CÁO ĐỒ ÁN MÔN PHÂN TÍCH MẠNG XÃ HỘI"
lang: vi-VN
---

[Họ tên — MSSV]

[Lớp]

[Giảng viên]

[Ngày nộp]

[[TOC]]

# Bảng đối chiếu yêu cầu đề bài

EduRadar tra cứu điểm chuẩn 2022–2026 từ 94.440 dòng sạch của 294 trường. Đợt đầu thu thập 2024–2026 vào 23/10/2026. Đợt bổ sung thu thập 2022–2023 vào 03/12/2026. Phân tích mạng chính dùng 2024–2026. Mục 3.5 đối chiếu hai năm cũ và trình bày giới hạn về độ phủ phương thức.

Nguồn: `data/eduradar.db`, `data/raw/fetch_log.csv` và `data/clean/quality_report.md`. Nguồn mạng gồm `data/network/summary.csv` và `data/network_2022_2023/summary.csv`.

**Bảng ĐC.1. Đối chiếu các yêu cầu của đề bài.**

| Yêu cầu | Mục báo cáo | Bằng chứng chính |
| --- | --- | --- |
| (1) Chọn chủ đề, lấy được dữ liệu | Chương 1 | 294 trường, 2022–2026. Câu hỏi nghiên cứu và Hình 2.1. |
| (2) Crawl ít nhất 20.000 record; mô tả làm sạch và chuẩn hoá | 2.1–2.6; Phụ lục A–C | 1.535 trang, 100.204 dòng thô và 94.440 dòng sạch. Hình 2.1–2.4. |
| (3) Tính các độ đo SNA | 3.1–3.4; bảng ĐC.2 dưới đây | `summary.csv` đủ bốn mạng × ba năm (G1–G4 đủ độ đo); `metrics/*.csv` không ô trống; Hình 3.1–3.7 |
| (3') Chọn thuật toán áp dụng | 4.1–4.6 | Louvain, Girvan–Newman toàn đồ thị, HITS, PageRank, Adamic–Adar; kiểm chứng theo thời gian và độ nhạy |
| (4) Trực quan và mô phỏng | Chương 5 | NetworkX, Matplotlib, Gephi (ForceAtlas2); phân bố bậc log–log, mạng tương tác; Hình 5.1–5.8 |
| (5) Ứng dụng minh hoạ | Chương 6 | Web https://diemthidaihoc.com; FastAPI; sáu tab; Hình 6.1–6.9; kịch bản demo |

Nguồn: `data/eduradar.db`, `data/raw/fetch_log.csv` và `data/clean/quality_report.md`. Số liệu mạng từ `data/network/summary.csv` và `data/network_2022_2023/summary.csv`.

**Bảng ĐC.2. Đối chiếu riêng từng độ đo bắt buộc và bổ sung.**

| Độ đo | Tiểu mục | Bảng và hình đối chiếu |
| --- | --- | --- |
| Degree centrality và Degree distribution (kèm γ luật lũy thừa) | 3.2.1 | Bảng 3.3–3.6; Hình 3.2–3.7 |
| Betweenness centrality | 3.2.2 | Bảng 3.7–3.8; Hình 5.3 |
| Closeness centrality | 3.2.3 | Bảng 3.9 |
| Eigenvector centrality (có và không trọng số, localization) | 3.2.4 | Bảng 3.10–3.11 |
| PageRank | 3.2.5 | Bảng 3.12; Bảng 4.4; Hình 4.1 |
| HITS hub và authority | 3.2.6 | Bảng 3.13; Bảng 4.4–4.5 |
| Density | 3.2.7 | Bảng 3.14 |
| Average shortest path length | 3.2.8 | Bảng 3.15 |
| Diameter | 3.2.9 | Bảng 3.15 |
| Clustering coefficient và Transitivity | 3.2.10 | Bảng 3.16 |
| Modularity | 3.2.11 | Bảng 3.17; Bảng 4.1–4.3; Hình 5.1–5.2, 5.7–5.8 |
| Thành phần liên thông, LCC, assortativity, reciprocity | 3.2.12 | Bảng 3.18 |

Nguồn: `sna/build.py` cho cách tính; `data/network/summary.csv`, `data/network/metrics/*.csv` cho kết quả; `docs/do_nhay_sna.md` cho độ nhạy. Mỗi tiểu mục 3.2 tách định nghĩa, công thức, cách tính, kết quả và ý nghĩa; bảng toàn bộ chỉ tiêu ba năm ở mục 3.3.

# Trả lời 8 câu hỏi trọng tâm

Mục này trả lời trực tiếp tám câu hỏi về mô hình và dữ liệu; chi tiết ở các chương sau. Định nghĩa đồ thị lấy từ trường `definition` của `data/network/*_2026.json` (cũng là nội dung thẻ “Định nghĩa đồ thị” trên web).

**Câu 1. Đồ thị gì?** Bốn đồ thị, mỗi năm 2024, 2025, 2026 một bản:

| Mạng | Loại đồ thị | Câu hỏi trả lời |
| --- | --- | --- |
| G1 Trường–Ngành | Hai phía (bipartite), vô hướng, có trọng số | Trường mở ngành nào, ngành nào phổ biến |
| G2 Trường–Trường | Chiếu một phía từ G1, vô hướng, có trọng số | Trường nào có danh mục ngành giống nhau |
| G3 Ngành–Ngành | Chiếu một phía từ G1, vô hướng, có trọng số | Ngành nào thường được mở cùng nhau |
| G4 Cạnh tranh | Có hướng Trường → Trường, có trọng số | Trường nào cạnh tranh trực tiếp theo điểm |

**Câu 2. Nút là gì?** G1: trường (292 mã trường trong lát cắt SNA chính; mỗi năm 276–278 trường có dòng đã gán mã ngành) và ngành theo mã 7 số Bộ GD&ĐT (413–421 ngành mỗi năm). G2, G4: trường. G3: ngành. G2, G3, G4 bỏ nút cô lập.

**Câu 3. Cạnh là gì?** G1: trường có ít nhất một dòng điểm chuẩn của ngành trong năm (mọi phương thức). G2: hai trường có Jaccard(tập ngành) ≥ 0,25. G3: hai ngành có Jaccard(tập trường mở ngành) ≥ 0,25. G4: A → B khi ở cùng một ngành, điểm THPT thang 30 cao nhất của B cao hơn A trong khoảng (0; 2] điểm (dòng không cờ).

**Câu 4. Trọng số là gì?** G1: số dòng điểm chuẩn của cặp (trường, ngành), tính mọi phương thức, chương trình, tổ hợp. G2, G3: hệ số Jaccard $|A\cap B|/|A\cup B|$. G4: số ngành thỏa điều kiện cạnh. Năm 2026 các mạng có lần lượt 697/5.046, 250/2.540, 370/1.391, 226/9.215 nút/cạnh (Bảng 3.1–3.2).

**Câu 5. Thu thập dữ liệu thế nào?** Crawler gọi API JSON công khai của Tuyensinh247, một trang cho mỗi trường và năm. Đợt 1 gồm **921 trang** 2024–2026. Đợt 2 gồm **614 trang** 2022–2023. Bảng 2.3 ghi riêng số lượt tải và số dòng từ nhật ký.

**Câu 6. Thời gian lấy dữ liệu?** Nhật ký ghi hai đợt vào **23/10/2026** và **03/12/2026**. Mốc xử lý trong SQLite là **03/12/2026**.

**Câu 7. Làm sạch thế nào?** Từ 100.204 dòng thô còn 94.440 dòng sạch sau lọc điểm, ghép điểm gốc với điểm quy đổi và loại trùng. Có 92.269 dòng có mã ngành (97,70%). Xem Bảng 2.7 và Bảng 2.9.

**Câu 8. Đã tính các độ đo nào?**

| Nhóm | Độ đo | Mạng | Mục |
| --- | --- | --- | --- |
| Quy mô | Số nút, cạnh, mật độ (thường và hai phía), bậc trung bình | G1–G4 | 3.2.7 |
| Trung tâm | Degree, betweenness, closeness, eigenvector (có và không trọng số), PageRank | G1–G4 | 3.2.1–3.2.5 |
| Trung tâm có hướng | HITS hub/authority, bậc vào/ra, cường độ vào | G4 (authority cả G1) | 3.2.6 |
| Liên thông & đường đi | Thành phần (yếu/mạnh), LCC, SCC, đường đi trung bình, đường kính | G1–G4 | 3.2.8–3.2.9, 3.2.12 |
| Phân cụm & cộng đồng | Clustering (Latapy cho G1, có hướng cho G4), transitivity, assortativity, reciprocity, modularity | G1–G4 | 3.2.10–3.2.12 |
| Phân bố bậc | Histogram, CCDF log–log, ước lượng γ luật lũy thừa (MLE, KS) | G1–G4 | 3.2.1 |
| Thuật toán | Louvain, Girvan–Newman toàn đồ thị, Spearman, Adamic–Adar, độ nhạy ARI/NMI | G2–G4 | Chương 4 |

# Chương 1. Chủ đề và mục tiêu

## 1.1. Bối cảnh và lý do chọn đề tài

Thông tin tuyển sinh đại học được công bố theo trường, năm, phương thức xét tuyển, chương trình và tổ hợp. Vì vậy, một mức điểm chỉ có ý nghĩa khi đi cùng đúng bối cảnh. So sánh trực tiếp điểm THPT với điểm đánh giá năng lực, hoặc dùng học phí của một chương trình cho toàn bộ trường, có thể dẫn đến nhận định sai. Đề tài chọn dữ liệu điểm chuẩn công khai vì có cấu trúc lặp theo thời gian, có thể thu thập bằng chương trình và phục vụ nhu cầu tra cứu thực tế.

Góc nhìn SNA bổ sung cho các bảng tra cứu: hai trường có thể giống nhau về danh mục ngành dù nằm ở hai địa phương khác nhau; một ngành có thể nối các khối đào tạo vốn tách biệt; các trường có cùng ngành và mức điểm gần nhau tạo thành một mạng cạnh tranh có hướng. Từ đó, đề tài nghiên cứu một mạng tổ chức và lĩnh vực đào tạo. Các quan hệ là quan hệ được suy ra từ dữ liệu công bố, cần được diễn giải theo quy tắc xây dựng mạng.

## 1.2. Mục tiêu và câu hỏi nghiên cứu

Mục tiêu thứ nhất là tạo một tập dữ liệu đủ lớn và có thể truy nguồn: làm sạch điểm, chuẩn hoá mã ngành, phương thức và tổ hợp, đồng thời giữ thông tin điểm gốc, điểm quy đổi, năm và cờ chất lượng. Mục tiêu thứ hai là áp dụng các độ đo và thuật toán SNA để diễn giải cấu trúc tuyển sinh. Mục tiêu thứ ba là xây dựng một ứng dụng để giảng viên và người dùng có thể kiểm tra kết quả bằng thao tác trực tiếp.

Các câu hỏi nghiên cứu được trả lời ở Chương 7:

1. Trường nào có danh mục ngành giống nhau và tạo thành những cộng đồng đào tạo nào?
2. Ngành nào phổ biến, ngành nào đóng vai trò cầu nối giữa các nhóm ngành?
3. Trường nào nhận nhiều quan hệ cạnh tranh trực tiếp; HITS và PageRank khác nhau như thế nào?
4. Cấu trúc mạng thay đổi ra sao từ 2024 đến 2026, và kết luận nào bền vững khi đổi tham số?
5. Kết quả SNA có thể hỗ trợ tư vấn ngành và tìm lựa chọn tương tự như thế nào?

## 1.3. Phạm vi và sản phẩm

Phạm vi tra cứu gồm 294 mã trường có điểm trong ít nhất một năm thuộc 2022–2026. Nhật ký có tác vụ của 307 trường, gồm 13 trường chưa có dòng điểm trong cả năm năm. Có 498 mã ngành 7 số trên toàn kỳ, trong đó 455 mã xuất hiện ở 2024–2026. Mạng chính và tab Mạng dùng 2024–2026.

Nguồn: `data/eduradar.db`, `data/raw/fetch_log.csv` và `data/clean/quality_report.md`.

Sản phẩm gồm dữ liệu chuẩn hoá trong SQLite, các tệp độ đo và GEXF, các biểu đồ, báo cáo và ứng dụng EduRadar. Bản công khai tại [https://diemthidaihoc.com](https://diemthidaihoc.com) phục vụ tra cứu bằng dữ liệu tĩnh; bản FastAPI phục vụ trực tiếp từ dữ liệu trên máy. Phạm vi này phản ánh mẫu đã thu thập, không được xem là điều tra toàn bộ hệ thống đại học hay xác suất trúng tuyển.


# Chương 2. Thu thập và xử lý dữ liệu

## 2.1. Nguồn dữ liệu và phạm vi thu thập

Bộ dữ liệu của EduRadar V2 được xây dựng để tra cứu điểm chuẩn các năm 2022–2026, tư vấn theo điểm và tạo mạng phục vụ phân tích SNA. Nguồn chính là API công khai của Tuyensinh247; các thông tin bổ trợ gồm danh mục tổ hợp, xếp hạng VNUR 2026, đề án tuyển sinh HOCMAI, học phí và địa bàn của trường. Đây là tập dữ liệu đã thu thập phục vụ đồ án, không đại diện cho toàn bộ cơ sở giáo dục hoặc mọi thông báo tuyển sinh đang tồn tại trên Internet.

Nhật ký ghi ngày tải 23/10/2026 cho đợt đầu và 03/12/2026 cho đợt bổ sung. Cột `universities.updated_on` trong SQLite ghi ngày xử lý 03/12/2026. Các nguồn bổ trợ có mốc cập nhật riêng.

**Bảng 2.1. Danh mục nguồn, cách truy cập và khả năng truy nguyên**

| Nhóm dữ liệu và quy mô | URL hoặc vị trí URL nguồn | Cách truy cập và đơn vị thu thập | Ngày thu thập được ghi nhận | Robots.txt và Content-Signal |
| --- | --- | --- | --- | --- |
| Danh mục trường: 307 trường có tác vụ điểm | `https://diemthi.tuyensinh247.com/api/school/search` | GET API JSON; lọc `level = 2` | Chưa có nhật ký riêng cho request danh mục trong các nguồn kiểm chứng của chương | Crawler hiện có kiểm tra `https://diemthi.tuyensinh247.com/robots.txt`; chưa ghi nhận bản nội dung robots hoặc Content-Signal tại thời điểm tải |
| Điểm chuẩn 2024–2026, 921 trang, 76.726 dòng thô | `https://diemthi.tuyensinh247.com/api/common/cutoff-score?school_id=…&year=…` | GET API JSON theo trường và năm | 23/10/2026, 13:51:00–14:20:33 | Crawler kiểm tra robots.txt |
| Điểm chuẩn 2022–2023, 614 trang, 23.478 dòng thô | `https://diemthi.tuyensinh247.com/api/common/cutoff-score?school_id=…&year=…` | GET API JSON theo trường và năm | 03/12/2026, 17:16:14–17:46:33 | Crawler kiểm tra robots.txt |
| Tổ hợp: 298 mã có tên môn; 400 mã dùng trong điểm | `https://diemthi.tuyensinh247.com/api/common/blocks` | GET API JSON; tách mã tổ hợp, giữ các định nghĩa của nguồn | Chưa ghi nhận ngày riêng trong nguồn kiểm chứng | Chưa ghi nhận bản robots/Content-Signal lịch sử |
| VNUR 2026: 149 mã trường gồm 95 trực tiếp, 54 kế thừa | Các URL `universities.vnur_url`, thí dụ `https://vnur.vn/dai-hoc-bach-khoa-ha-noi/` và `https://vnur.vn/dai-hoc-quoc-gia-ha-noi-3/` | Tra cứu và ánh xạ thủ công qua `vnur_2026.csv`, `vnur_map.csv`; giữ hạng, tên đơn vị và quan hệ kế thừa | Năm bảng xếp hạng là 2026; chưa ghi nhận ngày tải riêng | Chưa ghi nhận trong bộ bằng chứng của chương |
| Đề án HOCMAI | URL bài gốc được giữ trong trường `source_url` của dữ liệu đề án; tài liệu tổng kết không liệt kê toàn bộ URL bài | Đọc dữ liệu bài viết có nội dung HTML, bóc tách theo heading; quyết định ghép trường ở `dean_map.csv` | Chưa ghi nhận ngày tải riêng trong các nguồn kiểm chứng của chương | Chưa ghi nhận bản robots/Content-Signal; không đồng nhất khả năng đọc bài với cấp phép tái sử dụng |
| Học phí bộ đầu: 203 trường có mức | `tuition.source_url` trong SQLite; thí dụ [Đại học Đông Á](https://donga.edu.vn/tuyensinh/ts-chi-tiet/dai-hoc-dong-a-cong-bo-hoc-phi-nam-2026-bac-dai-hoc-chinh-quy-44617), [Báo Nhân Dân](https://nhandan.vn/hoc-phi-dai-hoc-tang-theo-lo-trinh-tu-chu-post978685.html), [Tuyensinhso](https://tuyensinhso.vn/chua-phan-loai/hien-co-gan-120-truong-dai-hoc-cong-bo-hoc-phi-nam-2026-c430564.html) | Tổng hợp thủ công từ website chính thức, báo chí, trang tổng hợp; lưu khoảng học phí và loại bằng chứng | Chưa có mốc tải thống nhất; năm học được giữ riêng theo từng mục | Chưa ghi nhận bản robots/Content-Signal của từng URL |
| Học phí bổ sung | Danh sách nguồn theo từng mục trong `data/manual/hoc_phi_bo_sung_89_truong_20261024.md`; tài liệu tổng kết không chép toàn bộ URL | Nhập ghi chú nghiên cứu thủ công; `tuition_import.py` giữ đơn vị của từng khoản | Tên hồ sơ mang mốc 24/10/2026, không dùng thay ngày truy cập từng URL | Chưa ghi nhận trong bộ bằng chứng của chương |
| Tỉnh/thành: 294 trường trong phạm vi tra cứu, 187 trường có tỉnh trong DB nền | URL trong `universities.province_url`, thí dụ `https://www.is.vnu.edu.vn/`, `https://sao.agu.edu.vn/`, `https://vju.ac.vn/`; kết hợp VNUR, HOCMAI | Đối chiếu địa chỉ trường/phân hiệu; quy về tên tỉnh sau sắp xếp hành chính 2025 | Chưa ghi nhận ngày tải riêng của từng địa chỉ | Chưa ghi nhận trong bộ bằng chứng của chương |
| Danh mục chuẩn hóa tỉnh/thành | [Danh mục tỉnh trên Cổng Chính phủ](https://xaydungchinhsach.chinhphu.vn/bang-danh-muc-va-ma-so-cua-34-tinh-thanh-moi-cac-don-vi-hanh-chinh-cap-xa-moi-11925070418263625.htm) | Tài liệu tham chiếu cho chuẩn hóa tên địa bàn | Chưa ghi nhận ngày truy cập; mốc danh mục 2025 | Chưa ghi nhận trong bộ bằng chứng của chương |

Nguồn: `data/eduradar.db`, `data/raw/fetch_log.csv` và `data/clean/quality_report.md`. Nguồn bổ trợ có dữ liệu riêng được dẫn ở mục 2.5.5–2.5.6.

Bảng 2.1 liệt kê mọi **nhóm nguồn** tham gia hệ thống. Với các nguồn có URL theo từng trường, báo cáo chỉ đưa ví dụ có thể đối chiếu trong SQLite; danh sách đầy đủ phải lấy từ cột URL hoặc hồ sơ thủ công tương ứng. Trong bộ đầu học phí, SQLite có **58 URL phân biệt** cho 203 mã trường, nên số URL không bằng số trường. Script `scripts/report_data_evidence.py` truy vấn toàn bộ URL học phí, URL VNUR và URL địa chỉ đang có trong DB. Các nguồn kiểm chứng được chốt cho chương này không chứa đầy đủ URL bài HOCMAI hoặc URL của 89 mục học phí bổ sung; do đó chưa thể trình bày một danh sách URL hoàn chỉnh đến từng bài cho hai nhóm này. Đây là giới hạn hồ sơ nguồn, không được thay bằng URL tự suy đoán.

Crawler hiện kiểm tra robots trước khi gọi API và dừng nếu `can_fetch` trả về không cho phép. Tuy nhiên, mã chương trình hiện hành chỉ cho biết cách thực hiện, không thay thế bản chụp robots ở ngày thu thập. Nhật ký hiện có không lưu response header hay Content-Signal. Vì vậy, báo cáo ghi **chưa ghi nhận bằng chứng** cho các nội dung này, không kết luận trang cho phép mọi hình thức thu thập hoặc tái sử dụng. Phạm vi sử dụng của đồ án là học tập phi thương mại, có dẫn nguồn khi hiển thị.

**Bảng 2.2. Quy mô các lớp dữ liệu sau xử lý**

| Lớp dữ liệu | Số lượng và cách hiểu |
| --- | --- |
| Danh mục trường API | 307 trường có tác vụ điểm, 294 trường có điểm, 13 trường chưa có điểm |
| Điểm chuẩn | 100.204 dòng thô, 94.440 dòng sạch, 498 mã ngành, 92.269 dòng có mã ngành |
| Tổ hợp | 400 mã đang dùng, 329.391 lượt gắn. Trong 298 mã có tên môn, 256 mã xuất hiện trong dữ liệu điểm |
| VNUR 2026 | 149/294 trường có hạng, gồm 95 hạng trực tiếp và 54 đơn vị kế thừa |
| Đề án HOCMAI | Dữ liệu đề án ghép theo mã trường, xem mục 2.5.5 |
| Học phí bộ đầu | 203 trường: 17 nguồn chính thức, 30 báo chí, 156 trang tổng hợp |
| Học phí bổ sung | Hồ sơ mức tiền, năm học, đơn vị và loại nguồn, xem mục 2.5.6 |
| Học phí hợp hai bộ | Hợp nguồn học phí theo mã trường và giữ mốc thời gian của từng nguồn. Tập dữ liệu điểm hiện gồm 294 trường |
| Địa bàn | SQLite có tỉnh cụ thể cho 187/294 trường. Ứng dụng bổ sung từ đề án HOCMAI |

Nguồn: `data/eduradar.db`, `data/raw/fetch_log.csv` và `data/clean/quality_report.md`.

## 2.2. Kiến trúc và quy trình crawler

Luồng xử lý được giữ đơn giản: `crawler/fetch.py` → `data/raw/` → `pipeline/clean.py` → `data/eduradar.db` → web và `sna/build.py` → `data/network/`. Các quyết định sửa tay đặt tại `data/manual/`, sau đó chạy lại pipeline để tái tạo kết quả; không sửa trực tiếp bảng sạch hoặc DB. Hình 2.1 mô tả luồng này.

![Hình 2.1. Luồng thu thập, làm sạch và sử dụng dữ liệu EduRadar V2](fig/data_flow.png)

Hình 2.1. Luồng thu thập, làm sạch và sử dụng dữ liệu EduRadar V2.

Nguồn: tổng hợp từ cấu trúc xử lý của dự án.

`crawler/fetch.py` sử dụng thư viện chuẩn Python: `urllib.request` gửi HTTP, `urllib.parse` tạo query string, `json` đọc phản hồi, `csv` ghi nhật ký và `urllib.robotparser` kiểm tra robots. Danh mục trường được lấy một lần hoặc đọc lại từ cache. Mỗi trường có một tác vụ điểm cho từng năm thuộc phạm vi của đợt tải. Đoạn mã rút gọn sau phản ánh cách gọi endpoint, không được chạy lại khi lập báo cáo:

```python
data = get_json(
    "/api/common/cutoff-score",
    {"school_id": school["id"], "year": year},
)
rows = data.get("data") or []
out = RAW / "cutoff" / str(year) / f"{school['code']}.json"
```

Phản hồi được giữ cùng đối tượng trường, năm, `fetched_at`, `source_url` và `response`. Địa chỉ `source_url` trỏ tới trang điểm chuẩn của trường trên Tuyensinh247; nó không phải đường dẫn tới quyết định tuyển sinh chính thức. Mỗi tác vụ ghi một dòng vào `fetch_log.csv` với các cột `time`, `school_id`, `code`, `year`, `rows`, `error`. Nhật ký được flush sau mỗi tác vụ để giảm nguy cơ mất dấu khi bị ngắt.

**Bảng 2.3. Kết quả hai đợt tải điểm chuẩn**

| Đợt | Năm tuyển sinh | Ngày tải | Khung giờ | Trang | Lượt | Lỗi | Rỗng | Dòng thô |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Đợt 1 | 2024–2026 | 23/10/2026 | 13:51:00–14:20:33 | 921 | 921 | 0 | 88 | 76.726 |
| Đợt 2 | 2022–2023 | 03/12/2026 | 17:16:14–17:46:33 | 614 | 621 | 7 | 75 | 23.478 |

Nguồn: `data/raw/fetch_log.csv`. Trang đếm theo khóa trường–năm phân biệt. Lượt và lỗi đếm theo dòng nhật ký. Trang rỗng và dòng thô lấy theo lần tải cuối.

Bảng 2.3 thống kê tác vụ điểm chuẩn. Các request danh mục và robots được thực hiện riêng. Bảy lượt có lỗi trong đợt bổ sung đều được tải lại thành công. Nhật ký ghi kết quả theo tác vụ.

Crawler hiện đặt khoảng nghỉ tối thiểu `DELAY = max(1.5, args.delay)` trước request mạng, đồng thời nghỉ `args.delay + random.uniform(0, 0.5)` giữa các tác vụ điểm. Khi lỗi kết nối, timeout hoặc JSON không hợp lệ, `get_json` thử tối đa ba lần, tăng thời gian chờ theo `5 × attempt` giây. Thời điểm log chỉ chính xác đến giây; một số hai mốc liên tiếp chênh một giây không phải bằng chứng rằng thời gian nghỉ thực dưới 1,5 giây. Trong phiên lập báo cáo không chạy crawler, và nguyên tắc vận hành là không crawl khi đang mở web.

Các file đã tồn tại được bỏ qua khi chạy lại; chỉ dùng `--force` khi chủ động tải lại. Tác vụ thất bại vẫn ghi lỗi rồi chuyển sang tác vụ tiếp theo. Nếu API trả `success = false`, phản hồi vẫn được lưu kèm thông báo trong log; khi cần tải lại các trường hợp đã có file phải dùng `--force` có chọn mã/năm. Trang trả mảng rỗng được xem là thiếu dữ liệu ở nguồn, không tạo bản ghi điểm giả. Bảng 2.3 ghi số trang rỗng của từng đợt.

## 2.3. Định nghĩa record và quy mô tập dữ liệu

Một record trong `admissions` là **một mức điểm chuẩn của một chương trình tại một trường, trong một năm, theo một phương thức và phương thức con, với một nhóm tổ hợp và ghi chú như nguồn công bố**, sau khi ghép điểm gốc/quy đổi và loại dòng trùng. Record không phải một thí sinh, một hồ sơ đăng ký hoặc một ngành duy nhất. Cùng `major_code` có thể xuất hiện ở nhiều trường, chương trình và năm; một chương trình có nhiều nhóm tổ hợp hoặc mức điểm khác nhau vẫn có thể tạo nhiều dòng.

Khóa nghiệp vụ dùng khi phát hiện trùng là `(uni_code, year, method, sub_method, program_code, program_name, combos, note)`. Khi loại trùng hoàn toàn, pipeline bổ sung `score` vào khóa này. Các dòng cùng khóa nghiệp vụ nhưng khác điểm được giữ để tránh tự chọn một giá trị không có căn cứ. `id` là số thứ tự sinh lại sau làm sạch, không phải định danh bền vững do API cung cấp.

**Bảng 2.4. Các trường thông tin của một record sạch**

| Nhóm | Cột | Nội dung |
| --- | --- | --- |
| Định danh | `id`, `uni_code`, `year` | Khóa kỹ thuật của lần xuất, mã trường, năm tuyển sinh |
| Phương thức | `method`, `method_name`, `sub_method` | Mã chuẩn, tên hiển thị, phương thức con của nguồn |
| Chương trình | `program_code`, `program_name`, `program_type` | Mã, tên chương trình và loại chương trình suy từ tên/mã |
| Ngành | `major_code`, `match_how` | Mã ngành chuẩn hóa và quy tắc đã gán; có thể chưa gán |
| Tổ hợp | `combos` | Danh sách mã ngăn bởi `;`, đồng thời tách sang `admission_combos` |
| Điểm | `score`, `scale_max`, `score_equiv` | Điểm, thang điểm suy ra, điểm quy đổi nếu ghép được |
| Chất lượng | `note`, `flag` | Ghi chú nguồn và cảnh báo dữ liệu |
| Truy nguyên | `source_url`, `crawled_at` | Trang điểm chuẩn và thời điểm thu thập |

Nguồn: schema và dữ liệu `admissions` trong `data/eduradar.db`; định nghĩa khóa từ `pipeline/clean.py`.

Hình 2.2 thể hiện phễu làm sạch gồm 100.204 dòng thô, 100.103 sau lọc điểm và tên, 95.142 sau ghép điểm gốc/quy đổi và 94.440 sau loại trùng.

![Hình 2.2. Số dòng qua các bước làm sạch](fig/cleaning_funnel.png)

Hình 2.2. Số dòng qua các bước làm sạch.

Nguồn: `data/clean/quality_report.md`.

**Bảng 2.5. Số dòng sạch theo năm và phương thức**

| Phương thức | 2022 | 2023 | 2024 | 2025 | 2026 | Tổng |
| --- | --- | --- | --- | --- | --- | --- |
| THPT | 5.276 | 5.377 | 5.988 | 7.910 | 6.763 | 31.314 |
| HOCBA | 2.909 | 4.202 | 5.539 | 5.227 | 4.518 | 22.395 |
| DGNL_HCM | 1.517 | 2.069 | 2.422 | 2.672 | 3.000 | 11.680 |
| DGNL_HN | 499 | 683 | 1.035 | 1.594 | 2.008 | 5.819 |
| DGTD | 227 | 476 | 712 | 1.021 | 1.306 | 3.742 |
| DGNL_SPT | 0 | 73 | 231 | 803 | 903 | 2.010 |
| KETHOP | 0 | 0 | 1.124 | 1.887 | 7.053 | 10.064 |
| CCQT | 0 | 0 | 512 | 984 | 700 | 2.196 |
| UTXT | 0 | 0 | 670 | 655 | 284 | 1.609 |
| KHAC | 22 | 99 | 357 | 1.481 | 1.652 | 3.611 |
| Dòng sạch | 10.450 | 12.979 | 18.590 | 24.234 | 28.187 | 94.440 |
| Dòng thô từ log | 10.470 | 13.008 | 18.757 | 25.758 | 32.211 | 100.204 |
| Trường có dữ liệu sạch | 269 | 270 | 279 | 278 | 276 | 294 |
| Mã ngành được dùng | 430 | 420 | 413 | 419 | 421 | 498 |
| Có mã ngành | 98,94% | 98,76% | 98,02% | 97,35% | 96,85% | 97,70% |

Nguồn: `data/eduradar.db`, `data/raw/fetch_log.csv` và `data/clean/quality_report.md`. Tổng số trường và ngành đếm theo mã phân biệt.

![Hình 2.3. Phân bố số record theo năm và phương thức](fig/year_method.png)

Hình 2.3. Phân bố số record theo năm và phương thức.

Nguồn: Bảng 2.5.

KETHOP tăng mạnh về số dòng trong năm 2026. Đây là thay đổi về số dòng dữ liệu nguồn sau chuẩn hóa, chưa đủ để kết luận số người sử dụng phương thức hoặc mức độ phổ biến xã hội tăng tương ứng. Số record của trường cũng phụ thuộc việc nguồn tách tổ hợp, phương thức con, chương trình và ghi chú. Do đó, bảng xếp theo số dòng chỉ đo quy mô dữ liệu của trường trong bộ thu thập.

**Bảng 2.6. Mười trường có nhiều record sạch nhất**

| Mã | Tên theo danh mục nguồn | 2022 | 2023 | 2024 | 2025 | 2026 | Tổng |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DTT | Trường Đại Học Tôn Đức Thắng | 258 | 235 | 517 | 598 | 1.139 | 2.747 |
| KHA | Đại Học Kinh Tế Quốc Dân | 78 | 240 | 460 | 529 | 937 | 2.244 |
| HHA | Trường Đại Học Hàng Hải Việt Nam | 79 | 79 | 281 | 868 | 699 | 2.006 |
| SPK | Trường Đại Học Công nghệ Kỹ thuật TP HCM | 228 | 231 | 648 | 526 | 243 | 1.876 |
| DAD | Trường Đại Học Đông Á | 34 | 268 | 214 | 228 | 883 | 1.627 |
| TCT | Đại Học Cần Thơ | 185 | 205 | 309 | 363 | 381 | 1.443 |
| PKA | Đại Học Phenikaa | 143 | 102 | 220 | 320 | 510 | 1.295 |
| NTT | Trường Đại Học Nguyễn Tất Thành | 196 | 208 | 252 | 286 | 341 | 1.283 |
| SPS | Trường Đại Học Sư Phạm TPHCM | 70 | 110 | 133 | 524 | 426 | 1.263 |
| DDT | Đại Học Duy Tân | 186 | 192 | 205 | 290 | 351 | 1.224 |

Nguồn: `data/eduradar.db`, nhóm theo trường và năm, xếp theo tổng số dòng giảm dần.

## 2.4. Các bước làm sạch và xử lý vấn đề dữ liệu

### 2.4.1. Trình tự xử lý và số dòng ảnh hưởng

Pipeline đọc toàn bộ phản hồi đã lưu, gắn thông tin trường, năm, URL và thời điểm thu thập. Nếu trường `year` của dòng thiếu, chương trình dùng năm của file rồi ép về số nguyên. Cột `mark` được ép sang kiểu số; giá trị không chuyển được thành số trở thành thiếu. Các bước tiếp theo được thực hiện theo thứ tự cố định trong Bảng 2.7.

**Bảng 2.7. Nhật ký làm sạch ngày 03/12/2026**

| Bước | Dòng giảm hoặc ghi nhận | Dòng còn lại |
| --- | --- | --- |
| Đọc dữ liệu thô | 100.204 | 100.204 |
| Lọc điểm thiếu hoặc ≤ 0 | −101 | 100.103 |
| Bỏ tên ngành rỗng | −0 | 100.103 |
| Ghép điểm gốc/quy đổi | −4.961 | 95.142 |
| Gán thang điểm và cờ | Giữ dòng | 95.142 |
| Loại trùng hoàn toàn | −702 | 94.440 |
| Mâu thuẫn điểm | 639 dòng giữ lại | 94.440 |
| Gán mã ngành | 92.269 có mã, 2.171 thiếu mã | 94.440 |

Nguồn: `data/eduradar.db`, `data/raw/fetch_log.csv` và `data/clean/quality_report.md`.

### 2.4.2. Điểm số, văn bản và tổ hợp

Việc bỏ 101 dòng điểm không hợp lệ nhằm bảo đảm `score` dùng được cho tra cứu và tính toán. Trái lại, điểm lớn bất thường hoặc thấp nhưng vẫn là số dương không bị tự sửa hoặc xóa: pipeline giữ giá trị và gắn cờ để người dùng nhận biết. Chẳng hạn DB còn dòng KHA, năm 2024, KETHOP, chương trình `EP15` Khoa học dữ liệu có `score = 2600`, thang không xác định, cờ `outlier`. Báo cáo không tự kết luận giá trị đúng phải là 26,00 vì chưa có bằng chứng từ văn bản gốc.

Văn bản được chuẩn Unicode NFC, xóa ký tự thay thế `U+FFFD`, gộp khoảng trắng và bỏ khoảng trắng đầu/cuối. Tên chương trình được bỏ tiền tố đánh số dạng `(1)`, `(2)` ở đầu; mã chương trình được bỏ dấu cách. BKA năm 2022 bỏ hậu tố x/y đứng sau chữ số để nối lịch sử với mã các năm sau. Tên gốc sau làm sạch vẫn được lưu ở `program_name`, tách khỏi khóa so khớp `name_key`. Các nguồn hiện hành không lưu cặp trước/sau của từng ô đã sửa; vì vậy không coi một ví dụ giả định là bằng chứng một dòng raw cụ thể đã xảy ra lỗi này, và không gán số dòng ảnh hưởng riêng cho từng phép biến đổi.

Với tổ hợp, mã được viết hoa, bỏ khoảng trắng và sửa chữ `O` thành số `0` ở phần số của mã. Tổng kết dữ liệu xác nhận các dạng `BO3 → B03`, `BO0 → B00`, `AO1 → A01`. DB xác nhận B03 là “Toán, Ngữ văn, Sinh học”, B00 là “Toán, Hóa học, Sinh học” và A01 là “Toán, Vật lí, Tiếng Anh”. Các mã sau chuẩn hóa được loại lặp trong một record, sắp xếp và nối bằng `;`; bảng `admission_combos` tách mỗi cặp `(admission_id, combo)` để truy vấn. Quy tắc này tạo **329.391 lượt gắn** trong bảng tổ hợp.

Trong 400 mã đang dùng, 256 mã có tên môn và 144 mã thiếu định nghĩa. Pipeline giữ các mã như K02, R22 và NL. Nội dung tổ hợp dạng văn bản chưa tách được còn trong JSON thô. `data/clean/quality_report.md` ghi số dòng bị ảnh hưởng của hai năm cũ.

### 2.4.3. Ghép điểm gốc và điểm quy đổi

Nguồn có thể trả hai biểu diễn điểm cho một chương trình. Theo cách dùng của pipeline, `is_converted_score == 1` là dòng điểm gốc; các giá trị khác, kể cả thiếu hoặc giá trị bất thường, được đưa về nhánh còn lại. Dòng nhánh còn lại có khóa ghép trùng với dòng gốc được chuyển thành `score_equiv`; nếu không có cặp gốc thì vẫn giữ làm dòng đơn. Khóa ghép gồm trường, năm, phương thức, phương thức con, mã/tên chương trình và nhóm tổ hợp, **không gồm ghi chú**. Điều này cần được lưu ý vì hai dòng khác ghi chú vẫn có thể được coi là một cặp.

Nhờ ghép, số dòng giảm 4.961; trong bảng cuối có **4.940 dòng** mang `score_equiv`. Hai số không nhất thiết bằng nhau vì sau đó còn bước loại trùng, và một khóa ghép có thể có nhiều biểu diễn quy đổi. Mã hiện hành loại trùng theo khóa ghép trong bảng quy đổi trước khi merge; khi có nhiều điểm quy đổi cho cùng khóa, chỉ giữ dòng đầu tiên. Đây là giới hạn của cách ghép hiện tại, cần thận trọng nếu dùng điểm quy đổi cho phân tích sâu.

Báo cáo làm sạch trước đây ghi nhận trường hợp bất thường `is_converted_score = 26` ở SP2, năm 2026, Sư phạm Khoa học tự nhiên và đã sửa điều kiện phân nhánh để mọi giá trị khác 1 không bị bỏ âm thầm. Con số “ba dòng raw” trong ghi chép lịch sử chưa được tái kiểm ở đây vì phạm vi bằng chứng không bao gồm nội dung raw điểm. Bằng chứng hiện tại trong DB là chương trình `7140247`, năm 2026 có hai dòng KHAC: `score = 21,27` và `19,69`, đều mang `score_equiv = 25,57`, cùng một dòng THPT có `score = 25,57`. Không được hiểu ba dòng kết quả này là ba dòng raw bất thường, hoặc suy ra mỗi dòng raw bất thường đều trở thành một record sạch độc lập.

### 2.4.4. Dòng trùng và dòng mâu thuẫn

Sau ghép, 702 dòng trùng khóa và cùng điểm được bỏ. Việc bỏ trùng không dựa riêng vào mã ngành vì như vậy sẽ làm mất các chương trình, phương thức hoặc nhóm tổ hợp có ý nghĩa khác nhau. Với cùng khóa nhưng khác điểm, pipeline giữ toàn bộ 639 dòng liên quan và xuất danh sách vào `data/interim/conflicts.csv`. Số này đếm dòng tham gia mâu thuẫn, không phải số cặp và cũng không phải số trường sai dữ liệu.

Ví dụ kiểm chứng được trong DB là hai dòng KHAC của SP2 nêu trên: trường, năm, phương thức, mã/tên chương trình, nhóm tổ hợp và ghi chú giống nhau, nhưng điểm lần lượt 21,27 và 19,69. Pipeline không tự chọn số cao hơn hoặc lấy trung bình vì đó là quyết định cần thông tin nguồn bổ sung. Các dòng này có thể vẫn không mang `flag`, do kiểm tra trùng khóa được lưu riêng với bộ cờ về thang/giá trị điểm.

## 2.5. Chuẩn hóa và bổ sung thông tin phục vụ phân tích

### 2.5.1. Phương thức và thang điểm

**Bảng 2.8. Ánh xạ phương thức của nguồn sang mã sử dụng trong hệ thống**

| `mark_type` nguồn | Mã chuẩn | Tên hiển thị | Thang mặc định |
| --- | --- | --- | ---: |
| 1 | THPT | Điểm thi THPT | 30 |
| 2 | DGNL_HCM | ĐGNL ĐHQG-HCM (V-ACT) | 1.200 |
| 3 | HOCBA | Học bạ | 30 |
| 5 | DGNL_HN | ĐGNL ĐHQG-HN (HSA) | 150 |
| 6 | DGTD | Đánh giá tư duy (TSA) | 100 |
| 7 | DGNL_SPT | ĐGNL ĐHSP HN (SPT) | 30 |
| 10 | KETHOP | Xét tuyển kết hợp | Suy từ giá trị |
| 12 | CCQT | Chứng chỉ quốc tế | Suy từ giá trị |
| 11 | UTXT | Ưu tiên / xét tuyển thẳng | Suy từ giá trị |
| 4, 8, 9 và mã chưa nhận diện | KHAC | Khác | Suy từ giá trị |

Nguồn: bảng `METHODS` trong `pipeline/clean.py`; mã thực sự xuất hiện và số dòng sau chuẩn hóa tại Bảng 2.5 được kiểm chứng bằng SQLite.

Pipeline dùng thang mặc định theo phương thức hoặc suy thang từ giá trị. Riêng 2022–2023, V-ACT, HSA và TSA có điểm dương không quá 30 được gán thang 30 và cờ `quy_doi_suy_luan`. Học bạ có điểm dương không quá 10 được gán thang 10. Dòng THPT 193 điểm của XDA năm 2023 mang cờ `outlier`, cùng nhóm cờ với điểm vượt miền. Giá trị `score_equiv` đến từ biểu diễn nguồn.

Hai ví dụ trong DB cho thấy giới hạn của suy thang. NTS, học bạ 2024, `KDQS2.1`, có điểm 31 được gán thang 40 và cờ `thang_khac_30`, trong khi cùng chương trình còn điểm 30 và 29 ở thang 30. Không đủ bằng chứng xác định 31 là thang 40 hay điểm có cộng ưu tiên. DDT, năm 2026, KHAC, `7510205_11`, có điểm 225 được gán thang 1.200 do không có thang 300 trong tập ứng viên. Đây là kết quả thuật toán, không phải nguồn xác nhận rằng bài thi tương ứng dùng thang 1.200.

### 2.5.2. Chuẩn hóa mã ngành

Danh mục ngành được dựng từ chính dữ liệu điểm: lấy tiền tố bảy chữ số bắt đầu bằng 7 trong mã chương trình, chọn tên phổ biến nhất cho từng mã, ưu tiên các dòng loại CHUAN. Do vậy, thuật ngữ “mã ngành chuẩn hóa” trong báo cáo chỉ nói về danh mục thống nhất nội bộ; chưa thể coi đây là danh mục chính thức đã đối chiếu toàn bộ với Bộ GD&ĐT.

Với dòng chưa nhận diện được mã bảy số, pipeline tạo `name_key` bằng cách bỏ dấu, viết thường, bỏ phần trong ngoặc và một số từ chỉ chương trình, gộp dấu cách. Các từ như “quốc tế” hoặc “tiếng Anh” không bị xóa như những từ đơn lẻ không có nghĩa; tuy nhiên một số cụm mô tả chương trình đã quy định trong biểu thức chuẩn hóa vẫn có thể bị loại. Việc giữ nội dung phân biệt ngành giúp tránh gộp “Kinh doanh quốc tế” vào một ngành kinh doanh khác chỉ vì cùng có phần tên chung.

Thứ tự thực hiện là **`ma_7_so` → sửa mã nguồn (`doi_ma_nguon`/`bo_ma_nguon`) → `thu_cong` → `ten_khop` → `dau_ten_chuan` → `ten_gan_dung` → `chua_ten_chuan`**, dừng ở quy tắc khớp đầu tiên; cuối cùng `ten_tu_ma` thay tên chương trình chỉ gồm chữ số bằng tên ngành chuẩn. Dòng `ma:<mã>` hoặc `ma:<mã>@<TRƯỜNG>` trong `data/manual/major_map.csv` đổi (`doi_ma_nguon`) hoặc bỏ (`bo_ma_nguon`, giá trị `-`) mã 7 số mà nguồn ghi sai. `thu_cong_bo` là nhánh của bước thủ công theo tên: dấu `-` yêu cầu để trống mã, ngăn những phép gán tự động chưa đáng tin. Các số liệu và tỉ lệ ở Bảng 2.9 lấy trực tiếp từ DB, tính trên mẫu số 94.440 và làm tròn hai chữ số thập phân.

**Bảng 2.9. Kết quả gán mã ngành theo quy tắc**

| Thứ tự | Cách gán | Quy tắc | Số dòng | Tỉ lệ |
| --- | --- | --- | ---: | ---: |
| 1 | `ma_7_so` | Dùng tiền tố `7\d{6}` của mã chương trình | 76.932 | 81,46% |
| 1a | `doi_ma_nguon` | Mã nguồn ghi sai, đổi theo dòng `ma:<mã>` của bảng map | 5 | 0,01% |
| 1b | `bo_ma_nguon` | Mã nguồn ghi sai, bỏ theo dòng `ma:<mã>` có giá trị `-` | 212 | 0,22% |
| 2 | `thu_cong` | Tra `name_key` trong bảng map thủ công | 2.363 | 2,50% |
| 2b | `thu_cong_bo` | Chủ động để trống mã theo dấu `-` | 71 | 0,08% |
| 3 | `ten_khop` | Khớp `name_key` với tên đã biết mã | 11.282 | 11,95% |
| 4 | `dau_ten_chuan` | Bắt đầu bằng tên chuẩn có ít nhất hai từ | 1.434 | 1,52% |
| 5 | `ten_gan_dung` | `difflib` có độ giống tối thiểu 0,9 | 111 | 0,12% |
| 6 | `chua_ten_chuan` | Chứa cụm tên chuẩn, đủ điều kiện và chiếm ít nhất 60% số từ cốt lõi | 127 | 0,13% |
| 7 | `ten_tu_ma` | Tên chương trình chỉ là mã số, thay bằng tên ngành chuẩn | 15 | 0,02% |
| — | Chưa khớp | Không có kết quả từ các quy tắc trên | 1.888 | 2,00% |
|  | **Có mã** | Không tính `bo_ma_nguon`, `thu_cong_bo` và chưa khớp | 92.269 | 97,70% |
|  | **Chưa có mã** | Gồm dòng chưa khớp và các nhánh chủ động bỏ mã | 2.171 | 2,30% |

Nguồn: `SELECT match_how, COUNT(*) FROM admissions GROUP BY match_how` và kiểm tra `major_code` trong `data/eduradar.db`; mô tả quy tắc từ `pipeline/clean.py`. Các tỉ lệ thành phần có thể không cộng đúng 100,00% do làm tròn.

![Hình 2.4. Cơ cấu các cách gán mã ngành](fig/mapping_share.png)

Hình 2.4. Cơ cấu các cách gán mã ngành.

Nguồn: Bảng 2.9.

**Bảng 2.10. Ví dụ có thể truy vấn trong dữ liệu sạch cho từng cách gán**

| Cách gán | Trường / mã chương trình | Tên chương trình đang lưu | Kết quả |
| --- | --- | --- | --- |
| `ma_7_so` | ANH / `7480201_Nam` | Ngành Công nghệ thông tin | `7480201` — Công nghệ thông tin |
| `thu_cong` | BKA / `ET-LUH` | Điện tử - Viễn thông - ĐH Leibniz Hannover (CHLB Đức) | `7520207` — Kỹ thuật điện tử - viễn thông |
| `thu_cong_bo` | BKA / `MS5` | Kỹ thuật in | Để trống mã |
| `ten_khop` | ANH / `DS7480201` | Công nghệ thông tin (Hệ dân sự) | `7480201` — Công nghệ thông tin |
| `dau_ten_chuan` | BKA / `ET-E16` | Truyền thông số và Kỹ thuật đa phương tiện (CT tiên tiến) | `7320111` — Truyền thông số |
| `ten_gan_dung` | BKA / `CH-E11` | Kỹ thuật Hóa dược (CT tiên tiến) | `7520301` — Kỹ thuật hóa học |
| `chua_ten_chuan` | BKA / `IT1` | CNTT: Khoa học Máy tính | `7480101` — Khoa học máy tính |
| Chưa khớp | BKA / `BF-E19` | Kỹ thuật sinh học (CT tiên tiến) | Để trống mã |

Nguồn: truy vấn `admissions` LEFT JOIN `majors` trong `data/eduradar.db`. Đây là ví dụ quy tắc trên các giá trị sạch có chứng thực, không phải cặp chụp raw trước/sau và không phải kết luận mọi phép map đều chính xác.

Lỗi đã được sửa trong cách dựng từ điển tên là chọn **mã xuất hiện trội** thay cho mã gặp đầu tiên. Nếu nhiều mã dùng cùng một tên, `key_to_code` đếm lượt xuất hiện của cặp tên–mã; khi dựng tên danh mục và cụm từ chuẩn, hàm `dominant` ưu tiên mã có nhiều dòng sử dụng. Ví dụ DB đồng thời có `7310120` và `7340120` mang tên Kinh doanh quốc tế; `7340002` và `7340101` cùng mang tên Quản trị kinh doanh. Quy tắc đa số giảm sự phụ thuộc thứ tự đọc dữ liệu, nhưng không xác thực được mã ít gặp là sai hay mã trội là mã pháp lý đúng. Những trường hợp bất định cần sửa qua `data/manual/major_map.csv`.

Khớp gần đúng có thể gộp tên chuyên biệt vào một ngành rộng hơn. Tỉ lệ 97,70% đo độ phủ gán mã. Còn 2.171 dòng chưa có mã, gồm các nhánh chủ động bỏ và dòng chưa khớp. Tham chiếu map ngành cho 2024–2026 lấy từ lát cắt đã chốt.

### 2.5.3. Loại chương trình và địa bàn

Loại chương trình được nhận diện trên tên cộng mã sau bỏ dấu, theo thứ tự: tiên tiến, chất lượng cao, liên kết, tiếng Anh, phân hiệu/cơ sở, tài năng; không khớp thì gán CHUAN. Mỗi record chỉ nhận một nhãn theo quy tắc đầu tiên khớp. Vì tên chương trình có thể đồng thời chứa nhiều đặc điểm, nhãn này là phân loại tiện ích cho bộ lọc, không phải phân loại chương trình đã được trường xác nhận đầy đủ.

**Bảng 2.11. Số dòng theo loại chương trình**

| Nhãn | Số dòng |
| --- | --- |
| CHUAN | 84.268 |
| TIENG_ANH | 3.498 |
| CLC | 2.051 |
| LIEN_KET | 1.805 |
| TIEN_TIEN | 1.433 |
| PHAN_HIEU | 1.247 |
| TAI_NANG | 138 |
| Tổng | 94.440 |

Nguồn: `data/eduradar.db`, `data/raw/fetch_log.csv` và `data/clean/quality_report.md`.

Địa bàn được gán theo địa chỉ trường hoặc phân hiệu cụ thể; không lấy tỉnh đại học mẹ áp cho mọi thành viên. Các địa chỉ cũ được chuẩn hóa về tên sau sắp xếp năm 2025. Theo tổng kết, VJU/QHQ/QHY thuộc Hà Nội, QSA thuộc An Giang; phân hiệu ĐHTN tại Hà Giang được quy về Tuyên Quang, phân hiệu ĐH Đà Nẵng tại Kon Tum về Quảng Ngãi, phân hiệu ĐHQG-HCM tại Bến Tre về Vĩnh Long. Với một mã có nhiều cơ sở, bộ lọc chỉ biểu diễn một tỉnh theo địa chỉ chính đã đối chiếu; dữ liệu không mô tả đầy đủ mạng lưới cơ sở.

SQLite có tỉnh cụ thể cho 187 trường. Ứng dụng bổ sung địa bàn từ đề án HOCMAI. DNV và DVX được cập nhật tỉnh từ bảng địa bàn thủ công.

### 2.5.4. VNUR 2026 và quan hệ kế thừa

Hạng VNUR được nhập thủ công và ghép theo mã trường. Pipeline kiểm tra mã trường có trong danh mục và không được gán hai hạng cho cùng một mã. Các trường có ghi chú bắt đầu bằng “thuộc …” được đánh dấu quan hệ kế thừa, lưu tên đại học mẹ ở `vnur_parent`. Có **95 trường có hạng trực tiếp, 54 đơn vị kế thừa**, tổng cộng 149/294 trường, tương ứng 50,68%.

Hạng kế thừa chỉ là thông tin tham khảo theo đơn vị mẹ; không được diễn giải rằng VNUR đã xếp hạng riêng từng phân hiệu hoặc trường thành viên. Trên giao diện phải giữ nhãn tên đại học mẹ. Hạng VNUR 2026 được dùng tham khảo cho cả ba năm của bộ điểm, nên không phù hợp để suy luận thứ hạng trường đã thay đổi thế nào từ 2024 đến 2026.

### 2.5.5. Đề án HOCMAI: bóc tách HTML theo heading

`pipeline/dean.py` dùng BeautifulSoup đọc phần HTML trong nội dung bài, bỏ `style`, `script`, `noscript` và các bảng danh sách ngành. Bộ trích xuất duyệt H2/H3/H4 cùng đoạn văn, mục danh sách và hàng bảng; H2 xác định nhóm phương thức hoặc thời gian/hồ sơ, H3 tạo từng phương thức, H4 định hướng các trường như đối tượng, điều kiện, chỉ tiêu, điểm cộng và quy tắc. Các đoạn được tách thành dữ kiện ngắn, loại lặp; dữ kiện xuất hiện ở nhiều phương thức được đưa sang phần dùng chung. Thời gian và hồ sơ chỉ được hiển thị khi nội dung nguồn có căn cứ.

Kết quả có **267/292 trường trong tổng kết bộ bổ trợ 2024–2026** có đề án. Trong 271 bài nguồn, 268 bài ghép vào 267 mã trường, tức có một mã nhận hai bài; ba bài ngoài danh mục điểm được để chưa ghép. Dữ liệu có 1.190 mục phương thức và 8.208 gạch đầu dòng dữ kiện, không phải 8.208 thông báo độc lập. Quyết định ghép bài với mã trường nằm ở `data/manual/dean_map.csv`; đầu ra chỉ giữ dữ kiện cấu trúc và URL bài gốc.

Có **91 bài** mà năm ở tiêu đề khác năm trong H2 phương thức. Bộ xử lý giữ cả `year` và `methods_year`, đồng thời ghi chú để người đọc thấy sự khác biệt; không đổi mọi đề án cũ thành năm 2026 chỉ vì bài xuất hiện trong trang tổng hợp hiện tại. Đây là giới hạn về tính đồng nhất thời gian của nguồn, không được giải quyết bằng cách ghi đè năm.

### 2.5.6. Học phí hai tầng, đơn vị và mức độ bằng chứng

Học phí được trình bày thành hai bộ có cách biểu diễn khác nhau. Bộ đầu có 203 trường, lưu khoảng triệu đồng/năm và ghi rõ các trường hợp ước tính quy đổi. Bộ bổ sung có 89 trường, giữ nguyên đơn vị theo nguồn: đồng/tín chỉ, học kỳ, tháng, năm, toàn khóa hoặc từng khoản thu; không tự nhân chia về học phí năm. Hai bộ không trùng mã nên độ phủ hợp không bị đếm hai lần.

**Bảng 2.12. Học phí theo loại bằng chứng và bộ dữ liệu**

| Loại bằng chứng | Bộ đầu | Bộ bổ sung | Tổng mã trường |
| --- | ---: | ---: | ---: |
| Nguồn chính thức | 17 | 53 | 70 |
| Văn bản chính thức, bản lưu bên thứ ba | 0 | 4 | 4 |
| Báo chí | 30 | 0 | 30 |
| Trang tổng hợp | 156 | 0 | 156 |
| Tham khảo thứ cấp trong bộ bổ sung | 0 | 25 | 25 |
| Chưa xác minh được mức tiền | 0 | 7 | 7 |
| **Tổng mã trường được lập mục** | **203** | **89** | **292** |
| **Có mức tiền tham khảo** | **203** | **82** | **285** |

Nguồn: `docs/TONG_KET_DU_LIEU.md`; bộ đầu đối chiếu bảng `tuition` trong `data/eduradar.db`.

`tuition_import.py` nhận diện số tiền cùng đơn vị, tách mức theo nhóm ngành/chương trình khi đủ thông tin và giữ câu giới hạn. Các mức không rõ đơn vị không được tùy ý coi là triệu đồng/năm. Mỗi mục cần giữ nguồn, năm học, khóa, phạm vi áp dụng, học bổng hoặc điều kiện thanh toán nếu có. Loại nguồn chính thức hay thứ cấp mô tả xuất xứ bằng chứng, không bảo đảm mọi mức đều áp dụng cho mọi sinh viên năm 2026.

Theo tổng kết, đã ghi overrides cho đủ **32 mục** trong `data/manual/tuition_extra_overrides.json`, dựa trên phần Mức học phí và Giới hạn của hồ sơ nhập. Sau import còn 0 mục trong danh sách cần xem tay; điều này chỉ nói danh sách chờ của importer đã được xử lý. Vẫn còn 13 mục khác chưa tách được bảng theo ngành nên giữ tóm tắt. Không được coi “0 cần xem tay” là học phí đã đầy đủ hoặc đã xác minh hết ở nguồn chính thức.

Các ví dụ có bằng chứng trong tổng kết minh họa lý do phải giữ đơn vị và giới hạn: HHA giữ “gần 700.000 đồng/tín chỉ” và tách chương trình tiếng Việt/Anh; KTA, DVB, TDB giữ đơn vị riêng cho từng dòng để không cộng hoặc nhân hai cách thu; NTS chỉ gán đơn vị năm cho mức tiêu chuẩn 28–32 triệu đồng/năm, các khoảng viết tắt thiếu đơn vị được ghi rõ chưa có đơn vị trong nguồn; SIU ghi biểu phí đã bao gồm ưu đãi học bổng và giảm theo cách thanh toán. Không dùng một mức i-Hons của bảng chung FTU làm trần cho mọi chương trình tại NTS.

Bảy mã **DBH, DKT, DNB, HFH, NHP, NLG, SDU** chưa xác minh được mức tiền. Các mục này giữ thông báo giới hạn và không hiển thị số tiền. Độ phủ học phí có mức là **285/292 trường trong tổng kết bộ bổ trợ 2024–2026**, không đồng nghĩa 97,60% trường đã có học phí chính thức 2026 theo cùng một đơn vị.

## 2.6. Đánh giá chất lượng, độ phủ và giới hạn

### 2.6.1. Cờ chất lượng và độ phủ theo trường–năm

**Bảng 2.13. Cờ chất lượng trong bảng điểm sạch**

| Cờ | Ý nghĩa | Số dòng |
| --- | --- | --- |
| Rỗng (ok) | Dòng không có cờ | 90.515 |
| thang_khac_30 | THPT hoặc học bạ có thang khác 30 | 2.344 |
| quy_doi_suy_luan | V-ACT, HSA hoặc TSA năm cũ gán thang 30 | 1.565 |
| diem_thap_bat_thuong | THPT dưới 12 điểm | 9 |
| outlier | Điểm vượt miền hoặc trường hợp XDA nêu ở mục 2.5.1 | 7 |
| Tổng |  | 94.440 |

Nguồn: `data/eduradar.db`, `data/raw/fetch_log.csv` và `data/clean/quality_report.md`.

Trong lát cắt 2024–2026, ba điểm THPT thấp là DNC/2024, Kỹ thuật y sinh và Kiến trúc, cùng 6 điểm; GNT/2024, Diễn viên Kịch - Điện ảnh liên thông, 5 điểm. Hai outlier của lát cắt này là KHA/2024/KETHOP/EP15 với 2.600 điểm và PKA/2025/HOCBA/FBE8 với 2.333 điểm. Các dòng này vẫn được giữ để người dùng thấy giá trị nguồn; cần lọc cờ khi tạo tập phân tích yêu cầu điểm tin cậy hơn. Cờ rỗng chỉ cho biết dòng không thuộc quy tắc gắn cờ.

**Bảng 2.14. Độ phủ điểm theo năm và tính liên tục của trường**

| Chỉ tiêu | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | --- | --- | --- | --- |
| Trường có ít nhất một record | 269 | 270 | 279 | 278 | 276 |
| Trường thiếu so với tập có điểm | 25 | 24 | 15 | 16 | 18 |
| Trang rỗng ở lần tải cuối | 38 | 37 | 28 | 29 | 31 |
| Số record sạch | 10.450 | 12.979 | 18.590 | 24.234 | 28.187 |

Nguồn: `data/eduradar.db`, `data/raw/fetch_log.csv` và `data/clean/quality_report.md`. Có 244/294 trường có dữ liệu cả năm năm.

**Bảng 2.15. Độ phủ các lớp thông tin bổ trợ**

| Lớp thông tin | Độ phủ | Điều kiện diễn giải |
| --- | --- | --- |
| Gán mã ngành | 92.269/94.440 dòng = 97,70% | Độ phủ gán mã |
| Học phí bộ đầu trong SQLite | 203 trường | Học phí bổ sung và giới hạn đơn vị ở mục 2.5.6 |
| VNUR | 149/294 trường | Gồm hạng trực tiếp và kế thừa |
| Tỉnh trong DB nền | 187/294 trường | Web bổ sung địa bàn từ đề án |
| Tổ hợp có tên môn | 256/400 mã | Giữ mã thiếu tên môn |

Nguồn: `data/eduradar.db` cho tập trường, mã ngành, hạng, tỉnh và tổ hợp. Hồ sơ về đề án và học phí dẫn tại mục 2.5.5–2.5.6.

Lược đồ SQLite hiện có bốn bảng lõi `universities`, `majors`, `admissions`, `admission_combos`, cùng hai bảng tra cứu/bổ trợ `combos`, `tuition`. Việc mô tả bốn bảng lõi không có nghĩa file DB chỉ chứa bốn bảng. Đề án và học phí bổ sung được xuất ở lớp JSON riêng của pipeline. Tương tự, độ phủ tỉnh 100% trong tổng kết là kết quả hợp cuối; nếu chỉ cấp DB nền cho một phép phân tích khác thì vẫn phải xử lý 107 mã chưa có địa bàn tại đó.

### 2.6.2. Kiểm chứng 20 dòng và các giới hạn còn lại

Hồ sơ kiểm chứng trước đây đề xuất chọn 20 dòng, phân tầng hai dòng cho mỗi trong mười phương thức và dùng seed 42. Tuy nhiên kết quả số dòng khớp trong báo cáo làm sạch vẫn để **\_\_/20**; các nguồn kiểm chứng được chốt cho chương này chưa cung cấp kết quả đối chiếu hoàn tất với trang nguồn. Vì vậy, báo cáo **chưa công bố tỉ lệ chính xác của mẫu 20 dòng**, không tự điền 20/20. Đếm số record, tính độ phủ và kiểm tra quy tắc trong DB là kiểm chứng tính nhất quán nội bộ; chúng không thay cho việc xác minh giá trị với thông báo tuyển sinh gốc.

Các giới hạn chính gồm: (i) phụ thuộc một trang tổng hợp cho điểm chuẩn, có thể kế thừa thiếu hoặc sai từ nguồn; (ii) thang điểm một phần là suy luận từ giá trị, chưa bao quát mọi bài thi; (iii) 639 dòng cùng khóa khác điểm chưa được phân xử; (iv) danh mục ngành dựng từ dữ liệu có mã đồng tên, và các phép map tên chưa đo độ chính xác riêng; (v) 2.171 dòng chưa gán mã sẽ không tạo quan hệ trường–ngành ở bước cần mã ngành; (vi) thiếu trường–năm làm thay đổi tập nút giữa các năm; (vii) học phí, đề án và VNUR không đồng nhất về mốc thời gian hoặc phạm vi; (viii) chưa có hồ sơ URL/ngày truy cập đầy đủ đến từng bài cho mọi nguồn bổ trợ trong bộ bằng chứng của chương.

Tập tra cứu có **94.440 dòng sạch, 294 trường và 498 mã ngành**, với 97,70% dòng có mã. Mạng chính 2024–2026 dùng lát cắt có 455 mã ngành.


# Chương 3. Mô hình mạng và các độ đo SNA

## 3.1. Xây dựng bốn mạng trường – ngành

Đầu vào là các dòng `admissions` đã có `major_code` (69.112/71.011 dòng, 97,33%), tách theo năm 2024, 2025, 2026. Dòng chưa có mã ngành không tham gia mạng. Định nghĩa dưới đây lấy từ trường `definition` mà `sna/build.py` ghi vào `data/network/<mạng>_2026.json`; web hiển thị đúng nội dung này trong thẻ “Định nghĩa đồ thị”.

**Bảng 3.1. Định nghĩa bốn mạng**

| Mạng | Loại đồ thị | Nút | Cạnh | Trọng số | Ngưỡng / tham số | Nút / cạnh 2026 |
| --- | --- | --- | --- | --- | --- | --- |
| G1 Trường–Ngành | Hai phía (bipartite), vô hướng, có trọng số | Trường (hình tròn) và ngành theo mã 7 số Bộ GD&ĐT (hình kim cương) | Trường có điểm chuẩn của ngành đó trong năm | Số dòng điểm chuẩn của cặp (trường, ngành), tính mọi phương thức, chương trình, tổ hợp | Chỉ dùng dòng đã có mã ngành 7 số | 697 / 5.046 |
| G2 Trường–Trường | Chiếu một phía Trường–Trường từ G1, vô hướng, có trọng số | Trường | Nối 2 nút khi Jaccard(tập ngành của 2 trường) ≥ 0,25 | Hệ số Jaccard = \|giao\| / \|hợp\| | Ngưỡng Jaccard 0,25; bỏ nút cô lập (không có cạnh) | 250 / 2.540 |
| G3 Ngành–Ngành | Chiếu một phía Ngành–Ngành từ G1, vô hướng, có trọng số | Ngành (mã 7 số) | Nối 2 nút khi Jaccard(tập trường mở 2 ngành) ≥ 0,25 | Hệ số Jaccard = \|giao\| / \|hợp\| | Ngưỡng Jaccard 0,25; bỏ nút cô lập (không có cạnh) | 370 / 1.391 |
| G4 Cạnh tranh | Có hướng Trường → Trường, có trọng số | Trường có điểm chuẩn THPT thang 30 | A → B khi cùng một ngành, điểm B cao hơn A trong khoảng (0; 2] điểm | Số ngành thỏa điều kiện | Chỉ phương thức THPT thang 30, dòng không gắn cờ; lấy điểm cao nhất của trường cho mỗi ngành; khoảng điểm 2; bỏ nút cô lập | 226 / 9.215 |

*Nguồn: `data/network/*_2026.json`, trường `definition`; số nút/cạnh từ `data/network/summary.csv`.*

**G1** là đồ thị hai phía $G_1=(U\cup M,E)$, trọng số $w_{um}$ là số dòng điểm của cặp trường–ngành. **G2/G3** là phép chiếu một phía của G1 với hệ số Jaccard

$$J(a,b)=\frac{|N(a)\cap N(b)|}{|N(a)\cup N(b)|},$$

trong đó $N(a)$ là tập ngành của trường $a$ (G2) hoặc tập trường mở ngành $a$ (G3); giữ cạnh khi $J\ge0{,}25$. **G4** có cạnh $A\to B$ với trọng số

$$w_{AB}=\sum_m\mathbf1\{0<s_{B,m}-s_{A,m}\le2\},$$

với $s_{X,m}$ là điểm THPT thang 30 cao nhất (dòng không cờ) của trường $X$ ở ngành $m$. Cạnh G4 biểu diễn khả năng lựa chọn gần nhau theo điểm trong mô hình, không phải hành vi chuyển nguyện vọng đã quan sát. Hai tham số 0,25 và 2 được kiểm độ nhạy ở mục 4.5.

![Hình 3.1. Minh họa G1 và hai phép chiếu Jaccard](fig/projection.png)

*Hình 3.1. Nguyên lý chiếu mạng hai phía. Nguồn phương pháp: `sna/build.py`, hàm `g1_bipartite`, `jaccard_projection`, `g4_competition`.*

**Bảng 3.2. Quy mô bốn mạng qua ba năm**

| Mạng | Năm | Số đỉnh | Số cạnh | Đỉnh là |
| --- | --- | --- | --- | --- |
| G1 Trường–Ngành | 2024 | 689 | 4.429 | 276 trường + 413 ngành |
| G2 Trường–Trường | 2024 | 249 | 2.581 | trường |
| G3 Ngành–Ngành | 2024 | 374 | 1.316 | ngành |
| G4 Cạnh tranh | 2024 | 259 | 10.542 | trường |
| G1 Trường–Ngành | 2025 | 697 | 4.662 | 278 trường + 419 ngành |
| G2 Trường–Trường | 2025 | 251 | 2.478 | trường |
| G3 Ngành–Ngành | 2025 | 371 | 1.381 | ngành |
| G4 Cạnh tranh | 2025 | 260 | 10.788 | trường |
| G1 Trường–Ngành | 2026 | 697 | 5.046 | 276 trường + 421 ngành |
| G2 Trường–Trường | 2026 | 250 | 2.540 | trường |
| G3 Ngành–Ngành | 2026 | 370 | 1.391 | ngành |
| G4 Cạnh tranh | 2026 | 226 | 9.215 | trường |

*Nguồn: `data/network/summary.csv`.*

## 3.2. Định nghĩa, công thức, kết quả và ý nghĩa các độ đo

Ký hiệu $n=|V|$, $m=|E|$, $k_v$ là bậc, $d(u,v)$ là khoảng cách theo số cạnh. Đường đi, betweenness, closeness, clustering và assortativity tính **không trọng số** (Jaccard là độ giống, chưa đổi thành độ dài); eigenvector, PageRank, HITS và Louvain dùng `weight`. Mọi độ đo nút có giá trị cho **mọi** đỉnh (đỉnh ngoài thành phần lớn nhất nhận 0 ở eigenvector), nên `metrics/*.csv` không còn ô trống. Bảng top 10 dưới đây là năm 2026; số ba năm ở mục 3.3.

### 3.2.1. Degree centrality và Degree distribution

**(1) Định nghĩa.** Bậc là số quan hệ trực tiếp; degree distribution là phân bố số đỉnh theo bậc. Bậc G1 phía trường là số ngành mở, phía ngành là số trường mở; G2/G3 là số đối tác vượt ngưỡng Jaccard; G4 tách bậc vào (số trường “nhắm lên” mình) và bậc ra.

**(2) Công thức.** $C_D(v)=k_v/(n-1)$; G1 chuẩn hoá theo phía đối diện $C_D(u)=k_u/|M|$, $C_D(m)=k_m/|U|$. Phân bố $P(k)=n_k/n$ và hàm phân phối bù $P(K\ge k)$. Đuôi được khớp luật lũy thừa $P(k)\propto k^{-\gamma}$ với $k\ge k_{min}$ bằng MLE rời rạc (Clauset, Shalizi & Newman 2009):

$$\hat\gamma=1+n_{tail}\Big[\sum_{i:\,k_i\ge k_{min}}\ln\frac{k_i}{k_{min}-0{,}5}\Big]^{-1},$$

$k_{min}$ chọn theo khoảng cách Kolmogorov–Smirnov nhỏ nhất, đuôi tối thiểu $\max(30;\,20\%\,n)$ đỉnh.

**(3) Cách tính.** `bipartite.degree_centrality`, `nx.degree_centrality`, `in_degree`/`out_degree`; `powerlaw_fit` và `degree_plot` trong `sna/build.py` (histogram + CCDF log–log có đường khớp).

**(4) Kết quả.**

**Bảng 3.3. Mười trường và mười ngành có bậc cao nhất ở G1 năm 2026**

| Hạng | Trường (số ngành mở) | Ngành (số trường mở) |
| --- | --- | --- |
| 1 | Đại Học Cần Thơ (TCT) — 97 | Quản trị kinh doanh (7340101) — 157 |
| 2 | Đại Học Phenikaa (PKA) — 66 | Công nghệ thông tin (7480201) — 154 |
| 3 | Trường Đại Học Văn Lang (DVL) — 64 | Kế toán (7340301) — 137 |
| 4 | Trường Đại Học Vinh (TDV) — 64 | Ngôn ngữ Anh (7220201) — 136 |
| 5 | Đại Học Duy Tân (DDT) — 62 | Tài chính - Ngân hàng (7340201) — 114 |
| 6 | Trường Đại Học Đông Á (DAD) — 60 | Quản trị dịch vụ du lịch và lữ hành (7810103) — 81 |
| 7 | Trường Đại học Công Nghệ TPHCM (DKC) — 60 | Ngôn ngữ Trung Quốc (7220204) — 80 |
| 8 | Trường Đại Học Đồng Tháp (SPD) — 58 | Luật (7380101) — 79 |
| 9 | Trường Đại Học Nguyễn Tất Thành (NTT) — 57 | Marketing (7340115) — 77 |
| 10 | Trường Đại Học Quy Nhơn (DQN) — 52 | Logistics và quản lý chuỗi cung ứng (7510605) — 76 |

**Bảng 3.4. Mười đỉnh bậc cao nhất ở G2 và G3 năm 2026**

| Hạng | G2: trường (bậc) | G3: ngành (bậc) |
| --- | --- | --- |
| 1 | Trường Đại Học Ngoại Ngữ Tin Học TPHCM (DNT) — 73 | Sư phạm Địa lý (7140219) — 25 |
| 2 | Đại học Kinh Tế TPHCM - Phân hiệu Vĩnh Long (KSV) — 70 | Giáo dục Chính trị (7140205) — 23 |
| 3 | Trường Đại Học Công Nghệ và Quản Lý Hữu Nghị (DCQ) — 67 | Logistics và quản lý chuỗi cung ứng (7510605) — 23 |
| 4 | Trường Đại Học Ngân Hàng TPHCM (NHS) — 67 | Giáo dục Công dân (7140204) — 22 |
| 5 | Trường Đại học Hùng Vương TPHCM (DHV) — 66 | Tài chính - Ngân hàng (7340201) — 22 |
| 6 | Trường Đại Học Kinh Tế Kỹ Thuật Bình Dương (DKB) — 66 | Quản trị khách sạn (7810201) — 22 |
| 7 | Trường Đại Học Bà Rịa – Vũng Tàu (BVU) — 65 | Sư phạm Lịch sử - Địa lý (7140249) — 21 |
| 8 | Trường Đại Học Lạc Hồng (DLH) — 65 | Truyền thông đa phương tiện (7320104) — 21 |
| 9 | Trường Đại Học Đại Nam (DDN) — 64 | Kỹ thuật trắc địa - bản đồ (7520503) — 21 |
| 10 | Học Viện Ngân Hàng (NHH) — 60 | Sư phạm Tin học (7140210) — 20 |

**Bảng 3.5. Mười trường có bậc vào, bậc ra và cường độ vào cao nhất ở G4 năm 2026**

| Hạng | Bậc vào | Bậc ra | Cường độ vào (tổng số ngành) |
| --- | --- | --- | --- |
| 1 | Trường Đại Học Công Đoàn (LDA) — 128 | Trường Đại Học Vinh (TDV) — 100 | Trường Đại Học Kiến Trúc Đà Nẵng (KTD) — 554 |
| 2 | Trường Đại Học Thăng Long (DTL) — 126 | Trường Đại Học Đồng Tháp (SPD) — 97 | Trường Đại Học Công Đoàn (LDA) — 418 |
| 3 | Học Viện Nông Nghiệp Việt Nam (HVN) — 124 | Đại Học Cần Thơ (TCT) — 96 | Trường Đại Học Sư Phạm Kỹ Thuật Hưng Yên (SKH) — 405 |
| 4 | Trường Đại Học Quy Nhơn (DQN) — 122 | Trường Đại học Thủ Dầu Một (TDM) — 94 | Đại Học Cần Thơ (TCT) — 402 |
| 5 | Trường Đại Học Đồng Tháp (SPD) — 121 | Trường Đại Học Quy Nhơn (DQN) — 92 | Trường Đại Học Công Nghiệp Việt - Hung (VHD) — 366 |
| 6 | Trường Đại Học Vinh (TDV) — 121 | Trường Đại Học Văn Lang (DVL) — 92 | Trường Đại học Nghệ An (CEA) — 355 |
| 7 | Trường Đại Học Hải Phòng (THP) — 120 | Đại Học Phenikaa (PKA) — 87 | Trường Đại Học Hồng Đức (HDT) — 353 |
| 8 | Trường Đại Học Hồng Đức (HDT) — 118 | Trường Đại Học Hải Phòng (THP) — 86 | Trường Đại Học Vinh (TDV) — 352 |
| 9 | Trường Đại học Thủ Dầu Một (TDM) — 117 | Trường Đại Học Hùng Vương (THV) — 82 | Trường Đại Học Quy Nhơn (DQN) — 322 |
| 10 | Trường Đại Học Công Thương TPHCM (DCT) — 115 | Trường Đại Học Tây Nguyên (TTN) — 81 | Trường Đại Học Nông Lâm Thái Nguyên (DTN) — 304 |

*Nguồn Bảng 3.3–3.5: `data/network/metrics/<mạng>_2026.csv`; tên đối chiếu bảng `universities`, `majors` của DB.*

**Bảng 3.6. Ước lượng luật lũy thừa của phân bố bậc**

| Mạng / chỉ tiêu | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| G1: Power-law γ (bậc trường) | 2,9250 | 2,6632 | 2,8732 |
| G1: Power-law k_min (bậc trường) | 17 | 14 | 17 |
| G1: Power-law số đỉnh ở đuôi (bậc trường) | 103 | 140 | 130 |
| G1: Power-law KS (bậc trường) | 0,1006 | 0,1008 | 0,0883 |
| G1: Power-law γ (bậc ngành) | 2,4595 | 2,3878 | 2,4384 |
| G1: Power-law k_min (bậc ngành) | 16 | 14 | 17 |
| G1: Power-law số đỉnh ở đuôi (bậc ngành) | 85 | 105 | 92 |
| G1: Power-law KS (bậc ngành) | 0,0856 | 0,0948 | 0,0976 |
| G2: Power-law γ | 4,5467 | 2,5747 | 2,6435 |
| G2: Power-law k_min | 38 | 16 | 16 |
| G2: Power-law số đỉnh ở đuôi | 50 | 134 | 143 |
| G2: Power-law KS | 0,1137 | 0,1108 | 0,0938 |
| G3: Power-law γ | 2,9230 | 2,5054 | 2,8913 |
| G3: Power-law k_min | 7 | 6 | 8 |
| G3: Power-law số đỉnh ở đuôi | 170 | 193 | 145 |
| G3: Power-law KS | 0,1030 | 0,1255 | 0,1197 |
| G4: Power-law γ (bậc vào) | 6,2016 | 5,2177 | 3,8357 |
| G4: Power-law k_min (bậc vào) | 77 | 69 | 59 |
| G4: Power-law số đỉnh ở đuôi (bậc vào) | 50 | 64 | 77 |
| G4: Power-law KS (bậc vào) | 0,1458 | 0,0866 | 0,1252 |

*Nguồn: `data/network/summary.csv`, các cột `*powerlaw_*`.*

![Hình 3.2. Bậc phía trường G1 năm 2026](fig/g1_uni_degree_2026.png)

*Hình 3.2. Bậc trường trong G1 2026: histogram (trái) và CCDF log–log với đường khớp luật lũy thừa (phải). Nguồn: `data/network/fig/g1_uni_degree_2026.png` do `sna/build.py` vẽ.*

![Hình 3.3. Bậc phía ngành G1 năm 2026](fig/g1_major_degree_2026.png)

*Hình 3.3. Bậc ngành trong G1 2026 (số trường mở ngành). Nguồn: như Hình 3.2.*

![Hình 3.4. Phân bố bậc G2 năm 2026](fig/g2_uni_uni_degree_2026.png)

*Hình 3.4. Phân bố bậc G2 2026. Nguồn: `data/network/fig/g2_uni_uni_degree_2026.png`.*

![Hình 3.5. Phân bố bậc G3 năm 2026](fig/g3_major_major_degree_2026.png)

*Hình 3.5. Phân bố bậc G3 2026. Nguồn: `data/network/fig/g3_major_major_degree_2026.png`.*

![Hình 3.6. Bậc vào G4 năm 2026](fig/g4_in_degree_2026.png)

*Hình 3.6. Bậc vào G4 2026. Nguồn: `data/network/fig/g4_in_degree_2026.png`.*

![Hình 3.7. Bậc ra G4 năm 2026](fig/g4_out_degree_2026.png)

*Hình 3.7. Bậc ra G4 2026. Nguồn: `data/network/fig/g4_out_degree_2026.png`.*

**(5) Ý nghĩa.** Quản trị kinh doanh (157 trường) và Công nghệ thông tin (154 trường) có bậc G1 cao nhất: đây là các ngành “đại trà”. Bậc G3 cao lại thuộc khối sư phạm (Sư phạm Địa lý), tức ngành có nhiều ngành đồng hành trong cùng tập trường. Phân bố bậc có đuôi nặng: γ năm 2026 khoảng 2,4–2,9 ở G1, G2, G3 và 3,84 ở bậc vào G4, nhưng KS 0,09–0,13 và $k_{min}$ khá lớn (chỉ 20–40% số đỉnh ở đuôi). Vì vậy kết luận là **đuôi nặng, gần luật lũy thừa ở phần đuôi, không phải mạng scale-free thuần**; báo cáo không suy ra cơ chế gắn kết ưu tiên. Trong tư vấn, bậc là độ rộng lựa chọn, không phải chất lượng đào tạo.

### 3.2.2. Betweenness centrality

**(1) Định nghĩa.** Mức một đỉnh nằm trên các đường đi ngắn nhất giữa những đỉnh khác; đỉnh ít cạnh vẫn có thể cao nếu nối các khối xa nhau.

**(2) Công thức.** $C_B(v)=\dfrac{2}{(n-1)(n-2)}\sum_{s\ne v\ne t}\dfrac{\sigma_{st}(v)}{\sigma_{st}}$ (vô hướng; có hướng chia $(n-1)(n-2)$), với $\sigma_{st}$ là số đường ngắn nhất $s\to t$, $\sigma_{st}(v)$ số đường qua $v$.

**(3) Cách tính.** `nx.betweenness_centrality(normalized=True)` không trọng số (thuật toán Brandes, $O(nm)$); G1 dùng `bipartite.betweenness_centrality`.

**(4) Kết quả.**

**Bảng 3.7. Mười đỉnh betweenness cao nhất ở G2, G3, G4 năm 2026**

| Hạng | G2 | G3 | G4 |
| --- | --- | --- | --- |
| 1 | Trường Đại Học Võ Trường Toản (VTT) — 0,1004 | Sinh học (7420101) — 0,1624 | Đại Học Phenikaa (PKA) — 0,0593 |
| 2 | Trường Đại Học Hải Phòng (THP) — 0,0685 | Kỹ thuật vật liệu (7520309) — 0,0802 | Trường Đại Học Y Dược Thái Bình (YTB) — 0,0552 |
| 3 | Trường Đại Học Quốc Tế Hồng Bàng (HIU) — 0,0614 | Khoa học đất (7620103) — 0,0762 | Đại Học Cần Thơ (TCT) — 0,0286 |
| 4 | Trường Đại Học Hà Tĩnh (HHT) — 0,0551 | Địa lý học (7310501) — 0,0709 | Trường Đại Học Vinh (TDV) — 0,0271 |
| 5 | Trường Đại Học Kiến Trúc Đà Nẵng (KTD) — 0,0475 | Vật lý Y khoa (7520403) — 0,0702 | Trường Đại Học Đồng Tháp (SPD) — 0,0204 |
| 6 | Trường Đại Học Kiến Trúc Hà Nội (KTA) — 0,0438 | Kỹ thuật xây dựng (7580201) — 0,0684 | Đại Học Trà Vinh (DVT) — 0,0184 |
| 7 | Trường Đại học Nghệ An (CEA) — 0,0421 | Hán Nôm (7220104) — 0,0659 | Trường Đại Học Quy Nhơn (DQN) — 0,0174 |
| 8 | Trường Đại Học Luật TPHCM (LPS) — 0,0372 | Kỹ thuật công nghiệp (7520117) — 0,0643 | Trường Đại học Thủ Dầu Một (TDM) — 0,0166 |
| 9 | Học Viện Phụ Nữ Việt Nam (HPN) — 0,0369 | Ngôn ngữ Đức (7220205) — 0,0626 | Trường Đại học Y Dược Buôn Ma Thuột (BMU) — 0,0165 |
| 10 | Trường Đại Học Kiến Trúc TPHCM (KTS) — 0,0366 | Hải dương học (7440228) — 0,0623 | Trường Đại Học Công Nghiệp TPHCM (IUH) — 0,0163 |

**Bảng 3.8. Betweenness hai phía của G1 năm 2026**

| Hạng | G1 phía trường | G1 phía ngành |
| --- | --- | --- |
| 1 | Đại Học Cần Thơ (TCT) — 0,0454 | Công nghệ thông tin (7480201) — 0,0968 |
| 2 | Trường Đại Học Mỏ Địa Chất (MDA) — 0,0429 | Ngôn ngữ Anh (7220201) — 0,0784 |
| 3 | Trường Đại Học Văn Lang (DVL) — 0,0398 | Quản trị kinh doanh (7340101) — 0,0714 |
| 4 | Trường Đại Học Công nghệ Kỹ thuật TP HCM (SPK) — 0,0254 | Kế toán (7340301) — 0,0487 |
| 5 | Đại Học Trà Vinh (DVT) — 0,0247 | Tài chính - Ngân hàng (7340201) — 0,0307 |
| 6 | Trường Đại Học Khoa Học Xã Hội và Nhân Văn TPHCM (QSX) — 0,0230 | Luật (7380101) — 0,0253 |
| 7 | Trường Đại Học Nguyễn Tất Thành (NTT) — 0,0227 | Quản trị dịch vụ du lịch và lữ hành (7810103) — 0,0252 |
| 8 | Đại Học Phenikaa (PKA) — 0,0217 | Ngôn ngữ Trung Quốc (7220204) — 0,0231 |
| 9 | Trường Đại học Công Nghệ TPHCM (DKC) — 0,0214 | Điều dưỡng (7720301) — 0,0163 |
| 10 | Trường Đại Học Đông Á (DAD) — 0,0209 | Marketing (7340115) — 0,0159 |

*Nguồn: `data/network/metrics/<mạng>_2026.csv`, cột `betweenness`.*

**(5) Ý nghĩa.** Đại học Võ Trường Toản dẫn G2 dù không nằm trong top bậc; Sinh học dẫn G3 (0,1624), nối các khối khoa học tự nhiên, nông nghiệp và sư phạm. Ở G1, Công nghệ thông tin và Đại học Mỏ – Địa chất là cầu nối giữa khối ngành phổ thông và khối ngành đặc thù. Thứ hạng betweenness **nhạy với ngưỡng**: Sinh học đứng hạng 23 ở Jaccard 0,15 và hạng 76 ở 0,35 (mục 4.5), nên chỉ đọc như đặc điểm của cấu hình 0,25.

### 3.2.3. Closeness centrality

**(1) Định nghĩa.** Mức gần trung bình của một đỉnh tới các đỉnh nó đi tới được.

**(2) Công thức.** $C_C(v)=\dfrac{n_v-1}{n-1}\cdot\dfrac{n_v-1}{\sum_{u}d(v,u)}$ (hiệu chỉnh Wasserman–Faust khi đồ thị không liên thông, $n_v$ là số đỉnh tới được). G4 dùng khoảng cách **đi vào** đỉnh.

**(3) Cách tính.** `nx.closeness_centrality` cho cả bốn mạng (G1 tính trên toàn đồ thị hai phía, khoảng cách trường–ngành–trường; G4 theo khoảng cách đi vào).

**(4) Kết quả.**

**Bảng 3.9. Mười đỉnh closeness cao nhất năm 2026**

| Hạng | G1 (cả hai phía) | G2 | G3 | G4 (theo khoảng cách đi vào) |
| --- | --- | --- | --- | --- |
| 1 | Công nghệ thông tin (7480201) — 0,4570 | Trường Đại Học Ngoại Ngữ Tin Học TPHCM (DNT) — 0,4312 | Sinh học (7420101) — 0,2359 | Trường Đại Học Công Đoàn (LDA) — 0,6788 |
| 2 | Quản trị kinh doanh (7340101) — 0,4506 | Trường Đại Học Công Nghệ và Quản Lý Hữu Nghị (DCQ) — 0,4303 | Hải dương học (7440228) — 0,2242 | Trường Đại Học Thăng Long (DTL) — 0,6724 |
| 3 | Ngôn ngữ Anh (7220201) — 0,4449 | Trường Đại học Hùng Vương TPHCM (DHV) — 0,4235 | Nông học (7620109) — 0,2196 | Trường Đại Học Quy Nhơn (DQN) — 0,6703 |
| 4 | Kế toán (7340301) — 0,4329 | Trường Đại Học Kinh Tế Kỹ Thuật Bình Dương (DKB) — 0,4235 | Lịch sử (7229010) — 0,2193 | Trường Đại Học Vinh (TDV) — 0,6682 |
| 5 | Tài chính - Ngân hàng (7340201) — 0,4091 | Trường Đại Học Bà Rịa – Vũng Tàu (BVU) — 0,4145 | Khoa học đất (7620103) — 0,2189 | Trường Đại Học Hải Phòng (THP) — 0,6682 |
| 6 | Đại Học Cần Thơ (TCT) — 0,3909 | Trường Đại Học Kinh Tế Công Nghiệp Long An (DLA) — 0,4129 | Toán tin (7460117) — 0,2177 | Học Viện Nông Nghiệp Việt Nam (HVN) — 0,6599 |
| 7 | Quản trị dịch vụ du lịch và lữ hành (7810103) — 0,3897 | Trường Đại Học Lạc Hồng (DLH) — 0,4082 | Địa lý học (7310501) — 0,2149 | Trường Đại Học Đồng Tháp (SPD) — 0,6599 |
| 8 | Ngôn ngữ Trung Quốc (7220204) — 0,3893 | Trường Đại học Sao Đỏ (SDU) — 0,4082 | Kỹ thuật trắc địa - bản đồ (7520503) — 0,2108 | Trường Đại học Thủ Dầu Một (TDM) — 0,6579 |
| 9 | Trường Đại Học Văn Lang (DVL) — 0,3886 | Trường Đại Học Trưng Vương (DVP) — 0,4074 | Hóa dược (7720203) — 0,2107 | Trường Đại Học Công Nghiệp TPHCM (IUH) — 0,6559 |
| 10 | Trường Đại học Công Nghệ TPHCM (DKC) — 0,3871 | Trường Đại Học Đại Nam (DDN) — 0,4036 | Khí tượng và khí hậu học (7440222) — 0,2092 | Đại Học Cần Thơ (TCT) — 0,6519 |

*Nguồn: `data/network/metrics/<mạng>_2026.csv`, cột `closeness`.*

**(5) Ý nghĩa.** G2 và G4 có closeness cao ở các trường đa ngành phía Nam (G2) và trường điểm trung bình được nhiều trường khác “nhắm lên” (G4: Công Đoàn, Thăng Long). G3 có closeness thấp hơn hẳn (≈ 0,21–0,24) vì đường đi trung bình 5,67 bước. Ở G1, closeness dùng công thức Wasserman–Faust như các mạng khác nên mọi giá trị ≤ 1 (lớn nhất 0,4570); năm đỉnh gần mọi đỉnh khác nhất đều là ngành đại trà: Công nghệ thông tin (7480201) — 0,4570; Quản trị kinh doanh (7340101) — 0,4506; Ngôn ngữ Anh (7220201) — 0,4449; Kế toán (7340301) — 0,4329; Tài chính - Ngân hàng (7340201) — 0,4091. Các ngành này được nhiều trường mở nên từ đó tới các đỉnh khác trong thành phần lớn nhất trung bình chỉ khoảng 2,1 bước (Công nghệ thông tin); trường đứng đầu là Đại học Cần Thơ (hạng 6). Bản hai phía `bipartite.closeness_centrality` trước đây chuẩn hoá theo phía đối diện nên ở thành phần nhỏ (khối ngành quân sự) có giá trị vượt 1 và đã được thay.

### 3.2.4. Eigenvector centrality

**(1) Định nghĩa.** Một đỉnh quan trọng khi nối với những đỉnh quan trọng.

**(2) Công thức.** $\lambda x_v=\sum_u w_{vu}x_u$, $x$ là vector riêng ứng với trị riêng lớn nhất của ma trận kề có trọng số; bản không trọng số dùng $w_{vu}\in\{0,1\}$.

**(3) Cách tính.** `nx.eigenvector_centrality_numpy` trên thành phần liên thông lớn nhất (G4: thành phần liên thông mạnh lớn nhất); đỉnh ngoài nhận 0. Tính cả bản có trọng số (`eigenvector`) và không trọng số (`eigenvector_unw`).

**(4) Kết quả.**

**Bảng 3.10. Mười đỉnh eigenvector cao nhất G2, G3 năm 2026, có và không trọng số**

| Hạng | G2 có trọng số | G2 không trọng số | G3 có trọng số | G3 không trọng số |
| --- | --- | --- | --- | --- |
| 1 | Trường Đại Học Ngoại Ngữ Tin Học TPHCM (DNT) — 0,2029 | Trường Đại Học Ngoại Ngữ Tin Học TPHCM (DNT) — 0,1789 | Quản lý và phân tích dữ liệu khoa học (7440229) — 0,2965 | Sư phạm Địa lý (7140219) — 0,2481 |
| 2 | Trường Đại Học Ngân Hàng TPHCM (NHS) — 0,1901 | Trường Đại Học Ngân Hàng TPHCM (NHS) — 0,1674 | Địa tin học (7480206) — 0,2965 | Sư phạm Lịch sử - Địa lý (7140249) — 0,2353 |
| 3 | Trường Đại Học Gia Định (GDU) — 0,1766 | Trường Đại Học Bà Rịa – Vũng Tàu (BVU) — 0,1662 | Kỹ thuật địa vật lý (7520502) — 0,2965 | Giáo dục Chính trị (7140205) — 0,2350 |
| 4 | Trường Đại Học Bà Rịa – Vũng Tàu (BVU) — 0,1761 | Trường Đại Học Kinh Tế Kỹ Thuật Bình Dương (DKB) — 0,1658 | Đá quý Đá mỹ nghệ (7520505) — 0,2965 | Sư phạm Tin học (7140210) — 0,2346 |
| 5 | Trường Đại Học Đại Nam (DDN) — 0,1753 | Trường Đại học Hùng Vương TPHCM (DHV) — 0,1658 | Kỹ thuật khí thiên nhiên (7520605) — 0,2965 | Sư phạm Lịch sử (7140218) — 0,2333 |
| 6 | Trường Đại học Hùng Vương TPHCM (DHV) — 0,1750 | Trường Đại Học Đại Nam (DDN) — 0,1655 | Công nghệ số trong thăm dò và khai thác tài nguyên thiên nhiên (7520606) — 0,2965 | Sư phạm Ngữ văn (7140217) — 0,2329 |
| 7 | Trường Đại Học Kinh Tế Kỹ Thuật Bình Dương (DKB) — 0,1737 | Trường Đại Học Công Nghệ và Quản Lý Hữu Nghị (DCQ) — 0,1642 | Xây dựng công trình ngầm thành phố và Hệ thống tàu điện ngầm (7580204) — 0,2965 | Sư phạm Toán học (7140209) — 0,2310 |
| 8 | Trường Đại Học Công Nghệ và Quản Lý Hữu Nghị (DCQ) — 0,1664 | Trường Đại Học Lạc Hồng (DLH) — 0,1619 | Du lịch địa chất (7810105) — 0,2965 | Sư phạm Vật lý (7140211) — 0,2310 |
| 9 | Đại học Kinh Tế TPHCM - Phân hiệu Vĩnh Long (KSV) — 0,1660 | Trường Đại Học Gia Định (GDU) — 0,1601 | Quản lý tài nguyên khoáng sản (7850196) — 0,2965 | Sư phạm Hóa học (7140212) — 0,2310 |
| 10 | Trường Đại Học Lạc Hồng (DLH) — 0,1632 | Đại học Kinh Tế TPHCM - Phân hiệu Vĩnh Long (KSV) — 0,1597 | An toàn, Vệ sinh lao động (7850202) — 0,2965 | Sư phạm Sinh học (7140213) — 0,2310 |

**Bảng 3.11. Mức tập trung của eigenvector năm 2026**

| Mạng 2026 | Bản | Đỉnh > 0,001 | Đỉnh > 0,05 | Lớn nhất |
| --- | --- | --- | --- | --- |
| G1 Trường–Ngành | có trọng số | 456/697 | 60/697 | 0,3701 |
| G1 Trường–Ngành | không trọng số | 594/697 | 105/697 | 0,2111 |
| G2 Trường–Trường | có trọng số | 174/250 | 68/250 | 0,2029 |
| G2 Trường–Trường | không trọng số | 179/250 | 75/250 | 0,1789 |
| G3 Ngành–Ngành | có trọng số | 34/370 | 18/370 | 0,2965 |
| G3 Ngành–Ngành | không trọng số | 52/370 | 23/370 | 0,2481 |
| G4 Cạnh tranh | có trọng số | 173/226 | 65/226 | 0,3327 |

*Nguồn: `data/network/metrics/<mạng>_2026.csv`, cột `eigenvector`, `eigenvector_unw`.*

**(5) Ý nghĩa.** Eigenvector dồn vào khối dày đặc nhất (*localization*) do mạng gồm nhiều khối tách biệt. Ở G3 có trọng số, chỉ 34/370 ngành có giá trị > 0,001; mười ngành đầu cùng giá trị 0,2965 vì là khối ngành địa chất – mỏ chỉ do một trường mở, mọi cặp có Jaccard = 1. Bỏ trọng số, khối sư phạm (52/370 ngành > 0,001) thay chỗ. G2 ít bị ảnh hưởng hơn (174/250 đỉnh > 0,001) và cả hai bản cùng chỉ ra lõi trường tư đa ngành phía Nam. Do đó **xếp hạng toàn cục nên xem PageRank/degree**; eigenvector chỉ dùng để chỉ ra “lõi dày đặc nhất”. Web ghi chú điều này ngay dưới bảng eigenvector.

### 3.2.5. PageRank

**(1) Định nghĩa.** Xác suất dừng của bước ngẫu nhiên đi theo cạnh có trọng số, có xác suất nhảy ngẫu nhiên.

**(2) Công thức.** $PR(v)=\dfrac{1-\alpha}{n}+\alpha\sum_{u\to v}PR(u)\dfrac{w_{uv}}{s_u^{out}}$, $\alpha=0{,}85$, $s_u^{out}$ là tổng trọng số cạnh ra.

**(3) Cách tính.** `nx.pagerank(weight="weight")` cho cả bốn mạng (vô hướng coi mỗi cạnh là hai chiều).

**(4) Kết quả.**

**Bảng 3.12. Mười đỉnh PageRank cao nhất năm 2026**

| Hạng | G1 (cả hai phía) | G2 | G3 | G4 |
| --- | --- | --- | --- | --- |
| 1 | Quản trị kinh doanh (7340101) — 0,0183 | Trường Đại Học Ngoại Ngữ Tin Học TPHCM (DNT) — 0,0103 | Tài chính - Ngân hàng (7340201) — 0,0055 | Đại Học Cần Thơ (TCT) — 0,0243 |
| 2 | Trường Đại Học Tôn Đức Thắng (DTT) — 0,0152 | Đại học Kinh Tế TPHCM - Phân hiệu Vĩnh Long (KSV) — 0,0096 | Logistics và quản lý chuỗi cung ứng (7510605) — 0,0053 | Đại Học Kinh Tế Quốc Dân (KHA) — 0,0212 |
| 3 | Công nghệ thông tin (7480201) — 0,0140 | Trường Đại Học Ngân Hàng TPHCM (NHS) — 0,0095 | Toán kinh tế (7310108) — 0,0052 | Trường Đại Học Nha Trang (TSN) — 0,0165 |
| 4 | Kế toán (7340301) — 0,0123 | Trường Đại Học Công Nghệ và Quản Lý Hữu Nghị (DCQ) — 0,0090 | Sư phạm Địa lý (7140219) — 0,0051 | Trường Đại Học Mở TPHCM (MBS) — 0,0160 |
| 5 | Trường Đại Học Đông Á (DAD) — 0,0116 | Trường Đại Học Kinh Tế Kỹ Thuật Bình Dương (DKB) — 0,0090 | Kế toán (7340301) — 0,0051 | Trường Đại Học Sài Gòn (SGD) — 0,0158 |
| 6 | Tài chính - Ngân hàng (7340201) — 0,0116 | Trường Đại học Hùng Vương TPHCM (DHV) — 0,0089 | Tôn giáo học (7229009) — 0,0049 | Trường Đại Học Sư Phạm Hà Nội (SPH) — 0,0155 |
| 7 | Đại Học Kinh Tế Quốc Dân (KHA) — 0,0109 | Trường Đại Học Lạc Hồng (DLH) — 0,0088 | Nhân học (7310302) — 0,0049 | Đại Học Phenikaa (PKA) — 0,0139 |
| 8 | Ngôn ngữ Anh (7220201) — 0,0107 | Trường Đại Học Bà Rịa – Vũng Tàu (BVU) — 0,0087 | Ngôn ngữ Anh (7220201) — 0,0048 | Đại Học Bách Khoa Hà Nội (BKA) — 0,0137 |
| 9 | Marketing (7340115) — 0,0084 | Trường Đại Học Đại Nam (DDN) — 0,0086 | Quản trị kinh doanh (7340101) — 0,0048 | Trường Đại Học Giao Thông Vận Tải (GHA) — 0,0137 |
| 10 | Luật (7380101) — 0,0078 | Học Viện Ngân Hàng (NHH) — 0,0085 | Hán Nôm (7220104) — 0,0048 | Trường Đại học Thủ Đô Hà Nội (HNM) — 0,0133 |

*Nguồn: `data/network/metrics/<mạng>_2026.csv`, cột `pagerank`.*

**(5) Ý nghĩa.** Ở G1, PageRank xen kẽ ngành đại trà và trường nhiều dòng điểm (Tôn Đức Thắng, Đông Á) vì trọng số là số dòng. Ở G4, PageRank xếp đầu Cần Thơ, Kinh tế Quốc dân, Nha Trang, Bách khoa Hà Nội…, tương quan hạng dương với điểm THPT trung bình ở cả ba năm (ρ = 0,5670; 0,5421; 0,6075). PageRank G4 đo vị trí “được hướng tới qua nhiều bước” trong mô hình, không phải xếp hạng học thuật.

### 3.2.6. HITS: hub và authority

**(1) Định nghĩa.** Authority cao khi được nhiều hub tốt trỏ tới; hub cao khi trỏ tới nhiều authority tốt.

**(2) Công thức.** $a_v=\sum_{u\to v}w_{uv}h_u$, $h_v=\sum_{v\to u}w_{vu}a_u$, lặp và chuẩn hoá đến hội tụ (vector riêng chính của $A^TA$ và $AA^T$).

**(3) Cách tính.** `nx.hits(max_iter=1000, normalized=True)` trên G4; trên G1 (vô hướng) chạy trên thành phần lớn nhất, khi đó hub = authority.

**(4) Kết quả.**

**Bảng 3.13. Mười trường authority/hub cao nhất G4 và authority G1 năm 2026**

| Hạng | G4 authority | G4 hub | G1 authority (= hub, vô hướng) |
| --- | --- | --- | --- |
| 1 | Trường Đại Học Kiến Trúc Đà Nẵng (KTD) — 0,0336 | Trường Đại Học Vinh (TDV) — 0,0141 | Quản trị kinh doanh (7340101) — 0,0355 |
| 2 | Trường Đại Học Công Đoàn (LDA) — 0,0252 | Trường Đại học Công Nghệ TPHCM (DKC) — 0,0140 | Trường Đại Học Tôn Đức Thắng (DTT) — 0,0285 |
| 3 | Trường Đại Học Sư Phạm Kỹ Thuật Hưng Yên (SKH) — 0,0236 | Trường Đại Học Đồng Tháp (SPD) — 0,0140 | Đại Học Kinh Tế Quốc Dân (KHA) — 0,0238 |
| 4 | Trường Đại Học Công Nghiệp Việt - Hung (VHD) — 0,0227 | Trường Đại Học Nguyễn Tất Thành (NTT) — 0,0138 | Tài chính - Ngân hàng (7340201) — 0,0226 |
| 5 | Trường Đại học Nghệ An (CEA) — 0,0209 | Trường Đại Học Đông Á (DAD) — 0,0136 | Kế toán (7340301) — 0,0195 |
| 6 | Trường Đại Học Hồng Đức (HDT) — 0,0199 | Trường Đại học Nam Cần Thơ (DNC) — 0,0132 | Marketing (7340115) — 0,0191 |
| 7 | Trường Đại Học Vinh (TDV) — 0,0192 | Đại Học Duy Tân (DDT) — 0,0132 | Trường Đại Học Thương Mại (TMU) — 0,0149 |
| 8 | Trường Đại Học Nông Lâm Thái Nguyên (DTN) — 0,0188 | Trường Đại Học Quy Nhơn (DQN) — 0,0131 | Công nghệ thông tin (7480201) — 0,0140 |
| 9 | Đại Học Cần Thơ (TCT) — 0,0180 | Trường Đại Học Văn Lang (DVL) — 0,0128 | Trường Đại Học Đông Á (DAD) — 0,0128 |
| 10 | Trường Đại Học Quy Nhơn (DQN) — 0,0179 | Trường Đại Học Văn Hiến (DVH) — 0,0124 | Ngôn ngữ Anh (7220201) — 0,0126 |

*Nguồn: `data/network/metrics/g4_competition_2026.csv`, `g1_uni_major_2026.csv`.*

**(5) Ý nghĩa.** Authority G4 cao = trường được nhiều trường khác “nhắm lên” trong vùng điểm gần nhau. HITS tập trung vào lõi cạnh tranh dày nhất nên authority tương quan hạng với điểm trung bình đổi dấu qua năm (−0,4013 năm 2024, 0,2349 năm 2026; mục 4.3). Tên gọi “authority” vì vậy không thể hiểu là uy tín học thuật.

### 3.2.7. Density

**(1) Định nghĩa.** Tỉ lệ cạnh có trên số cạnh tối đa.

**(2) Công thức.** Vô hướng $D=\dfrac{2m}{n(n-1)}$; có hướng $D=\dfrac{m}{n(n-1)}$; hai phía $D_B=\dfrac{m}{|U|\,|M|}$. Bậc trung bình $\langle k\rangle=2m/n$ (có hướng $m/n$).

**(3) Cách tính.** `nx.density`, `bipartite.density`.

**(4) Kết quả.**

**Bảng 3.14. Mật độ và bậc trung bình qua ba năm**

| Mạng / chỉ tiêu | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| G1: Mật độ | 0,0187 | 0,0192 | 0,0208 |
| G1: Bậc trung bình | 12,8563 | 13,3773 | 14,4792 |
| G2: Mật độ | 0,0836 | 0,0790 | 0,0816 |
| G2: Bậc trung bình | 20,7309 | 19,7450 | 20,3200 |
| G3: Mật độ | 0,0189 | 0,0201 | 0,0204 |
| G3: Bậc trung bình | 7,0374 | 7,4447 | 7,5189 |
| G4: Mật độ | 0,1578 | 0,1602 | 0,1812 |
| G4: Bậc trung bình | 40,7027 | 41,4923 | 40,7743 |
| G1: Mật độ hai phía | 0,0389 | 0,0400 | 0,0434 |

*Nguồn: `data/network/summary.csv`.*

**(5) Ý nghĩa.** Cả bốn mạng đều thưa (G1 hai phía 0,04; G3 0,02). G4 dày nhất (0,18) vì một cặp trường chỉ cần một ngành có điểm cách nhau ≤ 2 là có cạnh. Mật độ G1 hai phía tăng 0,0389 → 0,0434: các trường hiện diện mở nhiều ngành hơn (18,28 ngành/trường năm 2026).

### 3.2.8. Average shortest path length

**(1) Định nghĩa.** Số bước trung bình giữa hai đỉnh tới được nhau.

**(2) Công thức.** $L=\dfrac{1}{n_c(n_c-1)}\sum_{u\ne v}d(u,v)$ trên thành phần lớn nhất (LCC) có $n_c$ đỉnh.

**(3) Cách tính.** `nx.average_shortest_path_length` trên LCC; G4 tính hai cách: theo hướng trên SCC lớn nhất và bỏ hướng trên thành phần yếu lớn nhất.

**(4) Kết quả.** Năm 2026 (ba năm ở Bảng 3.15):

| Mạng 2026 | Miền tính | Số đỉnh | Đường đi trung bình |
| --- | --- | ---: | ---: |
| G1 | LCC | 669 | 3,2793 |
| G2 | LCC | 232 | 3,2444 |
| G3 | LCC | 357 | 5,6705 |
| G4 | SCC lớn nhất, theo hướng | 192 | 1,9803 |
| G4 | Thành phần yếu lớn nhất, bỏ hướng | 224 | 1,7399 |

*Nguồn: `data/network/summary.csv`.*

**(5) Ý nghĩa.** G1 có $L$ = 3,28 bước (trường → ngành → trường → ngành); G2 3,24; G4 chỉ 1,98 theo hướng. G3 dài nhất (5,67) vì các khối ngành nối với nhau qua ít cầu nối.

### 3.2.9. Diameter

**(1) Định nghĩa.** Khoảng cách ngắn nhất lớn nhất giữa hai đỉnh của thành phần.

**(2) Công thức.** $\operatorname{diam}=\max_{u,v\in LCC}d(u,v)$.

**(3) Cách tính.** `nx.diameter` trên LCC; G4 thêm đường kính có hướng trên SCC lớn nhất.

**(4) Kết quả.**

**Bảng 3.15. Thành phần lớn nhất, đường đi trung bình và đường kính qua ba năm**

| Mạng / chỉ tiêu | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| G1: Số đỉnh thành phần lớn nhất (LCC) | 663 | 672 | 669 |
| G1: Đường đi ngắn nhất TB (LCC) | 3,3014 | 3,3171 | 3,2793 |
| G1: Đường kính (LCC) | 8 | 8 | 7 |
| G2: Số đỉnh thành phần lớn nhất (LCC) | 219 | 235 | 232 |
| G2: Đường đi ngắn nhất TB (LCC) | 2,7499 | 3,4301 | 3,2444 |
| G2: Đường kính (LCC) | 8 | 13 | 12 |
| G3: Số đỉnh thành phần lớn nhất (LCC) | 345 | 350 | 357 |
| G3: Đường đi ngắn nhất TB (LCC) | 5,6952 | 5,6750 | 5,6705 |
| G3: Đường kính (LCC) | 17 | 14 | 14 |
| G4: Số đỉnh thành phần lớn nhất (LCC) | 257 | 256 | 224 |
| G4: Đường đi ngắn nhất TB (LCC) | 1,8558 | 1,7984 | 1,7399 |
| G4: Đường kính (LCC) | 4 | 4 | 4 |
| G4: Số đỉnh SCC lớn nhất | 243 | 248 | 192 |
| G4: Đường đi TB có hướng (SCC) | 2,1242 | 2,0691 | 1,9803 |
| G4: Đường kính có hướng (SCC) | 6 | 5 | 4 |

*Nguồn: `data/network/summary.csv`.*

**(5) Ý nghĩa.** G2 và G3 có đường kính 12–14 bước dù đường đi trung bình chỉ 3,2–5,7: một chuỗi dài các trường/ngành ở rìa nối vào lõi. G4 có SCC lớn nhất 192/226 trường, đường kính có hướng 4: hầu hết trường trong lõi cạnh tranh tới được nhau trong ≤ 4 bước “nhắm lên”.

### 3.2.10. Clustering coefficient và Transitivity

**(1) Định nghĩa.** Mức các láng giềng của một đỉnh cũng nối với nhau (cục bộ), và tỉ lệ bộ ba khép kín (toàn cục).

**(2) Công thức.** $C_v=\dfrac{2T_v}{k_v(k_v-1)}$, $\bar C=\frac1n\sum_vC_v$; transitivity $T=\dfrac{3\times\text{số tam giác}}{\text{số bộ ba nối}}$. G1 hai phía không có tam giác nên dùng clustering Latapy: $C_{uv}=\dfrac{|N(u)\cap N(v)|}{|N(u)\cup N(v)|}$, $C_u$ là trung bình trên các $v$ cách $u$ hai bước. G4 dùng clustering có hướng (Fagiolo).

**(3) Cách tính.** `nx.clustering`, `nx.average_clustering`, `nx.transitivity`; `bipartite.clustering(mode="dot")` cho G1.

**(4) Kết quả.**

**Bảng 3.16. Hệ số phân cụm và transitivity qua ba năm**

| Mạng / chỉ tiêu | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| G1: Hệ số phân cụm TB | 0,1291 | 0,1279 | 0,1227 |
| G1: Transitivity | 0 | 0 | 0 |
| G2: Hệ số phân cụm TB | 0,5582 | 0,5493 | 0,5485 |
| G2: Transitivity | 0,5304 | 0,5493 | 0,5436 |
| G3: Hệ số phân cụm TB | 0,5149 | 0,5611 | 0,5122 |
| G3: Transitivity | 0,6454 | 0,6690 | 0,6679 |
| G4: Hệ số phân cụm TB | 0,4700 | 0,4521 | 0,4637 |
| G4: Transitivity | 0,5845 | 0,5684 | 0,5444 |

*Nguồn: `data/network/summary.csv`. Transitivity G1 = 0 theo định nghĩa đồ thị hai phía.*

**(5) Ý nghĩa.** G2 có $\bar C$ ≈ 0,55 so với mật độ 0,08 (gấp gần 7 lần), cùng đường đi ngắn: **dấu hiệu thế giới nhỏ** (chưa kiểm định với mô hình null). G3 có transitivity 0,67: ngành mở cùng nhau thành khối khép kín. Clustering Latapy G1 0,12 nghĩa là hai trường chung một ngành thường chỉ trùng ~12% tập ngành.

### 3.2.11. Modularity

**(1) Định nghĩa.** Mức một phân hoạch có nhiều cạnh trong nhóm hơn kỳ vọng ngẫu nhiên cùng bậc.

**(2) Công thức.** $Q=\dfrac{1}{2m}\sum_{ij}\Big[A_{ij}-\dfrac{k_ik_j}{2m}\Big]\delta(c_i,c_j)$; bản có trọng số thay $A_{ij}$, $k_i$, $m$ bằng trọng số tương ứng.

**(3) Cách tính.** `community.louvain_communities(weight="weight", seed=42)` và `community.modularity` cho cả bốn mạng (G4 dùng bản có hướng của NetworkX).

**(4) Kết quả.**

**Bảng 3.17. Số cộng đồng Louvain và modularity qua ba năm**

| Mạng / chỉ tiêu | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| G1: Số cộng đồng Louvain | 21 | 20 | 21 |
| G1: Modularity Q (Louvain) | 0,4079 | 0,3929 | 0,3619 |
| G2: Số cộng đồng Louvain | 18 | 16 | 19 |
| G2: Modularity Q (Louvain) | 0,4489 | 0,4939 | 0,4845 |
| G3: Số cộng đồng Louvain | 27 | 23 | 20 |
| G3: Modularity Q (Louvain) | 0,8358 | 0,8443 | 0,8363 |
| G4: Số cộng đồng Louvain | 6 | 6 | 5 |
| G4: Modularity Q (Louvain) | 0,3685 | 0,3642 | 0,3184 |

*Nguồn: `data/network/summary.csv`.*

**(5) Ý nghĩa.** G3 có Q ≈ 0,84: cấu trúc cộng đồng rất rõ (ngưỡng thường dùng Q > 0,3). G2 ≈ 0,48 và G1 ≈ 0,36: cộng đồng rõ vừa phải; G4 0,32 với 5 cụm là các dải điểm. Danh sách cộng đồng và so sánh với Girvan–Newman ở mục 4.1–4.2.

### 3.2.12. Các độ đo bổ sung: components, LCC, assortativity, reciprocity

**(1) Định nghĩa.** Số thành phần liên thông (G4: yếu/mạnh), kích thước thành phần lớn nhất, assortativity theo bậc (đỉnh bậc cao có nối đỉnh bậc cao không), reciprocity (tỉ lệ cạnh có chiều ngược).

**(2) Công thức.** $r=\dfrac{\sum_{(u,v)\in E}(k_u-\bar k)(k_v-\bar k)}{\sum_{(u,v)\in E}(k_u-\bar k)^2}$ (hệ số Pearson giữa bậc hai đầu cạnh; G4 dùng bậc vào – bậc vào); $\rho=\dfrac{|\{(u,v)\in E:(v,u)\in E\}|}{m}$.

**(3) Cách tính.** `nx.number_connected_components`, `number_weakly/strongly_connected_components`, `degree_assortativity_coefficient`, `nx.reciprocity`.

**(4) Kết quả.**

**Bảng 3.18. Liên thông, assortativity và reciprocity qua ba năm**

| Mạng / chỉ tiêu | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| G1: Số thành phần liên thông | 13 | 12 | 14 |
| G1: Assortativity theo bậc | −0,1478 | −0,1312 | −0,1241 |
| G2: Số thành phần liên thông | 11 | 7 | 8 |
| G2: Assortativity theo bậc | 0,3720 | 0,4271 | 0,3934 |
| G3: Số thành phần liên thông | 13 | 10 | 7 |
| G3: Assortativity theo bậc | 0,6165 | 0,6005 | 0,6562 |
| G4: Thành phần liên thông yếu | 2 | 3 | 2 |
| G4: Thành phần liên thông mạnh | 17 | 13 | 35 |
| G4: Reciprocity | 0,3415 | 0,3454 | 0,3377 |
| G4: Assortativity theo bậc | −0,0717 | −0,0187 | −0,1348 |

*Nguồn: `data/network/summary.csv`.*

**(5) Ý nghĩa.** G2, G3 assortative mạnh (0,39; 0,66): trường đa ngành giống trường đa ngành, ngành phổ biến đi với ngành phổ biến. G1 disassortative (−0,12): trường mở nhiều ngành chủ yếu nối các ngành hiếm hơn và ngược lại. G4 có reciprocity 0,34: một phần ba quan hệ “nhắm lên” là hai chiều (điểm đảo thứ tự giữa các ngành); số SCC tăng 17 → 35 năm 2026 do bớt trường có điểm THPT thang 30.

## 3.3. Bảng tổng hợp toàn bộ chỉ tiêu đã xuất

Các bảng sau chép đủ mọi cột của `summary.csv` cho từng mạng và ba năm (tên tiếng Việt kèm tên cột gốc). Ô “—” là chỉ tiêu không áp dụng cho mạng đó. `compute_seconds`, `gn_seconds` là thời gian của lượt chạy đã lưu, phụ thuộc máy.

**Bảng 3.19. Toàn bộ chỉ tiêu G1**

| Chỉ tiêu (cột) | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| Số đỉnh (`nodes`) | 689 | 697 | 697 |
| Số trường (`universities`) | 276 | 278 | 276 |
| Số ngành (`majors`) | 413 | 419 | 421 |
| Số cạnh (`edges`) | 4.429 | 4.662 | 5.046 |
| Mật độ hai phía (`bipartite_density`) | 0,0389 | 0,0400 | 0,0434 |
| Mật độ (`density`) | 0,0187 | 0,0192 | 0,0208 |
| Bậc trung bình (`avg_degree`) | 12,8563 | 13,3773 | 14,4792 |
| Số ngành TB / trường (`avg_majors_per_uni`) | 16,0471 | 16,7698 | 18,2826 |
| Số trường TB / ngành (`avg_unis_per_major`) | 10,7240 | 11,1265 | 11,9857 |
| Số thành phần liên thông (`components`) | 13 | 12 | 14 |
| Số đỉnh thành phần lớn nhất (LCC) (`lcc_nodes`) | 663 | 672 | 669 |
| Hệ số phân cụm TB (`avg_clustering`) | 0,1291 | 0,1279 | 0,1227 |
| Transitivity (`transitivity`) | 0 | 0 | 0 |
| Đường đi ngắn nhất TB (LCC) (`avg_path_length_lcc`) | 3,3014 | 3,3171 | 3,2793 |
| Đường kính (LCC) (`diameter_lcc`) | 8 | 8 | 7 |
| Assortativity theo bậc (`assortativity`) | −0,1478 | −0,1312 | −0,1241 |
| Số cộng đồng Louvain (`louvain_communities`) | 21 | 20 | 21 |
| Modularity Q (Louvain) (`modularity_louvain`) | 0,4079 | 0,3929 | 0,3619 |
| Power-law γ (bậc trường) (`uni_powerlaw_gamma`) | 2,9250 | 2,6632 | 2,8732 |
| Power-law k_min (bậc trường) (`uni_powerlaw_kmin`) | 17 | 14 | 17 |
| Power-law số đỉnh ở đuôi (bậc trường) (`uni_powerlaw_tail_nodes`) | 103 | 140 | 130 |
| Power-law KS (bậc trường) (`uni_powerlaw_ks`) | 0,1006 | 0,1008 | 0,0883 |
| Power-law γ (bậc ngành) (`major_powerlaw_gamma`) | 2,4595 | 2,3878 | 2,4384 |
| Power-law k_min (bậc ngành) (`major_powerlaw_kmin`) | 16 | 14 | 17 |
| Power-law số đỉnh ở đuôi (bậc ngành) (`major_powerlaw_tail_nodes`) | 85 | 105 | 92 |
| Power-law KS (bậc ngành) (`major_powerlaw_ks`) | 0,0856 | 0,0948 | 0,0976 |
| Thời gian tính độ đo (giây) (`compute_seconds`) | 5,3110 | 6,1401 | 5,7719 |

**Bảng 3.20. Toàn bộ chỉ tiêu G2**

| Chỉ tiêu (cột) | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| Số đỉnh (`nodes`) | 249 | 251 | 250 |
| Số cạnh (`edges`) | 2.581 | 2.478 | 2.540 |
| Mật độ (`density`) | 0,0836 | 0,0790 | 0,0816 |
| Bậc trung bình (`avg_degree`) | 20,7309 | 19,7450 | 20,3200 |
| Số thành phần liên thông (`components`) | 11 | 7 | 8 |
| Số đỉnh thành phần lớn nhất (LCC) (`lcc_nodes`) | 219 | 235 | 232 |
| Hệ số phân cụm TB (`avg_clustering`) | 0,5582 | 0,5493 | 0,5485 |
| Transitivity (`transitivity`) | 0,5304 | 0,5493 | 0,5436 |
| Đường đi ngắn nhất TB (LCC) (`avg_path_length_lcc`) | 2,7499 | 3,4301 | 3,2444 |
| Đường kính (LCC) (`diameter_lcc`) | 8 | 13 | 12 |
| Assortativity theo bậc (`assortativity`) | 0,3720 | 0,4271 | 0,3934 |
| Số cộng đồng Louvain (`louvain_communities`) | 18 | 16 | 19 |
| Modularity Q (Louvain) (`modularity_louvain`) | 0,4489 | 0,4939 | 0,4845 |
| Thời gian tính độ đo (giây) (`compute_seconds`) | 60,1818 | 40,6768 | 51,8732 |
| GN: số đỉnh xét (`gn_nodes`) | 249 | 251 | 250 |
| GN: Q tốt nhất (`gn_best_modularity`) | 0,2659 | 0,3480 | 0,3239 |
| GN: số cộng đồng tại Q tốt nhất (`gn_best_k`) | 36 | 25 | 32 |
| GN: k tối đa đã xét (`gn_max_k_checked`) | 40 | 40 | 40 |
| GN: thời gian (giây) (`gn_seconds`) | 59,4702 | 39,9793 | 51,2114 |
| Louvain không trọng số: Q (`louvain_unweighted_modularity`) | 0,4019 | 0,4421 | 0,4347 |
| Louvain không trọng số: số cộng đồng (`louvain_unweighted_communities`) | 18 | 16 | 16 |
| Power-law γ (`powerlaw_gamma`) | 4,5467 | 2,5747 | 2,6435 |
| Power-law k_min (`powerlaw_kmin`) | 38 | 16 | 16 |
| Power-law số đỉnh ở đuôi (`powerlaw_tail_nodes`) | 50 | 134 | 143 |
| Power-law KS (`powerlaw_ks`) | 0,1137 | 0,1108 | 0,0938 |
| Ngưỡng Jaccard (`jaccard_threshold`) | 0,2500 | 0,2500 | 0,2500 |

**Bảng 3.21. Toàn bộ chỉ tiêu G3**

| Chỉ tiêu (cột) | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| Số đỉnh (`nodes`) | 374 | 371 | 370 |
| Số cạnh (`edges`) | 1.316 | 1.381 | 1.391 |
| Mật độ (`density`) | 0,0189 | 0,0201 | 0,0204 |
| Bậc trung bình (`avg_degree`) | 7,0374 | 7,4447 | 7,5189 |
| Số thành phần liên thông (`components`) | 13 | 10 | 7 |
| Số đỉnh thành phần lớn nhất (LCC) (`lcc_nodes`) | 345 | 350 | 357 |
| Hệ số phân cụm TB (`avg_clustering`) | 0,5149 | 0,5611 | 0,5122 |
| Transitivity (`transitivity`) | 0,6454 | 0,6690 | 0,6679 |
| Đường đi ngắn nhất TB (LCC) (`avg_path_length_lcc`) | 5,6952 | 5,6750 | 5,6705 |
| Đường kính (LCC) (`diameter_lcc`) | 17 | 14 | 14 |
| Assortativity theo bậc (`assortativity`) | 0,6165 | 0,6005 | 0,6562 |
| Số cộng đồng Louvain (`louvain_communities`) | 27 | 23 | 20 |
| Modularity Q (Louvain) (`modularity_louvain`) | 0,8358 | 0,8443 | 0,8363 |
| Thời gian tính độ đo (giây) (`compute_seconds`) | 34,3414 | 24,5849 | 37,1930 |
| GN: số đỉnh xét (`gn_nodes`) | 374 | 371 | 370 |
| GN: Q tốt nhất (`gn_best_modularity`) | 0,8045 | 0,8260 | 0,8066 |
| GN: số cộng đồng tại Q tốt nhất (`gn_best_k`) | 26 | 22 | 23 |
| GN: k tối đa đã xét (`gn_max_k_checked`) | 40 | 40 | 40 |
| GN: thời gian (giây) (`gn_seconds`) | 33,5918 | 23,8528 | 36,1405 |
| Louvain không trọng số: Q (`louvain_unweighted_modularity`) | 0,8090 | 0,8287 | 0,8167 |
| Louvain không trọng số: số cộng đồng (`louvain_unweighted_communities`) | 25 | 21 | 17 |
| Power-law γ (`powerlaw_gamma`) | 2,9230 | 2,5054 | 2,8913 |
| Power-law k_min (`powerlaw_kmin`) | 7 | 6 | 8 |
| Power-law số đỉnh ở đuôi (`powerlaw_tail_nodes`) | 170 | 193 | 145 |
| Power-law KS (`powerlaw_ks`) | 0,1030 | 0,1255 | 0,1197 |
| Ngưỡng Jaccard (`jaccard_threshold`) | 0,2500 | 0,2500 | 0,2500 |

**Bảng 3.22. Toàn bộ chỉ tiêu G4**

| Chỉ tiêu (cột) | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| Số đỉnh (`nodes`) | 259 | 260 | 226 |
| Số cạnh (`edges`) | 10.542 | 10.788 | 9.215 |
| Mật độ (`density`) | 0,1578 | 0,1602 | 0,1812 |
| Bậc trung bình (`avg_degree`) | 40,7027 | 41,4923 | 40,7743 |
| Số đỉnh thành phần lớn nhất (LCC) (`lcc_nodes`) | 257 | 256 | 224 |
| Hệ số phân cụm TB (`avg_clustering`) | 0,4700 | 0,4521 | 0,4637 |
| Transitivity (`transitivity`) | 0,5845 | 0,5684 | 0,5444 |
| Đường đi ngắn nhất TB (LCC) (`avg_path_length_lcc`) | 1,8558 | 1,7984 | 1,7399 |
| Đường kính (LCC) (`diameter_lcc`) | 4 | 4 | 4 |
| Assortativity theo bậc (`assortativity`) | −0,0717 | −0,0187 | −0,1348 |
| Số cộng đồng Louvain (`louvain_communities`) | 6 | 6 | 5 |
| Modularity Q (Louvain) (`modularity_louvain`) | 0,3685 | 0,3642 | 0,3184 |
| Thành phần liên thông yếu (`weak_components`) | 2 | 3 | 2 |
| Thành phần liên thông mạnh (`strong_components`) | 17 | 13 | 35 |
| Reciprocity (`reciprocity`) | 0,3415 | 0,3454 | 0,3377 |
| Số đỉnh SCC lớn nhất (`scc_nodes`) | 243 | 248 | 192 |
| Đường đi TB có hướng (SCC) (`scc_avg_path_length`) | 2,1242 | 2,0691 | 1,9803 |
| Đường kính có hướng (SCC) (`scc_diameter`) | 6 | 5 | 4 |
| Power-law γ (bậc vào) (`in_powerlaw_gamma`) | 6,2016 | 5,2177 | 3,8357 |
| Power-law k_min (bậc vào) (`in_powerlaw_kmin`) | 77 | 69 | 59 |
| Power-law số đỉnh ở đuôi (bậc vào) (`in_powerlaw_tail_nodes`) | 50 | 64 | 77 |
| Power-law KS (bậc vào) (`in_powerlaw_ks`) | 0,1458 | 0,0866 | 0,1252 |
| Spearman(authority, điểm TB) (`spearman_authority_vs_avg_score`) | −0,4013 | −0,4098 | 0,2349 |
| Spearman(PageRank, điểm TB) (`spearman_pagerank_vs_avg_score`) | 0,5670 | 0,5421 | 0,6075 |
| Khoảng điểm tối đa (`score_gap`) | 2 | 2 | 2 |

*Nguồn Bảng 3.19–3.22: `data/network/summary.csv`; bảng sinh bằng `scripts/report_sna_tables.py`.*

## 3.4. Nhận xét cấu trúc và thay đổi 2024–2026

**Dấu hiệu thế giới nhỏ.** G2 có đường đi trung bình trong LCC 2,75–3,43 bước và clustering trung bình 0,55–0,56, gấp 6–7 lần mật độ 0,08. Đây là dấu hiệu phù hợp cấu trúc thế giới nhỏ; đồ án chưa so với mô hình null cùng phân bố bậc nên không khẳng định chính thức.

**Mở rộng danh mục ngành ở G1.** Cạnh tăng 4.429 → 5.046 (+13,9%) trong khi số trường gần như giữ nguyên (276 → 276) và số ngành tăng 413 → 421; số ngành trung bình mỗi trường tăng 16,05 → 18,28. Cạnh không đồng nghĩa chỉ tiêu hay số sinh viên.

**G2, G3 ở ngưỡng 0,25.** G2 giảm 11 → 8 thành phần, LCC tăng 219 → 232 đỉnh; G3 giảm 13 → 7 thành phần, 27 → 20 cộng đồng, transitivity tăng 0,6454 → 0,6679 trong khi Q giữ ≈ 0,84. Phân tích độ nhạy (mục 4.5) cho thấy chiều “liên thông hơn” của G2/G3 chỉ đúng ở 0,25, còn chiều tăng Q của G2 và transitivity của G3 vững hơn.

**G4 cần tách biến động cấu trúc khỏi độ phủ.** Đỉnh giảm 259 → 226, cạnh 10.542 → 9.215, mật độ tăng 0,158 → 0,181 vì mẫu số giảm; số trường có điểm THPT thang 30 (có mã ngành) giảm 272 → 238 (Bảng 4.6). Không đủ căn cứ kết luận cạnh tranh ngoài thực tế giảm.

*Nguồn mục 3.4: `data/network/summary.csv`, `data/eduradar.db`, `docs/do_nhay_sna.md`.*

## 3.5. Xu hướng mạng 5 năm (bổ sung)

Các mạng 2022–2023 được dựng riêng với cùng định nghĩa G1–G4. Nguồn hai năm cũ thiếu nhiều nhãn xét tuyển,
gồm xét tuyển kết hợp, xét thẳng, chứng chỉ quốc tế và V-SAT. Hàng G1 chỉ THPT dùng cùng một phương thức
ở cả năm năm để so sánh công bằng hơn. Độ phủ trường và ngành vẫn khác nhau giữa các năm.

**Bảng 3.23. Quy mô G1**

| Phạm vi | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | --- | --- | --- | --- |
| G1 mọi phương thức | 266 / 430 / 3.985 | 267 / 420 / 4.124 | 276 / 413 / 4.429 | 278 / 419 / 4.662 | 276 / 421 / 5.046 |
| G1 chỉ THPT | 266 / 429 / 3.971 | 266 / 412 / 4.076 | 276 / 407 / 4.384 | 271 / 410 / 4.539 | 238 / 389 / 4.455 |

Nguồn: `data/network/summary.csv` và `data/network_2022_2023/summary.csv`. Mỗi ô là số trường / ngành / cạnh. G1 chỉ THPT tính từ `data/eduradar.db`, dùng dòng THPT đã gán mã ngành.

**Bảng 3.24. Độ đo toàn mạng**

| Mạng | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | --- | --- | --- | --- |
| G1 Trường–Ngành | 0,0165 / 3,4006 / 10 / 0,1321 / 0,4056 | 0,0175 / 3,3351 / 8 / 0,1371 / 0,3976 | 0,0187 / 3,3014 / 8 / 0,1291 / 0,4079 | 0,0192 / 3,3171 / 8 / 0,1279 / 0,3929 | 0,0208 / 3,2793 / 7 / 0,1227 / 0,3619 |
| G2 Trường–Trường | 0,0830 / 3,4682 / 16 / 0,5673 / 0,4714 | 0,0838 / 2,9617 / 8 / 0,5354 / 0,4678 | 0,0836 / 2,7499 / 8 / 0,5582 / 0,4489 | 0,0790 / 3,4301 / 13 / 0,5493 / 0,4939 | 0,0816 / 3,2444 / 12 / 0,5485 / 0,4845 |
| G3 Ngành–Ngành | 0,0184 / 5,6727 / 14 / 0,5449 / 0,8442 | 0,0198 / 5,4344 / 14 / 0,5618 / 0,8400 | 0,0189 / 5,6952 / 17 / 0,5149 / 0,8358 | 0,0201 / 5,6750 / 14 / 0,5611 / 0,8443 | 0,0204 / 5,6705 / 14 / 0,5122 / 0,8363 |
| G4 Cạnh tranh | 0,1429 / 1,8969 / 5 / 0,4343 / 0,3620 | 0,1541 / 1,8594 / 4 / 0,4651 / 0,3709 | 0,1578 / 1,8558 / 4 / 0,4700 / 0,3685 | 0,1602 / 1,7984 / 4 / 0,4521 / 0,3642 | 0,1812 / 1,7399 / 4 / 0,4637 / 0,3184 |
| G1 chỉ THPT | 0,0165 / 3,4068 / 10 / 0,1324 / 0,4602 | 0,0178 / 3,3288 / 8 / 0,1379 / 0,4355 | 0,0188 / 3,2852 / 8 / 0,1281 / 0,4277 | 0,0196 / 3,2715 / 8 / 0,1230 / 0,4197 | 0,0227 / 3,1598 / 7 / 0,1155 / 0,3759 |

Nguồn: `data/network/summary.csv` và `data/network_2022_2023/summary.csv`. G1 chỉ THPT tính từ `data/eduradar.db` theo cùng quy tắc dựng G1.
Mỗi ô theo thứ tự mật độ / đường đi trung bình / đường kính / clustering / modularity Louvain.
Đường đi và đường kính tính trên thành phần liên thông lớn nhất và bỏ hướng cạnh đối với G4.
G1 dùng clustering hai phía Latapy.

# Chương 4. Thuật toán áp dụng

## 4.1. Louvain: phát hiện cộng đồng trường và ngành

**Mục tiêu và lý do chọn.** Nhận diện nhóm trường có danh mục ngành giống nhau (G2) và khối ngành thường mở cùng nhau (G3). Louvain xử lý được trọng số Jaccard, nhanh ở quy mô vài trăm đỉnh và cho phân hoạch đưa lên web (màu nút, bộ lọc cộng đồng).

**Nguyên lý và mã giả.** Hai pha luân phiên: chuyển từng đỉnh sang cộng đồng láng giềng nếu làm tăng $Q$, rồi gộp mỗi cộng đồng thành siêu đỉnh và lặp lại. Kết quả là tối ưu cục bộ.

```text
khởi tạo mỗi đỉnh là một cộng đồng
lặp:
    với từng đỉnh, chuyển sang cộng đồng láng giềng có ΔQ dương lớn nhất
    lặp đến khi không còn cải thiện
    gộp cộng đồng thành siêu đỉnh (cộng trọng số cạnh)
dừng khi Q không tăng; trả phân hoạch, tính Q trên mạng gốc
```

**Tham số và độ phức tạp.** `louvain_communities(g, weight="weight", seed=42)`, resolution 1. Mỗi lượt cục bộ khoảng $O(m)$; thực nghiệm dưới 1 giây cho G2/G3. Seed cố định để tái lập; độ dao động theo seed đo ở mục 4.5.

**Kết quả.** Số cộng đồng và Q ba năm ở Bảng 3.17. Năm 2026:

**Bảng 4.1. Cộng đồng G2 năm 2026 và trường tiêu biểu**

| Cộng đồng | Số đỉnh | Bốn đỉnh bậc cao nhất |
| --- | --- | --- |
| 1 | 61 | Trường Đại Học Ngoại Ngữ Tin Học TPHCM; Trường Đại Học Công Nghệ và Quản Lý Hữu Nghị; Trường Đại học Hùng Vương TPHCM; Trường Đại Học Kinh Tế Kỹ Thuật Bình Dương |
| 2 | 41 | Đại học Kinh Tế TPHCM - Phân hiệu Vĩnh Long; Trường Đại Học Ngân Hàng TPHCM; Học Viện Ngân Hàng; Trường Đại Học Kinh Tế Công Nghiệp Long An |
| 3 | 34 | Trường Đại Học Hải Phòng; Trường Đại Học Hà Tĩnh; Trường Đại Học Hùng Vương; Trường Đại Học Hải Dương |
| 4 | 26 | Trường Đại học Y Dược - ĐHQG Hà Nội; Trường Đại học Kỹ thuật Y Dược Đà Nẵng; Trường Y Dược Đà Nẵng; Trường Đại Học Y Dược Huế |
| 5 | 22 | Trường Đại Học Thủy Lợi; Phân hiệu Đại học Xây dựng miền Trung tại Đà Nẵng; Trường Đại Học Xây Dựng Miền Trung; Trường Đại Học Giao Thông Vận Tải (Cơ sở 2) |
| 6 | 19 | Học Viện Công Nghệ Bưu Chính Viễn Thông; Trường Đại học Công Nghệ Thông Tin và Truyền Thông Thái Nguyên; Trường Đại Học Sư Phạm Kỹ Thuật Vinh; Trường Đại Học Tiền Giang |
| 7 | 6 | Trường Ngoại Ngữ Thái Nguyên; Trường Đại Học Ngoại Ngữ Đà Nẵng; Trường Đại Học Ngoại Ngữ Huế; Học Viện Khoa Học Quân Sự - Hệ Dân sự |
| 8 | 6 | Khoa Giáo Dục Thể Chất Huế; Trường Đại Học Sư Phạm Thể Dục Thể Thao TPHCM; Trường Đại Học Thể Dục Thể Thao Bắc Ninh; Trường Đại Học Sư Phạm Thể Dục Thể Thao Hà Nội |
| 9 | 5 | Trường Đại Học Luật Hà Nội; Trường Đại học Luật Huế; Trường Đại học Kiểm Sát ; Học viện Tòa án |
| 10 | 5 | Trường Đại Học Nghệ Thuật Huế; Trường Đại Học Mỹ Thuật Công Nghiệp; Trường Đại Học Mỹ Thuật Việt Nam; Trường Đại Học Mỹ Thuật TPHCM |
| 11 | 5 | Học Viện Hành Chính và Quản trị công; Học Viện Thanh Thiếu Niên Việt Nam; Học viện cán bộ TPHCM; Trường Đại Học Văn Hóa Hà Nội |
| 12 | 4 | Trường Đại Học Khoa Học Thái Nguyên; Trường Đại Học Khoa Học Tự Nhiên Hà Nội; Trường Đại Học Khoa Học Huế; Trường Đại Học Khoa Học Tự Nhiên TPHCM |
| 13 | 4 | Học Viện An Ninh Nhân Dân; Trường Đại Học An Ninh Nhân Dân; Học Viện Cảnh Sát Nhân Dân; Trường Đại Học Cảnh Sát Nhân Dân |
| 14 | 2 | Trường Sĩ Quan Lục Quân 1 - Đại học Trần Quốc Tuấn; Trường Sĩ Quan Lục Quân 2 - Đại học Nguyễn Huệ |
| 15 | 2 | Học Viện Chính Trị Công An Nhân Dân; Trường Sĩ Quan Chính Trị - Đại Học Chính Trị |
| 16 | 2 | Học Viện Âm Nhạc Huế; Nhạc Viện TPHCM |
| 17 | 2 | Học viện Phòng cháy chữa cháy và Cứu nạn cứu hộ; Học viện Phòng cháy chữa cháy và cứu nạn cứu hộ (phía Nam) |
| 18 | 2 | Trường Đại Học Khoa Học Xã Hội và Nhân Văn Hà Nội; Trường Đại Học Khoa Học Xã Hội và Nhân Văn TPHCM |
| 19 | 2 | Trường Đại Học Sân Khấu Điện Ảnh TPHCM; Trường Đại Học Sân Khấu Điện Ảnh Hà Nội |

**Bảng 4.2. Cộng đồng G3 năm 2026 và ngành tiêu biểu**

| Cộng đồng | Số đỉnh | Bốn đỉnh bậc cao nhất |
| --- | --- | --- |
| 1 | 48 | Logistics và quản lý chuỗi cung ứng; Tài chính - Ngân hàng; Quản trị khách sạn; Truyền thông đa phương tiện |
| 2 | 45 | Hán Nôm; Quản lý thông tin; Ngôn ngữ Đức; Lưu trữ học |
| 3 | 38 | Kỹ thuật xây dựng; Kỹ thuật cơ điện tử; Kỹ thuật môi trường; Kỹ thuật cơ khí |
| 4 | 36 | Công nghệ chế biến thuỷ sản; Phát triển nông thôn; Công nghệ chế biến lâm sản; Quản lý thủy sản |
| 5 | 33 | Sư phạm Địa lý; Giáo dục Chính trị; Giáo dục Công dân; Sư phạm Lịch sử - Địa lý |
| 6 | 27 | Sinh học; Hải dương học; Vật lý Y khoa; Quản lý năng lượng |
| 7 | 25 | Khí tượng và khí hậu học; Toán kinh tế; Thủy văn học; Quản lý tài nguyên nước |
| 8 | 23 | Nhạc công kịch hát dân tộc; Biên kịch điện ảnh; Diễn viên kịch, điện ảnh - truyền hình; Đạo diễn điện ảnh, truyền hình |
| 9 | 21 | Kỹ thuật trắc địa - bản đồ; Địa chất học; Quản lý và phân tích dữ liệu khoa học; Địa tin học |
| 10 | 20 | Robot và trí tuệ nhân tạo; Kỹ thuật công nghiệp; Công nghệ may; Hệ thống nhúng và IoT |
| 11 | 16 | Y học dự phòng; Y học cổ truyền; Răng - Hàm - Mặt; Kỹ thuật hình ảnh y học |
| 12 | 10 | Chăn nuôi; Quản lý tài nguyên rừng; Thú y; Quản lý đất đai |
| 13 | 10 | Piano; Âm nhạc học; Biểu diễn nhạc cụ truyền thống; Sáng tác âm nhạc |
| 14 | 5 | Kinh doanh xuất bản phẩm; Sáng tác văn học; Di sản học; Bảo tàng học |
| 15 | 3 | Khoa học và Kỹ thuật máy tính; Công nghệ Thực phẩm và sức khỏe; Nông nghiệp thông minh và bền vững |
| 16 | 2 | Nghiệp vụ An ninh; An ninh mạng và phòng chống tội phạm công nghệ cao |
| 17 | 2 | Công nghệ kỹ thuật máy tính; Công nghệ kỹ thuật nhiệt |
| 18 | 2 | Du lịch điện tử; Quản trị du lịch và khách sạn |
| 19 | 2 | Khoa học y sinh; Quản lý bệnh viện |
| 20 | 2 | Kinh tế thể thao; Quản trị công nghệ truyền thông |

*Nguồn: `data/network/metrics/g2_uni_uni_2026.csv`, `g3_major_major_2026.csv`, cột `community` (1 = cộng đồng đông nhất); tên từ DB.*

**Đánh giá.** G2 tách được các nhóm dễ giải thích: trường tư đa ngành phía Nam, kinh tế – ngân hàng, đại học địa phương đa ngành, y dược, xây dựng – giao thông, công nghệ thông tin – viễn thông, ngoại ngữ, thể thao, luật, mỹ thuật, công an – quân đội. G3 có khối nông – lâm – thủy sản, kinh tế – dịch vụ, khoa học xã hội – ngôn ngữ, sư phạm, khoa học tự nhiên, kỹ thuật, nghệ thuật, y dược. Nhãn lĩnh vực là diễn giải thủ công từ tên tiêu biểu. Cộng đồng nhỏ (2–4 đỉnh) thường là thành phần tách rời.

## 4.2. Girvan–Newman trên toàn đồ thị, so với Louvain

**Mục tiêu và lý do chọn.** Girvan–Newman (GN) phát hiện cộng đồng bằng cách cắt cầu nối, bổ sung góc nhìn cho Louvain (tối ưu $Q$ trực tiếp). GN chạy trên **toàn bộ** G2 (250 đỉnh) và G3 (370 đỉnh) năm 2026, không lấy mẫu.

**Nguyên lý và mã giả.**

```text
lặp (community.girvan_newman):
    tính edge betweenness, xoá cạnh lớn nhất đến khi tách thêm một thành phần
    tính Q không trọng số của phân hoạch trên đồ thị gốc; giữ Q lớn nhất
dừng khi đủ 40 cộng đồng hoặc quá 300 giây
chạy Louvain không trọng số (seed 42) trên cùng đồ thị để so
```

**Tham số và độ phức tạp.** Edge betweenness không trọng số; $Q$ và Louvain so sánh đều **không trọng số** (`weight=None`) để cùng điều kiện. Chi phí GN xấu nhất $O(m^2n)$ cho mỗi lần tách hoàn toàn; vì vậy dừng ở $k\le40$.

**Kết quả.**

**Bảng 4.3. Girvan–Newman toàn đồ thị so với Louvain**

| Mạng / chỉ tiêu | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| G2: GN: số đỉnh xét | 249 | 251 | 250 |
| G2: GN: số cộng đồng tại Q tốt nhất | 36 | 25 | 32 |
| G2: GN: Q tốt nhất | 0,2659 | 0,3480 | 0,3239 |
| G2: Louvain không trọng số: số cộng đồng | 18 | 16 | 16 |
| G2: Louvain không trọng số: Q | 0,4019 | 0,4421 | 0,4347 |
| G2: Số cộng đồng Louvain | 18 | 16 | 19 |
| G2: Modularity Q (Louvain) | 0,4489 | 0,4939 | 0,4845 |
| G2: GN: thời gian (giây) | 59,4702 | 39,9793 | 51,2114 |
| G3: GN: số đỉnh xét | 374 | 371 | 370 |
| G3: GN: số cộng đồng tại Q tốt nhất | 26 | 22 | 23 |
| G3: GN: Q tốt nhất | 0,8045 | 0,8260 | 0,8066 |
| G3: Louvain không trọng số: số cộng đồng | 25 | 21 | 17 |
| G3: Louvain không trọng số: Q | 0,8090 | 0,8287 | 0,8167 |
| G3: Số cộng đồng Louvain | 27 | 23 | 20 |
| G3: Modularity Q (Louvain) | 0,8358 | 0,8443 | 0,8363 |
| G3: GN: thời gian (giây) | 33,5918 | 23,8528 | 36,1405 |

*Nguồn: `data/network/summary.csv`, các cột `gn_*`, `louvain_unweighted_*`, `louvain_communities`, `modularity_louvain`.*

**Đánh giá.** Trên G3, GN đạt Q = 0,8066 gần Louvain không trọng số (0,8167): cấu trúc khối rõ đến mức cắt cầu nối cũng tìm ra gần đúng phân hoạch tối ưu. Trên G2, GN chỉ đạt 0,3239 so với 0,4347 của Louvain: G2 dày, nhiều đường song song, việc cắt cạnh betweenness cao tách ra các mảnh nhỏ trước khi chạm ranh giới cộng đồng. GN chậm hơn Louvain hàng trăm lần (≈ 51 giây so với dưới 1 giây). Louvain được chọn cho web; GN dùng để kiểm chứng.

## 4.3. HITS, PageRank và tương quan Spearman với điểm chuẩn

**Mục tiêu và lý do chọn.** Kiểm xem vị trí trong mạng cạnh tranh G4 có phản ánh mức điểm của trường không. Spearman dùng hạng nên không cần quan hệ tuyến tính.

**Nguyên lý và mã giả.**

```text
dựng G4 (THPT thang 30, không cờ, điểm cao nhất theo trường–ngành, khoảng 2)
chạy HITS (1000 vòng) và PageRank có trọng số (α = 0,85)
điểm TB của trường = MEAN(score) các dòng THPT thang 30 có mã ngành
ρ = Pearson(rank(độ đo), rank(điểm TB)) trên các trường có cả hai
```

**Tham số và độ phức tạp.** Mỗi vòng lặp HITS/PageRank là một phép nhân ma trận thưa $O(m)$; xếp hạng $O(n\log n)$. Điểm TB không lọc cờ và không lấy MAX, nên chịu ảnh hưởng cơ cấu chương trình của trường.

**Kết quả.**

**Bảng 4.4. Tương quan hạng với điểm THPT trung bình**

| Mạng / chỉ tiêu | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| G4: Số đỉnh | 259 | 260 | 226 |
| G4: Số cạnh | 10.542 | 10.788 | 9.215 |
| G4: Spearman(authority, điểm TB) | −0,4013 | −0,4098 | 0,2349 |
| G4: Spearman(PageRank, điểm TB) | 0,5670 | 0,5421 | 0,6075 |

**Bảng 4.5. Số trường / authority trung bình theo nhóm điểm THPT trung bình**

| Nhóm điểm TB | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| ≤ 17 | 71 / 0,00650 | 76 / 0,00684 | 69 / 0,00309 |
| (17; 19] | 35 / 0,00845 | 25 / 0,00524 | 29 / 0,00749 |
| (19; 21] | 39 / 0,00318 | 52 / 0,00351 | 49 / 0,00667 |
| (21; 23] | 34 / 0,00170 | 51 / 0,00210 | 38 / 0,00362 |
| (23; 25] | 41 / 0,00069 | 28 / 0,00079 | 26 / 0,00295 |
| > 25 | 39 / 0,00084 | 28 / 0,00135 | 15 / 0,00189 |

**Bảng 4.6. Các cặp trường–ngành dùng dựng G4**

| Chỉ tiêu | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| Cặp trường–ngành (THPT 30, không cờ, điểm cao nhất) | 4.270 | 4.518 | 4.445 |
| Cặp đúng 15 điểm | 884 | 1.134 | 1.430 |
| Cặp ≤ 16 điểm | 1.385 | 1.544 | 1.630 |
| Trường có điểm THPT 30 (trước lọc cờ, bỏ cô lập) | 272 | 270 | 238 |

*Nguồn: `data/network/summary.csv`, `metrics/g4_competition_<năm>.csv`, `data/eduradar.db`.*

**Đánh giá.** PageRank tương quan dương ổn định (0,54–0,61): dòng “nhắm lên” nhiều bước dồn về trường điểm cao. Authority âm năm 2024–2025 vì HITS dồn vào lõi dày nhất là các trường điểm thấp – trung bình nhiều ngành (Bảng 4.5); năm 2026 số cặp đúng 15 điểm tăng mạnh và nhóm > 25 điểm còn ít trường, authority chuyển sang nhóm 17–21 điểm nên tương quan thành dương. Đây là mô tả trong mẫu, chưa có kiểm định ý nghĩa thống kê.

![Hạng PageRank và điểm trung bình](fig/g4_pagerank_score.png)

*Hình 4.1. Hạng PageRank G4 (1 = cao nhất) và điểm THPT trung bình theo trường, ba năm. Nguồn: `metrics/g4_competition_<năm>.csv`, `data/eduradar.db`; script `scripts/build_report_figures.py`.*

## 4.4. Adamic–Adar: dự đoán liên kết ngành

**Mục tiêu và lý do chọn.** Xếp hạng các cặp ngành **chưa có cạnh** G3 nhưng có nhiều láng giềng chung ít phổ biến, để dự đoán cặp ngành sẽ được mở cùng nhau.

**Nguyên lý và mã giả.** $AA(x,y)=\sum_{z\in N(x)\cap N(y)}\dfrac{1}{\ln|N(z)|}$.

```text
với mọi cặp chưa có cạnh trong G3 năm gốc: cộng 1/ln(bậc láng giềng chung)
giữ 300 cặp AA cao nhất
kiểm: bao nhiêu cặp thành cạnh ở G3 năm đích; so tỉ lệ nền ngẫu nhiên
```

**Tham số và độ phức tạp.** `nx.adamic_adar_index` trên mọi non-edge, không trọng số; xấu nhất $O(n^2\Delta)$.

**Kết quả.**

**Bảng 4.7. Mười cặp AA cao nhất G3 năm 2026**

| Hạng | Ngành A | Ngành B | AA |
| --- | --- | --- | --- |
| 1 | Văn học | Giáo dục Chính trị | 5,0762 |
| 2 | Giáo dục Công dân | Sư phạm Tiếng Anh | 5,0363 |
| 3 | Kinh doanh quốc tế | Quản trị dịch vụ du lịch và lữ hành | 5,0023 |
| 4 | Tâm lý học giáo dục | Việt Nam học | 4,8374 |
| 5 | Tâm lý học giáo dục | Văn học | 4,7365 |
| 6 | Giáo dục Mầm non | Việt Nam học | 4,6962 |
| 7 | Giáo dục Thể chất | Việt Nam học | 4,6962 |
| 8 | Truyền thông đa phương tiện | Kế toán | 4,6943 |
| 9 | Công nghệ thông tin | Công nghệ tài chính | 4,6943 |
| 10 | Kỹ thuật trắc địa - bản đồ | Kỹ thuật Dầu khí | 4,4406 |

*Nguồn: `data/network/metrics/link_prediction_2026.csv`.*

**Bảng 4.8. Kiểm chứng theo thời gian (top 300)**

| Gốc → đích | Trúng top 10 | Trúng top 100 | Trúng top 300 (precision) | Tỉ lệ nền | Gấp nền |
| --- | --- | --- | --- | --- | --- |
| 2024 → 2025 | 5 | 25 | 55 (18,3%) | 0,32% | 57,2 lần |
| 2025 → 2026 | 1 | 19 | 36 (12,0%) | 0,31% | 38,3 lần |
| 2024 → 2026 | 8 | 29 | 68 (22,7%) | 0,53% | 42,6 lần |

*Nguồn: `scripts/report_network_supplement.py` (dựng lại G3 từ DB bằng hàm của `sna/build.py`, Jaccard 0,25).*

**Đánh giá.** Dự đoán tốt hơn nền ngẫu nhiên hàng chục lần ở mọi cặp năm; precision@300 hai năm (2024 → 2026) cao hơn một năm vì có thêm thời gian để cạnh xuất hiện. Kết quả vững theo ngưỡng (Bảng 4.11). Mô hình dự đoán đồng xuất hiện trong danh mục trường, không dự báo điểm chuẩn hay nhu cầu lao động.

## 4.5. Độ nhạy tham số và độ ổn định cộng đồng

**Mục tiêu.** Jaccard 0,25 và khoảng 2 điểm là tham số chọn tay; cần biết kết luận nào đổi khi tham số đổi.

**Cách làm.** Mỗi lần đổi một tham số; dựng lại mạng bằng chính hàm của `sna/build.py` (cấu hình chuẩn trùng `summary.csv`); so phân hoạch Louvain bằng ARI và NMI trên đỉnh chung:

$$\operatorname{ARI}=\frac{\sum_{ij}\binom{n_{ij}}2-\left[\sum_i\binom{a_i}2\sum_j\binom{b_j}2\right]/\binom n2}{\frac12\left[\sum_i\binom{a_i}2+\sum_j\binom{b_j}2\right]-\left[\sum_i\binom{a_i}2\sum_j\binom{b_j}2\right]/\binom n2},\qquad\operatorname{NMI}=\frac{2I(X;Y)}{H(X)+H(Y)}.$$

Mức nền là ARI giữa 20 seed Louvain và seed 42 ở cùng ngưỡng 0,25. Toàn bộ số liệu: `docs/do_nhay_sna.md` (sinh bằng `scripts/report_sensitivity.py`).

**Kết quả.**

**Bảng 4.10. Độ nhạy G2 theo ngưỡng Jaccard (2026)**

| Độ đo | 0,15 | 0,20 | 0,25 | 0,30 | 0,35 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Số đỉnh | 262 | 259 | 250 | 237 | 218 |
| Số cạnh | 7.472 | 4.446 | 2.540 | 1.332 | 720 |
| Mật độ | 0,218 | 0,133 | 0,082 | 0,048 | 0,030 |
| Số thành phần | 5 | 6 | 8 | 14 | 23 |
| LCC (đỉnh) | 250 | 245 | 232 | 201 | 141 |
| LCC (%) | 95,4 | 94,6 | 92,8 | 84,8 | 64,7 |
| Đường đi TB (LCC) | 2,21 | 2,63 | 3,24 | 3,75 | 3,93 |
| Clustering TB | 0,657 | 0,610 | 0,548 | 0,523 | 0,439 |
| Modularity Louvain | 0,257 | 0,363 | 0,484 | 0,615 | 0,703 |
| Số cộng đồng | 10 | 11 | 19 | 22 | 30 |

Năm 2024 (0,15 / 0,25 / 0,35): Q = 0,242 / 0,449 / 0,668; LCC = 251 / 219 / 163 đỉnh; thành phần = 4 / 11 / 20; cộng đồng = 10 / 18 / 26.

**Bảng 4.11. Độ nhạy G3 theo ngưỡng Jaccard (2026)**

| Độ đo | 0,15 | 0,20 | 0,25 | 0,30 | 0,35 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Số đỉnh | 399 | 392 | 370 | 330 | 267 |
| Số cạnh | 3.429 | 2.135 | 1.391 | 906 | 579 |
| Mật độ | 0,043 | 0,028 | 0,020 | 0,017 | 0,016 |
| Số thành phần | 3 | 4 | 7 | 21 | 50 |
| LCC (đỉnh) | 395 | 385 | 357 | 211 | 23 |
| LCC (%) | 99,0 | 98,2 | 96,5 | 63,9 | 8,6 |
| Đường đi TB (LCC) | 3,28 | 4,03 | 5,67 | 12,82 | 1,72 |
| Clustering TB | 0,538 | 0,535 | 0,512 | 0,483 | 0,505 |
| Modularity Louvain | 0,682 | 0,775 | 0,836 | 0,879 | 0,895 |
| Số cộng đồng | 13 | 14 | 20 | 32 | 50 |

Năm 2024 (0,15 / 0,25 / 0,35): Q = 0,716 / 0,836 / 0,905; LCC = 381 / 345 / 28 đỉnh; thành phần = 5 / 13 / 41; cộng đồng = 16 / 27 / 42.

**Bảng 4.12. Độ nhạy G4 theo khoảng điểm**

| Độ đo | Năm | 1 điểm | 2 điểm | 3 điểm |
| --- | --- | ---: | ---: | ---: |
| Số đỉnh | 2026 | 224 | 226 | 226 |
| Số cạnh | 2026 | 6.098 | 9.215 | 11.492 |
| Mật độ | 2026 | 0,122 | 0,181 | 0,226 |
| Thành phần liên thông mạnh | 2026 | 50 | 35 | 23 |
| Spearman(PageRank, điểm TB) | 2026 | 0,528 | 0,608 | 0,664 |
| Spearman(authority, điểm TB) | 2026 | 0,233 | 0,235 | 0,249 |
| Top 10 PageRank trùng mốc 2 điểm | 2026 | 6 | 10 | 9 |
| Top 10 authority trùng mốc 2 điểm | 2026 | 5 | 10 | 8 |
| Số đỉnh | 2024 | 257 | 259 | 259 |
| Số cạnh | 2024 | 7.107 | 10.542 | 12.731 |
| Mật độ | 2024 | 0,108 | 0,158 | 0,191 |
| Thành phần liên thông mạnh | 2024 | 19 | 17 | 16 |
| Spearman(PageRank, điểm TB) | 2024 | 0,450 | 0,567 | 0,634 |
| Spearman(authority, điểm TB) | 2024 | −0,384 | −0,401 | −0,309 |
| Top 10 PageRank trùng mốc 2 điểm | 2024 | 7 | 10 | 9 |
| Top 10 authority trùng mốc 2 điểm | 2024 | 7 | 10 | 10 |

**Bảng 4.13. Độ ổn định cộng đồng Louvain (2026)**

| So sánh | G2: ARI / NMI (đỉnh chung) | G3: ARI / NMI (đỉnh chung) |
| --- | --- | --- |
| 0,15 so với 0,25 | 0,525 / 0,725 (250) | 0,639 / 0,774 (370) |
| 0,35 so với 0,25 | 0,598 / 0,804 (218) | 0,521 / 0,808 (267) |
| 0,15 so với 0,35 | 0,406 / 0,663 (218) | 0,426 / 0,753 (267) |
| Mức nền: 20 seed so với seed 42 (0,25) | TB 0,796 (thấp nhất 0,543) / 0,888 | TB 0,907 (thấp nhất 0,863) / 0,956 |

Cụm y dược (10 trường QHY, YDN, DDY, DHY, QSY, TYS, YDS, YHB, YPB, DTY) trong G2 2026:

- Ngưỡng 0,15: 10/10 trường cùng một cộng đồng; tỉ lệ cạnh của cộng đồng đó đi ra ngoài 24,6%.
- Ngưỡng 0,20: 10/10 trường cùng một cộng đồng; tỉ lệ cạnh của cộng đồng đó đi ra ngoài 10,9%.
- Ngưỡng 0,25: 10/10 trường cùng một cộng đồng; tỉ lệ cạnh của cộng đồng đó đi ra ngoài 6,6%.
- Ngưỡng 0,30: 10/10 trường cùng một cộng đồng; tỉ lệ cạnh của cộng đồng đó đi ra ngoài 1,4%.
- Ngưỡng 0,35: 10/10 trường cùng một cộng đồng; tỉ lệ cạnh của cộng đồng đó đi ra ngoài 0,9%.

**Bảng 4.14. Trùng lặp top 10 so với ngưỡng 0,25 (2026)**

| Mạng | Ngưỡng | Bậc | Betweenness | Eigenvector | PageRank |
| --- | --- | ---: | ---: | ---: | ---: |
| G2 | 0,15 | 5/10 | 4/10 | 8/10 | 7/10 |
| G2 | 0,35 | 6/10 | 2/10 | 8/10 | 7/10 |
| G3 | 0,15 | 2/10 | 1/10 | 10/10 | 3/10 |
| G3 | 0,35 | 4/10 | 0/10 | 0/10 | 1/10 |

G2: đỉnh betweenness cao nhất ở 0,25 là `U:VTT`; hạng ở 0,15 / 0,25 / 0,35 = 1 / 1 / 74.


G3: đỉnh betweenness cao nhất ở 0,25 là `M:7420101`; hạng ở 0,15 / 0,25 / 0,35 = 23 / 1 / 76.

**Bảng 4.15. Adamic–Adar G3 2024 → 2026 theo ngưỡng**

| Ngưỡng | Trúng trong top 300 | Tỉ lệ nền | Gấp nền |
| --- | ---: | ---: | ---: |
| 0,15 | 121/300 | 0,01426 | 28,3 |
| 0,25 | 68/300 | 0,00532 | 42,6 |
| 0,35 | 57/300 | 0,00361 | 52,6 |

**Bảng 4.16. Mức dao động điểm chuẩn giữa hai năm liền kề**

Điểm THPT thang 30 cao nhất của cùng (trường, ngành), dòng không cờ.

| Cặp năm | Số cặp | Trung vị mức thay đổi | ≤ 1 điểm | ≤ 2 điểm | ≤ 3 điểm |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2024 → 2025 | 3.985 | 1,00 | 54,7% | 76,3% | 87,6% |
| 2025 → 2026 | 3.957 | 0,95 | 61,1% | 79,5% | 88,8% |

*Nguồn Bảng 4.10–4.16: `docs/do_nhay_sna.md`, `docs/do_nhay_sna.json` (sinh bằng `scripts/report_sensitivity.py`).*

**Đánh giá.** Jaccard 0,25 là ngưỡng lớn nhất mà cả G2 và G3 giữ > 90% đỉnh trong LCC (92,8% và 96,5%); ở 0,30 LCC của G3 còn 63,9%, ở 0,35 còn 8,6% (bước chuyển thẩm thấu), làm các độ đo đường đi mất ý nghĩa; ngưỡng 0,15 làm G2 gần như một khối (Q = 0,257). Khoảng 2 điểm khớp với dao động thực tế: điểm chuẩn cùng trường–ngành giữa hai năm liền kề có trung vị thay đổi 1,00–0,95 điểm và 76,3–79,5% không vượt 2 điểm.

**Kết luận vững:** đuôi nặng ở G1; cụm lĩnh vực rõ ở G3 (Q ≥ 0,68 mọi ngưỡng); cụm y dược luôn cùng một cộng đồng (10/10 ở mọi ngưỡng); PageRank G4 tương quan dương với điểm ở mọi khoảng điểm; dấu authority (âm 2024, dương 2026) giữ ở mọi khoảng điểm; Adamic–Adar tốt hơn nền 28–53 lần. **Kết luận nhạy:** top betweenness (Sinh học hạng 1 chỉ ở 0,25), số cộng đồng chính xác, top eigenvector của G3 (khối mỏ – địa chất ở 0,15–0,25, khối sư phạm ở 0,35) và nhận định G2/G3 “liên thông hơn” qua năm.

## 4.6. Chuyển kết quả mạng thành chỉ số “độ hot” và ngành tương tự

**Mục tiêu.** Đưa kết quả mạng vào tư vấn: một chỉ số tham khảo để sắp xếp lựa chọn và danh sách ngành gần nhau.

**Công thức.** $H=0{,}5S_{trường}+0{,}3S_{ngành}+0{,}2S_{xu\ hướng}$, mỗi phần 0–1:

- $S_{trường}=(101-\text{hạng VNUR})/100$; hạng kế thừa đại học mẹ nhân 0,8; chưa xếp hạng = 0.
- $S_{ngành}$ = percentile của $\Delta k_m=k_m^{2026}-k_m^{2024}$, bậc của nút ngành trong **G1** (số trường mở ngành); 10% ngành cao nhất gắn nhãn “Ngành hot 2026”.
- $S_{xu\ hướng}$ = percentile (trong cùng phương thức) của $s^{2026}-s^{2025}$ của cùng (trường, mã chương trình, phương thức, thang), điểm cao nhất, dòng không cờ; thiếu một năm = 0,5.

Percentile hạng trung bình $p=\dfrac{L+R+1}{2N}$ ($L$: số giá trị nhỏ hơn, $R$: nhỏ hơn hoặc bằng). Ngành tương tự: tối đa 8 láng giềng G3 theo Jaccard giảm dần.

**Bảng 4.9. Phạm vi dữ liệu của chỉ số**

| Thành phần | Kết quả |
| --- | --- |
| Ngành trong tập so sánh tăng bậc G1 (2024 ∪ 2026) | 451 |
| Nhãn “Ngành hot 2026” (10% cao nhất) | 46 |
| Khóa (trường, chương trình, phương thức, thang) đủ 2025 và 2026 | 12.914 |

*Nguồn: `webapp/main.py`, hàm `hot_index`; `data/network/metrics/g1_uni_major_{2024,2026}.csv`.*

**Đánh giá.** Trọng số 50–30–20 là quy ước sản phẩm, chưa hiệu chỉnh bằng dữ liệu kết quả tuyển sinh; H không phải xác suất trúng tuyển. Danh sách ngành tương tự dùng cạnh **đã có** của G3, khác với Adamic–Adar dự đoán cạnh **chưa có**.

# Chương 5. Trực quan hoá và mô phỏng

## 5.1. Công cụ và quy ước đọc hình

NetworkX dựng đồ thị, tính độ đo; Matplotlib vẽ biểu đồ tái lập được (`scripts/build_report_figures.py`); Gephi 0.10 (ForceAtlas2) vẽ hai hình mạng chính từ GEXF do `sna/build.py` xuất (đủ đỉnh, cạnh và thuộc tính độ đo). Web dùng vis-network: kéo, thu phóng, tìm nút, bấm nút để xem độ đo, lọc theo cộng đồng. Mọi độ đo tính trên đồ thị đầy đủ; web chỉ vẽ 1.500 cạnh nặng nhất để giữ tương tác mượt, điều này ghi ngay trên thẻ định nghĩa.

## 5.2. Mạng trường và mạng ngành năm 2026

![Mạng G2 năm 2026](fig/g2_uni_uni_net_2026.png)

*Hình 5.1. G2 năm 2026 (NetworkX, bố cục lực, seed 42); màu = cộng đồng Louvain, kích thước theo bậc, nhãn = 8 đỉnh betweenness cao nhất. Nguồn: `data/eduradar.db`, `metrics/g2_uni_uni_2026.csv`.*

G2 có 250 đỉnh, 2.540 cạnh, 19 cộng đồng, Q = 0,4845. Vị trí trên hình không phải khoảng cách địa lý hay chênh lệch điểm.

![Mạng G3 năm 2026](fig/g3_major_major_net_2026.png)

*Hình 5.2. G3 năm 2026, cùng quy ước Hình 5.1. Nguồn: `metrics/g3_major_major_2026.csv`.*

G3 có 370 đỉnh, 1.391 cạnh, 20 cộng đồng, Q = 0,8363.

![Top 10 betweenness G3](fig/g3_betweenness_top10.png)

*Hình 5.3. Mười ngành betweenness cao nhất G3 2026. Nguồn: `metrics/g3_major_major_2026.csv`.*

## 5.3. Mô phỏng thay đổi tham số

![Độ nhạy Jaccard](fig/sensitivity_jaccard.png)

*Hình 5.4. Tỉ lệ đỉnh trong LCC, modularity và số cạnh của G2/G3 năm 2026 theo ngưỡng Jaccard. Nguồn: `docs/do_nhay_sna.json`.*

Modularity tăng khi ngưỡng tăng vì mạng bị chia nhỏ; LCC của G3 sụp giữa 0,25 và 0,35. Modularity cao hơn vì vậy không tự động là mô hình tốt hơn.

![Độ nhạy khoảng điểm](fig/sensitivity_gap.png)

*Hình 5.5. Số cạnh và Spearman của G4 theo khoảng điểm. Nguồn: `docs/do_nhay_sna.json`.*

Số cạnh G4 2026 tăng 6.098 → 11.492 khi khoảng điểm tăng 1 → 3; dấu tương quan không đổi. Đây là phép đổi tham số mô hình, không phải can thiệp vào tuyển sinh thực tế.

![Tab Mạng SNA trên web](fig/web_network.png)

*Hình 5.6. Tab Mạng SNA (G2 2026) ở 1.280 px: thẻ “Định nghĩa đồ thị”, mốc thu thập của hai đợt, ô tìm nút, bộ lọc cộng đồng, bảng chỉ số có tên tiếng Việt và chú thích công thức khi rê chuột. Ảnh chụp web công khai ngày 05/12/2026.*

## 5.4. Hình mạng vẽ bằng Gephi

Hai hình dưới xuất từ Gephi theo cùng quy ước: mở `data/network/gexf/<mạng>_2026.gexf` (vô hướng), tô màu theo thuộc tính `community` đã tính bằng Louvain (không chạy lại Modularity của Gephi), kích thước theo `degree`, bố cục ForceAtlas2 (Prevent Overlap), chỉ hiện nhãn đỉnh bậc cao, xuất PNG nền trắng.

![Mạng G2 năm 2026 trong Gephi](fig/gephi_g2_2026.png)

*Hình 5.7. G2 năm 2026 trong Gephi, ForceAtlas2, màu = cộng đồng Louvain (19 cộng đồng, Q = 0,4845), kích thước = bậc. Nguồn: `data/network/gexf/g2_uni_uni_2026.gexf`.*

Hình cho thấy một lõi lớn dày đặc gồm các trường tư đa ngành (nhãn LHU, BVU, HUFLIT, GDU, DNU…), sát bên là cụm kinh tế – ngân hàng (KSV, HUB, BAV, TMU, DLA); một cụm lớn khác nằm phía trên lõi, một cụm nhỏ dày tách hẳn bên phải và nhiều cụm 2–6 trường rời rạc ở rìa, đúng với 8 thành phần liên thông của G2.

![Mạng G3 năm 2026 trong Gephi](fig/gephi_g3_2026.png)

*Hình 5.8. G3 năm 2026 trong Gephi, cùng quy ước (20 cộng đồng, Q = 0,8363). Nguồn: `data/network/gexf/g3_major_major_2026.gexf`.*

Các khối ngành tách rõ, giữa các khối có rất ít cạnh: khối kinh tế – dịch vụ (nhãn Logistics), khối địa chất – trắc địa (Kỹ thuật trắc địa – bản đồ), khối khoa học xã hội – ngôn ngữ (Hán Nôm), khối kỹ thuật (Kỹ thuật xây dựng), khối nông – thủy sản (Công nghệ chế biến thủy sản) cùng các khối nhỏ hơn. Hình phù hợp Q ≈ 0,84 và đường đi trung bình 5,67 bước.

# Chương 6. Ứng dụng minh hoạ

## 6.1. Địa chỉ và kiến trúc vận hành

Ứng dụng công khai: [https://diemthidaihoc.com](https://diemthidaihoc.com). Bản tĩnh gồm HTML, CSS, JavaScript và JSON xuất trước bởi `scripts/export_static.py`, chạy được khi máy chủ FastAPI đã tắt. Bản chạy tại máy dùng `webapp/main.py` (FastAPI) truy vấn SQLite cho cùng giao diện `webapp/static/`. Luồng: crawler → raw → `pipeline/clean.py` → SQLite → FastAPI và `sna/build.py`; xuất JSON chỉ là bước đóng gói. Đầu trang hiển thị mốc thu thập lấy từ dữ liệu: **Thu thập: 23/10/2026 (2024–2026), 03/12/2026 (2022–2023)**. Mốc này được tính từ `data/raw/fetch_log.csv`: các năm bắt đầu tải trong cùng một ngày gom thành một đợt, lượt chạy lại tính vào giờ kết thúc của đợt.

## 6.2. Sáu tab và chức năng

**Bảng 6.1. Chức năng của ứng dụng**

| Tab | Chức năng chính | Liên hệ với đồ án |
| --- | --- | --- |
| Theo trường | Tìm tên/mã, lọc tỉnh và năm 2022–2026, mặc định năm mới nhất. Bấm thẻ trường mở đúng năm đang chọn nếu trường có điểm năm đó, nếu không thì mở năm cuối có dữ liệu. Điểm theo phương thức, chương trình, tổ hợp; đề án, học phí có nguồn | Kiểm tra dữ liệu sạch, đơn vị học phí, năm đề án, hạng kế thừa |
| Theo ngành | Tra mã ngành chuẩn hoặc tên chương trình; so trường theo năm, phương thức; gợi ý ngành tương tự từ G3 (năm 2022–2023 chưa dựng mạng trên web nên dùng G3 năm 2024, có ghi rõ năm tham chiếu) | Đưa chuẩn hoá mã ngành và mạng chiếu G3 vào tra cứu |
| Xếp nguyện vọng | Nhập điểm, tổ hợp, 5–15 nguyện vọng và mức mong muốn (1–5 sao); dự báo điểm chuẩn năm sau, xác suất đỗ từng nguyện vọng và thứ tự đăng ký đề xuất | Hiển thị lịch sử đến năm năm. Mô hình dùng ba năm THPT gần nhất |
| Tư vấn chọn ngành | Trắc nghiệm 58 câu (sở thích RIASEC, tính cách MBTI, giá trị, học lực, điều kiện) và bảng điểm; chấm mức phù hợp với 86 ngành, kèm khả năng trúng tuyển và lý do | Kết hợp hồ sơ người dùng với điểm chuẩn THPT 2026 thật |
| Mạng SNA | G1–G4 cho 2024–2026. Thẻ định nghĩa đồ thị; chỉ số nhóm theo chủ đề, tên tiếng Việt và công thức; tìm nút, bấm nút xem độ đo, lọc cộng đồng | Minh hoạ trực tiếp Chương 3–4 |
| Độ phủ dữ liệu | Cách thu thập (nguồn, 2 API, số request, độ trễ, robots.txt, giờ bắt đầu – kết thúc của đợt 1 và đợt 2), phễu làm sạch 100.204 → 94.440, cách gán mã ngành, cờ chất lượng; độ phủ từng trường–năm, học phí, đề án | Công khai quy trình và phần thiếu để người dùng tự đánh giá |

Nguồn: SQLite cho phạm vi điểm chuẩn, quality_report.md cho phễu làm sạch và data/network/summary.csv cho phạm vi mạng. Chức năng giao diện đối chiếu với webapp/.

**Xếp nguyện vọng** (`nv.js`). Với mỗi chương trình, điểm chuẩn năm sau được dự báo bằng $\hat s=0{,}5\,(\beta_0+\beta_1s_{t-1}+\beta_2s_t)+0{,}5\,s_t$, hệ số hồi quy học từ dữ liệu ba năm (dự báo năm thứ ba từ hai năm trước rồi so với thực tế; chương trình chỉ có một năm dùng hồi quy một biến). Sai số không giả định phân phối chuẩn: dùng 41 phân vị của sai số thực tế, chia theo mức dao động giữa hai năm gần nhất (ổn định / dao động vừa / mạnh). Xác suất đỗ $P=F(\text{điểm}-\hat s)$ xếp nhóm An toàn (≥ 90%), Vừa sức (≥ 60%), Mạo hiểm (≥ 20%), Rất khó. Thứ tự đề xuất sắp theo mức mong muốn giảm dần rồi xác suất đỗ tăng dần (nguyện vọng khó đặt trước không làm mất cơ hội nguyện vọng sau); trang tính xác suất trúng ở từng nguyện vọng theo chuỗi xét lần lượt và giải thích lý do mỗi lần đổi chỗ. Giới hạn 15 nguyện vọng, ngành sư phạm chỉ ở nguyện vọng 1–5.

**Tư vấn chọn ngành** (`career.js`). Điểm tổng = 80% độ phù hợp + 20% khả năng trúng tuyển. Độ phù hợp gồm sở thích RIASEC 35% (so hồ sơ 6 nhóm Holland với mã 3 chữ của ngành, cả mức và hình dạng hồ sơ), học lực 20%, tính cách MBTI 15% (4 trục cộng trục “vững vàng”, dạng phần trăm liên tục), giá trị nghề nghiệp 15% và điều kiện thực tế 15%. RIASEC và MBTI được đối chiếu chéo để báo độ tin cậy; khả năng trúng tuyển dùng điểm chuẩn THPT 2026 của tổ hợp tốt nhất người dùng đủ điều kiện. Kết quả là gợi ý tham khảo.

![Theo trường](fig/web_uni.png)

*Hình 6.1. Tab Theo trường, 1.280 px: 294 trường, bộ chọn năm 2022–2026 và mốc thu thập hai đợt ở đầu trang, xếp theo hạng VNUR.*

![Theo ngành](fig/web_major.png)

*Hình 6.2. Tra ngành Công nghệ thông tin (7480201), 1.280 px; dòng chưa có mã ngành tra được theo tên chương trình.*

![Xếp nguyện vọng](fig/web_nv.png)

*Hình 6.3. Tab Xếp nguyện vọng với hồ sơ mẫu (26 điểm, A00, 8 nguyện vọng), 1.280 px; điểm 26 là đầu vào minh hoạ.*

![Tư vấn chọn ngành](fig/web_career.png)

*Hình 6.4. Tab Tư vấn chọn ngành với hồ sơ mẫu: mã Holland, kiểu MBTI, ngành gợi ý kèm khả năng trúng tuyển, 1.280 px.*

![Độ phủ dữ liệu](fig/web_coverage.png)

*Hình 6.5. Tab Độ phủ dữ liệu: khối “Cách thu thập” và “Các bước làm sạch” (phễu, gán mã ngành, cờ chất lượng), 1.280 px. Số liệu đọc từ `data/raw/fetch_log.csv` và `data/clean/quality_report.md` qua API `/api/coverage`.*

![Đề án trường](fig/web_dean.png)

*Hình 6.6. Phần đề án của Đại học Bách khoa Hà Nội: dữ kiện bóc theo heading thành từng phương thức, thời gian, hồ sơ.*

![Học phí trường](fig/web_tuition.png)

*Hình 6.7. Thẻ học phí cùng trang: mức tiền kèm đơn vị, năm học và nhãn loại nguồn.*

![Trang trường có đề án và học phí](fig/web_school_info.png)

*Hình 6.8. Một trang trường hiển thị cả đề án và học phí sau khi thu gọn các khối chi tiết.*

![Giao diện điện thoại](fig/web_mobile.png)

*Hình 6.9. Tab Xếp nguyện vọng ở 375 px: các khối xếp dọc, không tràn ngang.*

*Ảnh Hình 6.1–6.9 chụp bằng `scripts/capture_report_web.cjs` từ web công khai https://diemthidaihoc.com ngày 05/12/2026, sau khi triển khai bản 2022–2026 (PR #10, #11).*

## 6.3. Kiểm chứng ứng dụng

Bản xuất 2022–2026 được đối chiếu với FastAPI. Bộ chọn mở năm mới nhất và cho chuyển sang 2022 hoặc 2023. Các trường chỉ có điểm lịch sử vẫn mở được theo năm cuối có dữ liệu. Dòng mang `quy_doi_suy_luan` hiển thị “thang 30 (suy luận)”. Dữ liệu điểm lấy từ `data/eduradar.db`, mạng trên web lấy từ `data/network/summary.csv`.

Ngày 03/12/2026, sau khi triển khai bản 2022–2026, web công khai được kiểm tra trực tiếp trên trình duyệt ở 1.280 px và 375 px. Lần kiểm tra phát hiện bốn lỗi giao diện: bấm thẻ trường làm mất năm đang chọn; mốc thu thập chỉ ghi một ngày và tab Độ phủ ghi thời gian chạy liền từ 23/10 đến 03/12; mục ngành tương tự gọi tệp mạng không tồn tại cho 2022–2023 (lỗi 404 trong console); nhãn “thang 30 (suy luận)” làm lệch cột điểm trên màn hình hẹp. Cả bốn lỗi được sửa trong commit `075a8b03` (PR #11) và kiểm tra lại trên web công khai cùng ngày. `scripts/check_static_browser.cjs` được bổ sung phép kiểm cho bốn trường hợp này, gồm điều kiện không có request 404.

**Bảng 6.2. Kiểm tra trên web công khai ngày 03/12/2026**

| Thao tác | Kết quả |
| --- | --- |
| Mở trang chủ | Tiêu đề “Điểm chuẩn đại học 2022–2026”; 94.440 điểm chuẩn, 294 trường, 498 ngành, 5 năm |
| Chọn 2022, bấm thẻ BKA | Mở “68 chương trình · năm 2022” |
| Chọn 2024, bấm thẻ DNV | Mở năm 2022, năm duy nhất trường có điểm |
| Đổi năm của BKA | 2023: 63, 2024: 67, 2025: 130, 2026: 83 chương trình |
| Theo ngành 7480201, năm 2023 | 183 dòng THPT; ngành tương tự “theo mạng G3 năm 2024” |
| Xếp nguyện vọng, hồ sơ mẫu | Lịch sử điểm đến năm năm; dự báo 2027 vẫn từ ba năm gần nhất |
| Độ phủ dữ liệu | Đợt 1 (2024–2026) 13:51–14:20 ngày 23/10/2026; đợt 2 (2022–2023) 17:16–17:46 ngày 03/12/2026 |
| Màn hình 375 px, BKA 2022 | Điểm căn phải, nhãn “thang 30 (suy luận)” nằm dưới điểm |

Nguồn: kiểm tra thủ công trên https://diemthidaihoc.com sau khi triển khai PR #10 và PR #11.

## 6.4. Kịch bản demo sáu bước

1. Mở bản xuất EduRadar, xem hai mốc thu thập (23/10 và 03/12/2026). Tại Theo trường, chọn năm 2022 rồi bấm thẻ BKA để mở đúng năm đó; chuyển sang năm mới nhất để so sánh.
2. Theo ngành, nhập mã ngành trong hình minh họa, chuyển sang 2023 để thấy gợi ý ngành tương tự ghi “theo mạng G3 năm 2024”, rồi trở lại năm mới nhất.
3. Xếp nguyện vọng, mở hồ sơ mẫu và xem lịch sử đến năm năm của chương trình có dữ liệu. Đọc giải thích thứ tự đề xuất.
4. Tư vấn chọn ngành: “Xem lại hồ sơ mẫu”, giải thích trọng số RIASEC/MBTI và khả năng trúng tuyển.
5. Mạng SNA: G2 2026, đọc thẻ định nghĩa; tìm “Võ Trường Toản”, bấm nút xem betweenness; lọc cộng đồng y dược; chuyển G4 để giải thích mũi tên, authority và PageRank.
6. Độ phủ dữ liệu, đối chiếu phễu 100.204 → 94.440 và hai cột 2022–2023.

# Chương 7. Kết luận

## 7.1. Trả lời các câu hỏi nghiên cứu

**Trường giống nhau.** G2 năm 2026 có 19 cộng đồng, Q = 0,4845: trường tư đa ngành phía Nam, đại học địa phương, kinh tế – ngân hàng, kỹ thuật, y dược, công an – quân đội, nghệ thuật, thể thao. Cụm y dược giữ nguyên ở mọi ngưỡng Jaccard đã thử; số cộng đồng chính xác thì nhạy với ngưỡng.

**Ngành phổ biến và ngành cầu nối.** Bậc G1 đo độ phổ biến (Quản trị kinh doanh, Công nghệ thông tin mở ở hơn 150 trường); betweenness G3 đo vai trò nối khối (Sinh học 0,1624), nhưng thứ hạng cầu nối nhạy với ngưỡng. Eigenvector G3 bị localization vào khối ngành mỏ – địa chất (Jaccard = 1), không đo tầm quan trọng toàn cục.

**Cạnh tranh.** G4 năm 2026 có 226 đỉnh, 9.215 cạnh, SCC lớn nhất 192 trường, đường kính có hướng 4. PageRank tương quan dương với điểm THPT trung bình ở cả ba năm (0,54–0,61); authority đổi dấu (âm 2024–2025, dương 2026) vì HITS dồn vào lõi cạnh tranh dày nhất, nên “authority” không phải uy tín học thuật.

**Thay đổi 2024–2026.** G1 dày hơn (cạnh +13,9%, 16,05 → 18,28 ngành/trường); G3 giữ Q ≈ 0,84; phân bố bậc đuôi nặng (γ ≈ 2,4–2,9) nhưng không phải scale-free thuần. Chiều tăng Q của G2 và transitivity của G3 vững qua các ngưỡng; mức liên thông và thứ hạng cầu nối thì nhạy.

**Ứng dụng.** Mức tăng bậc ngành G1 là một thành phần của độ hot; G3 cho ngành tương tự; Adamic–Adar dự đoán cặp ngành mở cùng nhau tốt hơn nền hàng chục lần. Sáu tab đưa người dùng từ điểm số đến trường/ngành, xếp nguyện vọng, tư vấn ngành, cấu trúc mạng và độ phủ dữ liệu.

*Nguồn: `data/network/summary.csv`, `metrics/*.csv`, `docs/do_nhay_sna.md`, `docs/TONG_KET_DU_LIEU.md`.*

## 7.2. Hạn chế

Dữ liệu điểm đến từ một trang tổng hợp nên có thể kế thừa sai sót của nguồn. Thang điểm một phần là suy luận; dòng có cờ và 639 dòng trùng khoá khác điểm chưa được phân xử. Tỉ lệ 97,70% dòng có mã ngành là độ phủ ánh xạ, chưa phải độ chính xác đã đo; kết quả kiểm 20 dòng còn để người thực hiện điền.

Phép chiếu Jaccard làm mất thông tin của mạng hai phía và tạo khối Jaccard = 1 ở ngành hiếm (nguyên nhân localization của eigenvector). Đường đi tính không trọng số, giới hạn trên LCC. Chưa kiểm định thế giới nhỏ với mô hình null; ước lượng power-law chưa so với phân bố thay thế (log-normal, mũ cắt). Louvain là heuristic; GN dừng ở 40 cộng đồng. Dự đoán liên kết lưu theo tên ngành nên có nguy cơ nhập nhằng tên–mã.

Đề án, học phí, xếp hạng và tỉnh có phạm vi và mốc thời gian khác nhau; chỉ dùng kèm các ghi chú đi cùng.

## 7.3. Hướng phát triển

Hoàn tất kiểm tra 20 dòng và đo độ chính xác ánh xạ mã ngành; so phân bố bậc với các phân bố thay thế bằng kiểm định tỉ số hợp lý; thêm mô hình null bảo toàn bậc cho nhận định thế giới nhỏ; thử khoảng cách $1-J$ cho đường đi có trọng số; lưu mã ngành trong dự đoán liên kết và so Adamic–Adar với các nền khác; phân tích mạng theo từng phương thức và cộng đồng động qua năm.

# Tài liệu tham khảo

1. Tuyensinh247. [Điểm chuẩn đại học](https://diemthi.tuyensinh247.com/diem-chuan.html), API công khai `school/search`, `common/cutoff-score`, `common/blocks`. Ngày thu thập điểm: 23/10/2026 theo `fetch_log.csv`.
2. VNUR. [Bảng xếp hạng đại học Việt Nam](https://vnur.vn/bang-xep-hang/), bản 2026. Phạm vi sử dụng và hạng kế thừa: `docs/TONG_KET_DU_LIEU.md`.
3. HOCMAI. [Hướng nghiệp và thông tin tuyển sinh](https://huongnghiep.hocmai.vn/). Dữ kiện đề án bóc theo heading; ngày tải từng bài chưa được tổng hợp trong các nguồn thống kê của báo cáo.
4. Cổng Thông tin điện tử Chính phủ. [Danh mục và mã số các tỉnh, thành sau sắp xếp năm 2025](https://xaydungchinhsach.chinhphu.vn/bang-danh-muc-va-ma-so-cua-34-tinh-thanh-moi-cac-don-vi-hanh-chinh-cap-xa-moi-11925070418263625.htm). Địa chỉ từng trường và nguồn học phí được gắn tại thẻ trên ứng dụng.
5. NetworkX Developers. [Centrality](https://networkx.org/documentation/stable/reference/algorithms/centrality.html), [community algorithms](https://networkx.org/documentation/stable/reference/algorithms/community.html), [link prediction](https://networkx.org/documentation/stable/reference/algorithms/link_prediction.html). Tài liệu API đối chiếu các hàm ở Chương 3–4.
6. Blondel, V. D., Guillaume, J.-L., Lambiotte, R., & Lefebvre, E. (2008). [Fast unfolding of communities in large networks](https://arxiv.org/abs/0803.0476). Journal of Statistical Mechanics: Theory and Experiment, P10008. DOI: 10.1088/1742-5468/2008/10/P10008.
7. Girvan, M., & Newman, M. E. J. (2002). [Community structure in social and biological networks](https://arxiv.org/abs/cond-mat/0112110). PNAS, 99(12), 7821–7826. DOI: 10.1073/pnas.122653799.
8. Kleinberg, J. M. (1999). [Authoritative sources in a hyperlinked environment](https://www.cs.cornell.edu/home/kleinber/auth.pdf). Journal of the ACM, 46(5), 604–632. DOI: 10.1145/324133.324140.
9. Brin, S., & Page, L. (1998). [The anatomy of a large-scale hypertextual Web search engine](https://infolab.stanford.edu/~backrub/google.html). Computer Networks and ISDN Systems, 30, 107–117. DOI: 10.1016/S0169-7552(98)00110-X.
10. Adamic, L. A., & Adar, E. (2003). [Friends and neighbors on the Web](https://doi.org/10.1016/S0378-8733(03)00009-1). Social Networks, 25(3), 211–230.
11. Clauset, A., Shalizi, C. R., & Newman, M. E. J. (2009). [Power-law distributions in empirical data](https://arxiv.org/abs/0706.1062). SIAM Review, 51(4), 661–703. DOI: 10.1137/070710111.
12. Latapy, M., Magnien, C., & Del Vecchio, N. (2008). [Basic notions for the analysis of large two-mode networks](https://doi.org/10.1016/j.socnet.2007.04.006). Social Networks, 30(1), 31–48.

Số liệu thực nghiệm của báo cáo lấy từ `docs/TONG_KET_DU_LIEU.md`, `data/clean/quality_report.md`, `data/raw/fetch_log.csv`, `data/network/summary.csv`, `data/network/metrics/*.csv`, `docs/do_nhay_sna.md` (`scripts/report_sensitivity.py`) và `data/eduradar.db`; các bảng Chương 3–4 sinh bằng `scripts/report_sna_tables.py`. Các tài liệu học thuật dùng cho định nghĩa, thuật toán và diễn giải phương pháp.

# Phụ lục A. Cấu trúc thư mục và lệnh chạy

## A.1. Cấu trúc chính

```text
crawler/                Thu thập API điểm và HTML đề án
data/raw/               Phản hồi gốc và fetch_log.csv (không commit)
data/manual/            Bản đồ sửa tay, VNUR, tỉnh và học phí
pipeline/clean.py       Làm sạch, chuẩn hoá và tạo SQLite
pipeline/dean.py        Bóc dữ kiện đề án theo heading
pipeline/tuition_import.py  Nhập học phí bổ sung và overrides
data/eduradar.db        DB sinh tại máy (không commit)
sna/build.py            Dựng bốn mạng, tính độ đo, xuất GEXF
data/network/           Kết quả mạng chính 2024–2026
data/network_2022_2023/  Kết quả mạng bổ sung 2022–2023
webapp/                 FastAPI và HTML/JS tĩnh
site/                   Bản tĩnh công khai tại https://diemthidaihoc.com
scripts/                Xuất site, dựng báo cáo, kiểm tra và chụp ảnh
docs/                   Báo cáo và docs/fig/ (commit)
```

## A.2. Lệnh tái lập

Chạy tại thư mục repo bằng PowerShell; các lệnh dưới đây dùng Python của môi trường dự án. Dừng web trước khi crawl; khi raw đã có, bắt đầu từ bước làm sạch. Không chạy lại thu thập chỉ để dựng báo cáo.

```powershell
uv sync --locked
# Chỉ khi cần thu thập và đã dừng web:
.venv/Scripts/python.exe -m crawler.fetch
.venv/Scripts/python.exe -m crawler.fetch_dean
# Tái tạo dữ liệu từ raw có sẵn:
.venv/Scripts/python.exe -m pipeline.clean
.venv/Scripts/python.exe -m pipeline.tuition_import
.venv/Scripts/python.exe -m pipeline.dean
.venv/Scripts/python.exe -m sna.build
.venv/Scripts/python.exe -m sna.build --years 2022 2023 --out data/network_2022_2023
.venv/Scripts/python.exe scripts/export_static.py
# Chạy bản FastAPI hoặc bản tĩnh:
.venv/Scripts/python.exe -m uvicorn webapp.main:app --port 8000
.venv/Scripts/python.exe -m http.server 8001 --directory site
# Dựng hình và báo cáo từ dữ liệu có sẵn:
.venv/Scripts/python.exe -X utf8 scripts/report_sensitivity.py
.venv/Scripts/python.exe -X utf8 scripts/report_sna_tables.py
.venv/Scripts/python.exe scripts/build_report_figures.py
node scripts/capture_report_web.cjs [url]
.venv/Scripts/python.exe scripts/build_report_docx.py
.venv/Scripts/python.exe scripts/check_report.py
```

Hai lệnh chạy web là hai lựa chọn phục vụ tương ứng; dừng tiến trình đang chạy trước khi chuyển bước. Chỉnh dữ liệu thủ công qua `data/manual/`, sau đó chạy lại pipeline; không sửa trực tiếp bảng sạch hay DB. Để chụp ảnh cần Playwright ở `.venv/browser-check/node_modules` và Edge; để xuất Word cần `pypandoc_binary`, `python-docx` đã khai báo trong môi trường dự án.



## A.3. Số record sạch theo từng trường

**Bảng A.1. Số record của 294 trường. Số 0 biểu diễn năm chưa có điểm thu thập được**

| Trường (mã) | 2022 | 2023 | 2024 | 2025 | 2026 | Tổng |
| --- | --- | --- | --- | --- | --- | --- |
| Học Viện An Ninh Nhân Dân (ANH) | 38 | 14 | 22 | 26 | 16 | 116 |
| Trường Đại Học An Ninh Nhân Dân (ANS) | 35 | 10 | 19 | 20 | 4 | 88 |
| Đại Học Bách Khoa Hà Nội (BKA) | 115 | 124 | 192 | 325 | 287 | 1043 |
| Trường Đại học Y Dược Buôn Ma Thuột (BMU) | 12 | 12 | 12 | 16 | 28 | 80 |
| Học Viện Biên Phòng (BPH) | 15 | 12 | 12 | 40 | 30 | 109 |
| Học Viện Công Nghệ Bưu Chính Viễn Thông (BVH) | 46 | 56 | 88 | 252 | 351 | 793 |
| Học Viện Công Nghệ Bưu Chính Viễn Thông (Cơ sở TP.HCM) (BVS) | 32 | 31 | 59 | 117 | 162 | 401 |
| Trường Đại Học Bà Rịa – Vũng Tàu (BVU) | 69 | 48 | 152 | 188 | 180 | 637 |
| Trường Đại học Công nghiệp và Thương mại Hà Nội (CCM) | 24 | 27 | 22 | 22 | 33 | 128 |
| Trường Đại học Nghệ An (CEA) | 14 | 22 | 30 | 80 | 73 | 219 |
| Trường Đại Học CMC (CMC) | 5 | 12 | 40 | 42 | 100 | 199 |
| Học Viện Cảnh Sát Nhân Dân (CSH) | 29 | 8 | 15 | 16 | 4 | 72 |
| Trường Đại Học Cảnh Sát Nhân Dân (CSS) | 36 | 10 | 19 | 20 | 4 | 89 |
| Trường Đại Học Đông Á (DAD) | 34 | 268 | 214 | 228 | 883 | 1627 |
| Trường Đại Học Bình Dương (DBD) | 51 | 46 | 52 | 52 | 37 | 238 |
| Trường Đại học Nông Lâm Bắc Giang (DBG) | 39 | 45 | 53 | 40 | 60 | 237 |
| Trường Đại Học Quốc Tế Bắc Hà (DBH) | 16 | 16 | 16 | 0 | 0 | 48 |
| Trường Đại Học Bạc Liêu (DBL) | 33 | 30 | 34 | 44 | 58 | 199 |
| Trường Đại học Intracom (DCA) | 4 | 9 | 14 | 0 | 68 | 95 |
| Trường Đại Học Công Nghệ Đồng Nai (DCD) | 30 | 30 | 44 | 75 | 66 | 245 |
| Trường Sĩ Quan Đặc Công (DCH) | 2 | 2 | 5 | 6 | 20 | 35 |
| Trường Đại Học Cửu Long (DCL) | 27 | 51 | 61 | 76 | 126 | 341 |
| Đại Học Công Nghiệp Hà Nội (DCN) | 103 | 125 | 195 | 179 | 222 | 824 |
| Trường Đại Học Công Nghệ và Quản Lý Hữu Nghị (DCQ) | 32 | 32 | 30 | 34 | 34 | 162 |
| Trường Đại Học Công Thương TPHCM (DCT) | 128 | 99 | 136 | 153 | 176 | 692 |
| Trường Đại học Công nghiệp Vinh (DCV) | 16 | 16 | 12 | 8 | 6 | 58 |
| Trường Đại Học Công Nghệ Đông Á (DDA) | 0 | 17 | 105 | 0 | 0 | 122 |
| Trường Đại Học Thành Đông (DDB) | 46 | 50 | 50 | 0 | 58 | 204 |
| Trường Đại Học Ngoại Ngữ Đà Nẵng (DDF) | 18 | 40 | 39 | 63 | 24 | 184 |
| Trường Đại Học Bách Khoa Đà Nẵng (DDK) | 67 | 120 | 124 | 163 | 133 | 607 |
| Trường Đại Học Điện Lực (DDL) | 38 | 57 | 57 | 96 | 114 | 362 |
| Trường Đại Học Công Nghiệp Quảng Ninh (DDM) | 22 | 22 | 18 | 22 | 60 | 144 |
| Trường Đại Học Đại Nam (DDN) | 42 | 48 | 78 | 84 | 146 | 398 |
| Phân Hiệu Đại Học Đà Nẵng tại Kon Tum (DDP) | 8 | 13 | 13 | 29 | 17 | 80 |
| Trường Đại Học Kinh Tế – Đại Học Đà Nẵng (DDQ) | 19 | 57 | 57 | 70 | 55 | 258 |
| Trường Đại Học Sư Phạm - Đại Học Đà Nẵng (DDS) | 34 | 72 | 81 | 100 | 112 | 399 |
| Đại Học Duy Tân (DDT) | 186 | 192 | 205 | 290 | 351 | 1224 |
| Trường Đại Học Đông Đô (DDU) | 14 | 32 | 36 | 60 | 102 | 244 |
| Viện nghiên cứu và đào tạo Việt Anh - Đại học Đà Nẵng (DDV) | 2 | 9 | 6 | 24 | 0 | 41 |
| Trường Y Dược Đà Nẵng (DDY) | 4 | 6 | 7 | 11 | 11 | 39 |
| Trường Đại học Luật Huế (DHA) | 2 | 4 | 4 | 4 | 4 | 18 |
| Khoa Giáo Dục Thể Chất Huế (DHC) | 1 | 2 | 2 | 2 | 2 | 9 |
| Trường Du Lịch - Đại Học Huế (DHD) | 7 | 14 | 21 | 14 | 28 | 84 |
| Khoa Kỹ thuật và Công nghệ - Đại học Huế (DHE) | 6 | 12 | 18 | 21 | 40 | 97 |
| Trường Đại Học Ngoại Ngữ Huế (DHF) | 11 | 22 | 33 | 24 | 52 | 142 |
| Khoa Quốc tế - Đại học Huế (DHI) | 3 | 6 | 9 | 8 | 9 | 35 |
| Trường Đại Học Kinh Tế - Đại Học Huế (DHK) | 21 | 32 | 43 | 42 | 88 | 226 |
| Trường Đại Học Nông Lâm Huế (DHL) | 22 | 42 | 43 | 40 | 76 | 223 |
| Trường Đại Học Nghệ Thuật Huế (DHN) | 6 | 12 | 12 | 12 | 12 | 54 |
| Phân Hiệu Đại Học Huế tại Quảng Trị (DHQ) | 8 | 10 | 10 | 6 | 0 | 34 |
| Trường Đại Học Sư Phạm Huế (DHS) | 27 | 48 | 97 | 88 | 170 | 430 |
| Trường Đại Học Khoa Học Huế (DHT) | 23 | 46 | 76 | 102 | 144 | 391 |
| Trường Đại học Hùng Vương TPHCM (DHV) | 33 | 33 | 38 | 57 | 92 | 253 |
| Trường Đại Học Y Dược Huế (DHY) | 11 | 13 | 14 | 11 | 34 | 83 |
| Trường Đại Học Kinh Tế Kỹ Thuật Bình Dương (DKB) | 42 | 48 | 51 | 54 | 80 | 275 |
| Trường Đại học Công Nghệ TPHCM (DKC) | 177 | 177 | 189 | 244 | 312 | 1099 |
| Trường Đại Học Dược Hà Nội (DKH) | 7 | 8 | 13 | 14 | 17 | 59 |
| Trường Đại Học Kinh Tế Kỹ Thuật Công Nghiệp (DKK) | 80 | 184 | 192 | 200 | 196 | 852 |
| Trường Đại học Kiểm Sát  (DKS) | 31 | 16 | 64 | 54 | 76 | 241 |
| Trường Đại Học Hải Dương (DKT) | 18 | 38 | 50 | 91 | 128 | 325 |
| Trường Đại Học Kỹ Thuật Y Tế Hải Dương (DKY) | 12 | 12 | 24 | 25 | 25 | 98 |
| Trường Đại Học Kinh Tế Công Nghiệp Long An (DLA) | 33 | 24 | 24 | 27 | 27 | 135 |
| Trường Đại Học Lạc Hồng (DLH) | 60 | 69 | 25 | 104 | 113 | 371 |
| Trường Đại Học Lao Động – Xã Hội (Cơ sở II) (DLS) | 20 | 22 | 22 | 14 | 98 | 176 |
| Trường Đại Học Lao Động – Xã Hội (DLX) | 31 | 30 | 30 | 18 | 196 | 305 |
| Trường Đại Học Tài Chính Marketing (DMS) | 69 | 72 | 181 | 88 | 136 | 546 |
| Trường Đại học Tài Nguyên và Môi Trường Hà Nội (DMT) | 89 | 73 | 86 | 70 | 108 | 426 |
| Trường Đại Học Hoa Lư (DNB) | 16 | 20 | 14 | 13 | 13 | 76 |
| Trường Đại học Nam Cần Thơ (DNC) | 74 | 77 | 87 | 180 | 199 | 617 |
| Học Viện Khoa Học Quân Sự - Hệ Dân sự (DNH) | 0 | 0 | 0 | 3 | 9 | 12 |
| Trường Đại Học Ngoại Ngữ Tin Học TPHCM (DNT) | 37 | 100 | 76 | 69 | 115 | 397 |
| Trường Đại Học Đồng Nai (DNU) | 9 | 18 | 15 | 24 | 35 | 101 |
| Trường Đại học Nội vụ Hà Nội (DNV) | 121 | 0 | 0 | 0 | 0 | 121 |
| Trường Đại Học Phan Châu Trinh (DPC) | 15 | 15 | 18 | 42 | 35 | 125 |
| Trường Đại Học Phương Đông (DPD) | 35 | 47 | 50 | 64 | 146 | 342 |
| Trường Đại Học Phạm Văn Đồng (DPQ) | 19 | 16 | 28 | 28 | 54 | 145 |
| Trường Đại Học Phan Thiết (DPT) | 54 | 48 | 45 | 45 | 48 | 240 |
| Trường Đại Học Phú Xuân (DPX) | 18 | 13 | 9 | 12 | 45 | 97 |
| Trường Đại Học Phú Yên (DPY) | 13 | 13 | 18 | 24 | 21 | 89 |
| Trường Đại Học Quảng Bình (DQB) | 14 | 13 | 26 | 131 | 116 | 300 |
| Học Viện Kỹ Thuật Quân Sự - Hệ Dân sự (DQH) | 0 | 0 | 0 | 32 | 61 | 93 |
| Trường Đại Học Kinh Doanh và Công Nghệ Hà Nội (DQK) | 23 | 52 | 52 | 90 | 94 | 311 |
| Trường Đại Học Quy Nhơn (DQN) | 147 | 144 | 181 | 399 | 286 | 1157 |
| Trường Đại Học Quang Trung (DQT) | 13 | 39 | 39 | 30 | 0 | 121 |
| Trường Đại Học Quảng Nam (DQU) | 16 | 22 | 26 | 60 | 56 | 180 |
| Trường Đại Học Sân Khấu Điện Ảnh TPHCM (DSD) | 0 | 0 | 0 | 0 | 4 | 4 |
| Trường Đại Học Công Nghệ Sài Gòn (DSG) | 24 | 24 | 40 | 54 | 80 | 222 |
| Trường Đại học Sư phạm Kỹ thuật - Đại học Đà Nẵng (DSK) | 16 | 38 | 50 | 92 | 25 | 221 |
| Trường Đại Học Thái Bình (DTB) | 8 | 8 | 50 | 20 | 40 | 126 |
| Trường Đại học Công Nghệ Thông Tin và Truyền Thông Thái Nguyên (DTC) | 102 | 48 | 48 | 75 | 99 | 372 |
| Trường Đại Học Tây Đô (DTD) | 81 | 79 | 73 | 100 | 145 | 478 |
| Trường Đại học Kinh tế và Quản trị kinh doanh Thái Nguyên (DTE) | 48 | 48 | 38 | 84 | 203 | 421 |
| Trường Ngoại Ngữ Thái Nguyên (DTF) | 10 | 10 | 10 | 16 | 15 | 61 |
| Phân hiệu Đại học Thái Nguyên tại Hà Giang (DTG) | 0 | 6 | 14 | 15 | 0 | 35 |
| Trường Đại Học Kỹ Thuật Công Nghiệp Thái Nguyên (DTK) | 21 | 46 | 47 | 78 | 116 | 308 |
| Trường Đại Học Thăng Long (DTL) | 41 | 87 | 62 | 176 | 169 | 535 |
| Trường Đại học Tài Nguyên và Môi Trường TPHCM (DTM) | 18 | 19 | 57 | 187 | 100 | 381 |
| Trường Đại Học Nông Lâm Thái Nguyên (DTN) | 69 | 60 | 46 | 75 | 69 | 319 |
| Phân Hiệu Đại Học Thái Nguyên Tại Lào Cai (DTP) | 19 | 20 | 20 | 32 | 0 | 91 |
| Khoa Quốc Tế - Đại Học Thái Nguyên (DTQ) | 12 | 8 | 12 | 42 | 104 | 178 |
| Đại Học Sư Phạm Thái Nguyên (DTS) | 50 | 48 | 71 | 139 | 127 | 435 |
| Trường Đại Học Tôn Đức Thắng (DTT) | 258 | 235 | 517 | 598 | 1139 | 2747 |
| Trường Đại Học Lương Thế Vinh (DTV) | 0 | 0 | 20 | 22 | 22 | 64 |
| Trường Đại Học Y Dược Thái Nguyên (DTY) | 14 | 14 | 18 | 36 | 45 | 127 |
| Trường Đại Học Khoa Học Thái Nguyên (DTZ) | 69 | 68 | 66 | 186 | 280 | 669 |
| Trường Đại Học Kinh tế công nghệ Thái Nguyên (DVB) | 0 | 18 | 17 | 46 | 44 | 125 |
| Trường Đại Học Văn Hóa, Thể Thao Và Du Lịch Thanh Hóa (DVD) | 18 | 39 | 126 | 120 | 0 | 303 |
| Trường Đại Học Văn Hiến (DVH) | 89 | 96 | 214 | 127 | 130 | 656 |
| Trường Đại Học Văn Lang (DVL) | 122 | 123 | 178 | 227 | 448 | 1098 |
| Trường Đại Học Trưng Vương (DVP) | 14 | 28 | 28 | 32 | 34 | 136 |
| Đại Học Trà Vinh (DVT) | 149 | 124 | 178 | 313 | 144 | 908 |
| Trường Đại Học Công Nghệ Vạn Xuân (DVX) | 16 | 0 | 0 | 0 | 0 | 16 |
| Trường Đại Học Yersin Đà Lạt (DYD) | 42 | 77 | 80 | 68 | 51 | 318 |
| Học Viện Quân Y - Hệ Dân sự (DYH) | 0 | 0 | 0 | 6 | 12 | 18 |
| Trường Đại Học Quốc Tế Miền Đông (EIU) | 21 | 24 | 30 | 30 | 30 | 135 |
| Trường Đại Học Hòa Bình (ETU) | 18 | 32 | 47 | 42 | 59 | 198 |
| Trường Đại Học Tài Chính Ngân Hàng Hà Nội (FBU) | 16 | 8 | 9 | 30 | 36 | 99 |
| Trường Đại Học FPT (FPT) | 0 | 0 | 7 | 0 | 16 | 23 |
| Trường Đại Học Gia Định (GDU) | 66 | 60 | 59 | 75 | 87 | 347 |
| Trường Đại Học Giao Thông Vận Tải (GHA) | 78 | 87 | 117 | 139 | 175 | 596 |
| Trường Đại Học Sư Phạm Nghệ Thuật Trung Ương (GNT) | 17 | 0 | 17 | 27 | 38 | 99 |
| Trường Đại Học Giao Thông Vận Tải (Cơ sở 2) (GSA) | 18 | 46 | 47 | 72 | 79 | 262 |
| Trường Đại học Công nghệ Giao thông vận tải (GTA) | 92 | 93 | 99 | 336 | 338 | 958 |
| Học viện Báo chí và Tuyên truyền (HBT) | 133 | 145 | 218 | 165 | 98 | 759 |
| Học Viện Chính Trị Công An Nhân Dân (HCA) | 15 | 4 | 8 | 8 | 8 | 43 |
| Học viện Kỹ thuật và Công nghệ an ninh (Phía Bắc) (HCB) | 4 | 4 | 4 | 14 | 18 | 44 |
| Học Viện Hành Chính và Quản trị công (HCH) | 0 | 55 | 149 | 203 | 184 | 591 |
| Học viện Kỹ thuật và Công nghệ an ninh (Phía Nam) (HCN) | 4 | 4 | 4 | 14 | 14 | 40 |
| Học Viện Chính Sách và Phát Triển (HCP) | 40 | 48 | 80 | 81 | 225 | 474 |
| Học Viện Hành Chính Và Quản Trị Công (phía Nam) (HCS) | 0 | 0 | 32 | 82 | 0 | 114 |
| Trường Đại Học Hồng Đức (HDT) | 34 | 80 | 217 | 208 | 254 | 793 |
| Học Viện Hậu Cần - Hệ Quân sự (HEH) | 5 | 5 | 20 | 24 | 20 | 74 |
| Học Viện Hậu Cần - Hệ Dân sự (HFH) | 0 | 0 | 0 | 9 | 30 | 39 |
| Trường Sĩ Quan Phòng Hóa (HGH) | 2 | 2 | 8 | 6 | 8 | 26 |
| Trường Đại Học Hàng Hải Việt Nam (HHA) | 79 | 79 | 281 | 868 | 699 | 2006 |
| Học Viện Hàng không Việt Nam (HHK) | 29 | 60 | 76 | 196 | 245 | 606 |
| Trường Đại Học Hà Tĩnh (HHT) | 30 | 30 | 30 | 109 | 158 | 357 |
| Trường Đại Học Quốc Tế Hồng Bàng (HIU) | 38 | 156 | 151 | 320 | 405 | 1070 |
| Trường Đại Học Hạ Long (HLU) | 16 | 0 | 46 | 93 | 64 | 219 |
| Trường Đại học Thủ Đô Hà Nội (HNM) | 48 | 55 | 78 | 122 | 58 | 361 |
| Học Viện Phụ Nữ Việt Nam (HPN) | 34 | 31 | 52 | 63 | 184 | 364 |
| Trường Đại học Quản lý và Công nghệ Hải Phòng (HPU) | 14 | 12 | 18 | 12 | 28 | 84 |
| Học Viện Hải Quân (HQH) | 2 | 2 | 12 | 10 | 20 | 46 |
| Học Viện Ngoại Giao (HQT) | 54 | 56 | 56 | 33 | 41 | 240 |
| Trường Đại Học Hoa Sen (HSU) | 33 | 116 | 128 | 186 | 186 | 649 |
| Học viện Tòa án (HTA) | 32 | 32 | 32 | 8 | 16 | 120 |
| Học Viện Tài chính (HTC) | 39 | 52 | 42 | 68 | 103 | 304 |
| Học Viện Thanh Thiếu Niên Việt Nam (HTN) | 7 | 14 | 20 | 24 | 22 | 87 |
| Học viện Tài chính - Phân hiệu Hưng Yên (HTY) | 14 | 21 | 21 | 21 | 32 | 109 |
| Học Viện Âm Nhạc Huế (HVA) | 0 | 0 | 0 | 0 | 12 | 12 |
| Học viện cán bộ TPHCM (HVC) | 5 | 5 | 10 | 20 | 15 | 55 |
| Học Viện Dân Tộc (HVD) | 2 | 2 | 2 | 2 | 2 | 10 |
| Học Viện Nông Nghiệp Việt Nam (HVN) | 47 | 18 | 36 | 38 | 46 | 185 |
| Học Viện Quản Lý Giáo Dục (HVQ) | 8 | 10 | 12 | 35 | 42 | 107 |
| Học Viện Y Dược Học Cổ Truyền Việt Nam (HYD) | 3 | 6 | 6 | 3 | 3 | 21 |
| Trường Đại Học Công Nghiệp TPHCM (IUH) | 195 | 193 | 189 | 198 | 273 | 1048 |
| Trường Đại học Kỹ Thuật Công Nghệ Cần Thơ (KCC) | 66 | 66 | 44 | 66 | 88 | 330 |
| Trường Đại Học Khoa Học Và Công Nghệ Hà Nội (KCN) | 15 | 15 | 16 | 60 | 60 | 166 |
| Trường Sĩ Quan Không Quân - Hệ Đại học (KGH) | 1 | 1 | 14 | 9 | 21 | 46 |
| Đại Học Kinh Tế Quốc Dân (KHA) | 78 | 240 | 460 | 529 | 937 | 2244 |
| Học Viện Kỹ Thuật Mật Mã (KMA) | 5 | 4 | 4 | 4 | 20 | 37 |
| Học Viện Kỹ Thuật Quân Sự - Hệ Quân sự (KQH) | 8 | 8 | 12 | 14 | 31 | 73 |
| Đại Học Kinh Tế TPHCM (KSA) | 98 | 152 | 222 | 177 | 164 | 813 |
| Đại học Kinh Tế TPHCM - Phân hiệu Vĩnh Long (KSV) | 11 | 44 | 60 | 90 | 45 | 250 |
| Trường Đại Học Kiến Trúc Hà Nội (KTA) | 34 | 34 | 35 | 38 | 30 | 171 |
| Trường Đại Học Kiến Trúc Đà Nẵng (KTD) | 35 | 48 | 56 | 32 | 37 | 208 |
| Trường Đại Học Kiến Trúc TPHCM (KTS) | 20 | 54 | 55 | 58 | 44 | 231 |
| Trường Sĩ Quan Lục Quân 1 - Đại học Trần Quốc Tuấn (LAH) | 1 | 1 | 4 | 16 | 10 | 32 |
| Trường Sĩ Quan Lục Quân 2 - Đại học Nguyễn Huệ (LBH) | 4 | 4 | 16 | 12 | 41 | 77 |
| Trường Sĩ Quan Chính Trị - Đại Học Chính Trị (LCH) | 7 | 9 | 24 | 17 | 35 | 92 |
| Trường Đại Học Công Đoàn (LDA) | 11 | 15 | 17 | 27 | 65 | 135 |
| Phân hiệu Đại học Lâm nghiệp tỉnh Gia Lai (LNA) | 0 | 12 | 12 | 0 | 0 | 24 |
| Trường Đại Học Lâm nghiệp (LNH) | 0 | 50 | 54 | 112 | 134 | 350 |
| Phân hiệu Đại Học Lâm nghiệp tại Đồng Nai (LNS) | 26 | 30 | 41 | 30 | 44 | 171 |
| Trường Đại Học Luật Hà Nội (LPH) | 16 | 26 | 62 | 32 | 26 | 162 |
| Trường Đại Học Luật TPHCM (LPS) | 15 | 19 | 37 | 120 | 210 | 401 |
| Trường Đại Học Mở TPHCM (MBS) | 38 | 61 | 171 | 183 | 335 | 788 |
| Trường Đại Học Mỏ Địa Chất (MDA) | 108 | 100 | 83 | 188 | 204 | 683 |
| Trường Đại Học Mở Hà Nội (MHN) | 27 | 29 | 48 | 49 | 67 | 220 |
| Trường Đại học Công nghệ Miền Đông (MIT) | 48 | 66 | 75 | 57 | 0 | 246 |
| Trường Đại Học Mỹ Thuật Công Nghiệp (MTC) | 7 | 7 | 0 | 7 | 7 | 28 |
| Trường Đại Học Mỹ Thuật Việt Nam (MTH) | 6 | 0 | 0 | 5 | 6 | 17 |
| Trường Đại Học Mỹ Thuật TPHCM (MTS) | 0 | 0 | 0 | 5 | 10 | 15 |
| Trường Đại Học Xây Dựng Miền Tây (MTU) | 16 | 16 | 18 | 27 | 32 | 109 |
| Học Viện Ngân Hàng (Phân Viện Bắc Ninh) (NHB) | 3 | 9 | 12 | 16 | 36 | 76 |
| Trường Đại Học Hà Nội (NHF) | 25 | 61 | 172 | 54 | 58 | 370 |
| Học Viện Ngân Hàng (NHH) | 38 | 75 | 120 | 181 | 247 | 661 |
| Học Viện Ngân Hàng (Phân Viện Phú Yên) (NHP) | 4 | 6 | 6 | 15 | 45 | 76 |
| Trường Đại Học Ngân Hàng TPHCM (NHS) | 9 | 18 | 44 | 57 | 76 | 204 |
| Phân hiệu Đại học Nông Lâm TPHCM tại Gia Lai (NLG) | 8 | 24 | 24 | 24 | 0 | 80 |
| Phân hiệu Đại học Nông Lâm TPHCM tại Ninh Thuận (NLN) | 11 | 21 | 20 | 42 | 28 | 122 |
| Trường Đại Học Nông Lâm TPHCM (NLS) | 120 | 125 | 129 | 288 | 220 | 882 |
| Học Viện Khoa Học Quân Sự - Hệ Quân sự (NQH) | 14 | 16 | 36 | 30 | 24 | 120 |
| Trường Đại học Ngoại thương (NTH) | 15 | 33 | 278 | 184 | 372 | 882 |
| Trường Đại học Ngoại thương (Cơ sở II) (NTS) | 4 | 11 | 50 | 52 | 55 | 172 |
| Trường Đại Học Nguyễn Tất Thành (NTT) | 196 | 208 | 252 | 286 | 341 | 1283 |
| Trường Đại Học Nguyễn Trãi (NTU) | 20 | 16 | 22 | 28 | 28 | 114 |
| Nhạc Viện TPHCM (NVS) | 7 | 0 | 0 | 0 | 7 | 14 |
| Trường Sĩ Quan Pháo Binh (PBH) | 2 | 2 | 8 | 6 | 8 | 26 |
| Học viện Phòng cháy chữa cháy và Cứu nạn cứu hộ (PCH) | 4 | 4 | 4 | 4 | 8 | 24 |
| Học viện Phòng cháy chữa cháy và cứu nạn cứu hộ (phía Nam) (PCS) | 4 | 4 | 4 | 4 | 4 | 20 |
| Đại Học Phenikaa (PKA) | 143 | 102 | 220 | 320 | 510 | 1295 |
| Học Viện Phòng Không – Không Quân (PKH) | 4 | 2 | 8 | 14 | 20 | 48 |
| Trường Đại Học Dầu Khí Việt Nam (PVU) | 0 | 12 | 36 | 15 | 30 | 93 |
| Trường Quản Trị và Kinh Doanh - ĐHQG Hà Nội (QHD) | 4 | 4 | 14 | 18 | 18 | 58 |
| Trường Đại Học Kinh Tế - ĐHQG Hà Nội (QHE) | 12 | 6 | 19 | 18 | 18 | 73 |
| Trường Đại Học Ngoại Ngữ - ĐH Quốc gia Hà Nội (QHF) | 14 | 40 | 122 | 58 | 48 | 282 |
| Trường Đại Học Công Nghệ – Đại Học Quốc Gia Hà Nội (QHI) | 34 | 34 | 53 | 60 | 80 | 261 |
| Trường Khoa học liên ngành và Nghệ thuật Hà Nội (QHK) | 4 | 34 | 68 | 41 | 30 | 177 |
| Trường Đại học Luật – ĐHQG Hà Nội (QHL) | 13 | 9 | 32 | 12 | 9 | 75 |
| Trường Quốc Tế  - ĐHQG Hà Nội (QHQ) | 12 | 12 | 58 | 28 | 42 | 152 |
| Trường Đại Học Giáo Dục - ĐHQG Hà Nội (QHS) | 5 | 15 | 20 | 22 | 42 | 104 |
| Trường Đại Học Khoa Học Tự Nhiên Hà Nội (QHT) | 54 | 56 | 102 | 140 | 112 | 464 |
| Trường Đại Học Khoa Học Xã Hội và Nhân Văn Hà Nội (QHX) | 184 | 138 | 203 | 219 | 87 | 831 |
| Trường Đại học Y Dược - ĐHQG Hà Nội (QHY) | 12 | 6 | 12 | 36 | 18 | 84 |
| Trường Đại Học An Giang (QSA) | 64 | 105 | 111 | 170 | 43 | 493 |
| Trường Đại Học Bách Khoa HCM (QSB) | 82 | 82 | 88 | 64 | 73 | 389 |
| Trường Đại Học Công Nghệ Thông Tin - ĐHQG TPHCM (QSC) | 26 | 28 | 26 | 84 | 38 | 202 |
| Trường Đại học Kinh Tế Luật TPHCM (QSK) | 96 | 84 | 182 | 205 | 38 | 605 |
| Phân hiệu Đại học Quốc gia TPHCM tại Bến Tre (QSP) | 0 | 2 | 6 | 0 | 0 | 8 |
| Trường Đại Học Quốc Tế - ĐHQG TPHCM (QSQ) | 42 | 98 | 131 | 30 | 38 | 339 |
| Trường Đại Học Khoa Học Tự Nhiên TPHCM (QST) | 52 | 54 | 126 | 294 | 78 | 604 |
| Trường Đại Học Khoa Học Xã Hội và Nhân Văn TPHCM (QSX) | 125 | 125 | 363 | 409 | 162 | 1184 |
| Trường Đại học Khoa học sức khỏe TPHCM (QSY) | 15 | 19 | 35 | 15 | 5 | 89 |
| Trường Đại học Sao Đỏ (SDU) | 48 | 36 | 70 | 60 | 105 | 319 |
| Trường Đại Học Sài Gòn (SGD) | 77 | 132 | 142 | 241 | 235 | 827 |
| Trường Đại học Quốc Tế Sài Gòn (SIU) | 16 | 30 | 56 | 42 | 42 | 186 |
| Trường Đại Học Sân Khấu Điện Ảnh Hà Nội (SKD) | 0 | 0 | 0 | 27 | 25 | 52 |
| Trường Đại Học Sư Phạm Kỹ Thuật Hưng Yên (SKH) | 59 | 60 | 62 | 119 | 142 | 442 |
| Trường Đại Học Sư Phạm Kỹ Thuật Nam Định (SKN) | 0 | 32 | 64 | 80 | 84 | 260 |
| Trường Đại Học Sư Phạm Kỹ Thuật Vinh (SKV) | 29 | 0 | 31 | 56 | 84 | 200 |
| Trường Sĩ Quan Công Binh - Hệ Quân sự - Đại học Ngô Quyền (SNH) | 2 | 2 | 8 | 0 | 0 | 12 |
| Trường Đại Học Sư Phạm Hà Nội 2 (SP2) | 64 | 89 | 103 | 149 | 82 | 487 |
| Trường Đại Học Đồng Tháp (SPD) | 91 | 109 | 129 | 438 | 213 | 980 |
| Trường Đại Học Sư Phạm Hà Nội (SPH) | 73 | 130 | 138 | 141 | 165 | 647 |
| Trường Đại Học Công nghệ Kỹ thuật TP HCM (SPK) | 228 | 231 | 648 | 526 | 243 | 1876 |
| Trường Đại Học Sư Phạm TPHCM (SPS) | 70 | 110 | 133 | 524 | 426 | 1263 |
| Trường Đại Học Sư Phạm Thể Dục Thể Thao TPHCM (STS) | 2 | 0 | 2 | 6 | 6 | 16 |
| Trường Đại Học Thái Bình Dương (TBD) | 24 | 39 | 75 | 48 | 138 | 324 |
| Đại Học Cần Thơ (TCT) | 185 | 205 | 309 | 363 | 381 | 1443 |
| Trường Sĩ Quan Thông Tin - Hệ Dân Sự - Đại Học Thông Tin Liên Lạc (TCU) | 0 | 0 | 0 | 6 | 20 | 26 |
| Trường Đại Học Thể Dục Thể Thao Bắc Ninh (TDB) | 8 | 3 | 6 | 8 | 8 | 33 |
| Trường Đại học Thành Đô (TDD) | 12 | 24 | 13 | 28 | 56 | 133 |
| Trường Đại Học Sư Phạm Thể Dục Thể Thao Hà Nội (TDH) | 4 | 0 | 6 | 4 | 8 | 22 |
| Trường Đại Học Đà Lạt (TDL) | 123 | 123 | 120 | 160 | 155 | 681 |
| Trường Đại học Thủ Dầu Một (TDM) | 138 | 105 | 146 | 151 | 189 | 729 |
| Trường Đại Học Thể Dục Thể Thao TPHCM (TDS) | 0 | 8 | 6 | 8 | 8 | 30 |
| Trường Đại Học Vinh (TDV) | 88 | 182 | 251 | 204 | 228 | 953 |
| Trường Sĩ Quan Tăng - Thiết Giáp (TGH) | 2 | 2 | 8 | 6 | 20 | 38 |
| Trường Đại Học Hải Phòng (THP) | 43 | 40 | 41 | 205 | 251 | 580 |
| Trường Đại học Y khoa Tokyo Việt Nam (THU) | 4 | 4 | 4 | 12 | 16 | 40 |
| Trường Đại Học Hùng Vương (THV) | 44 | 49 | 40 | 69 | 58 | 260 |
| Trường Đại học Kiên Giang (TKG) | 60 | 66 | 75 | 93 | 112 | 406 |
| Trường Đại Học Thủy Lợi (TLA) | 74 | 89 | 96 | 103 | 109 | 471 |
| Trường Đại Học Thủy Lợi (Cơ sở 2) (TLS) | 0 | 0 | 14 | 34 | 40 | 88 |
| Trường Đại Học Thương Mại (TMU) | 22 | 133 | 264 | 225 | 407 | 1051 |
| Trường Đại học Tân Trào (TQU) | 40 | 32 | 26 | 22 | 38 | 158 |
| Trường Đại Học Nha Trang (TSN) | 72 | 120 | 135 | 178 | 468 | 973 |
| Trường Đại Học Tây Bắc (TTB) | 50 | 48 | 50 | 74 | 134 | 356 |
| Trường Đại Học Thể Dục Thể Thao Đà Nẵng (TTD) | 5 | 0 | 7 | 10 | 8 | 30 |
| Trường Đại Học Tiền Giang (TTG) | 48 | 36 | 43 | 64 | 97 | 288 |
| Trường Sĩ Quan Thông Tin - Hệ Quân sự - Đại Học Thông Tin Liên Lạc (TTH) | 2 | 3 | 8 | 6 | 20 | 39 |
| Trường Đại Học Tây Nguyên (TTN) | 113 | 104 | 110 | 108 | 151 | 586 |
| Trường Đại học Tân Tạo (TTU) | 10 | 30 | 10 | 40 | 0 | 90 |
| Trường Đại Học Y Khoa Phạm Ngọc Thạch (TYS) | 20 | 20 | 12 | 12 | 14 | 78 |
| Trường Đại Học Kinh Tế Tài Chính TPHCM (UEF) | 105 | 99 | 144 | 242 | 168 | 758 |
| Trường Đại học Tài Chính - Marketing - Phân hiệu Quảng Ngãi (UFA) | 10 | 16 | 10 | 20 | 20 | 76 |
| Trường Đại Học Kinh Bắc (UKB) | 33 | 33 | 17 | 0 | 0 | 83 |
| Trường Đại học Khánh Hòa (UKH) | 56 | 53 | 45 | 51 | 63 | 268 |
| Trường Đại học Quản lý và công nghệ TPHCM (UMT) | 18 | 24 | 24 | 27 | 40 | 133 |
| Trường Đại Học Giao Thông Vận Tải TPHCM (UTH) | 108 | 256 | 117 | 55 | 64 | 600 |
| Trường Đại Học Việt Đức (VGU) | 14 | 14 | 18 | 33 | 130 | 209 |
| Trường Đại Học Công Nghiệp Việt - Hung (VHD) | 16 | 16 | 16 | 26 | 126 | 200 |
| Trường Đại Học Văn Hóa Hà Nội (VHH) | 72 | 72 | 111 | 81 | 42 | 378 |
| Trường Đại Học Văn Hóa TPHCM (VHS) | 28 | 28 | 28 | 28 | 30 | 142 |
| Trường Đại học Việt Nhật - ĐHQG Hà Nội (VJU) | 4 | 6 | 36 | 45 | 45 | 136 |
| Trường Đại học Công nghệ Thông tin và Truyền thông Việt Hàn - Đại học Đà Nẵng (VKU) | 28 | 42 | 48 | 76 | 44 | 238 |
| Trường Đại học Công nghệ kỹ thuật Vĩnh Long (VLU) | 34 | 156 | 150 | 105 | 109 | 554 |
| Trường Sĩ Quan Kĩ Thuật Quân Sự -  Hệ Quân sự - Đại Học Trần Đại Nghĩa (VPH) | 0 | 0 | 0 | 0 | 8 | 8 |
| Trường Đại Học Võ Trường Toản (VTT) | 20 | 10 | 28 | 0 | 32 | 90 |
| Trường Đại Học Công Nghiệp Việt Trì (VUI) | 26 | 26 | 28 | 52 | 72 | 204 |
| Trường Đại Học Xây Dựng Hà Nội (XDA) | 52 | 67 | 168 | 273 | 192 | 752 |
| Phân hiệu Đại học Xây dựng miền Trung tại Đà Nẵng (XDN) | 0 | 16 | 13 | 38 | 52 | 119 |
| Trường Đại Học Xây Dựng Miền Trung (XDT) | 32 | 64 | 75 | 47 | 104 | 322 |
| Trường Đại Học Y Dược Cần Thơ (YCT) | 10 | 10 | 12 | 15 | 28 | 75 |
| Trường Đại Học Điều Dưỡng Nam Định (YDD) | 2 | 6 | 6 | 9 | 9 | 32 |
| Trường Đại học Kỹ thuật Y Dược Đà Nẵng (YDN) | 6 | 18 | 17 | 25 | 44 | 110 |
| Đại Học Y Dược TPHCM (YDS) | 23 | 28 | 32 | 32 | 36 | 151 |
| Trường Đại Học Y Hà Nội (YHB) | 13 | 16 | 28 | 22 | 35 | 114 |
| Trường Đại Học Y Khoa Vinh (YKV) | 6 | 8 | 8 | 9 | 9 | 40 |
| Trường Đại Học Y Dược Hải Phòng (YPB) | 10 | 10 | 17 | 14 | 14 | 65 |
| Học Viện Quân Y - Hệ Quân sự (YQH) | 10 | 12 | 30 | 24 | 40 | 116 |
| Trường Đại Học Y Dược Thái Bình (YTB) | 6 | 7 | 6 | 6 | 12 | 37 |
| Trường Đại Học Y Tế Công Cộng (YTC) | 15 | 15 | 12 | 11 | 11 | 64 |

Nguồn: `data/eduradar.db`, đếm theo mã trường và năm, ghép tên từ bảng universities.

# Phụ lục B. Từ điển dữ liệu bảng admissions

Bảng B.1. Các cột thực tế trong SQLite.

| Cột | Kiểu SQLite | Ý nghĩa và quy ước |
| --- | --- | --- |
| id | INTEGER | Khóa kỹ thuật sinh lại sau pipeline, không dùng làm định danh bền vững của nguồn. |
| uni_code | TEXT | Mã trường, liên kết universities.uni_code; ví dụ BKA. |
| year | INTEGER | Năm tuyển sinh 2024, 2025 hoặc 2026. |
| method | TEXT | Một trong 10 mã phương thức chuẩn. |
| method_name | TEXT | Tên phương thức hiển thị. |
| sub_method | TEXT | Mã phương thức con từ nguồn; có thể rỗng. |
| program_code | TEXT | Mã chương trình do nguồn/trường công bố, giữ tách với mã ngành. |
| major_code | TEXT | Mã ngành thống nhất nội bộ gồm 7 chữ số; NULL nếu chưa map hoặc chủ động bỏ map. |
| program_name | TEXT | Tên chương trình sau NFC, loại tiền tố đánh số và chuẩn khoảng trắng. |
| program_type | TEXT | CHUAN, TIENG_ANH, LIEN_KET, TIEN_TIEN, CLC, PHAN_HIEU hoặc TAI_NANG. |
| combos | TEXT | Nhóm mã tổ hợp đã chuẩn, loại lặp, nối bằng dấu chấm phẩy; quan hệ tách ở admission_combos. |
| score | REAL | Điểm chuẩn số dương được giữ từ nhánh điểm gốc hoặc dòng đơn. |
| scale_max | REAL | Thang mặc định hoặc suy ra; NULL cho ngoại lai không xác định được thang. |
| score_equiv | REAL | Điểm biểu diễn quy đổi lấy từ nguồn khi ghép được; NULL nếu không có. |
| note | TEXT | Ghi chú nội dung của nguồn sau chuẩn văn bản. |
| flag | TEXT | Rỗng hoặc thang_khac_30, diem_thap_bat_thuong, outlier; không bao phủ mọi lỗi. |
| match_how | TEXT | Dấu vết quy tắc gán mã ngành; thu_cong_bo là chủ động bỏ; rỗng là chưa khớp. |
| source_url | TEXT | URL trang tổng hợp điểm của trường trên Tuyensinh247. |
| crawled_at | TEXT | Thời điểm tải phản hồi gốc; khác ngày chạy lại pipeline. |

Nguồn: `PRAGMA table_info(admissions)` và dữ liệu `admissions` trong `data/eduradar.db`; cách sinh cột từ `pipeline/clean.py`. SQLite không ràng buộc toàn bộ miền giá trị bằng CHECK; các quy ước nêu trên là quy tắc pipeline.

# Phụ lục C. Hai mươi dòng kiểm tra đối chiếu

Mẫu phân tầng: chọn ngẫu nhiên hai dòng cho mỗi phương thức bằng `sample(n=2, random_state=42)`, trên dữ liệu đã sắp theo `id`. Người thực hiện đối chiếu trường, năm, phương thức, chương trình, tổ hợp, điểm và thang với nguồn; ghi Đúng/Sai và ghi chú sau kiểm. Kết quả tổng hợp: **\_\_/20**. Cột Đúng/Sai cố ý để trống. `id` hỗ trợ truy vấn lại `source_url` trong SQLite; bảng này không có cột URL.

Bảng C.1. Mẫu 20 dòng để kiểm tra thủ công.

| STT | ID | Trường | Năm | Phương thức | Chương trình | Tổ hợp | Điểm | Thang | Mã ngành | Đúng/Sai |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 21715 | DTT | 2025 | CCQT | K7340301 — Kế toán (song bằng 3+1) - Chương trình liên kết Đại học West of England, Bristol (Vương Quốc Anh) |  | 983 | 1200 | 7340301 |  |
| 2 | 51489 | QSC | 2025 | CCQT | 7340122 — Thương mại điện tử |  | 1340 | 1600 | 7340122 |  |
| 3 | 33215 | HHK | 2025 | DGNL_HCM | 7840102E — Quản lý hoạt động bay (học bằng Tiếng Anh); Quản lý và khai thác bay (học bằng Tiếng Anh) |  | 921.25 | 1200 | 7840102 |  |
| 4 | 6991 | DDK | 2024 | DGNL_HCM | 7520122 — Kỹ thuật Tàu thủy |  | 659 | 1200 | 7520122 |  |
| 5 | 33600 | HHT | 2025 | DGNL_HN | 7340101_01 — Quản trị kinh doanh |  | 50 | 150 | 7340101 |  |
| 6 | 8663 | DDT | 2024 | DGNL_HN | 7310206 — Quan hệ quốc tế |  | 85 | 150 | 7310206 |  |
| 7 | 19789 | DTL | 2025 | DGNL_SPT | 7480207 — Trí tuệ nhân tạo | A01;D01;D07 | 16 | 30 | 7480207 |  |
| 8 | 30654 | HDT | 2025 | DGNL_SPT | 7310401 — Tâm lý học |  | 11 | 30 | 7310401 |  |
| 9 | 1865 | BVS | 2025 | DGTD | 7320104 — Truyền thông đa phương tiện |  | 66.52 | 100 | 7320104 |  |
| 10 | 64415 | TMU | 2025 | DGTD | TM32 — Hệ thống thông tin quản lý (Quản trị Hệ thống thông tin - Chương trình định hướng chuyên sâu nghề nghiệp quốc tế - IPOP) |  | 65.48 | 100 | 7340405 |  |
| 11 | 46717 | NTS | 2024 | HOCBA | KDQS2.1 — Chương trình ĐHNNQT Logistics và Quản lý chuỗi cung ứng | A00;A01;D01;D07 | 31 | 40 | 7510605 |  |
| 12 | 67013 | UEF | 2025 | HOCBA | 7220210 — Ngôn ngữ Hàn Quốc | D01;D11;D14;D15;D66;X79 | 18 | 30 | 7220210 |  |
| 13 | 31879 | HHA | 2025 | KETHOP | D106 — Máy tàu thủy | C02 | 20.67 | 30 | — |  |
| 14 | 27948 | GSA | 2026 | KETHOP | GSA02 — Quản trị kinh doanh | A00;A01;C01;D01 | 24.47 | 30 | 7340101 |  |
| 15 | 9329 | DDT | 2026 | KHAC | 7510205_11 — Công nghệ Kỹ thuật Ô tô - Chương trình CTBT |  | 225 | 1200 | 7510205 |  |
| 16 | 66207 | TTG | 2025 | KHAC | 7340301 — Kế toán |  | 15 | 30 | 7340301 |  |
| 17 | 5308 | DCL | 2025 | THPT | 7540101 — Công nghệ thực phẩm | A00;A01;A02;A10;B00;C01;D01;D07;X11 | 15 | 30 | 7540101 |  |
| 18 | 52923 | QSX | 2024 | THPT | 7310613_CLC — Nhật Bản học (chuẩn quốc tế) | D01 | 23.3 | 30 | 7310613 |  |
| 19 | 1905 | BVS | 2025 | UTXT | 7329001 — Công nghệ đa phương tiện |  | 42.5 | 100 | 7329001 |  |
| 20 | 21613 | DTT | 2024 | UTXT | FA7310630Q — Việt Nam học (Chuyên ngành Du lịch và Quản lý du lịch) - Chương trình đại học bằng tiếng Anh |  | 28 | 30 | 7310630 |  |

Nguồn: `data/eduradar.db`, bảng `admissions`; chọn mẫu bằng pandas với seed 42. Cột kết quả phải được người thực hiện hoàn tất; báo cáo chưa khẳng định 20/20 dòng đúng.
