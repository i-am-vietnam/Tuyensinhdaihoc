# Báo cáo thu thập và làm sạch dữ liệu điểm chuẩn

EduRadar V2 có **100.204 dòng thô, 94.440 dòng sạch** của 294 trường trong 2022–2026.
SQLite có 498 mã ngành trên cả năm năm, trong đó **455 mã ngành chuẩn** thuộc lát cắt 2024–2026.
Có **92.269 dòng có mã ngành (97,70%)**.

## 1. Nguồn dữ liệu và cách thu thập

Nguồn là API JSON công khai của diemthi.tuyensinh247.com. Endpoint /api/school/search trả 587 cơ sở.
Crawler giữ 307 trường đại học (level = 2) và tải điểm theo trường × năm qua
/api/common/cutoff-score?school_id=…&year=…. Crawler kiểm robots.txt và nghỉ tối thiểu 1,5 giây giữa
hai request. JSON giữ trường, năm, địa chỉ nguồn và thời gian tải. Nhật ký fetch_log.csv ghi một
dòng cho mỗi lượt tải trang, gồm lần chạy lại.

| Năm | Trang JSON | Trang rỗng | Lượt lỗi | Dòng thô | Dòng sạch | Có mã ngành |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2022 | 307 | 38 | 4 | 10.470 | 10.450 | 10.339 (98,94%) |
| 2023 | 307 | 37 | 3 | 13.008 | 12.979 | 12.818 (98,76%) |
| 2024 | 307 | 28 | 0 | 18.757 | 18.590 | 18.221 (98,02%) |
| 2025 | 307 | 29 | 0 | 25.758 | 24.234 | 23.592 (97,35%) |
| 2026 | 307 | 31 | 0 | 32.211 | 28.187 | 27.299 (96,85%) |
| Tổng | 1.535 | 163 | 7 | 100.204 | 94.440 | 92.269 (97,70%) |

Nhóm 2024–2026 được thu ngày 23/10/2026. Nhóm 2022–2023 được thu ngày 03/12/2026, có bảy lượt
tải lỗi được chạy lại thành công. Mỗi trang JSON được đếm một lần theo lần tải cuối. Có 13 trường
không có dòng trong cả năm năm. Các nhãn xét tuyển kết hợp, xét thẳng, chứng chỉ quốc tế và V-SAT
không xuất hiện ở hai năm cũ trong nguồn này.

## 2. Các bước làm sạch và chuẩn hoá

| Bước | Xử lý | Số dòng còn lại |
| --- | --- | ---: |
| Đọc JSON | Gộp 1.535 trang và gắn mã trường, năm, thời gian và URL nguồn | 100.204 |
| Lọc điểm | Bỏ 101 dòng không có điểm hợp lệ hoặc điểm ≤ 0 | 100.103 |
| Chuẩn hóa văn bản và mã | Chuẩn Unicode và khoảng trắng, tách tổ hợp, chuẩn hóa hậu tố x/y sau chữ số cho BKA năm 2022 | 100.103 |
| Ghép điểm gốc và điểm quy đổi | Gộp 4.961 dòng vào cột score_equiv | 95.142 |
| Gán thang điểm và cờ | Giữ các dòng có cờ để tra cứu | 95.142 |
| Loại trùng hoàn toàn | Bỏ 702 dòng cùng khóa và điểm. Giữ 639 dòng trùng khóa khác điểm | 94.440 |
| Phân loại chương trình và map ngành | Nhận diện loại chương trình và gán mã cho 92.269 dòng | 94.440 |

Quy tắc riêng cho 2022–2023 gán thang 30 kèm cờ quy_doi_suy_luan cho V-ACT, HSA và TSA có
điểm dương ≤30. Học bạ có điểm dương ≤10 được gán thang 10 và mang cờ thang_khac_30.
Dòng XDA thi THPT 193 điểm được gắn outlier. Số dòng trùng khóa khác điểm theo năm lần lượt là
0, 8, 65, 106 và 460. Chi tiết nằm trong data/interim/conflicts.csv và data/clean/quality_report.md.
Đối chiếu SQLite theo từng dòng xác nhận 71.011 dòng của 2024–2026 khớp mốc trước mở rộng.

### Số dòng theo năm × phương thức

| method | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | --- | --- | --- | --- |
| CCQT | 0 | 0 | 512 | 984 | 700 |
| DGNL_HCM | 1,517 | 2,069 | 2,422 | 2,672 | 3,000 |
| DGNL_HN | 499 | 683 | 1,035 | 1,594 | 2,008 |
| DGNL_SPT | 0 | 73 | 231 | 803 | 903 |
| DGTD | 227 | 476 | 712 | 1,021 | 1,306 |
| HOCBA | 2,909 | 4,202 | 5,539 | 5,227 | 4,518 |
| KETHOP | 0 | 0 | 1,124 | 1,887 | 7,053 |
| KHAC | 22 | 99 | 357 | 1,481 | 1,652 |
| THPT | 5,276 | 5,377 | 5,988 | 7,910 | 6,763 |
| UTXT | 0 | 0 | 670 | 655 | 284 |

