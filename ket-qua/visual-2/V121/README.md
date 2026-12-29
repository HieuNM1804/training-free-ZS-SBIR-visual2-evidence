# V121 · Độ lớn query tương tác với đường residual của CLS

**Loại B.** Pilot 300 và 252 sketch, 12 nguồn mỗi lớp, đủ gallery. Hai T4, `train.ipynb` offline, seed 42, CLIP ViT-B/32 đóng băng. TU khóa. Bootstrap ghép lớp 10.000 lần. Hai split đều dùng phát triển.

|Hai phía|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|AR|48,312|55,675|
|FAR|59,134|63,541|
|NN0|58,526|59,875|
|B, FF0|67,134|64,875|
|NP|64,838|63,577|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|V105|72,252|67,892|
|V107|71,586|68,030|

B bỏ residual khỏi FAR và giữ MLP. Ext‑1 có mAP@200 79,089 và P@100 78,027. Ext‑2 có P@200 61,478. So CLIP tăng 37,329 và 29,072 điểm. So V105 Ext‑1 giảm 5,118 [−6,948 đến −3,359], thắng 2/25 lớp, bỏ lớp còn −5,423 đến −4,698. So V107 Ext‑2 giảm 3,155 [−5,718 đến −0,689], thắng 5/21, bỏ lớp còn −3,772 đến −2,548. Riêng sketch so FAR cho 61,770 và 66,115, riêng photo 60,875 và 67,163. Null đạt 56,109 và 54,303, Angle 59,447 và 58,678.

So QprojSR, ảnh đúng ngoài nguồn vào/ra top 200 là 9.841/11.332 và 7.172/8.659. Cặp đồng thuận V114 ngoài nguồn sửa/phá 22.706.063/77.732.294 và 12.323.343/51.290.594. Sai nhiều hơn đúng ở cả hai phép đếm.

## Tách các hiệu ứng

Đặt D là chênh lệch query cố định trừ query tự nhiên ở cùng cách đọc. Với cả hai phía, D của AR/FAR trừ D của NP/FP là +5,756 [4,188 đến 7,448] và +5,156 [3,334 đến 6,887]. Đây là **chênh lệch giữa hai hiệu ứng**. Cấu hình B không tăng 5 điểm. Bỏ lần lượt residual, MLP, rồi bias và đổi LN làm D giảm lần lượt 2,214 / 1,732 / 1,810 và 2,866 / 2,281 / 0,010. Thứ tự cố định nên không đồng nhất với Shapley 24 đường của [V070](../V070/README.md).

Giữ photo FAR, lấy trung bình hai thứ tự thay hướng và độ lớn từng head phía sketch. Phần tương tác với residual do độ lớn là +1,087 [0,590 đến 1,650], thắng 20/25, bỏ lớp +0,915 đến +1,153 và +1,270 [0,167 đến 2,463], thắng 16/21, bỏ lớp +0,859 đến +1,563. Phần hướng là −0,099 [−0,948 đến 0,756] và −0,611 [−2,523 đến 0,991]. Hướng trừ độ lớn là −1,186 [−1,894 đến −0,516] và −1,882 [−3,297 đến −0,630]. Không ủng hộ dự đoán hướng chiếm ưu thế ở tương tác. Riêng hiệu ứng đổi hướng với CLS được giữ lại vẫn dương. Chưa xác lập đóng góp mới. V122 sẽ thử tách phần chung của 12 head với mẫu khác nguồn, kiểm tra cả phía photo.

14 hàng khớp từng sketch V067. Trong 1.584 kiểm tra thứ tự có bốn lượt khác hai vị trí, một lượt trong top 200. Điểm cosine và bốn chỉ số không đổi. Lệnh trên cầu nối phiên riêng là `python -B visual2/submit.py pilot1` và `python -B visual2/fetch.py pilot1`. Hậu kiểm bằng `python -B factor.py` trong V121 sau giải nén hai lô V121 và V067. Thời gian cả lô lần lượt 219,63 và 172,24 giây.

[Kế hoạch](plan.md) · [44 cấu hình](all_modes.csv) · [CI](band.csv) · [Phân rã](factor.csv) · [Theo lớp](factor_class.csv) · [Đối chiếu](ref067.csv) · [Thứ tự](order.csv) · [Cặp đồng thuận](common.csv) · [Top 200](crossings.csv) · [Chi phí](pilot1/cost.csv) · [Mã](pilot1/code.tgz)
