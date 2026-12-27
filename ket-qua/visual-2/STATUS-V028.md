# Cập nhật đến V028

Chưa đạt 80/80. [Toàn tập V022](V022/README.md) có V016 đạt 71,04 mAP@all Ext‑1 và 66,69 mAP@200 Ext‑2. Hai pilot dưới đây dùng mẫu riêng, mỗi lần 300 và 252 sketch, đủ gallery. Δ tính trên cùng mẫu, CI95 bootstrap theo lớp 10.000 lần.

|Pilot|Split|CLIP|V016|B|Δ so CLIP [CI95]|Δ so V016 [CI95]|
|---|---|---:|---:|---:|---:|---:|
|[V027](V027/README.md)|Ext‑1|28,94|70,75|70,41|+41,47 [+35,32, +47,89]|-0,34 [-1,53, +0,71]|
|[V027](V027/README.md)|Ext‑2|32,17|64,24|63,71|+31,54 [+24,07, +39,03]|-0,53 [-2,38, +1,12]|
|[V028](V028/README.md)|Ext‑1|28,76|68,59|68,38|+39,62 [+34,10, +45,27]|-0,21 [-1,12, +0,93]|
|[V028](V028/README.md)|Ext‑2|36,57|67,51|67,27|+30,70 [+21,93, +38,87]|-0,24 [-1,63, +1,13]|

Loại cả hai. Với [V027](V027/other_drawings.csv), tác dụng của tráo kênh phụ thuộc cách chọn nhóm. Với [V028](V028/rank_loss.csv), tỷ lệ tìm được ảnh nguồn trong top 200 tăng 6,33 điểm phần trăm ở Ext‑1, nhưng chỉ thêm ròng 6 lượt ảnh đúng khác. Ext‑2 mất 93 lượt ảnh đúng khác. Chưa chứng minh được cơ chế mới cải thiện truy hồi theo lớp.

[Nhật ký](INDEX.md) · [Đối chiếu toàn tập theo ảnh nguồn](V022/source_recall.csv) · [Đo tốc độ](V026/speed.md)
