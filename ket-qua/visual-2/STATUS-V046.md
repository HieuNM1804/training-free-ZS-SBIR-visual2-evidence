# Kết quả đến V046 · 27/12/2026

**Chưa đạt 80/80.** V046 tái lập V022 trên từng truy vấn với 15 cấu hình. QprojSR là đối chứng. Chưa xác lập cơ chế mới vượt đối chứng mạnh. TU vẫn khóa.

## Điểm đo thật trên toàn tập

Ext‑1 gồm 14.179 sketch, 17.100 photo và 25 lớp. Ext‑2 gồm 12.694 sketch, 12.552 photo và 21 lớp. Hai tập đều dùng để phát triển. Mỗi hàng giữ cùng cấu hình trên hai tập. B trong tệp điểm là V016.

|Cấu hình|Ext‑1 mAP@all|mAP@200 phụ|P@100|Ext‑2 mAP@200|P@200|
|---|---:|---:|---:|---:|---:|
|CLIP|30,161|42,341|41,414|36,176|33,657|
|FP|69,159|77,421|76,854|64,692|61,531|
|Psham|70,353|78,495|77,925|66,234|63,224|
|V016|71,042|79,441|78,876|66,689|63,754|
|QprojSham|71,142|79,399|78,835|66,876|63,967|
|QprojSR|71,205|79,394|78,828|66,759|63,847|

QprojSR còn thiếu 8,795 điểm Ext‑1 và 13,241 điểm Ext‑2. Chênh lệch với QprojSham chứa 0 trong cả hai CI95. Chưa qua ngưỡng tăng 2 điểm Ext‑1. Bootstrap ghép cặp 10.000 lần theo lớp, seed 42.

|Tập|QprojSR trừ|Δ|CI95|Lớp thắng|Δ khi bỏ từng lớp|
|---|---|---:|---|---:|---|
|Ext‑1|CLIP|41,045|36,158 đến 46,130|25/25|39,996 đến 42,074|
|Ext‑1|V016|0,164|-0,202 đến 0,593|13/25|0,023 đến 0,220|
|Ext‑1|QprojSham|0,063|-0,014 đến 0,142|16/25|0,046 đến 0,081|
|Ext‑2|CLIP|30,583|23,311 đến 37,636|19/21|29,495 đến 32,337|
|Ext‑2|V016|0,070|-0,505 đến 0,791|8/21|-0,192 đến 0,192|
|Ext‑2|QprojSham|-0,117|-0,443 đến 0,107|14/21|-0,144 đến 0,028|

## Điều đã học

1. [V043](V043/README.md) thay tín hiệu CLS đi vào MLP10. Trên 300 và 252 sketch với đủ gallery, điểm là 66,783 và 65,622. So với V016 trên cùng mẫu, giảm 1,123 điểm [−2,441 đến +0,187] và 2,682 điểm [−4,830 đến −0,805], thắng 8/25 và 4/21 lớp. Bỏ từng lớp vẫn âm. So với QprojSR giảm 1,264 và 2,819. Có 3.878 và 2.865 lượt ảnh đúng ngoài nguồn vào top 200, trong khi 4.493 và 4.279 lượt rời top 200. Loại cách sửa này.
2. [V046](V046/README.md) dùng nhãn sau khi chốt điểm để thử chuyển mọi ảnh sai trong 200 hạng đầu xuống cuối và giữ thứ tự còn lại. QprojSR ở Ext‑1 chỉ tăng 2,705 [2,107 đến 3,371] lên 73,910. V016 tăng 2,730 [2,115 đến 3,411] lên 73,772. Kết quả giả định chỉ áp dụng cho phép chuyển này. Cần đo cả các ảnh đúng nằm sâu hơn hạng 200.
3. [Nhóm khó](V046/scope.csv) gồm truy vấn có hơn nửa số bản vẽ khác cùng ảnh nguồn dưới 50 AP ở cả 15 cấu hình. Nếu đặt AP của cả nhóm bằng 100 và giữ nguyên phần còn lại, QprojSR đạt 79,474 và 75,796 trên hai tập cố định. Chỉ tập trung vào nhóm này vẫn thiếu điểm. Thông tin ảnh nguồn và nhãn chỉ dùng khi hậu kiểm.

## Kiểm chứng

Kaggle offline qua `2.ipynb`, mỗi GPU phụ trách một tập, ảnh theo lô 64, từng sketch độc lập, hai luồng CPU chấm mỗi tập. Hai tiến trình chạy song song mất 1.024,65 và 830,07 giây gồm lập chỉ mục, chưa tính chuẩn bị và tải kết quả. Chỉ dùng CLIP ViT‑B/32 thị giác đóng băng, một vector mỗi ảnh, một tích vô hướng. Giữ cách xử lý hòa của KD. [Chạy](V046/full1/launch.json) · [Chi phí](V046/full1/cost.csv) · [Đối chiếu](V046/full_check.py) · [Ext‑1](V046/full1/split1/paired.csv) · [Ext‑2](V046/full1/split2/paired.csv).

Đã đối chiếu 46 hồ sơ, gồm cả các lần chạy lại và phân tích chẩn đoán. Có 56 trường hợp thay đổi thứ tự khi kiểm tra tính độc lập, sai số điểm và chênh lệch các chỉ số đều bằng 0. Riêng QprojSR khi dùng `topk(200)` thay cho cắt 200 phần tử của thứ tự toàn bảng, tập ảnh thay đổi ở 6/14.179 và 26/12.694 truy vấn. Hai phép kiểm tra khác nhau. [Hồ sơ](checked.csv) · [Kiểm tra độc lập](ties.csv) · [Hòa ở hạng 200](V046/ties.csv) · [Nhật ký](INDEX.md).
