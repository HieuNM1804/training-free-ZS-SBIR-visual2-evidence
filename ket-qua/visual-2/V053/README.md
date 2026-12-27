# V053 · Lỗi sâu và ảnh thường xuyên xuất hiện trong top 200

Hậu kiểm V016 trên mẫu V048 gồm 300 và 252 sketch. Bỏ toàn bộ ảnh nguồn của 12 sketch từng lớp. Tỷ lệ phương sai theo sketch vượt theo photo ở phần mất AP sau hạng 1.000 trên cả hai tập. Cận dưới Ext‑2 chỉ 0,49 điểm phần trăm. Đây là ước lượng mô tả. Không suy ra tăng mAP hay quan hệ nhân quả.

|Tập|Biến|Sketch %|Photo %|Dư %|Chênh lệch [CI95]|Lớp dương|Bỏ một lớp|
|---|---|---:|---:|---:|---|---:|---|
|1|late|53,48|19,85|26,66|33,63 [14,57 đến 51,90]|16|29,12 đến 37,21|
|1|deep|41,30|23,34|35,36|17,97 [1,69 đến 34,71]|17|14,22 đến 21,00|
|1|top|5,79|38,31|55,90|-32,52 [-39,19 đến -25,47]|1|-33,70 đến -31,13|
|2|late|45,43|23,21|31,36|22,21 [0,49 đến 41,37]|12|17,25 đến 26,47|
|2|deep|34,74|27,20|38,06|7,54 [-11,28 đến 26,16]|11|3,37 đến 10,56|
|2|top|8,04|31,03|60,93|-23,00 [-32,90 đến -12,55]|3|-26,53 đến -20,21|

`late` đo phần mất AP toàn bảng sau hạng 1.000. `deep` và `top` là hai biến có giá trị 0 hoặc 1 cho hạng sau 1.000 và trong 200 hạng đầu. Cả hai tập đều đạt ngưỡng đã đặt cho `late`. Với một sketch mỗi nguồn, chênh lệch còn 31,87 và 21,27 điểm phần trăm. Tại Ext‑2, `deep` có CI chứa 0. Tỷ lệ ở `top` không đo đóng góp vào mAP@200.

## Kiểm tra số chỗ trong top 200

So hai sketch cùng lớp khác nguồn, giữ số ảnh đúng ở từng hàng và loại ảnh nguồn của lớp. Mỗi lớp có trọng số bằng nhau. Kỳ vọng số ID trùng khi xáo độc lập là tích hai số hit chia số photo hợp lệ. Kiểm tra bằng 256 lần hoán vị. CI95 bootstrap 10.000 lần theo lớp, seed 42.

|Tập|Vùng|ID trùng|Kỳ vọng|Mô phỏng|Tỷ số [CI95]|Bỏ một lớp|
|---|---|---:|---:|---:|---:|---:|
|Ext‑1|Top 200|79,93|35,57|35,57|2,25 [2,03 đến 2,45]|2,21 đến 2,31|
|Ext‑1|Sau 1.000|89,24|60,58|60,59|1,47 [1,29 đến 1,76]|1,44 đến 1,59|
|Ext‑2|Top 200|60,00|31,56|31,55|1,90 [1,70 đến 2,17]|1,86 đến 1,96|
|Ext‑2|Sau 1.000|105,73|75,44|75,44|1,40 [1,22 đến 1,86]|1,37 đến 1,50|

Cả 25 và 21 lớp đều có nhiều ID trùng hơn kỳ vọng. Giữ phát hiện này để kiểm nghiệm trên mẫu khác. Chưa có điểm mới hoặc cơ chế mới. Các lượt V038, V039, V044, V045, V048 dùng cùng truy vấn nên chỉ tính mẫu một lần. Không dùng ID khi suy luận.

Chạy tại thư mục này với `python -B parts.py` rồi `python -B capacity.py`, khoảng 33 giây CPU. Đã lặp lại và đối chiếu SHA‑256 của bốn bảng. [Kế hoạch](plan.md) · [Mã](parts.py) · [Kết quả](summary.csv) · [Lớp](classes.csv) · [Bổ sung](capacity-plan.md) · [Phép xáo](capacity.py) · [Cặp](pairs.csv) · [Tỷ số](capacity.csv).
