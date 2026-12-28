# V067 · Tách query khỏi cách đọc trên toàn bộ Sketchy

**Giữ phát hiện về tương tác. Chưa đạt 80/80.** Cả 15 đối chứng V046 khớp cả 4 chỉ số ở từng truy vấn. Lặp Ext‑1, kiểm tra lần đầu ở đây trên Ext‑2. Bootstrap ghép lớp 10.000 lần, seed 42. Hai split dùng để phát triển, không phải hai tập kiểm định độc lập.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|30,161|36,176|
|AR, query tự nhiên và đầu ra CLS|48,085|56,022|
|FAR, query cố định và đầu ra CLS|59,186|63,045|
|NP, query tự nhiên và thông điệp patch|63,739|62,153|
|FP, query cố định và thông điệp patch|69,159|64,692|
|QprojSR|71,205|66,759|
|QprojSham|71,142|66,876|

|Hiệu ghép, điểm [CI95]|Ext‑1|Ext‑2|
|---|---:|---:|
|FP−AR|21,074 [17,007 đến 25,337]|8,670 [2,103 đến 14,761]|
|NP−AR|15,654 [12,144 đến 19,384]|6,131 [0,014 đến 11,591]|
|FAR−AR|11,101 [8,522 đến 13,865]|7,023 [4,589 đến 9,721]|
|FP−NP|5,420 [3,028 đến 7,983]|2,539 [0,080 đến 5,477]|
|FP−FAR|9,973 [6,571 đến 13,552]|1,647 [−3,913 đến 6,883]|
|(FAR−AR)−(FP−NP)|5,681 [4,425 đến 7,019]|4,484 [3,060 đến 5,996]|

Đổi query giúp nhiều hơn khi còn đầu ra CLS. Hiệu tương tác dương ở 25/25 và 20/21 lớp. Bỏ từng lớp, hiệu nhỏ nhất là 5,347 và 4,100 điểm. FP kém QprojSR 2,046 và 2,068. Không cộng chênh lệch giữa hai hàng tương tác vào FP.

## Lỗi sửa và phát sinh

NP so với AR đưa 734.208/585.415 lượt ảnh đúng ngoài nguồn vào top 200, đẩy 454.511/399.174 lượt ra. FP so NP thêm 485.963/353.479 lượt và mất 394.724/273.902 lượt. Ảnh nguồn vào/ra khi chuyển NP sang FP là 949/730 và 980/401. Mẫu 16 cặp mỗi sketch cho FP so NP sửa/hỏng 5.241/2.417 và 5.140/2.856. Các cặp là mẫu cố định, không suy rộng thành số cặp toàn gallery.

Thay query riêng phía photo khi đọc patch tăng 2,922 điểm Ext‑1 và chỉ 0,011 Ext‑2. Chênh lệch này cần kiểm tra thêm khi giữ cùng thước đo. Kết quả NP−AR trên Ext‑2 có cận dưới rất gần 0. Hai mốc +5 đều là ước lượng điểm, CI chưa đảm bảo đạt +5. Không suy ra tính mới của query cố định. Hướng tiếp theo là đo xem cùng bảng patch chứa những hướng phân biệt nào đã bị bỏ qua khi gộp.

[Phương pháp](plan.md) · [Nguồn](sources.md) · [Mã](full2/code.tgz) · [So sánh](full2/contrasts.csv) · [Tách hai phía](full2/sides.csv) · [Lỗi](full2/changes.csv) · [Ví dụ](full2/examples.csv) · [Chi phí](full2/cost.csv) · [Biên nhận](full2/receipt.sha256) · [Kiểm tra](audit.py)

Lượt hợp lệ dùng tag full2. Cấu hình full1 dừng trước khi chạy vì công cụ cũ trỏ sai notebook. Hai T4 dùng 2.031 và 1.642 giây theo đồng hồ đánh giá gồm 28 cấu hình, trung vị 45,82 và 42,15 ms mỗi sketch. Chạy từ train.ipynb, 14.179 và 12.694 sketch, gallery 17.100 và 12.552 photo, TU khóa.

