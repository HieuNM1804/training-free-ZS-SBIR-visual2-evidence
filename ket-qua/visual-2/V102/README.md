# V102 · Độ lớn query của sketch

**Lặp được lợi ích của FP so với Q. Bác bỏ dự đoán về độ lớn riêng từng head.** Chưa có ứng viên vượt đối chứng mạnh. Mẫu V087 gồm 300 và 252 sketch, 12 nguồn khác nhau mỗi lớp, không trùng nguồn V101 trong từng split. Dùng lại lớp và toàn bộ gallery nên đây vẫn là thử nghiệm phát triển. Hai T4 trên `train.ipynb` offline, CLIP ViT-B/32 đóng băng, seed 42, TU khóa. Bootstrap ghép 10.000 lần theo lớp. Bảy hàng trùng bốn chỉ số từng sketch với V067.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|Q, độ lớn tự nhiên phía sketch|68,748|65,236|
|P, độ lớn tự nhiên phía photo|69,618|66,325|
|B, cả hai phía|68,386|65,189|
|CommonQ, chỉ áp dụng hệ số chung|68,817|65,183|
|RelativeQ, chỉ áp dụng hệ số riêng|69,878|66,349|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|

Giữ hướng query cố định. Mỗi head có tỷ số độ lớn tự nhiên trên cố định. Tách tỷ số thành trung bình nhân g của 12 head và phần tương đối r_h/g. Với photo FP, bỏ g khỏi Q giúp +1,130 [0,544 đến 1,777] và +1,113 [0,401 đến 1,851]. Chỉ bỏ phần tương đối giúp +0,069 [−0,123 đến 0,257] và −0,053 [−0,237 đến 0,140]. Dấu hiệu ứng ủng hộ giả thuyết cạnh tranh về hệ số chung. Chưa chứng minh hai cấu hình tương đương.

FP − Q là +1,156 [0,512 đến 1,873] và +1,051 [0,281 đến 1,871], thắng 18/25 và 15/21 lớp. Bỏ từng lớp còn 0,947 đến 1,256 và 0,846 đến 1,212. CommonQ − RelativeQ ngược dự đoán, −1,061 [−1,678 đến −0,487] và −1,166 [−1,868 đến −0,493]. FP − RelativeQ chỉ +0,026 [−0,141 đến 0,192] và −0,062 [−0,204 đến 0,092].

## So với đối chứng cùng mẫu

B hơn CLIP +38,581 và +29,386. So QprojSR là −3,720 [−5,718 đến −1,876] và −2,410 [−4,722 đến −0,211], thắng 4/25 và 7/21 lớp. So QprojSham là −3,734 [−5,784 đến −1,843] và −2,470 [−4,985 đến −0,137]. So Angle là −0,062 và +0,185, cả hai CI chứa 0. RelativeQ còn kém QprojSham 2,242 và 1,311 điểm. Với B, P@100 và mAP@200 Ext‑1 là 77,033 và 77,785. P@200 Ext‑2 là 61,107.

Từ QprojSR sang B, top 200 theo evaluator có 7.964/10.107 và 5.446/7.127 lượt ảnh đúng ngoài nguồn vào/ra. Sửa/hỏng 39.210.884/56.072.904 và 27.337.266/36.749.060 cặp. Cắt bảng đầy đủ thay vì gọi topk(200) cho chênh 1 lượt mỗi chiều tại phần tử 103 tính từ 0 ở Ext‑1. Tổng ròng không đổi. Trong kiểm tra hoán vị có hai trường hợp khác hạng ngoài top 200 ở Ext‑1, cả bốn chỉ số giữ nguyên.

Trung vị 39,60 và 41,21 ms mỗi sketch cho 27 hàng. Không tinh chỉnh hệ số theo hai tập này. Chưa có bằng chứng về tính mới. Tiếp theo cần kiểm tra liệu hệ số chung có làm đổi hạng các ảnh đúng nằm sâu hay chỉ tái hiện kết quả FP. Để chạy lại phân tích, giải nén kết quả V067/full2 và pilot1 của V087, V101, V102 theo đúng thư mục.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Biên nhận](pilot1/receipt.sha256) · [Kiểm thử](test_factor.py) · [Tái lập](replicate.py) · [Hiệu ghép](replicate.csv) · [Hai phía](factors.csv) · [Thứ tự](order.csv) · [Hạng](crossings.csv) · [Chi phí](pilot1/cost.csv)

## Hậu kiểm hạng sâu và giới hạn của việc chọn hệ số

Trên Ext‑1, chênh lệch phần mất AP toàn bảng do ảnh đúng sau hạng 1.000 đóng góp +0,815 [0,325 đến 1,341] trong +1,156 của FP so Q. Với RelativeQ so Q là +0,779 trong +1,130. Trên Ext‑2 phần sau 1.000 đóng góp +0,746 [0,228 đến 1,318] trong +1,184 mAP@all của FP so Q. Phép tách này chỉ dùng AP toàn bảng, không phân rã AP@200. Tập ảnh sau hạng 1.000 có thể thay đổi giữa các hàng.

Ngay cả khi dùng nhãn sau chấm để chọn hàng tốt nhất trong FP, Q, CommonQ, RelativeQ riêng cho từng sketch, điểm chỉ đạt 70,370 và 66,975. So QprojSham vẫn −1,750 [−3,404 đến −0,159] và −0,685 [−2,987 đến 1,331]. Đây là giới hạn của việc chọn trong bốn bảng đã đo trên mẫu này. Dừng hướng chọn hệ số. Cần thay đổi thông tin được chiếu vào embedding.

[Mã hậu kiểm](depth.py) · [Điểm và khoảng tin cậy](depth.csv)
