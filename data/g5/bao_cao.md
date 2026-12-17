# G5 · Những chương trình nào có thể đặt cạnh nhau khi xếp nguyện vọng?

**Bài tập cá nhân môn Phân tích mạng xã hội · EduRadar V2 · THPT 2026**

Trong 5.577 chương trình, 5.327 chương trình thuộc cùng một thành phần liên thông. Hai chương trình có thể nối với nhau qua nhiều bước dù khác trường, ngành và mức điểm. Chỉ hai đầu của **một cạnh trực tiếp** mới thỏa đủ điều kiện thay thế.

## 1. Từ điểm chuẩn đến mạng vô hướng

| Thành phần | Định nghĩa |
|---|---|
| Nút (node) | Một chương trình tại một trường, định danh bằng `uni_code\|program_code`. Giữ cả nút cô lập. |
| Thuộc tính nút | Mã và tên trường, tỉnh, mã và tên chương trình, mã và tên ngành, nhóm ngành (5 chữ số đầu), điểm, tổ hợp và số dòng gốc. Ưu tiên tên trường viết tắt. |
| Cạnh (edge) | Hai chương trình có tổ hợp chung, chênh tối đa 1 điểm và thuộc một trong hai quan hệ dưới đây. Mỗi cặp chỉ có một cạnh. |
| Quan hệ | `cung_truong` nếu cùng trường. `cung_nganh` nếu khác trường và cùng mã ngành xác định. Chỉ xét các cặp trong từng nhóm trường hoặc ngành. |
| Trọng số (weight) | Với độ chênh điểm tuyệt đối Δ, trọng số là 1/(1 + Δ). Hai điểm bằng nhau cho trọng số 1, chênh 1 điểm cho 0,5. |
| Thuộc tính cạnh | `weight`, `diff` (Δ), `type` (quan hệ), `shared_combos` (các tổ hợp chung cách nhau bằng dấu chấm phẩy). |

