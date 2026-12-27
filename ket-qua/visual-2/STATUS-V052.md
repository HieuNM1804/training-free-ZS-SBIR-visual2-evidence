# Báo cáo visual‑2 ngày 28/12/2026

**Chưa đạt 80/80.** [V046](STATUS-V046.md) tái lập QprojSR ở 71,205 mAP@all Ext‑1 và 66,759 mAP@200 Ext‑2. Chưa có cơ chế mới qua ngưỡng. Đã có 54 hồ sơ chạy trên 2.ipynb gồm cả các lần lặp. V051 là hậu kiểm.

## Kết quả trên mẫu riêng

Mỗi pilot có 300 và 252 sketch, đủ gallery. So với V016 trên cùng mẫu, CI95 ghép theo lớp 10.000 lượt, seed 42. Vào và ra đếm lượt ảnh đúng ngoài nguồn ở top 200.

|Pilot|Tập|Điểm chính|Δ so V016 [CI95]|Δ so QprojSR|Vào / ra|
|---|---|---:|---|---:|---:|
|[V049](V049/README.md)|Ext‑1|71,430|−1,378 [−2,942 đến +0,175]|−1,491|4.873 / 5.948|
|V049|Ext‑2|66,876|−0,624 [−3,252 đến +1,843]|−0,760|3.882 / 4.128|
|[V050](V050/README.md)|Ext‑1|71,109|+0,0083 [+0,0006 đến +0,0174]|−0,162|24 / 22|
|V050|Ext‑2|63,344|+0,0177 [−0,0119 đến +0,0685]|+0,160|30 / 15|

Loại cả hai. V049 bỏ tín hiệu value chung làm mất ròng ảnh đúng. V050 bỏ phần cập nhật MLP11 ngược hướng MLP10 có tác dụng nhỏ, CI so đối chứng cùng góc chứa 0 ở cả hai tập. Không so trực tiếp hai dòng khác mẫu. Giữ TU khóa.

## Các lỗi còn lại

Trên mẫu [V048](V048/README.md), 22 hàng khác chỉ đưa vào top 200 các ảnh đúng chiếm 4,37% và 4,45% khối lượng mất AP toàn bảng ngoài nguồn sau hạng 1.000 của V016. Ở [V051](V051/README.md), bình phương chênh lệch tổn thất sâu giữa hai sketch cùng nguồn nhỏ hơn giữa hai nguồn cùng lớp 24,49% và 22,35%.

[V053](V053/README.md) dùng lại 552 sketch V048. Hai sketch khác nguồn cùng lớp có trung bình 79,93 và 60,00 ảnh đúng chung trong top 200. Khi giữ số ảnh đúng từng hàng và xáo ID độc lập, kỳ vọng là 35,57 và 31,56. Tỷ số quan sát trên kỳ vọng đạt 2,25 [2,03 đến 2,45] và 1,90 [1,70 đến 2,17]. Đây là phân tích sau chấm. Ảnh nguồn, nhãn và ID không đi vào suy luận.

[Route của P246](../../.method-worktrees/position-leverage/experiments/position_leverage/route246.py) tính tích hai phân bố trên 32.875 mục từ. Chỉ hàng CLIP dùng trực tiếp vector ảnh. Loại Route khỏi mốc thuần ảnh.

## Kết quả V052 và V054

[V052](V052/README.md) chạy xong trên hai T4 qua `2.ipynb`, 300 và 252 sketch với đủ gallery. B đạt 69,813 mAP@all và 66,551 mAP@200. So V016 trên cùng mẫu, Δ là −0,549 [−1,128 đến −0,028] và +0,554 [−0,180 đến +1,336]. Ảnh đúng ngoài nguồn vào/ra top 200 là 2.034/2.503 và 1.951/1.621. Loại hướng này.

[V054](V054/README.md) kiểm tra trên các nguồn tách rời. Ảnh thường vào top 200 có lợi thế biên khi đúng lớp khoảng 0,148 ở cả hai tập. Khi sai lớp, chênh lệch còn −0,0047 và +0,0035. Đây là phân tích sau chấm.

## V055 và V056

Cùng 300 và 252 sketch của V052. Đã kiểm tra lại 10 hàng đối chứng trên mỗi truy vấn. Không tăng cỡ mẫu. Bảng ghi điểm chính và chênh lệch với V016 cùng mẫu, CI95 bootstrap lớp 10.000 lần, seed 42.

|Pilot|Tập|Điểm|Δ [CI95]|Lớp thắng|Bỏ một lớp|
|---|---|---:|---:|---:|---:|
|[V055](V055/README.md)|Ext‑1|62,319|-8,043 [-10,144 đến -6,044]|2/25|-8,411 đến -7,646|
|[V055](V055/README.md)|Ext‑2|59,928|-6,069 [-9,571 đến -2,829]|5/21|-6,773 đến -5,289|
|[V056](V056/README.md)|Ext‑1|61,705|-8,657 [-13,564 đến -4,352]|6/25|-9,285 đến -7,065|
|[V056](V056/README.md)|Ext‑2|53,945|-12,052 [-16,708 đến -7,536]|3/21|-13,138 đến -11,006|

Loại hai cách đọc. [V055](V055/difficulty.csv) làm biên nhóm photo thường tìm thấy giảm thêm 0,042 và 0,037 so với nhóm chưa từng vào top 200 trong V048. V056 giữ 3.072 chiều kém bản chiếu về 512 chiều lần lượt 0,947 và 1,688 điểm. Không có đóng góp mới đủ bằng chứng.

## V057 · Tách ảnh hưởng của số vùng cạnh tranh

[V057](V057/README.md) dùng lại mẫu V052. Điểm Ext‑1 là 70,305 mAP@all và Ext‑2 là 66,144 mAP@200. So với V016 trên cùng mẫu, thay đổi lần lượt là −0,057 [−0,346 đến +0,227] và +0,147 [−0,141 đến +0,439]. So QprojSR giảm 0,207 và 0,259. Loại hướng này. Kiểm tra tắt can thiệp khớp V016 trên từng truy vấn.

Trên Ext‑1, thay đổi số ảnh sai đứng trước ảnh đúng đóng góp +0,312 điểm và thay đổi trọng số theo hạng đóng góp −0,369 điểm. [Phân rã](V057/rank_terms.csv) khớp AP toàn bảng từng sketch. Các nhóm hạng gốc 1–200 và 201–1.000 lần lượt mất 0,034 và 0,088 điểm. Phần sau hạng 1.000 tăng 0,065 điểm. Phép tính chỉ dùng cho AP toàn bảng.
