# Kiểm tra báo cáo đồ án EduRadar

Ngày kiểm: 03/12/2026 (UTC+7). Chạy `python scripts/check_report.py` để tái kiểm dữ liệu và cấu trúc.

## 1. Đối chiếu yêu cầu đề bài

| Yêu cầu | Mục | Bằng chứng và kết quả |
| --- | --- | --- |
| (1) | Chương 1 | Có bối cảnh, chủ đề, 5 câu hỏi nghiên cứu, phạm vi; trả lời ở Chương 7. |
| (2) | 2.1–2.6, Phụ lục A–C | Hai đợt thu thập, 94.440 dòng sạch và bảng dữ liệu 2022–2026. |
| (3) | 3.1–3.5 | Có 12 tiểu mục độ đo; bảng năm/top10; công thức, hàm, trọng số và giới hạn liên thông; xem bảng dưới. |
| (3') | 4.1–4.6 | Có Louvain, Girvan–Newman toàn đồ thị, HITS/PageRank, AA, độ nhạy, ứng dụng; AA 22,7% là 2024→2026, kèm hai kiểm chứng năm liền kề. |
| (4) | Chương 5 | Có mạng NetworkX và hai hình Gephi (Hình 5.7–5.8), phân bố bậc CCDF log–log, top betweenness, scatter, độ nhạy, web tương tác. |
| (5) | Chương 6 | URL https://diemthidaihoc.com; 6 tab; ảnh 1280px, 375px; đề án + học phí; kịch bản demo 6 bước. |

## 2. Kiểm từng độ đo

| Độ đo | Mục | Định nghĩa | Công thức | Số liệu/bảng | Diễn giải |
| --- | --- | --- | --- | --- | --- |
| Degree centrality và Degree distribution | 3.2.1 | Có | Có | Có | Có |
| Betweenness centrality | 3.2.2 | Có | Có | Có | Có |
| Closeness centrality | 3.2.3 | Có | Có | Có | Có |
| Eigenvector centrality | 3.2.4 | Có | Có | Có | Có |
| PageRank | 3.2.5 | Có | Có | Có | Có |
| HITS | 3.2.6 | Có | Có | Có | Có |
| Density | 3.2.7 | Có | Có | Có | Có |
| Average shortest path length | 3.2.8 | Có | Có | Có | Có |
| Diameter | 3.2.9 | Có | Có | Có | Có |
| Clustering coefficient | 3.2.10 | Có | Có | Có | Có |
| Modularity | 3.2.11 | Có | Có | Có | Có |
| Các độ đo bổ sung | 3.2.12 | Có | Có | Có | Có |

Các hình phân bố bậc (CCDF log–log + đường khớp power-law): Hình 3.2–3.7; mạng và cộng đồng: Hình 5.1–5.2, Gephi 5.7–5.8; betweenness: Hình 5.3; PageRank: Hình 4.1; độ nhạy: Hình 5.4–5.5. Các độ đo toàn cục có bảng riêng.

## 3. Số quan trọng và nguồn đối chiếu

| Chỉ tiêu | Đọc lại từ nguồn | Đối chiếu | Nguồn | Kết quả |
| --- | --- | --- | --- | --- |
| Bảng 2.3 | 2 | 2 | SQLite, fetch_log.csv hoặc summary.csv theo ghi chú dưới bảng | Khớp |
| Bảng 2.5 | 15 | 15 | SQLite, fetch_log.csv hoặc summary.csv theo ghi chú dưới bảng | Khớp |
| Bảng 2.6 | 10 | 10 | SQLite, fetch_log.csv hoặc summary.csv theo ghi chú dưới bảng | Khớp |
| Bảng 2.11 | 8 | 8 | SQLite, fetch_log.csv hoặc summary.csv theo ghi chú dưới bảng | Khớp |
| Bảng 2.14 | 4 | 4 | SQLite, fetch_log.csv hoặc summary.csv theo ghi chú dưới bảng | Khớp |
| Bảng A.1 | 294 | 294 | SQLite, fetch_log.csv hoặc summary.csv theo ghi chú dưới bảng | Khớp |
| Bảng 3.23 | 2 | 2 | SQLite, fetch_log.csv hoặc summary.csv theo ghi chú dưới bảng | Khớp |
| Bảng 3.24 | 5 | 5 | SQLite, fetch_log.csv hoặc summary.csv theo ghi chú dưới bảng | Khớp |
| Dòng thô | 100204 | 100204 | fetch_log.csv: lần tải cuối và quality_report.md | Khớp |
| Trang còn lỗi | 0 | 0 | fetch_log.csv: lần tải cuối | Khớp |
| Dòng sạch | 94440 | 94440 | SQLite và quality_report.md | Khớp |
| Mẫu số ngành | 498 | 498 | SQLite: majors và admissions | Khớp |
| Cờ Rỗng (ok) | 90.515 | 90.515 | SQLite: admissions GROUP BY flag và Bảng 2.13 | Khớp |
| Cờ diem_thap_bat_thuong | 9 | 9 | SQLite: admissions GROUP BY flag và Bảng 2.13 | Khớp |
| Cờ outlier | 7 | 7 | SQLite: admissions GROUP BY flag và Bảng 2.13 | Khớp |
| Cờ quy_doi_suy_luan | 1.565 | 1.565 | SQLite: admissions GROUP BY flag và Bảng 2.13 | Khớp |
| Cờ thang_khac_30 | 2.344 | 2.344 | SQLite: admissions GROUP BY flag và Bảng 2.13 | Khớp |
| Map ngành: Chưa khớp | ['1.888', '2,00%'] | ['1.888', '2,00%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: bo_ma_nguon | ['212', '0,22%'] | ['212', '0,22%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: chua_ten_chuan | ['127', '0,13%'] | ['127', '0,13%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: dau_ten_chuan | ['1.434', '1,52%'] | ['1.434', '1,52%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: doi_ma_nguon | ['5', '0,01%'] | ['5', '0,01%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: ma_7_so | ['76.932', '81,46%'] | ['76.932', '81,46%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: ten_gan_dung | ['111', '0,12%'] | ['111', '0,12%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: ten_khop | ['11.282', '11,95%'] | ['11.282', '11,95%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: ten_tu_ma | ['15', '0,02%'] | ['15', '0,02%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: thu_cong | ['2.363', '2,50%'] | ['2.363', '2,50%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: thu_cong_bo | ['71', '0,08%'] | ['71', '0,08%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: Có mã | ['92.269', '97,70%'] | ['92.269', '97,70%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Map ngành: Chưa có mã | ['2.171', '2,30%'] | ['2.171', '2,30%'] | SQLite: admissions GROUP BY match_how và Bảng 2.9 | Khớp |
| Dòng summary | 12 | 12 | data/network/summary.csv: số dòng | Khớp |
| g2_uni_uni 2026 nodes | 250.0 | 250 | summary.csv: network=g2_uni_uni, year=2026, nodes | Khớp |
| g2_uni_uni 2026 edges | 2540.0 | 2540 | summary.csv: network=g2_uni_uni, year=2026, edges | Khớp |
| g2_uni_uni 2026 modularity_louvain | 0.4845 | 0.4845 | summary.csv: network=g2_uni_uni, year=2026, modularity_louvain | Khớp |
| g3_major_major 2026 nodes | 370.0 | 370 | summary.csv: network=g3_major_major, year=2026, nodes | Khớp |
| g3_major_major 2026 edges | 1391.0 | 1391 | summary.csv: network=g3_major_major, year=2026, edges | Khớp |
| g3_major_major 2026 modularity_louvain | 0.8363 | 0.8363 | summary.csv: network=g3_major_major, year=2026, modularity_louvain | Khớp |
| g4_competition 2026 edges | 9215.0 | 9215 | summary.csv: network=g4_competition, year=2026, edges | Khớp |
| g4_competition 2026 spearman_authority_vs_avg_score | 0.2349 | 0.2349 | summary.csv: network=g4_competition, year=2026, spearman_authority_vs_avg_score | Khớp |
| g4_competition 2026 spearman_pagerank_vs_avg_score | 0.6075 | 0.6075 | summary.csv: network=g4_competition, year=2026, spearman_pagerank_vs_avg_score | Khớp |

Các bảng top10 được xuất/đối chiếu từ metrics với tên trong DB; bảng trường theo năm và bảng phương thức đối chiếu từng ô với SQLite. Tỉ lệ map là độ phủ, chưa phải độ chính xác. Kiểm số không đồng nghĩa kiểm chứng từng thông báo tuyển sinh gốc.

## 4. Kiểm cấu trúc và bản Word

| Kiểm tra | Kết quả |
| --- | --- |
| Bảng 2.3 khớp từng ô | Đạt |
| Bảng 2.5 khớp từng ô | Đạt |
| Bảng 2.6 khớp từng ô | Đạt |
| Bảng 2.11 khớp từng ô | Đạt |
| Bảng 2.14 khớp từng ô | Đạt |
| Bảng A.1 khớp từng ô | Đạt |
| Bảng 3.23 khớp từng ô | Đạt |
| Bảng 3.24 khớp từng ô | Đạt |
| Dòng thô | Đạt |
| Trang còn lỗi | Đạt |
| Dòng sạch | Đạt |
| Mẫu số ngành | Đạt |
| Cờ Rỗng (ok) | Đạt |
| Cờ diem_thap_bat_thuong | Đạt |
| Cờ outlier | Đạt |
| Cờ quy_doi_suy_luan | Đạt |
| Cờ thang_khac_30 | Đạt |
| Map ngành: Chưa khớp | Đạt |
| Map ngành: bo_ma_nguon | Đạt |
| Map ngành: chua_ten_chuan | Đạt |
| Map ngành: dau_ten_chuan | Đạt |
| Map ngành: doi_ma_nguon | Đạt |
| Map ngành: ma_7_so | Đạt |
| Map ngành: ten_gan_dung | Đạt |
| Map ngành: ten_khop | Đạt |
| Map ngành: ten_tu_ma | Đạt |
| Map ngành: thu_cong | Đạt |
| Map ngành: thu_cong_bo | Đạt |
| Map ngành: Có mã | Đạt |
| Map ngành: Chưa có mã | Đạt |
| Phễu làm sạch khớp số còn lại | Đạt |
| Số ngành theo hai phạm vi có trong báo cáo | Đạt |
| Dòng summary | Đạt |
| g2_uni_uni 2026 nodes | Đạt |
| g2_uni_uni 2026 edges | Đạt |
| g2_uni_uni 2026 modularity_louvain | Đạt |
| g3_major_major 2026 nodes | Đạt |
| g3_major_major 2026 edges | Đạt |
| g3_major_major 2026 modularity_louvain | Đạt |
| g4_competition 2026 edges | Đạt |
| g4_competition 2026 spearman_authority_vs_avg_score | Đạt |
| g4_competition 2026 spearman_pagerank_vs_avg_score | Đạt |
| Mọi hình nhúng tồn tại | Đạt |
| Đủ 20 dòng kiểm tra | Đạt |
| Độ đo Degree centrality và Degree distribution: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Độ đo Betweenness centrality: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Độ đo Closeness centrality: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Độ đo Eigenvector centrality: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Độ đo PageRank: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Độ đo HITS: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Độ đo Density: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Độ đo Average shortest path length: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Độ đo Diameter: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Độ đo Clustering coefficient: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Độ đo Modularity: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Độ đo Các độ đo bổ sung: mục/định nghĩa/công thức/bảng/diễn giải | Đạt |
| Mục lục tự động TOC | Đạt |
| Công thức Word OMML | Đạt |
| Bảng có header lặp | Đạt |
| Bảng rộng 100% | Đạt |
| Mọi chữ trong bảng kể cả hyperlink là 9pt | Đạt |
| Phụ lục C khổ ngang | Đạt |

Có 29 tham chiếu hình nhúng, 64 bảng Word và 93 công thức OMML. Bảng được kẻ ô, 100%vùng chữ, tiêu đề lặp; công thức không phải ảnh. Hai hình Gephi đã được nhúng ở mục 5.4.

### Kiểm tra hiển thị

Chưa hoàn tất kiểm tra hiển thị PDF; không coi kiểm XML là kiểm trang in.

## 5. Những chỗ người thực hiện cần tự điền

- Trang bìa: [Họ tên — MSSV], [Lớp], [Giảng viên], [Ngày nộp].
- Mục2.6.2 và Phụ lụcC: kết quả __/20; để trống toàn bộ cột Đúng/Sai cho đến khi đối chiếu nguồn.
- Nếu hồ sơ nguồn gốc còn giữ: bổ sung ngày truy cập, URL từng bài đề án/học phí và nội dung robots.txt/Content-Signal lịch sử còn thiếu ở2.1. Các mục này chưa đủ bằng chứng trong nguồn số được phép dùng; không tự điền từ suy đoán.

## 6. Phạm vi thay đổi

Không crawl, không sửa raw/clean/DB hoặc tính lại đè data/network; chỉ thêm báo cáo, hình và script. Không commit raw, DB, .venv hoặc tmp. Thực nghiệm bổ sung được tính đọc từ DB, không thay bộ summary gốc.
