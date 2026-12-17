# Dữ liệu thực hành G5 trên Colab

Nguồn điểm chuẩn công khai [Tuyển Sinh 247](https://diemthi.tuyensinh247.com/). Dùng cho bài tập phân tích mạng.

| Tệp | Số bản ghi | Nội dung và công đoạn |
|---|---:|---|
| [raw_sample/BKA.json](raw_sample/BKA.json) | 287 | Bách khoa Hà Nội, dữ liệu thô năm 2026 |
| [raw_sample/NTH.json](raw_sample/NTH.json) | 512 | Ngoại thương, dữ liệu thô năm 2026 |
| [raw_sample/KHA.json](raw_sample/KHA.json) | 1.352 | Kinh tế Quốc dân, dữ liệu thô năm 2026 |
| [admissions_clean_sample.csv](admissions_clean_sample.csv) | 2.000 | Mẫu đủ cột từ 94.440 dòng `admissions` sau `pipeline/clean.py`, lấy trên toàn bộ năm và phương thức theo thứ tự `id` với `random_state=42` |
| [admissions_2026_thpt.csv](admissions_2026_thpt.csv) | 6.737 | Đầu vào G5 trước khi gom nút. Lọc THPT 2026, cờ trống, thang 30, điểm dương. Bổ sung `uni_name`, `province`, `major_name` |

Ba JSON được chép nguyên từ `data/raw/cutoff/2026/` do `crawler/fetch.py` thu thập. Mỗi phần tử trong `response.data` có 26 thuộc tính. Các bản ghi thô gồm nhiều phương thức.

Để dựng mạng, đọc CSV THPT bằng `pd.read_csv("admissions_2026_thpt.csv", dtype={"program_code": str, "major_code": str}, keep_default_na=False)` để giữ mã và ô trống. Tách `combos` theo dấu chấm phẩy.