## 3. Định nghĩa một record

Một dòng của bảng `admissions` là **một mức điểm chuẩn** của **một chương trình đào tạo** tại
**một trường**, trong **một năm**, theo **một phương thức xét tuyển**, với **một nhóm tổ hợp** như
nguồn công bố.

Khoá xác định một record: `(uni_code, year, method, sub_method, program_code, program_name,
combos, note)`. Các cột chính:

| Cột | Ý nghĩa |
| --- | --- |
| `uni_code`, `year` | mã trường (VD `BKA`), năm tuyển sinh |
| `method`, `method_name`, `sub_method` | phương thức chuẩn hoá, tên hiển thị, phương thức con do nguồn ghi (VD `10.01`) |
| `program_code`, `program_name` | mã và tên chương trình sau chuẩn hóa, riêng mã BKA 2022 bỏ hậu tố x/y sau chữ số |
| `major_code` | mã ngành chuẩn 7 chữ số (rỗng nếu chưa map) |
| `program_type` | CHUAN / CLC / TIEN_TIEN / LIEN_KET / TIENG_ANH / PHAN_HIEU / TAI_NANG |
| `combos` | danh sách tổ hợp, ngăn bởi `;` (tách riêng ở `admission_combos`) |
| `score`, `scale_max`, `score_equiv` | điểm chuẩn, thang điểm, điểm quy đổi (nếu có) |
| `note`, `flag`, `match_how` | ghi chú của nguồn, cờ chất lượng, cách gán mã ngành |
| `source_url`, `crawled_at` | trang nguồn và thời điểm tải |

Hệ quả: một chương trình có nhiều nhóm tổ hợp với điểm khác nhau thì có nhiều dòng; nhiều
chương trình (chuẩn, CLC, liên kết…) cùng chung một `major_code`.

## 4. Gán mã ngành chuẩn

Danh mục tham chiếu lấy từ các dòng có mã 7 số và danh mục đã đối chiếu trong
data/manual/danh_muc_nganh.csv. Dòng 2024–2026 dùng tham chiếu của riêng lát cắt này để giữ cách
map đã công bố. Dòng 2022–2023 dùng thông tin từ cả năm năm. Các ánh xạ thủ công theo tên hoặc mã
nguồn nằm trong data/manual/major_map.csv. Đợt bổ sung thêm 13 tên có căn cứ, gán mã cho 32 dòng.

Pipeline xét mã nguồn và điều chỉnh thủ công trước, rồi khớp theo tên chính xác, tiền tố,
tên gần đúng, cụm tên ngành. Bảng dưới lấy từ quality_report.md. Mẫu số là 94.440 dòng.

| Cách map | Số dòng | Tỉ lệ |
| --- | ---: | ---: |
| ma_7_so | 76,932 | 81.5% |
| ten_khop | 11,282 | 11.9% |
| thu_cong | 2,363 | 2.5% |
| chua_map | 1,888 | 2.0% |
| dau_ten_chuan | 1,434 | 1.5% |
| bo_ma_nguon | 212 | 0.2% |
| chua_ten_chuan | 127 | 0.1% |
| ten_gan_dung | 111 | 0.1% |
| thu_cong_bo | 71 | 0.1% |
| ten_tu_ma | 15 | 0.0% |
| doi_ma_nguon | 5 | 0.0% |

Ví dụ thật cho mỗi loại (trường | mã chương trình | tên gốc → mã ngành):

- **ma_7_so:** DVL | `7210404` | Thiết kế thời trang → 7210404 Thiết kế thời trang
- **thu_cong:** HHA | `D110` | Xây dựng công trình thủy → 7580202 Kỹ thuật xây dựng công trình thủy;
  DTT | `DK7340301` | Kế toán (song bằng 3+1) – Chương trình dự bị liên kết Đại học West of England → 7340301 Kế toán
- **thu_cong_bo:** BKA | `MS5` | Kỹ thuật in → không map (tự động từng gán nhầm vào "Công nghệ kỹ thuật điện, điện tử")
- **ten_khop:** GSA | `GSA08QT` | Logistics và Quản lý chuỗi cung ứng (Chương trình CLC … Việt-Anh) → 7510605 Logistics và quản lý chuỗi cung ứng
- **dau_ten_chuan:** KHA | `EP32` | Thống kê và Trí tuệ kinh doanh → 7460201 Thống kê
- **ten_gan_dung:** HHA | `D407` | Logistics & chuỗi cung ứng → 7510605 Logistics và quản lý chuỗi cung ứng
- **chua_ten_chuan:** BKA | `IT1` | CNTT: Khoa học Máy tính → 7480101 Khoa học máy tính
- **chưa map:** BKA | `BF-E19` | Kỹ thuật sinh học (CT tiên tiến) — ngành Kỹ thuật sinh học không có trong danh mục dựng từ dữ liệu

## 5. Kiểm tra độ chính xác

Đối chiếu tay 20 dòng chọn ngẫu nhiên (seed 42, 2 dòng cho mỗi phương thức trong 10 phương thức)
với trang nguồn; chi tiết từng dòng ở [`docs/kiem_tra_20_dong.md`](kiem_tra_20_dong.md).

