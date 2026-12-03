# Tổng kết dữ liệu EduRadar V2

## Điểm chuẩn 2022–2026

| Năm | Trang | Dòng thô | Dòng sạch | Có mã ngành | Tỉ lệ có mã | Trường | Mã ngành |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2022 | 307 | 10.470 | 10.450 | 10.339 | 98,94% | 269 | 430 |
| 2023 | 307 | 13.008 | 12.979 | 12.818 | 98,76% | 270 | 420 |
| 2024 | 307 | 18.757 | 18.590 | 18.221 | 98,02% | 279 | 413 |
| 2025 | 307 | 25.758 | 24.234 | 23.592 | 97,35% | 278 | 419 |
| 2026 | 307 | 32.211 | 28.187 | 27.299 | 96,85% | 276 | 421 |
| Tổng | 1.535 | 100.204 | 94.440 | 92.269 | 97,70% | 294 | 498 |

Mốc 2024–2026 có **71.011 dòng sạch và 455 mã ngành chuẩn**. SQLite có **498 mã ngành** trên
toàn bộ năm năm. Số trường và mã ngành theo năm có thể lặp giữa các năm nên tổng đếm theo mã phân biệt.

Trong danh mục nguồn có 307 trường đại học. Có 13 trường chưa có điểm trong cả năm năm.
Đợt bổ sung ngày 03/12/2026 tải đủ 614 trang năm 2022–2023. Bảy lượt lỗi được tải lại thành công.
Hai năm cũ có 75 trang rỗng và ít nhãn phương thức hơn. Mốc thu thập 2024–2026 là ngày 23/10/2026.
Các trường chỉ có dữ liệu 2022 là DNV và DVX.

Có 400 mã tổ hợp xuất hiện và 329.391 lượt gắn mã với dòng điểm. Danh mục API có 298 mã kèm tên môn,
trong đó 256 mã xuất hiện trong dữ liệu. 144 mã đang dùng thiếu tên môn trong danh mục nguồn.
Bộ chọn chỉ hiển thị mã đã có tên môn, theo phương thức, năm và số dòng sử dụng giảm dần.
Khi một mã có nhiều định nghĩa, nhãn chọn dùng định nghĩa có school_count cao nhất.
Chi tiết thang điểm suy luận, mã thiếu định nghĩa và dữ liệu gốc nằm trong [báo cáo làm sạch](bao_cao_lam_sach.md).

## Đề án HOCMAI

- **267/294 trường** có đề án, 27 trường chưa có. Mốc 2024–2026 là **267/292**.
- 271 bài nguồn; 268 bài ghép vào 267 mã trường, có một mã có hai bài. Ba bài ngoài danh mục điểm được để chưa ghép trong `dean_map.csv`.
- 1.190 mục phương thức; 8.208 gạch đầu dòng trong các nhóm dữ kiện phương thức và phần dùng chung.
- 91 bài có năm tiêu đề khác năm H2 phương thức. Giữ cả hai mốc và ghi chú trên web; không đổi đề án cũ thành năm 2026.
- Chỉ xuất dữ kiện theo heading và link bài gốc, bỏ phần giới thiệu/danh sách ngành; không xuất HTML gốc. Thời gian và hồ sơ chỉ hiện khi nguồn có dữ kiện.

Nguồn và quyết định ghép: `data/raw/dean/`, `data/manual/dean_map.csv`; kết quả sinh ra tại `data/clean/dean.json` và `site/data/dean.json`.

## Học phí theo loại nguồn

**285/294 trường có mức học phí tham khảo**. Mốc 2024–2026 là **285/292**. Các thẻ giữ năm học, khóa, ngành, loại đơn vị và loại nguồn.

| Loại nguồn | Bộ đầu | Bộ tra tay bổ sung | Tổng mã trường |
| --- | ---: | ---: | ---: |
| Chính thức | 17 | 53 | 70 |
| Văn bản chính thức, bản lưu bên thứ ba | 0 | 4 | 4 |
| Báo chí | 30 | 0 | 30 |
| Trang tổng hợp | 156 | 0 | 156 |
| Tham khảo thứ cấp trong bộ bổ sung | 0 | 25 | 25 |
| Chưa xác minh được mức tiền | 0 | 7 | 7 |
| Tổng số trường trong hai bộ | 203 | 89 | 292 |

Hai bộ không trùng mã trường. 285 trường có mức = 203 bộ đầu + 82 bộ bổ sung có số tiền; bảy mục chưa xác minh có thông báo nhưng không hiện mức tiền. Bảy mã này là **DBH, DKT, DNB, HFH, NHP, NLG, SDU**.

Bộ đầu lưu khoảng triệu đồng/năm, gồm các trường hợp ước tính quy đổi có ghi rõ ở thẻ. Bộ bổ sung giữ nguyên đồng/tín chỉ, học kỳ, tháng, năm, toàn khóa hoặc khoản thu; không quy đổi thành năm.