## Phân tích hậu nghiệm về 28 bảng xếp hạng

Nếu dùng nhãn thật để chọn một bảng xếp hạng tốt nhất riêng cho từng sketch, điểm tăng từ 73,70 lên 74,92 trên Ext‑1 và từ 73,54 lên 77,12 trên Ext‑2 khi mở rộng từ 15 lên 28 bảng. Trong nhóm từng có AP dưới 50 ở cả 15 bảng, chỉ 211/3.212 và 529/3.047 sketch vượt lên mức 50. Đây chỉ là giới hạn của phép chọn giữa những bảng đã đo. Không dùng để suy luận hay đánh giá mô hình mới.

[Số liệu](oracle.csv) · [Mã](oracle.py) · Giải nén results.zip trong full2 trước khi chạy.


## Hậu kiểm cùng thước đo

Chỉ đổi query bên photo khi đọc patch, mAP@200 tăng 1,005 [0,177 đến 1,825] trên Ext‑1 và 0,011 [−1,596 đến 1,903] trên Ext‑2. mAP@all tăng 2,922 và 0,986. Trong Ext‑1, chênh giữa mức tăng theo hai thước đo là 1,917 [0,957 đến 2,961]. Trên Ext‑2 là 0,974 [−0,079 đến 2,026]. Không gán toàn bộ khác biệt giữa hai kết quả chính cho split.

Nếu giữ đầu ra CLS, tác dụng trên mAP@200 của đổi query bên photo lớn hơn khi đọc patch 3,005 [2,256 đến 3,811] và 3,098 [2,061 đến 4,156] điểm. Thắng 25/25 và 19/21 lớp, bỏ từng lớp vẫn còn ít nhất 2,828 và 2,815 điểm. Đây là chênh lệch tác dụng của can thiệp. QprojSR so với QprojSham trên hai chỉ số chính chỉ +0,063 [−0,014 đến +0,142] và −0,117 [−0,443 đến +0,107].

[Bảng](metric_check.csv) · [Mã](metric_check.py). Giải nén full2/results.zip trước khi chạy.

## Phần tăng ở ảnh khác cùng lớp khi đổi NP thành FP

Trên toàn bộ 14.179 và 12.694 sketch, 91.239/91.458 (99,76%) và 79.577/80.156 (99,28%) lượt ảnh đúng tăng ròng trong top 200 là ảnh khác cùng lớp với ảnh nguồn. Mỗi sketch có thêm trung bình 6,435 [2,666 đến 10,371] và 6,269 [0,947 đến 12,392] ảnh như vậy. Thắng 19/25 và 15/21 lớp. Khi bỏ lần lượt từng lớp, mức tăng trung bình vẫn ít nhất 5,236 và 4,297. Bootstrap ghép theo lớp 10.000 lần, seed 42.

Tỷ lệ này chỉ mô tả số lượt tăng ròng. Trên Ext‑1, 0,0076 trong +5,4202 điểm mAP@all là thay đổi trực tiếp của hạng tử ảnh nguồn khi giữ nguyên hai bảng xếp hạng. Các hạng tử khác vẫn có thể chịu ảnh hưởng gián tiếp từ vị trí ảnh nguồn. Không suy ra tỷ lệ đóng góp vào mAP@200 Ext‑2 vì mẫu số phụ thuộc số ảnh đúng trong top 200. Không dùng nhãn hoặc quan hệ nguồn để tính embedding.

[Bảng](source_delta.csv) · [Mã](source_delta.py). Giải nén full2/results.zip trước khi chạy.

## Độ nhạy khi bỏ ảnh nguồn và đưa ảnh hạng 201 vào

