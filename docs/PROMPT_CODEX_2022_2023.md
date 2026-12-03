# Nhiệm vụ: bổ sung điểm chuẩn 2022 và 2023 vào EduRadar V2

Đọc `AGENTS.md` và `CLAUDE.md` trước. Giữ nguyên kiến trúc V2:
`crawler/fetch.py` → `data/raw/` → `pipeline/clean.py` → `data/eduradar.db` → `webapp/` và `sna/build.py`.
Không thêm tầng, thư viện hay thư mục mới. Trả lời và viết báo cáo bằng tiếng Việt.
Chạy lệnh bằng `.venv\Scripts\python.exe` trong PowerShell tại thư mục dự án.

Mục tiêu: dữ liệu có đủ 5 năm 2022–2026; web hiển thị và lọc được 2022, 2023 như các năm khác;
mọi chức năng đang chạy (tra trường, tra ngành, tư vấn, xếp nguyện vọng, mạng SNA, site tĩnh) vẫn chạy và cho kết quả 2024–2026 không đổi.

Làm lần lượt từng giai đoạn. Cuối mỗi giai đoạn in bảng số liệu trước/sau. Gặp lỗi không tự xử lý được thì dừng và báo, không đoán.

## Giai đoạn 0 – Sao lưu và ghi mốc

1. Tạo thư mục `_backup_truoc_2022/`, chép vào đó: `data/eduradar.db`, `data/clean/`, `data/network/summary.csv`. Không xoá gì.
2. Ghi mốc vào `_backup_truoc_2022/moc.md`:
   - số dòng `admissions` theo năm × phương thức;
   - số trường, số ngành chuẩn, tỉ lệ dòng có `major_code`;
   - kết quả hiện tại của `/api/meta`, `/api/nv` (years, n3, sai số mô hình) và 5 dòng đầu `/api/advice?method=THPT&score=24&combo=A00`.
3. Chạy toàn bộ `scripts/check_*.py` và ghi script nào đang đạt, script nào đang lỗi (để sau này phân biệt lỗi cũ với lỗi mới).

## Giai đoạn 1 – Cào dữ liệu 2022, 2023

1. Chạy: `.venv\Scripts\python.exe -m crawler.fetch --years 2022 2023`
   (khoảng 614 trang, khoảng 20 phút, nghỉ ≥ 1,5 giây mỗi request; file đã có được bỏ qua; ngắt giữa chừng thì chạy lại lệnh y hệt).
2. Không đổi `DELAY`, không chạy song song, không dùng `--force` cho 2024–2026.
3. Đọc `data/raw/fetch_log.csv` và báo:
   - số trang, số dòng thô theo năm;
   - số trang lỗi (chạy lại riêng các trường lỗi bằng `--codes`);
   - số trường có 0 dòng ở 2022/2023 nhưng có dữ liệu 2024 (đây là bình thường với trường mới mở; chỉ liệt kê).

## Giai đoạn 2 – Kiểm tra dữ liệu cũ trước khi làm sạch

Trước khi sửa `pipeline/clean.py`, viết một đoạn kiểm tra tạm (in ra màn hình, không lưu file mới) so sánh 2022–2023 với 2024–2026 trong JSON thô:

- các giá trị `mark_type`, `admission_name`, `sub_mark_type`, `is_converted_score` mới xuất hiện ở 2022–2023 mà `METHODS` trong `pipeline/clean.py` chưa có;
- phân bố điểm theo phương thức (min, max, trung vị) để phát hiện thang điểm khác: ví dụ ĐGNL HCM thang 1200, ĐGNL HN thang 150, học bạ thang 30 hoặc 10, điểm có hệ số thang 40;
- tổ hợp môn lạ chưa có trong `data/raw/blocks.json`;
- tên chương trình có dạng khác (thêm "(CLC)", "Chương trình tiên tiến", mã có hậu tố như `BF-E12y`).

Báo cáo kết quả bằng bảng, rồi mới sửa code ở giai đoạn 3.

## Giai đoạn 3 – Chuẩn hoá và làm sạch

1. `pipeline/clean.py` đã đọc mọi năm trong `data/raw/cutoff/*/`. Chỉ sửa những chỗ giai đoạn 2 chỉ ra là cần:
   - thêm ánh xạ phương thức/thang điểm còn thiếu vào `METHODS` (không đổi ánh xạ đang có);
   - ngoại lai, thang điểm lạ: dùng đúng cơ chế cờ `flag` đang có, không xoá dòng.
2. Map ngành: chạy pipeline, mở `data/interim/major_unmatched.csv`, lọc các tên chỉ xuất hiện ở 2022–2023.
   Thêm vào `data/manual/major_map.csv` những dòng chắc chắn (name_key,major_code). Không chắc thì bỏ trống. Không sửa `data/clean/` hay DB bằng tay.
