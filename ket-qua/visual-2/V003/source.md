# Lỗi có lặp lại khi cùng một ảnh được vẽ lại?

Hậu kiểm V003. Với mỗi sketch có cả bảy AP dưới 50, tính tỷ lệ bản vẽ khác cũng dưới 50 ở cùng nguồn và ở nguồn khác cùng lớp. Mỗi sketch gốc có trọng số như nhau. Bỏ nguồn chỉ có một bản vẽ. Đây là tương quan sau khi chấm, không phải tín hiệu dùng được ở truy hồi. Bootstrap ghép theo lớp, 10.000 lần seed 42.

|Split|N đủ điều kiện|Cùng nguồn|Khác nguồn|Δ điểm % [CI95]|Lớp dương|
|---|---:|---:|---:|---:|---:|
|Ext‑1|3486|46.370%|31.730%|+14.640 [11.321, 18.282]|24/25|
|Ext‑2|3572|48.934%|38.870%|+10.064 [8.540, 12.082]|20/21|