Kết quả: **__/20** dòng đúng (trường, năm, phương thức, chương trình và điểm khớp với trang nguồn).

Phép kiểm tra này đo độ chính xác của khâu **thu thập và chuẩn hoá điểm**. Độ chính xác của việc gán mã ngành tự động chưa được đo riêng.

## 6. Giới hạn

1. **Thang điểm suy ra từ giá trị.** Nguồn không ghi thang điểm cho từng dòng. Pipeline dùng thang
   mặc định của phương thức (THPT/học bạ 30, HSA 150, TSA 100, ĐGNL HCM 1200). Khi điểm vượt thang
   đó, hoặc phương thức không có thang (KETHOP, CCQT, UTXT, KHAC), thang được suy ra
   là mức nhỏ nhất chứa được điểm. Cách này có thể sai, ví dụ hai dòng trong file kiểm tra:
   - **Dòng 11** — NTS, `KDQS2.1` (ĐHNNQT Logistics và Quản lý chuỗi cung ứng), học bạ 2024,
     **31 điểm → suy ra thang 40**. Cùng chương trình có dòng học bạ 30 và 29 điểm ở thang 30, nên
     31 có thể là điểm đã cộng ưu tiên hoặc một thang khác.
   - **Dòng 15** — DDT, `7510205_11` (Công nghệ Kỹ thuật Ô tô – Chương trình CTBT), phương thức
     "Khác" 2026, **225 điểm → suy ra thang 1200** (vì > 150), trong khi rất có thể là thang 300.
     Có 1.242 dòng KHAC bị gán thang 1200 với điểm ≤ 300 — cùng rủi ro này.

   Cần đọc cùng cột scale_max và flag. Hai năm cũ có 1.565 dòng mang cờ quy_doi_suy_luan,
   gồm 526 dòng năm 2022 và 1.039 dòng năm 2023.
2. **Tên chưa map ngành.** Có 2.171 dòng thiếu mã ngành. Báo cáo major_unmatched.csv chứa
   186 khóa tên còn thiếu ánh xạ. Các dòng bị bỏ map theo chỉ định thủ công được thống kê riêng
   bằng cờ match_how.
3. **Danh mục ngành dựng từ dữ liệu, không phải danh mục chính thức của Bộ.** Một số mã không
   chuẩn do trường công bố cũng vào danh mục (VD 7310120 bên cạnh 7340120 cho "Kinh doanh quốc
   tế", 7340002 bên cạnh 7340101 cho "Quản trị kinh doanh"); tên ngành hiển thị là tên phổ biến
   nhất trong dữ liệu.
4. **Phụ thuộc trang tổng hợp.** Toàn bộ số liệu lấy từ tuyensinh247, không phải thông báo chính
   thức của trường; sai sót hoặc thiếu sót của nguồn được kế thừa. 163 trang rỗng và 13 trường
   không có dữ liệu trong cả năm năm. Ý nghĩa của `mark_type` 13–17 (3.192 dòng) không được nguồn mô tả
   nên xếp vào "Khác". `source_url` trỏ tới trang tổng hợp của trường, không trỏ tới văn bản gốc.
   Nguồn được chụp vào 23/10/2026 và 03/12/2026.
5. **Lỗi và mâu thuẫn còn lại.** Trong quá trình làm báo cáo đã phát hiện 3 dòng có
   `is_converted_score = 26` (SP2, 2026, Sư phạm Khoa học tự nhiên) bị bỏ âm thầm ở bước gộp;
   lỗi đã được sửa (mọi giá trị khác 1 coi là điểm quy đổi) và các bước trong mục 2 giờ cộng trừ
   khớp. Có 639 dòng trùng khóa nhưng khác điểm được giữ lại để đối chiếu.
6. **Tổ hợp trong dữ liệu 2022–2023.** Các mã như `K02`, `R22` và `NL` được giữ trong `combos`.
   Chỉ những mã có định nghĩa trong danh mục nguồn mới có thông tin thành phần môn. Nội dung tự do
   như `Ngữ văn (× 2), Lịch sử` còn trong trường `block` của JSON gốc.

   | Năm | Dòng có mã thiếu định nghĩa | Dòng có nội dung nhưng bộ tách không nhận được mã | Tổng dòng thô bị ảnh hưởng |
   | --- | ---: | ---: | ---: |
   | 2022 | 2.544 | 71 | 2.615 |
   | 2023 | 2.433 | 110 | 2.543 |

   Các số trên đếm mỗi dòng thô một lần. Trong 2.544 dòng của năm 2022 có 237 dòng mang mã `NL`.
   Bảng được tái tạo trong `data/clean/quality_report.md` mỗi lần chạy pipeline.

### Việc còn lại

- Đối chiếu nhãn và thang điểm của các `mark_type` thuộc dữ liệu 2024–2026 đang xếp vào `KHAC`.
  Nguồn có 2.772 dòng V-SAT (`13`), 114 dòng xét tốt nghiệp THPT (`14`), 230 dòng QDA (`15`),
  74 dòng SP2E (`16`) và 2 dòng “Khác” (`17`).
