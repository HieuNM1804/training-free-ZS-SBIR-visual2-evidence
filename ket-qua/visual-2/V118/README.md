# V118 · Tổng trọng số patch và phân công giữa các head

**Loại.** Pilot 300/252 sketch, đủ gallery, `train.ipynb` offline, hai T4, seed 42, TU khóa. Hai split là tập phát triển. Chưa xác lập tính mới.

|Phương pháp|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|NP|64,838|63,577|
|FP|69,904|66,287|
|B, tổng trọng số FP|68,941|66,386|
|Reverse, tổng trọng số NP|67,591|64,492|
|Chỉ sketch so FP|69,583|66,002|
|Chỉ photo so FP|69,278|66,528|
|Khớp góc|69,386|66,565|
|QprojSR|72,106|67,599|
|V105|72,252|67,892|
|V107|71,586|68,030|

B hơn CLIP 39,136 và 30,583. P@100 và mAP@200 Ext‑1 là 78,070 và 78,715. P@200 Ext‑2 là 62,159. So Reverse tăng 1,350 [−0,480 đến 3,457] và 1,895 [−0,351 đến 4,440]. So V105 Ext‑1 giảm 3,311 [0,573 đến 6,020], thắng 5/25 lớp. So V107 Ext‑2 giảm 1,644 [−1,045 đến 4,522], thắng 7/21. Bỏ từng lớp vẫn giảm ít nhất 2,584 và 0,825 điểm. Bootstrap ghép lớp 10.000 lần.

So QprojSR, ảnh đúng ngoài nguồn vào/ra top 200 là 9.147/10.679 và 5.974/7.136. Cặp đồng thuận ngoài nguồn sửa/phá 9.904.596/23.039.562 và 5.168.063/10.862.819. V117 khớp bốn chỉ số từng sketch. Trong 1.008 kiểm tra, Reverse Ext‑1 (5‑0) đổi hai vị trí trong top 512, giữ điểm theo ID, top 100 và 200 cùng các chỉ số.

## Hậu kiểm ảnh rơi hạng

Trong cùng sketch, lấy ba ảnh đúng ngoài nguồn ở ba hạng liền nhau trong 201–1.000 theo QprojSR, có cùng số ảnh sai với cosine cao hơn. Ảnh giữa rơi sau 1.000 ở V117, hai ảnh kề vẫn trong nhóm. Có 656 bộ ba của 155 sketch Ext‑1 và 662 của 143 sketch Ext‑2. Ở V118, chênh tỷ lệ rơi sau 1.000 giữa ảnh giữa và trung bình hai ảnh bên là +32,62 [24,88 đến 41,46] và +32,40 [26,35 đến 38,72] điểm phần trăm. Kiểm tra độc lập theo ID ảnh xác nhận hai số này. FP cũng có +29,50 và +31,42, QprojSham có −0,30 và −0,91. Chọn theo V117 và QprojSR gây lệch có lợi cho phương pháp gần QprojSR. Đây là liên hệ có điều kiện, chưa chứng minh nguyên nhân hoặc lợi thế AP. Bước sau cần kiểm tra không chọn theo kết cục của V117.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [SHA‑256](pilot1/receipt.sha256) · [Hiệu ghép](band.csv) · [Cặp đồng thuận](common.csv) · [Trong sketch](within_query.csv) · [Theo ID](adjacent.csv) · [Chi phí](pilot1/cost.csv)

## Kiểm tra trên mọi bộ ba đủ điều kiện

Giữ nguyên điều kiện hạng ban đầu, không chọn ảnh theo V117 hoặc V118. Có 41.908 bộ ba của 278 sketch và 23.549 của 233 sketch. Chênh tỷ lệ rơi sau 1.000 của ảnh giữa so với hai ảnh kề ở V118 là −0,025 và −0,149 điểm phần trăm. So với việc cả V117 và V118 cùng làm rơi ảnh giữa, nếu thay riêng ảnh ở V118 bằng một trong hai ảnh bên thì tỷ lệ trùng lỗi giảm 0,791 [0,554 đến 1,087] và 1,450 [0,813 đến 2,177] điểm phần trăm. Thay V118 bằng FP cho hiệu tương tự, chênh giữa hai hiệu là +0,027 [−0,142 đến 0,203] và −0,038 [−0,385 đến 0,380]. Bootstrap theo lớp giữ nguyên các bộ ba chồng lấn. Hai đại lượng đo khác nhau. Không suy rộng 32 điểm phần trăm có điều kiện thành lợi thế phương pháp.

[Mọi bộ ba](eligible.csv) · [Lỗi đồng thời](joint_all.csv)