Cố định thứ tự các ảnh còn lại, kể cả hòa điểm. Trên hai tập đã đo, sau khi bỏ ảnh nguồn, chênh mAP@200 giữa FP và NP nằm trong [0,816 đến 3,546] và [0,546 đến 4,566] điểm. Giữa FP và AR là [10,302 đến 13,148] và [6,659 đến 10,734]. Đây là cận trên dữ liệu quan sát, khác khoảng tin cậy. Bootstrap 95% của cận dưới FP trừ NP còn chứa 0 trên cả hai split. Chỉ dùng mAP@200 cho phân tích này, mốc chính Ext‑1 vẫn là mAP@all.

Với k ảnh đúng, tử số AP@200 ban đầu là k nhân AP@200. Khi bỏ nguồn trong top 200, hạng tử của nguồn mất từ 1/200 đến 1. Mỗi ảnh đúng thứ i ở hạng r đứng sau nguồn mất i/r − (i−1)/(r−1) = (r−i)/(r(r−1)), tối đa 1/(4i−2) cho i ≥ 2. Nếu ảnh hạng 201 đúng lớp, cộng k/200 và chia cho k. Nếu sai lớp, chia cho k−1 và quy ước AP bằng 0 khi không còn ảnh đúng. Xét cả trường hợp nguồn ngoài top 200 nếu chưa xác định. Dòng moves dùng trạng thái nguồn vào/ra đã lưu, dòng agnostic bỏ thông tin này. Kiểm thử hết các dãy nhị phân với ngưỡng từ 1 đến 10 và đối chiếu thêm 120.000 danh sách ngẫu nhiên dài 201.

[Bảng cận](drop_source.csv) · [Mã và kiểm thử](drop_source.py). Giải nén full2/results.zip trước khi chạy.

## Đổi riêng query ở mỗi phía

Với đầu đọc NP, số lớp tăng điểm ở cả hai phép thử riêng là 16/25 trên Ext‑1 và 7/21 trên Ext‑2. Số lớp chỉ tăng khi đổi sketch là 3 và 7, chỉ tăng khi đổi photo là 4 và 3. Khi sửa cả hai cùng lúc, có 19 và 13 lớp tăng so với NP. Đây là mô tả hậu kiểm trên hai chỉ số chính. Không dùng lớp để chọn cấu hình.

[Bảng đầy đủ](side_overlap.csv) · [Mã](side_overlap.py)

## So sánh FP với hai đối chứng mạnh

[Hiệu A trừ B](stronger.csv) · [Mã tính lại](stronger.py) sau khi giải nén full2/results.zip. Hậu kiểm trên toàn bộ từng split. Dùng 10.000 bootstrap ghép theo lớp, seed 42. Kiểm tra bỏ từng lớp. So cả hai đối chứng để tránh chỉ báo cáo hàng thuận lợi.

## Giới hạn nếu chỉ sửa sketch mà CLIP gốc thắng

Dùng nhãn sau chấm, CLIP thắng QprojSR trên 501/14.179 và 1.601/12.694 sketch. Chọn CLIP đúng ở các trường hợp này chỉ tăng 0,123 [0,038 đến 0,238] và 1,580 [0,586 đến 2,737] điểm. Nếu gán AP tuyệt đối cho mọi sketch ấy và giữ nguyên phần còn lại, mức cao nhất là 74,390 và 76,807. Thay QprojSR bằng QprojSham cho 74,298 và 76,817. Đây là các cận có điều kiện trên toàn bộ hai split, không dùng để chọn cấu hình khi suy luận. Bootstrap 10.000 lần theo lớp, seed 42.

[Mã](recovery.py) · [Bảng](recovery.csv)

## Có thể chỉ sửa thứ tự đầu bảng không?

