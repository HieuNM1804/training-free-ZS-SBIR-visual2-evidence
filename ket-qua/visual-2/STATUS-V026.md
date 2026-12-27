# Tiến độ ảnh–ảnh đến V026, 27/12/2026

**Chưa đạt 80/80.** Cả hai split Sketchy đều dùng để phát triển. Chỉ chạy `2.ipynb`, giữ nguyên CLIP ViT‑B/32 thị giác đóng băng, một sketch mỗi yêu cầu, một vector mỗi ảnh và cosine. TU vẫn khóa. [Giao thức](GOAL-visual.md) · [Nhật ký](INDEX.md) · [Kiểm tra](verify_runs.py)

## Kết quả toàn tập

[V022](V022/README.md) chấm 14.179 sketch trên 17.100 photo ở Ext‑1 và 12.694 sketch trên 12.552 photo ở Ext‑2. Mỗi dòng giữ nguyên một cấu hình ở cả hai split.

| Cấu hình | Ext‑1 mAP@all | Ext‑1 mAP@200 | Ext‑1 P@100 | Ext‑2 mAP@200 | Ext‑2 P@200 |
|---|---:|---:|---:|---:|---:|
| CLIP gốc | 30,161 | 42,341 | 41,414 | 36,176 | 33,657 |
| Psham | 70,353 | 78,495 | 77,925 | 66,234 | 63,224 |
| SR | 70,413 | 78,504 | 77,942 | 66,120 | 63,112 |
| V016 đã định trước | **71,042** | 79,441 | 78,876 | **66,689** | 63,754 |
| QprojSR | 71,205 | 79,394 | 78,828 | 66,759 | 63,847 |
| QprojSham | 71,142 | 79,399 | 78,835 | 66,876 | 63,967 |

So với CLIP, V016 tăng 40,881 và 30,512 điểm. So với SR, V016 tăng 0,628 [−0,319, 1,666] và 0,569 [−0,798, 1,940]. So với QprojSham, V016 giảm 0,100 [−0,539, 0,300] và 0,188 [−1,033, 0,554]. Hai hàng cuối là đối chứng được chú ý sau khi xem kết quả. Không ghép điểm hai hàng. [Ext‑1](V022/full1/split1/paired.csv) · [Ext‑2](V022/full1/split2/paired.csv). Chưa có cơ chế mới vượt ngưỡng sàng lọc.

## Lượt mới và lỗi truy hồi

[V025](V025/README.md) là pilot 300 và 252 sketch với đầy đủ gallery. So với V016, phương pháp dịch trung bình kênh theo [SimAM](https://proceedings.mlr.press/v139/yang21o.html) đạt 71,635 và 64,460, tăng 0,332 [−1,125, 1,625] và 0,854 [−0,509, 2,335]. Thắng 15/25 và 11/21 lớp. Khi bỏ từng lớp, mức tăng còn 0,064 đến 0,823 và 0,484 đến 1,102. So với CLIP tăng 40,668 và 30,437 điểm. So với QprojSham tăng 0,281 [−1,195, 1,670] và 0,413 [−0,914, 1,827]. CI95 lấy mẫu theo lớp 10.000 lần với seed 42.

So với V016, số lượt ảnh đúng vào và ra top 200 lần lượt là 4.569 và 4.386 ở Ext‑1, 3.541 và 3.109 ở Ext‑2. Trên Ext‑2 có 17.429.114 cặp đổi từ sai sang đúng và 25.597.770 cặp đổi từ đúng sang sai trên toàn bảng. Tăng top 200 đi kèm tổn thất ở các hạng khác. [Chi tiết](V025/pilot1/diagnostics.csv) · [Cặp Ext‑1](V025/pilot1/split1/pairs.csv) · [Cặp Ext‑2](V025/pilot1/split2/pairs.csv).

Trên 64 sketch khó ở Ext‑2, B tăng 4,459 và Uniform cũng tăng 4,205. Trên 188 sketch còn lại, B giảm 0,374. [Đối chiếu](V025/cohort.csv). Loại V025 vì chưa chứng minh được lợi ích của hướng dịch và chưa đạt ngưỡng 2 điểm Ext‑1.

[So sánh trực tiếp](V025/paired_uniform.csv) trên cùng nhóm khó, V025 trừ Uniform đạt −0,255 [−0,679, +0,119] ở Ext‑1 và +0,254 [−0,527, +1,117] ở Ext‑2. Cả hai khoảng đều chứa 0. [Mã kiểm tra](V025/paired_uniform.py).

## Chi phí và đối chiếu nhánh

[V012](V012/speed.md) giảm 13,71% tổng thời gian sau kiểm tra khi chấm song song. [V026](V026/speed.md) giảm số luồng đọc photo từ 8 xuống 2 trên mỗi GPU, tổng giảm 0,087%, chỉ mục chậm hơn 0,56%. Giữ hai T4 chạy đồng thời, một split mỗi GPU, 8 luồng đọc trong pha lập chỉ mục và 2 luồng chấm trong pha truy hồi. Hai phép thử dùng mẫu cũ, mọi điểm đều khớp. Mỗi so sánh đo một lượt, chưa xác định cấu hình tối ưu cho mọi máy. [Chi phí V022 toàn tập](V022/full1/cost.csv) là 1.252,55 và 1.010,88 giây sau kiểm tra, hai split chạy song song.

Đã xác minh lại 184 HEAD ở [danh sách ban đầu](refs.csv). [Danh sách bổ sung](refs-extra.csv) chỉ kiểm kê nhánh. Đã rà [33 tệp trên 10 nhánh](extra-code.csv) và đối chiếu SHA‑256. Ví dụ `replicated-visual-geometry` tính hệ tọa độ từ photo seen, `prefix-mass-transport` đọc cache seen, `sibling-patch-components` nạp ngân hàng chữ. Không đưa điểm các nhánh ấy vào bảng. Các cột từ khóa chưa xác nhận điều kiện suy luận.

Đã kiểm tra V001–V026. Có 6.600 và 5.544 sketch không trùng giữa các mẫu pilot, nằm trong hai tập phát triển. Trong [25 ngoại lệ hòa](ties.csv) đã ghi, các lần đối chiếu không đổi chỉ số hoặc thành viên các top K đã kiểm tra. Mức lặp lỗi theo ảnh nguồn [cao hơn 14,58 và 10,37 điểm phần trăm](V022/source_repeat.csv) là manh mối hậu kiểm. Không dùng ảnh nguồn làm đầu vào.

[Mốc ghi tệp tại máy local](V026/local-times.csv) cho thấy V022 mất khoảng 35 phút 02 giây từ khi lưu biên nhận khởi chạy tới khi xác minh gói kết quả. Trong đó khoảng 11 phút 41 giây tính từ lúc tạo tệp nhận dữ liệu đến lần ghi cuối. Với V026, các mốc tương ứng là 4 phút 46 giây và 46 giây. Đây là ước lượng từ hệ thống tệp, gồm thời gian chờ của notebook và công cụ truyền. Không thể suy ra thời gian mạng thuần hoặc mức sử dụng GPU từ hai mốc này.