Đã đọc và ghi overrides cho đủ **32 mục** tại `data/manual/tuition_extra_overrides.json`, chỉ dựa trên mục Mức học phí và Giới hạn trong file người dùng. Importer còn 0 mục cần xem tay; 13 mục nhỏ khác vẫn bỏ bảng theo ngành khi chưa tách được, giữ tóm tắt.

- HHA giữ “gần 700.000 đồng/tín chỉ”, tách mức tiên tiến tiếng Việt/Anh.
- MDA giữ từng nhóm ngành và miễn học phí kỹ sư tài năng đúng năm 2026–2027; không dùng mức cũ.
- KTA, DVB, TDB giữ đơn vị riêng cho từng dòng, không cộng hoặc nhân hai cách thu.
- NTS chỉ có mức tiêu chuẩn ghi đủ đơn vị 28–32 triệu đồng/năm; các khoảng viết tắt sau đó được giữ nguyên số và ghi “không ghi đơn vị trong nguồn”. Bảng là bảng chung FTU, chưa khẳng định mọi chương trình mở ở Phân hiệu TP.HCM; không dùng i-Hons 88 triệu làm trần của NTS.
- SIU ghi rõ biểu đã gồm ưu đãi học bổng và giảm theo cách thanh toán, không gắn nhãn “chưa trừ ưu đãi”.

## VNUR và độ hot

**149/294 trường có hạng**, gồm **95 hạng trực tiếp và 54 đơn vị kế thừa**; 145 trường chưa gắn hạng. Hạng 2026 dùng tham khảo cho mọi năm. Đơn vị kế thừa không được coi là VNUR xếp hạng riêng, huy hiệu và cột tư vấn đều ghi tên đại học mẹ.

`Độ hot = 0,5 × điểm trường + 0,3 × điểm ngành + 0,2 × điểm xu hướng`.

1. Điểm trường: `(101 − hạng)/100`; hạng trực tiếp giữ nguyên, hạng kế thừa nhân 0,8, chưa có hạng = 0.
2. Điểm ngành: percentile mức tăng bậc nút ngành G1 từ 2024 đến 2026, tức thay đổi số trường mở ngành. Tập so sánh có **451 ngành** xuất hiện ở ít nhất một trong hai mạng; chọn `ceil(10% × 451) = 46 ngành` để gắn nhãn “Ngành hot 2026”. Dòng không có điểm ngành trong tập này = 0.
3. Điểm xu hướng: percentile chênh lệch điểm chuẩn 2026 − 2025, so trong cùng phương thức; ghép theo trường, mã chương trình, phương thức và thang điểm. Lấy MAX(score) của từng năm với flag rỗng; có **12.914 khóa** có đủ hai năm. Thiếu một trong hai năm = 0,5.
4. Percentile dùng hạng trung bình khi bằng nhau: `(L + R + 1)/(2N)`, L là số giá trị nhỏ hơn, R là số giá trị nhỏ hơn hoặc bằng; làm tròn bốn chữ số. Độ hot cuối cũng làm tròn bốn chữ số.

Độ hot là chỉ số tham khảo cố định theo bộ dữ liệu 2026, không phải xác suất trúng tuyển hoặc dự báo điểm chuẩn. Thứ tự tư vấn hiện tại là độ hot giảm dần; mức Thử sức/Vừa sức/An toàn vẫn tính theo điểm và thang của phương thức.

## Độ phủ tỉnh

**294/294 trường có tỉnh, còn 0 “Khác”**; bao phủ 30 tỉnh/thành theo tên sau sắp xếp hành chính 2025.
Nguồn tỉnh: **92 địa chỉ chính thức** trong `province_map.csv`, **95 VNUR**, **107 HOCMAI**. Không lấy tỉnh đại học mẹ gán cho mọi trường thành viên/phân hiệu.

VJU/QHQ/QHY → Hà Nội; QSA → An Giang. Phân hiệu ĐHTN tại Hà Giang → Tuyên Quang, tại Lào Cai → Lào Cai; Phân hiệu ĐH Đà Nẵng tại Kon Tum → Quảng Ngãi; Phân hiệu ĐHQG-HCM tại Bến Tre → Vĩnh Long. Với mã có nhiều cơ sở, bộ lọc chỉ có một tỉnh theo địa chỉ chính đã đối chiếu, không mô tả đầy đủ mọi cơ sở.

| Tỉnh/thành | Số mã trường |
| --- | ---: |
| An Giang | 2 |
| Bắc Ninh | 7 |
| Cà Mau | 1 |
| Gia Lai | 4 |
| Hà Tĩnh | 1 |
| Hưng Yên | 6 |
| Khánh Hoà | 8 |
| Lào Cai | 1 |
| Lâm Đồng | 3 |
| Nghệ An | 6 |
| Ninh Bình | 5 |
| Phú Thọ | 5 |
| Quảng Ngãi | 3 |
| Quảng Ninh | 2 |
| Quảng Trị | 2 |
| Sơn La | 1 |
| Thanh Hoá | 2 |
| Thành phố Cần Thơ | 6 |
| Thành phố Huế | 14 |
| Thành phố Hà Nội | 95 |
| Thành phố Hải Phòng | 8 |
| Thành phố Hồ Chí Minh | 63 |
| Thành phố Đà Nẵng | 16 |
| Thái Nguyên | 10 |
| Tuyên Quang | 2 |
| Tây Ninh | 2 |
| Vĩnh Long | 5 |
| Đắk Lắk | 5 |
| Đồng Nai | 7 |
| Đồng Tháp | 2 |