Nguồn [Tuyển Sinh 247](https://diemthi.tuyensinh247.com/) qua bảng `admissions` của EduRadar. Trong 94.440 dòng sạch, 92.269 dòng có mã ngành (97,70%). Phễu dưới đây chỉ xét tuyển bằng điểm thi THPT năm 2026.

| Bước | Còn lại | Loại hoặc gộp |
|---|---:|---:|
| THPT 2026 | 6.763 dòng | — |
| Cờ trống | 6.737 dòng | 26 dòng `thang_khac_30` |
| Thang điểm 30 | 6.737 dòng | 0 |
| Điểm dương | 6.737 dòng | 0 |
| Gom theo trường và mã chương trình | 5.577 nút | Gộp 1.160 dòng |

Mỗi nút lấy điểm thấp nhất, hợp tất cả tổ hợp và mã ngành đầu tiên khác rỗng. Có 138 nút thiếu mã ngành nên chỉ có thể nối trong trường. Cả 128 nút thiếu tổ hợp đều cô lập.

## 2. Cấu trúc toàn mạng

| Chỉ tiêu | Kết quả |
|---|---:|
| Nút / cạnh | 5.577 / 91.478 |
| Cùng trường / cùng ngành khác trường | 46.966 / 44.512 |
| Mật độ (density) | 0,005883 |
| Hệ số phân cụm trung bình (average clustering) | 0,568579 |
| Thành phần / nút cô lập | 210 / 181 |
| Thành phần lớn nhất | 5.327 nút (95,52%) |
| Đường kính / bán kính / khoảng cách trung bình trong LCC | 19 / 10 / 6,2601 |
| Số cộng đồng / độ mô-đun (modularity) | 231 / 0,704404 |

Chỉ 0,59% các cặp nút có cạnh. Tuy vậy, khi xét riêng lân cận từng nút, hệ số phân cụm trung bình đạt 0,569. Việc ghép chương trình cùng trường hoặc cùng ngành ở mức điểm gần nhau tạo nhiều tam giác liên kết.

## 3. Những chương trình có nhiều lựa chọn và những chương trình nối nhóm

Bậc và trung gian tính trên toàn mạng. **Trung gian, khoảng cách xa nhất và đường đi ngắn nhất đều không trọng số**, mỗi cạnh dài một bước. Khi bằng nhau, bảng lấy theo thứ tự mã trường rồi mã chương trình.

### 10 nút có bậc cao nhất (degree)

| Trường | Chương trình | Mã | Bậc | Bậc chuẩn hóa |
|---|---|---|---:|---:|
| UDA | Quản trị kinh doanh | 105 | 200 | 0,03587 |
| UDA | Kinh doanh số | 1052 | 200 | 0,03587 |
| UDA | Kinh doanh số, CS Đắk Lắk | 1052DL | 200 | 0,03587 |
| UDA | Quản trị kinh doanh, CS Đắk Lắk | 105DL | 200 | 0,03587 |
| UDA | Kế toán | 109 | 181 | 0,03246 |
| UDA | Kế toán, CS Đắk Lắk | 109DL | 181 | 0,03246 |
| UDA | Công nghệ thông tin | 120 | 181 | 0,03246 |
| UDA | Công nghệ thông tin, CS Đắk Lắk | 120DL | 181 | 0,03246 |
| DTU | Quản trị kinh doanh, tài năng | 7340101(HP) | 179 | 0,03210 |
| DTU | Quản trị kinh doanh, liên kết | 7340101(LK) | 179 | 0,03210 |

Bậc đếm các lựa chọn thay thế trực tiếp. Bốn chương trình đứng đầu đều có 200 láng giềng, tương ứng 200/5.576 ≈ 3,59% số nút còn lại (degree centrality). UDA có tám vị trí do các chương trình ở hai cơ sở mang mã riêng và được giữ thành các nút riêng.

![Số chương trình theo bậc](fig_degree_distribution.png)

### 10 nút có độ trung gian cao nhất (betweenness)

| Trường | Chương trình | Mã | Bậc | Trung gian chuẩn hóa |
|---|---|---|---:|---:|
| PhenikaaUni | Công nghệ thông tin | ICT1 | 56 | 0,039274 |
| VLU | Quản trị kinh doanh | 7340101 | 47 | 0,033955 |
| PhenikaaUni | Quản trị kinh doanh | FBE1 | 86 | 0,025486 |
| PhenikaaUni | Quản trị kinh doanh số | FIDT2 | 86 | 0,025486 |
| PhenikaaUni | Kế toán | FBE2 | 71 | 0,025339 |
| IUH | Quản trị kinh doanh | 7340101C | 60 | 0,024422 |
| PhenikaaUni | Luật | FOL3 | 90 | 0,022366 |
| HUMG | Công nghệ thông tin | 7480201 | 52 | 0,020304 |
| UTEHY | Quản trị kinh doanh | 7340101 | 56 | 0,019961 |
| PhenikaaUni | Ngôn ngữ Trung Quốc | FLC1 | 71 | 0,019767 |

Độ trung gian cộng tỷ phần đường đi ngắn nhất qua nút cho từng cặp đầu cuối rồi chuẩn hóa trên toàn mạng. ICT1 chỉ có 56 cạnh nhưng đứng đầu về trung gian, cho thấy nhiều đường đi ngắn nhất qua chương trình này. PhenikaaUni chiếm sáu trong mười vị trí.

## 4. Thành phần liên thông (connected components)

Có **210 thành phần**. Ngoài thành phần lớn nhất (LCC) còn 250 nút, gồm 181 nút cô lập và 69 nút thuộc 28 nhóm nhỏ. Trong 181 nút cô lập, 53 nút có tổ hợp nhưng không tìm được đối tác đủ điều kiện.

| Số nút trong một thành phần | 1 | 2 | 3 | 4 | 5 | 5.327 |
|---|---:|---:|---:|---:|---:|---:|
| Số thành phần | 181 | 18 | 8 | 1 | 1 | 1 |

Để tìm nguyên nhân tách nhóm, xét mọi cặp gồm một nút trong nhóm và một nút bên ngoài có cùng trường hoặc cùng mã ngành. Bảng ghi độ chênh nhỏ nhất trong số các cặp có tổ hợp chung. Mã nhóm tra tại [components.csv](components.csv).

| Mã | Chương trình trong thành phần | Vì sao tách |
|---|---|---|
| 2 | NHF · Ngôn ngữ Nhật, Ngôn ngữ Hàn Quốc CTTT, Quốc tế học, Truyền thông đa phương tiện và Marketing (ba chương trình cuối dạy bằng tiếng Anh) | 297 cặp có tổ hợp chung, gần nhất vẫn chênh 1,14 điểm. |
| 3 | HDT · Quản lý thể dục thể thao, Huấn luyện thể thao (7810302 và 7810302_DVD). TDM · Huấn luyện thể thao | Chỉ 7 cặp có tổ hợp chung, chênh ít nhất 6,25 điểm. |
| 7 | HBT · Ảnh báo chí, Biên tập xuất bản và Xuất bản điện tử | Cả 78 cặp có tổ hợp chung đều chênh ít nhất 1,87 điểm. Hai chương trình xuất bản còn thiếu mã ngành. |
| 8 | Giáo dục Thể chất tại HDT, SP2 và TCT | 14 cặp có tổ hợp chung, chênh ít nhất 1,54 điểm. Trong nhóm, TCT nối HDT qua T10 và SP2 qua T00, T01. |
| 17 | DVT · Âm nhạc học và Biểu diễn nhạc cụ truyền thống | Cả hai chỉ dùng N00. Không cặp nào trong 94 cặp ra ngoài có tổ hợp chung. |

## 5. Khoảng cách trong thành phần lớn nhất

Tìm kiếm theo chiều rộng (BFS) từ từng nút trong LCC cho khoảng cách đến mọi nút khác. Khoảng cách xa nhất từ mỗi nút (eccentricity) được lưu trong [nodes.csv](nodes.csv), để trống ngoài LCC. Giá trị nhỏ nhất là **10 bước** (bán kính, radius) với 334 nút tâm (center). Giá trị lớn nhất là **19 bước** (đường kính, diameter) với 7 nút rìa (periphery).

Có 14.185.801 cặp không thứ tự, không tính một nút với chính nó. Độ dài đường đi ngắn nhất trung bình (average shortest path length) là **6,2601 bước**. Phổ biến nhất là 5 bước với 1.785.466 cặp. Chỉ 6 cặp cách nhau 19 bước.

![Số cặp chương trình theo số bước trong LCC](fig_distance_distribution.png)

| Ví dụ đường đi ngắn nhất (shortest path) | Hai đầu | Số bước |
|---|---|---:|
| Cao nhất đến thấp nhất | Sư phạm Ngữ văn – HCMUE (29,8) → Khoa học vật liệu – HDU (13,75) | 19 |
| Khác ngành và trường | Y khoa – BMTU (22) → Công nghệ thông tin Việt – Nhật – HUST (27,74) | 6 |
| Cặp đạt đường kính | Thiết kế đồ họa – HUBT (15) → Sư phạm Ngữ văn – HCMUE (29,8) | 19 |

[Xem từng bước của ba đường đi](shortest_paths.md). Trong ví dụ thứ hai, đường đi đổi trường qua ngành Y khoa, chuyển ngành trong PhenikaaUni rồi đổi trường qua ngành Công nghệ thông tin. Chênh lệch hai đầu là 5,74 điểm nên ít nhất cần 6 cạnh khi mỗi cạnh chênh tối đa 1 điểm.

## 6. Ứng dụng phát hiện cộng đồng (community detection)

Louvain chạy trên toàn bộ mạng với trọng số cạnh và `seed=42`. Độ mô-đun 0,704404 cho thấy trọng số tập trung trong cộng đồng nhiều hơn kỳ vọng theo mô hình ngẫu nhiên bảo toàn bậc có trọng số theo kỳ vọng. Trong 231 cộng đồng có 181 nút cô lập đứng riêng.

Nhãn gợi ý lấy nhóm ngành đông nhất và khoảng điểm thực tế. Số trong ngoặc là số chương trình. [Bảng chi tiết](communities.csv) có mã nhóm và mã trường để đối chiếu.

| ID | Nút | Điểm TB (thấp–cao) | Ba nhóm ngành dẫn đầu | Ba trường dẫn đầu |
|---|---:|---|---|---|
| 1 | 1.277 | 22,48 (18–27,2) | Kinh doanh (142), Ngoại ngữ (111), Kế toán – kiểm toán (54) | CTU (56), TMU (49), UTT (46) |
| 2 | 868 | 18,69 (15–22,06) | Kinh doanh (103), Tài chính – ngân hàng – bảo hiểm (59), CNTT (57) | PhenikaaUni (68), NTU (40), IUH (37) |
| 3 | 596 | 15,05 (13,75–17) | Ngoại ngữ (56), Kinh doanh (53), Du lịch (44) | VLU (36), VHU (33), HIU (31) |
| 4 | 369 | 15,22 (15–18) | Nông nghiệp (61), Quản lý tài nguyên và môi trường (31), Công nghệ kỹ thuật cơ khí (27) | VLUTE (50), CTU (25), MKU (24) |
| 5 | 324 | 25,08 (22–29,54) | Kỹ thuật điện, điện tử và viễn thông (48), Kỹ thuật cơ khí (42), Máy tính (26) | HUST (55), HCMUTE (46), HUCE (37) |
| 6 | 308 | 25,30 (19,25–29,8) | Đào tạo giáo viên (301), Nhân văn khác (2), Khoa học giáo dục (1) | HCMUE (18), HNUE (17), HDU (15) |
| 7 | 184 | 15,13 (15–16,6) | Kinh doanh (118), Kỹ thuật cơ khí (8), Kỹ thuật điện, điện tử và viễn thông (6) | HUTECH (69), EIU (10), BVU (4) |
| 8 | 169 | 21,98 (18–28,5) | Dược học (42), Y học (38), Kỹ thuật y học (38) | HMU (18), UMP (16), PNTU (14) |

Nhóm đào tạo giáo viên chiếm 301/308 chương trình trong cộng đồng 6. Ở cộng đồng 1, kinh doanh dẫn đầu nhưng chỉ chiếm 142/1.277 chương trình. Khi tư vấn, có thể dùng cộng đồng để khám phá các nhóm lựa chọn, sau đó kiểm tra từng cạnh trực tiếp, điểm và tổ hợp phù hợp với thí sinh.

## 7. Hạn chế

- Quan hệ suy ra từ điểm chuẩn, chưa có dữ liệu nguyện vọng thật. Điểm thấp nhất có thể thuộc một tổ hợp khác với tổ hợp chung tạo cạnh.
- Ngưỡng `gap` quyết định cặp nào được nối. Đổi ngưỡng có thể làm thay đổi thứ hạng và cộng đồng.
- Mạng chỉ dùng phương thức THPT năm 2026. Chưa thể suy rộng sang năm hoặc phương thức khác.
