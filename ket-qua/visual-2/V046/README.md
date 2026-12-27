# V046 · Kiểm tra toàn tập

Nhánh `research/visual2-full-prefix-test`. Lặp 15 cách đọc V022. SHA điểm và các chỉ số khớp từng truy vấn của 14.179 sketch Ext‑1 và 12.694 sketch Ext‑2. [Kế hoạch](plan.md) · [Mã](full1/code.tgz) · [Chi phí](full1/cost.csv) · [Kiểm tra](full_check.py) · [Tổng hợp](audit.py).

QprojSR đạt 71,205 mAP@all Ext‑1 và 66,759 mAP@200 Ext‑2. So với CLIP tăng 41,045 [36,158 đến 46,130] và 30,583 [23,311 đến 37,636]. [Ext‑1](full1/split1/paired.csv) · [Ext‑2](full1/split2/paired.csv).

## Khi biết nhãn sau chấm

Chuyển ảnh sai trong K hạng đầu xuống cuối, giữ nguyên thứ tự phần còn lại. Giả định này không dùng trong truy hồi. Trên Ext‑1, V016 tại K=200 vẫn dưới 80 khi bỏ từng lớp và cả cận trên CI95. [Hậu kiểm](prefix.csv) · [Lớp](classes.csv) · [Khác biệt do cách lấy top 200](ties.csv).

|K|V016 mAP@all|CI95|Khoảng khi bỏ lớp|
|---|---|---|---|
|0|71,042|65,550 đến 76,318|70,089 đến 72,100|
|100|72,546|67,365 đến 77,532|71,640 đến 73,510|
|200|73,772|68,826 đến 78,540|72,903 đến 74,661|
|500|77,365|73,089 đến 81,477|76,610 đến 78,161|
|1000|82,800|79,221 đến 86,244|82,150 đến 83,506|

Khớp V045 trên 552 truy vấn và cả năm mốc. Giữ phát hiện chẩn đoán. Cần cải thiện thứ tự của ảnh sâu hơn 200. Chưa đạt 80/80. TU vẫn khóa.

## Nếu chỉ sửa nhóm bản vẽ khó

Nhóm này gồm các truy vấn có hơn nửa số bản vẽ khác của cùng ảnh nguồn đạt dưới 50 AP ở cả 15 cách đọc. Chỉ dùng nhãn để phân tích sau chấm. Với QprojSR, 1.992 sketch nhóm này ở Ext‑1 đạt 41,146 mAP@all. Sau khi chuyển toàn bộ ảnh sai trong 200 hạng đầu xuống cuối theo giả định trên, nhóm này đạt 46,385.

Nếu gán 100 AP cho toàn bộ nhóm và giữ nguyên các truy vấn còn lại, điểm chính trên hai tập lần lượt là 79,474 và 75,796. Ngay trong giả định này, nhóm còn lại vẫn cần tăng trung bình 0,612 và 4,917 điểm. Các giới hạn chỉ áp dụng cho nhóm đã nêu trong hai tập cố định. [Bảng](scope.csv) · [Mã](scope.py) · [Theo khoảng hạng](cohorts.csv) · [Mã theo khoảng](cohorts.py).
