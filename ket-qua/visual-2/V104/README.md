# V104 · Hướng đọc các patch ít được chọn

**Loại.** Dùng lại 300 và 252 sketch của V103, đủ gallery 17.100 và 12.552 ảnh. Khớp 11 hàng từng sketch với V103. Cả 756 phép kiểm thứ tự khớp chính xác. Hai T4, `train.ipynb` offline, seed 42, CLIP ViT-B/32 đóng băng, không mở TU. CI95 ghép theo lớp 10.000 lần.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|
|B cả hai|71,871|67,267|
|Q chỉ sketch|72,146|68,087|
|P chỉ photo|71,195|66,789|
|Null tráo patch|65,016|63,197|
|Angle cùng góc|71,121|66,974|
|Equal đọc đều|62,709|60,629|

B tăng 42,065 và 31,464 so CLIP. P@100 và mAP@200 Ext‑1 của B là 80,713 và 81,363. P@200 Ext‑2 là 64,048. B so QprojSR −0,236 [−1,198 đến 0,657] và −0,332 [−2,129 đến 1,606], thắng 12/25 và 10/21 lớp, khi bỏ từng lớp còn −0,483 đến 0,085 và −0,921 đến 0,033. So QprojSham −0,250 [−1,187 đến 0,616] và −0,392 [−2,206 đến 1,584]. So Angle +0,750 [0,124 đến 1,442] và +0,293 [−0,516 đến 1,042]. So Equal +9,161 và +6,638 do đối chứng đọc đều yếu. Chưa có bằng chứng mới đủ mạnh.

Q so QprojSR +0,040 [−0,980 đến 0,998] và +0,488 [−1,399 đến 2,305]. P −0,911 [−1,583 đến −0,254] và −0,810 [−2,514 đến 1,024]. Khác với V103, P và B đổi AP toàn bảng vì hướng bị bỏ phụ thuộc từng ảnh. Phép chiếu làm mất điểm khi chỉ sửa photo ở Ext‑1. Chưa kết luận có lợi khi chỉ sửa sketch.

## Lỗi sửa và lỗi mới

Từ QprojSR sang B, ngoài ảnh nguồn có 7.379 vào và 7.112 ra top 200 ở Ext‑1, 5.304 vào và 5.499 ra ở Ext‑2 theo topk(200). Ở Ext‑2 nếu cắt từ thứ tự đầy đủ, hai số cùng giảm 1, tổng ròng giữ nguyên. Riêng ảnh nguồn vào/ra 5/24 và 10/25. Số cặp ngoài nguồn sửa/hỏng 28.613.093/42.981.875 và 23.562.349/35.844.689. Với ảnh đúng ngoài nguồn vốn sau hạng 1.000, phần thay đổi AP toàn bảng +0,101 [−0,237 đến 0,402] và +0,069 [−0,507 đến 0,589]. Sau thay đổi, qua mốc 1.000 mất ròng 829 và 1.502 ảnh đúng ngoài nguồn. Thay đổi hạng sâu không đạt ngưỡng. Dừng trừ hướng chung. Trung vị 34,06 và 35,20 ms cho 21 hàng mỗi sketch.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Biên nhận](pilot1/receipt.sha256) · [So sánh](results.csv) · [Từng phía](side_check.csv) · [Thứ tự](order.csv) · [Chi phí](pilot1/cost.csv) · [Hạng sâu](rank_cost.csv) · [Vào ra](crossings.csv)