Trên 14.179 sketch Ext‑1, với mỗi cấu hình cố định, đẩy mọi ảnh đúng trong 1.000 hạng đầu lên trước mọi ảnh sai ở đó. Giữ nguyên phần sau. Với mỗi ảnh đúng ở hạng r sau 1.000, số ảnh sai đứng trước nó không đổi. Phần mất AP của nó vẫn bằng số đó chia cho Rr. Điểm tối đa bằng 100 trừ toàn bộ phần mất sau 1.000, theo điểm phần trăm. Phép tính dùng thứ tự toàn bảng kể cả hòa. Kiểm tra vét cạn danh sách ngắn, đối chiếu 300 sketch V094. Không dùng nhãn trong suy luận.

Cả 28 hàng đều dưới 80. QprojSR cao nhất đạt 79,652 với CI95 theo lớp [75,641 đến 83,482]. Bỏ từng lớp được 78,945 đến 80,404, có 19/25 lần dưới 80. Kết luận chỉ đúng trên tập cố định. Không áp dụng cho AP@200. Với Ext‑2, ngay cả cho AP tuyệt đối ở nhóm cả 28 hàng đều có tối đa 50 ảnh đúng trong top 200 cũng chỉ đưa QprojSR tới 77,063 nếu giữ nguyên các sketch khác.

[Giới hạn 1.000](tail_bound.csv) · [Mã](tail_bound.py) · [Nhóm](hit_groups.csv) · [Mã](hit_groups.py) · [Cận lỏng](order_bound.csv) · [Mã](order_bound.py). Giải nén V067/full2 và V094/pilot1 trước khi tính lại.

## Đổi gallery và bản vẽ

Kaggle xác nhận 2.231 sketch, 400 nguồn và 2.205 photo chung thuộc 4 lớp. Với QprojSR, 323 sketch có ảnh nguồn sau hạng 1.000 ở Ext‑1. Lặp ở Ext‑2 với 273 lượt (84,5%). Thay bằng bản vẽ khác cùng nguồn cho kỳ vọng 145,42 (45,0%). Tính trên toàn bộ 2.231 lượt, chênh 5,72 điểm phần trăm [4,88 đến 6,62], bỏ lớp còn 5,37 đến 6,13. Bốn lớp cùng dấu, bootstrap lớp 10.000 lần, seed 42. Hai gallery có phần chung, đây là liên hệ hậu kiểm. [Bảng](same_source_summary.csv) · [Mã](same_source_control.py).

## FP theo lớp

Trên toàn bộ hai split, FP vượt cả QprojSR và QprojSham ở 5/25 và 5/21 lớp. Chỉ một lớp mỗi split vượt cả hai từ 5 điểm trở lên. Đây là so sánh hậu kiểm theo lớp. [Bảng](fp_classes.csv) · [Mã](fp_classes.py)

## Mất AP ở đầu và cuối bảng trên toàn bộ Ext‑1

QprojSR mất 8,446 điểm mAP@all do các ảnh đúng nằm trong 1.000 hạng đầu và 20,348 do các ảnh đúng còn lại. Để từ 71,205 lên 80, nếu giữ nguyên phần mất ở đầu bảng thì phải giảm 8,795 điểm ở phần sau, tức 43,22% phần mất đó. Ngay cả khi xóa hết phần mất đầu bảng, phần sau vẫn cần giảm 0,348 điểm. Hai phần thay đổi đồng thời khi một ảnh đi qua ngưỡng 1.000.

Dùng nhãn chỉ sau khi chấm 14.179 sketch. Nếu với mỗi sketch lấy phần mất nhỏ nhất trong 28 hàng riêng cho từng đoạn rồi cộng hai phần mất, điểm tính ra là 79,600 [75,748 đến 83,316]. Bỏ từng lớp còn 78,907 đến 80,362. Hai phần có thể thuộc hai thứ tự khác nhau và không tương ứng với một bảng xếp hạng có thật. Nếu chỉ chọn một hàng tốt nhất mỗi sketch thì được 74,918 [70,223 đến 79,447]. Các số này mô tả 28 hàng đã đo, không giới hạn một encoder mới. Không áp dụng phép tách này cho mAP@200.

[Mã](depth_budget.py) · [Kết quả](depth_budget.csv)
