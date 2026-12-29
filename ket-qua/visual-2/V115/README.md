# V115 · Mức chung của cổng QuickGELU ở block 1

**Loại.** 300 và 252 sketch V111, toàn gallery, hai T4 trên `train.ipynb` offline, seed 42, CLIP ViT-B/32 đóng băng. TU khóa. Đếm cặp đúng–sai đồng thuận khớp V114 từng sketch. Tắt can thiệp trên mô hình thử cục bộ khôi phục chính xác hai vector gốc. Kiểm tra này chưa đo nguyên nhân giảm trên trọng số thật.

|Hàng|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|
|B chỉ sketch|5,501|5,666|
|Chỉ photo|4,449|11,969|
|Cả hai|4,849|6,463|
|Tráo vị trí|5,468|6,036|
|Cùng góc|5,482|6,172|

So CLIP −24,304 và −30,137. So QprojSR −66,605 [−73,784 đến −58,811] và −61,933 [−70,288 đến −53,207]. Bootstrap ghép theo lớp 10.000 lần, không thắng lớp nào. Bỏ từng lớp còn −68,402 đến −65,409 và −63,939 đến −60,524. P@100 và AP@200 Ext‑1 là 3,86 và 5,04. P@200 Ext‑2 là 4,41.

## Lỗi sửa và lỗi mới

Theo thứ tự KD, trong nhóm đồng thuận ngoài nguồn của V114, sửa 68.295.143 và 35.967.761 lượt cặp, phá 1.538.206.868 và 788.938.382. Top 200 có 1.959/47.097 và 1.642/31.822 ảnh đúng ngoài nguồn vào/ra. Ảnh nguồn vào/ra là 1/125 và 2/90. Chi phí trung vị 102,50 và 106,47 ms cho 26 hàng mỗi sketch. Có 936 kiểm tra thứ tự khớp. Chưa xác lập tính mới. Tiếp theo tách chuẩn và hướng phần chênh giữa các patch ở đầu ra block đầu tiên.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_bypass.py) · [Biên nhận](pilot1/receipt.sha256) · [Đếm lỗi](common.csv) · [So sánh](side_check.csv) · [Hạng sâu](rank_cost.csv) · [Vào ra](crossings.csv)

## Các sketch khác lớp nhận lại nhiều ảnh giống nhau

V115 chỉ đưa 990 và 960 photo khác nhau vào top 200 trên toàn mẫu, so với 11.994 và 9.042 của QprojSR. Hai sketch khác lớp có trung bình 98,51 và 106,47 ảnh chung trong top 200. Mức tăng so với QprojSR là 97,18 [92,33 đến 102,51] và 102,70 [96,72 đến 109,35] ảnh. Bỏ từng lớp còn 96,11 đến 98,05 và 101,02 đến 104,16. Đây là hậu kiểm, chưa xác định nguyên nhân.

Tính giao trực tiếp và đếm lại từ số lần từng photo xuất hiện theo lớp. Dùng khoảng tin cậy trong class_pairs.csv với trọng số bootstrap ở cả hai lớp, loại cặp cùng lớp khỏi phép tính khác lớp. overlap.csv chỉ lấy lại mẫu ở lớp thứ nhất.

[Đếm giao](overlap.py) · [Tần suất](coverage.csv) · [Kiểm tra độc lập](class_pairs.py) · [Hiệu ghép](class_pairs.csv)
