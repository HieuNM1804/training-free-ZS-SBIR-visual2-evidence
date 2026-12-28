# V088 · Vị trí tương đối trong attention đầu tiên

**Loại giả thuyết.** Mẫu 39, 300 và 252 sketch, 17.100 và 12.552 photo. Hai T4 trên train.ipynb, seed 42, bootstrap ghép 10.000 lần theo lớp. TU khóa.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B, chỉ sửa sketch|66,776|63,370|
|Chỉ sửa photo|70,332|66,259|
|Sửa cả hai|66,577|63,248|
|B − CLIP|+36,752|+27,598|
|B − FP|−2,044|−0,800|
|B − QprojSR|−3,737 [−5,633 đến −2,007]|−3,034 [−5,430 đến −0,940]|
|B − QprojSham|−3,662 [−5,574 đến −1,923]|−3,146 [−5,464 đến −1,161]|
|B − Null|−0,988|−0,596|
|B − Equal|−1,367|−1,873|
|B − Reverse|−3,783|−3,031|

So với QprojSR, B thắng 5/25 và 6/21 lớp. Bỏ từng lớp còn −3,989 đến −3,268 và −3,426 đến −2,230. Số lượt đúng ngoài nguồn vào/ra top 200 là 4.452/7.113 và 3.591/5.148. Số cặp sửa/hỏng là 25.543.616/61.359.703 và 20.828.600/32.655.671. P@100 và mAP@200 của Ext‑1 là 73,480 và 74,386. P@200 của Ext‑2 là 60,534.

Ở Ext‑1, riêng nhóm ảnh đúng ngoài nguồn ban đầu ở hạng 201–1.000 làm mất 2,320 điểm APall. Nhóm sau 1.000 đóng góp −0,200 và +0,022 điểm APall trên hai split. Không suy diễn phép phân rã này sang mAP@200. Khi đảo thứ tự gallery, 755/756 kiểm tra khớp hoàn toàn. Một hàng Opposite của Ext‑1 đổi hai vị trí ngoài top 200, cả bốn chỉ số khớp.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_relative.py) · [Thứ tự](order.csv) · [Phân rã](rank_cost.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv) · [Biên nhận](pilot1/receipt.sha256)
