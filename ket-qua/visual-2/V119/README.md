# V119 · Trung bình trên 2.401 cặp patch

**Loại.** Pilot 300/252 sketch, 17.100/12.552 photo. Hai T4, Kaggle offline `train.ipynb`, seed 42, TU khóa. Không có bằng chứng cho đóng góp mới.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|V119, sửa photo so với QprojSR|72,150|67,649|
|Sửa sketch|70,046|67,448|
|Cả hai|70,071|67,394|
|Tráo value|72,174|67,678|
|Khớp góc|72,170|67,656|
|V105|72,252|67,892|
|V107|71,586|68,030|

V119 hơn CLIP 42,345 và 31,845. Ext‑1 mAP@200 81,010 và P@100 80,530. Ext‑2 P@200 64,440. So QprojSR tăng 0,044 [0,005 đến 0,094] và 0,050 [−0,038 đến 0,143]. So V105 Ext‑1 giảm 0,101, hiệu [−0,683 đến 0,429], thắng 11/25 lớp. So V107 Ext‑2 giảm 0,382, hiệu [−1,183 đến 0,372], thắng 9/21. Bỏ lần lượt từng lớp cho hiệu −0,193 tới +0,081 và −0,585 tới −0,165. Bootstrap ghép lớp 10.000 lần.

So QprojSR, ảnh đúng ngoài nguồn vào/ra top 200 là 1.704/1.675 và 989/1.000. V119 sửa/phá 88.038/117.038 và 49.271/114.265 cặp đồng thuận ngoài nguồn. Hai lần đổi thứ tự của Angle ở Ext‑2 chỉ hoán đổi hai vị trí trong top 512. Điểm theo ID, top 100 và 200 và chỉ số giữ nguyên. Dừng đổi ngữ cảnh ở MLP11.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [SHA‑256](pilot1/receipt.sha256) · [Hiệu ghép](band.csv) · [Cặp đồng thuận](common.csv) · [Chi phí](pilot1/cost.csv)