3. Chạy lại: `.venv\Scripts\python.exe -m pipeline.clean`
4. Kiểm tra và báo:
   - **Bất biến:** số dòng 2024, 2025, 2026 theo phương thức phải giống mốc ở giai đoạn 0. Nếu khác, tìm nguyên nhân (thường do loại trùng hoặc map ngành dùng chung) và sửa cho đến khi giống, hoặc giải thích rõ từng dòng khác.
   - Số dòng sạch 2022, 2023 theo phương thức; tỉ lệ có `major_code` theo năm.
   - Trùng khoá khác điểm (`data/interim/conflicts.csv`) theo năm.
   - Lấy ngẫu nhiên 10 dòng 2022–2023 (seed 42, trải đều phương thức), in trường, năm, phương thức, ngành, điểm, `source_url` để tôi đối chiếu tay.

## Giai đoạn 4 – Cho web chạy khớp với 5 năm

1. Tìm mọi chỗ ghi cứng năm: `grep -rn "2024\|2025\|2026" webapp scripts sna`.
2. Sửa theo nguyên tắc: tính từ dữ liệu, không ghi cứng năm mới.
   - `webapp/main.py`: "điểm ngành hot" (hiện so 2024 → 2026) và "điểm xu hướng" (hiện so 2025 → 2026) đổi thành dùng năm mới nhất và năm cách 2 năm / năm liền trước, lấy từ DB. Kết quả phải giữ nguyên như trước khi thêm 2022–2023.
   - `nv_data` đã lấy 3 năm THPT gần nhất (`LIMIT 3`): giữ nguyên, tab Xếp nguyện vọng vẫn dùng 2024–2026. Không đổi mô hình.
   - `webapp/static/index.html`, `app.js`: các chữ "2024–2026" ở tiêu đề, mô tả, meta → "2022–2026". Bộ chọn năm phải tự có 2022, 2023 (từ `/api/meta`).
   - Tăng tham số `?v=` của file CSS/JS đã sửa để trình duyệt tải bản mới.
3. Chạy `uvicorn webapp.main:app` và gọi thử:
   - `/api/meta` (years phải là 2022–2026);
   - `/api/universities/BKA/scores?year=2022`, `/api/majors/7480201/scores?year=2023`;
   - `/api/advice?method=THPT&score=24&combo=A00` (so với mốc);
   - `/api/nv` (years, n3, sai số phải giống mốc).
4. Mở web, kiểm tra tay 4 tab ở năm 2022 và 2023; bảng "Độ phủ dữ liệu" phải có 2 năm mới.

## Giai đoạn 5 – SNA

1. Giữ kết quả chính 2024–2026 trong `data/network/` không đổi (báo cáo đang dùng các số này).
2. Chạy thêm 2022–2023 ra thư mục riêng: `.venv\Scripts\python.exe -m sna.build --years 2022 2023 --out data/network_2022_2023`
   (nếu `--out` chưa ghi đúng cấu trúc thì sửa nhẹ cho đúng, không đổi mặc định).
3. Báo bảng độ đo toàn mạng (density, path length, diameter, clustering, modularity) của G1–G4 cho 2022 và 2023, đặt cạnh 2024–2026.
4. Chỉ đổi mặc định `--years` của `sna/build.py` và web sang 5 năm khi tôi đồng ý.

## Giai đoạn 6 – Site tĩnh, kiểm thử, tài liệu

1. Cập nhật kỳ vọng trong `scripts/check_*.py` chỉ ở chỗ liên quan số năm (ví dụ danh sách years trong meta). Không sửa các số 2024–2026 để "cho qua" test: nếu chúng lệch là lỗi thật.
2. Chạy lại toàn bộ `scripts/check_*.py`. So với giai đoạn 0: không được có script mới bị lỗi.
3. Xuất lại site: `.venv\Scripts\python.exe scripts/export_static.py`, mở `site/index.html` kiểm tra năm 2022.
4. Cập nhật tài liệu (không bịa số, mọi số lấy từ DB hoặc `quality_report.md`):
   - `docs/TONG_KET_DU_LIEU.md`, `docs/bao_cao_lam_sach.md`, `docs/data-dictionary.md`: thêm 2022–2023 (số trang, dòng thô, dòng sạch, tỉ lệ map, vấn đề riêng của dữ liệu cũ);
   - `README.md`, `AGENTS.md`, `CLAUDE.md`: phạm vi "2022–2026";
   - Chưa sửa `docs/BAO_CAO_DO_AN.md`: chỉ liệt kê các đoạn cần đổi để tôi duyệt.
5. Git: cho tôi xem `git status` và `git diff --stat` trước khi commit. Không commit `data/raw/`, `data/eduradar.db`, `.venv`, `_backup_truoc_2022/`.
   Commit gợi ý: `feat(data): bổ sung điểm chuẩn 2022–2023`.

## Báo cáo cuối cùng

Một bảng ngắn gồm:
- dòng thô / dòng sạch theo 5 năm;
- tỉ lệ map ngành theo năm;
- số dòng 2024–2026 trước/sau (phải bằng nhau);
- các API đã thử và kết quả;
- check nào đạt/lỗi;
- việc còn lại cần tôi quyết định.
