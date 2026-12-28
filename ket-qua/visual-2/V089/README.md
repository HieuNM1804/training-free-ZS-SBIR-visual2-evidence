# V089 · Góc giữa hai patch kề nhau

**Loại can thiệp trước MLP10.** Mẫu 39 với 300 và 252 sketch trên toàn gallery, seed 42, 2 T4, train.ipynb. TU khóa.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|Sửa sketch|70,492|66,388|
|Chỉ photo|70,486|66,407|
|Cả hai|70,465|66,393|
|B − CLIP|+40,469|+30,617|
|B − FP|+1,672|+2,218|
|B − QprojSR|−0,021 [−0,044 đến +0,001]|−0,015 [−0,049 đến +0,019]|
|B − QprojSham|+0,054 [−0,034 đến +0,142]|−0,127 [−0,447 đến +0,097]|
|B − Null|+0,001|−0,003|

Bootstrap ghép 10.000 lần theo lớp. So với QprojSR thắng 10/25 và 8/21 lớp. Bỏ từng lớp còn −0,025 đến −0,013 và −0,027 đến −0,004. Ngoài nguồn, top 200 vào/ra 126/134 và 83/88. Hạng 201–1.000 ban đầu mất 0,016 và 0,018 điểm APall. Đảo thứ tự có một kiểm tra P thay đổi hai vị trí sau top 200, 756/756 khớp bốn chỉ số.

Attention 10 có phần co dương lớn hơn lưới tráo 0,00195 và 0,00188 radian nhưng góc trung bình tăng 0,0201 và 0,0208. Sau MLP10 góc giảm 0,0820 và 0,0814. Đây là mô tả hình học, chưa chứng minh mất thông tin. Góc ban đầu của hai loại cặp có thể khác.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_edges.py) · [22 bước](profile.csv) · [Thứ tự](order.csv) · [Phân rã](rank_cost.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
