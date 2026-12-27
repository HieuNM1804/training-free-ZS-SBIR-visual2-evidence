# Visual‑2 · Kết quả qua V031

Mục tiêu 80/80 chưa đạt. [V022 toàn tập](V022/README.md) và [V031 pilot](V031/README.md) có tập truy vấn khác nhau. Dùng cùng cấu hình trên cả hai tập. Chưa xác lập tính mới. TU vẫn khóa.

|Lượt|Cấu hình|Ext‑1 mAP@all|mAP@200|P@100|Ext‑2 mAP@200|P@200|
|---|---|---:|---:|---:|---:|---:|
|V022/full1|CLIP|30,161|42,341|41,414|36,176|33,657|
|V022/full1|QprojSR|71,205|79,394|78,828|66,759|63,847|
|V022/full1|QprojSham|71,142|79,399|78,835|66,876|63,967|
|V031/pilot1|CLIP|28,341|39,420|38,393|36,447|33,911|
|V031/pilot1|QprojSR|68,251|77,628|76,730|68,614|65,810|
|V031/pilot1|V016|68,239|77,657|76,843|68,779|65,895|
|V031/pilot1|B|68,109|77,886|77,040|69,677|66,647|
|V031/pilot1|BothPaths|68,089|78,035|77,273|70,105|66,982|

B chỉ thay value. Trên 300 và 252 sketch, B tăng ròng 126 và 374 ảnh đúng ngoài nguồn trong top 200 so với V016. Mức thay đổi mAP chính là −0,129 và +0,898. Hai CI95 chứa 0. Loại B. [Đối chứng và chi phí](V031/README.md).

## Đối chiếu hai mẫu không trùng sketch

Cùng cách trừ phần chung đi qua key và value được gọi là MeanOnly ở V030, BothPaths ở V031. Gộp hậu kiểm 24 sketch mỗi lớp, bootstrap ghép theo lớp 10.000 lần. Mẫu V030 đã gợi ý giả thuyết, nên xem riêng [phép thử V031](V031/cross_metric.csv).

Ở Ext‑1, phần tổn thất AP từ các ảnh đúng trong 1.000 hạng đầu giảm 0,238 điểm. Phần tổn thất từ các ảnh đúng nằm sâu hơn tăng 0,530 điểm. Tổng −0,292 [−1,286 đến +0,718]. Ext‑2 tăng 1,223 [+0,243 đến +2,295] mAP@200. 10/21 lớp tăng và 6/21 lớp giảm trên cả hai mẫu. Chưa đủ bằng chứng giữ cơ chế.

[Theo lớp](V031/repeat_classes.csv) · [Kết quả](V031/repeat.csv) · [Mã](V031/repeat.py) · [Worker](V026/speed.md) · [Nhật ký](INDEX.md).

## Kiểm tra khi bỏ từng lớp

So BothPaths với V016 trên hai mẫu V030 và V031, Ext‑1 tăng điểm ở 10/25 lớp khi gộp hai mẫu. Khi bỏ từng lớp, Δ nằm từ -0,550 đến -0,096 điểm. Ext‑2 tăng điểm ở 14/21 lớp khi gộp hai mẫu. Khi bỏ từng lớp, Δ nằm từ +0,943 đến +1,397 điểm. Phép kiểm tra này không thay thế CI95 bootstrap theo lớp.

## Vận hành V031

Hai tiến trình đã hoàn tất trên hai T4 qua `2.ipynb`, mỗi split dùng 8 luồng đọc ảnh và 2 luồng chấm. Từ sau kiểm tra, mỗi tiến trình mất lần lượt 118,44 và 98,23 giây, gồm lập chỉ mục. Không cộng thời gian của hai GPU chạy song song. [Chi phí](V031/pilot1/cost.csv) · [Log Ext‑1](V031/pilot1/log1) · [Log Ext‑2](V031/pilot1/log2).

Còn thiếu 8,795 và 13,241 điểm với cấu hình QprojSR trên toàn tập. Bước tiếp theo là tìm nguyên nhân ảnh cùng lớp rơi sâu trên Ext‑1. Đo riêng các ảnh vượt qua mốc 1.000 và các ảnh vẫn nằm sâu sau khi đổi cách đọc. Giữ nguyên tiêu chí 80/80.

## Thay đổi từng truy vấn của BothPaths

So với V016 trên mẫu mới V031. [Số lượt ảnh vào và ra khỏi top 200](V031/both_paths_changes.csv).

- Ext‑1 có 113/300 sketch tăng AP, 187 giảm và 0 giữ nguyên. Ngoài ảnh nguồn, 3704 lượt ảnh đúng vào top 200 và 3428 lượt rời top 200.
- Ext‑2 có 122/252 sketch tăng AP, 83 giảm và 47 giữ nguyên. Ngoài ảnh nguồn, 3138 lượt ảnh đúng vào top 200 và 2598 lượt rời top 200.
