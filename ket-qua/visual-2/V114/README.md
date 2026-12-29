# V114 · Giới hạn của mười cách đọc trên toàn bộ Sketchy

**Nếu giữ mọi cặp đúng–sai có cùng thứ tự nghiêm ngặt ở cả mười hàng, mAP@all Ext‑1 không thể vượt 77,694 trên tập này.** Xem [định nghĩa và chứng minh](../V113/README.md). Tính cả ảnh nguồn. Nhãn chỉ dùng sau khi nhận điểm. Không trộn điểm khi truy hồi.

|Đại lượng|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|30,161|36,176|
|FP|69,159|64,692|
|QprojSR|71,205|66,759|
|QprojSham|71,142|66,876|
|V105|71,355|66,646|
|V107|70,829|67,187|
|Chọn tốt nhất từng sketch bằng nhãn trong 10 hàng|73,800|71,490|
|Cận trên giữ đồng thuận|77,694|80,151|
|CI95 theo lớp của cận|73,450–81,803|75,010–84,999|
|Bỏ từng lớp|76,915–78,420|79,334–81,386|
|Số lần bỏ lớp còn dưới 80|25/25|12/21|

Cận có thể lỏng. Không suy ra đạt được 80,151 trên Ext‑2. CI phản ánh lấy lại mẫu lớp. Kết luận 77,694 áp dụng cho đúng tập Ext‑1 hiện tại. Một encoder mới có thể thay đổi các cặp đồng thuận.

## Cần thay đổi bao nhiêu truy vấn?

Với mỗi sketch có cận u trên thang 0–1, mức nới tối đa khi bỏ ràng buộc là 1−u. Cho 340 sketch có u thấp nhất đạt AP tuyệt đối, mọi sketch còn lại đạt đúng cận, vẫn chỉ được 79,99746. Với 341 sketch, mức nới lý tưởng cho 80,00411. Do đó cần thay đổi thứ tự đồng thuận ở ít nhất 341 sketch Ext‑1 để đạt 80 trước làm tròn. Đây chỉ là điều kiện cần. Nếu bỏ từng lớp thì số tối thiểu từ 222 đến 436.

## So sánh toàn tập

So với QprojSR, V105 tăng 0,150 [−0,107 đến 0,395] trên Ext‑1 và giảm 0,113 điểm trên Ext‑2. V107 giảm 0,377 trên Ext‑1 và tăng 0,428 [−0,305 đến 1,260] trên Ext‑2. Không cấu hình nào vượt ngưỡng +5 trên cả hai. V105 làm AP tăng ở 7.472 và giảm ở 6.706 sketch Ext‑1. V107 làm AP@200 tăng ở 5.359 và giảm ở 4.754 sketch Ext‑2. Cần thay đổi những lỗi chung của các cách đọc, chưa xác lập đóng góp mới.

14.179 và 12.694 sketch, đủ gallery 17.100 và 12.552 photo, `train.ipynb` offline, hai T4, seed 42, CLIP ViT-B/32 đóng băng. TU khóa. Khớp bốn chỉ số từng truy vấn cho chín hàng V067, cả 552 bảng điểm V113 và 900 kiểm tra thứ tự. Bootstrap ghép 10.000 lần theo lớp. Trung vị 53,37 và 46,31 ms mỗi sketch cho 25 hàng. B là V110.

[Kế hoạch](plan.md) · [Mã](full1/code.tgz) · [Biên nhận](full1/receipt.sha256) · [Điểm](summary.csv) · [Hiệu ghép](contrasts.csv) · [Lớp](classes.csv) · [Cận](ceiling.csv) · [Số truy vấn](minimum_changes.csv) · [Kiểm tra](report.py)

## Cần sửa bao nhiêu lượt cặp?

Với mỗi truy vấn Ext‑1, gọi a là dãy tăng dần số ảnh sai mà mười hàng cùng đặt trước từng ảnh đúng. Với một thứ tự mới, b là dãy tương tự chỉ đếm các lỗi chung vẫn còn. Sau sắp xếp, b_j ≤ a_j và tổng h_j = a_j − b_j trên mọi j, mọi truy vấn là số lượt sửa K. Một cặp ảnh xuất hiện ở nhiều truy vấn được tính nhiều lần.

Ảnh đúng thứ j có hạng ít nhất j + b_j. So với cận đơn giản dùng a_j (77,7456), phần tăng tối đa ở số hạng j là j h_j / [R (j + b_j)(j + a_j)] ≤ h_j / [R (j + h_j)]. Với λ dương, tổng phần tăng trên mọi truy vấn không quá λK cộng tổng các cực đại của h / [R (j + h)] − λh trên h nguyên không âm. Hàm này có sai phân giảm dần. Để đạt 80 trước làm tròn, **K ≥ 4.981.351**. Cận này cho phép mọi so sánh khác thay đổi tự do. Không suy ra sửa đủ số đó sẽ đạt 80. Không áp dụng cho AP@200.

[Mã](pair_floor.py) · [Kết quả](pair_floor.csv) · [Số hữu tỉ](verify_floor.py) · [Kiểm thử](test_floor.py)

## Hậu kiểm theo lớp

- Ext-1 có 13/25 lớp với cận trung bình AP@all dưới 80. Ba cận thấp nhất thuộc về ray (58,57), bell (60,44), butterfly (61,78). Lớp butterfly có số cặp đồng thuận sai lớn nhất (850,216,689 lượt).
- Ext-2 có 9/21 lớp với cận trung bình AP@200 dưới 80. Ba cận thấp nhất thuộc về saw (53,55), raccoon (60,06), songbird (63,73). Lớp saw có số cặp đồng thuận sai lớn nhất (689,280,256 lượt).

Các cận này giả định giữ nguyên thứ tự mọi cặp đúng–sai mà cả mười cách đọc xếp cùng chiều. Tổng lượt cặp phụ thuộc cả số sketch và kích thước lớp ảnh. Mốc 80 áp dụng cho trung bình toàn tập. Chỉ dùng thông tin lớp cho đánh giá sau khi chạy.