Địa chỉ cũ được quy về tên tỉnh năm 2025 theo [danh mục đơn vị cấp tỉnh](https://xaydungchinhsach.chinhphu.vn/bang-danh-muc-va-ma-so-cua-34-tinh-thanh-moi-cac-don-vi-hanh-chinh-cap-xa-moi-11925070418263625.htm). Mỗi mã bổ sung có URL nguồn chính thức tại `data/manual/province_map.csv`.

## Mạng SNA

Bộ mạng chính và tab Mạng dùng 2024–2026 (12 dòng trong summary.csv).
Kết quả G1–G4 năm 2022–2023 ở thư mục data/network_2022_2023/.
Bảng độ đo đầy đủ và phép so sánh G1 chỉ THPT nằm ở [Xu hướng mạng 5 năm](bao_cao_sna.md#10-xu-hướng-mạng-5-năm-bổ-sung).

| Mạng | Năm | Nút | Cạnh | Modularity Louvain |
| --- | --- | --- | --- | --- |
| G1 Trường–Ngành | 2024 | 689 | 4.429 | 0,4079 |
| G2 Trường–Trường | 2024 | 249 | 2.581 | 0,4489 |
| G3 Ngành–Ngành | 2024 | 374 | 1.316 | 0,8358 |
| G4 Cạnh tranh | 2024 | 259 | 10.542 | 0,3685 |
| G1 Trường–Ngành | 2025 | 697 | 4.662 | 0,3929 |
| G2 Trường–Trường | 2025 | 251 | 2.478 | 0,4939 |
| G3 Ngành–Ngành | 2025 | 371 | 1.381 | 0,8443 |
| G4 Cạnh tranh | 2025 | 260 | 10.788 | 0,3642 |
| G1 Trường–Ngành | 2026 | 697 | 5.046 | 0,3619 |
| G2 Trường–Trường | 2026 | 250 | 2.540 | 0,4845 |
| G3 Ngành–Ngành | 2026 | 370 | 1.391 | 0,8363 |
| G4 Cạnh tranh | 2026 | 226 | 9.215 | 0,3184 |

## Kiểm chứng và phát hành của bản trước

- Chạy toàn bộ pipeline từ raw sẵn có và export thành công.
- `check_static`, `check_dean`, `check_catalog` qua cả chế độ máy và `--committed`. Chế độ committed đã được chạy trong bản sao không có raw/DB/clean/network.
- Ruff check, Ruff format check toàn repo và kiểm cú pháp JavaScript đều qua.
- Edge headless ở **375px và 1280px**, cả **5 tab**, trên FastAPI và bản tĩnh dưới `/Tuyensinhdaihoc/`: **100 phép đối chiếu JSON** đều khớp; kiểm thêm bộ lọc tổ hợp theo năm/phương thức, tỉnh, sáu trường học phí, ngày cập nhật; không lỗi console/HTTP.
- Sau deploy, kiểm trực tiếp GitHub Pages ở cả hai kích thước: **50 phép đối chiếu JSON** đều khớp FastAPI mới, không lỗi console/HTTP.
- Bản xuất: **3.047 file, 105.851.078 byte**; lớn nhất `data/advice/THPT_2025.json` **5.986.351 byte**, không file nào vượt 50 MB.
- Đã gỡ đúng 334 file v1 đã theo dõi và 10 file chưa theo dõi được yêu cầu; xoá state/, _to_delete/ và phần Node v1. .claude/ được ignore. Code v1 còn trong lịch sử nhánh codex/crawler-pilot.

[Web công khai](https://tiennguyen2406.github.io/Tuyensinhdaihoc/) · [Deploy bản dữ liệu đã kiểm](https://github.com/tiennguyen2406/Tuyensinhdaihoc/actions/runs/40147434125) · [CI V2](https://github.com/tiennguyen2406/Tuyensinhdaihoc/actions/runs/40147434258).

Trigger Pages đã đổi sang push nhánh **main** trên v2-simple; cấu hình này có hiệu lực sau khi gộp vào main. Bản công khai đã được kiểm sau deploy commit 1223b4c; các commit tổng kết/cấu hình tiếp theo không đổi site/. Hướng dẫn tạo PR bằng nút GitHub có trong README.

Các số liệu là độ phủ của tập dữ liệu đã thu thập, không phải toàn bộ cơ sở giáo dục hoặc thông báo tuyển sinh đang có trên mạng. Học phí, đề án và hạng có năm/phạm vi khác nhau, phải đọc ghi chú của từng trường.
