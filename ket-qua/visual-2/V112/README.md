# V112 · Phần phản ứng của CLS vượt khoảng của 49 patch

**Loại.** 300 và 252 sketch, đủ gallery, seed 42, 2 T4 trên `train.ipynb` offline, CLIP ViT-B/32 đóng băng, TU khóa. 11 hàng trùng V111 và 756 kiểm tra thứ tự khớp. Bootstrap ghép 10.000 lần theo lớp.

|Phương pháp|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|
|B hai phía|70,485|66,799|
|Q chỉ sketch|71,187|67,159|
|P chỉ photo|71,778|67,822|
|Null|71,482|66,816|
|Angle|71,466|66,750|
|Reverse|71,678|66,248|
|Equal|70,910|65,382|
|Opposite chỉ dùng phần vượt|12,454|16,637|

So QprojSR, B −1,621 [−2,503 đến −0,846] và −0,800 [−2,193 đến 0,631]. Thắng 5/25 và 7/21 lớp. Bỏ từng lớp còn −1,737 đến −1,404 và −1,203 đến −0,491. So QprojSham −1,635 và −0,860. So Angle −0,981 và +0,048. Chưa có đóng góp mới.

## Lỗi sửa và lỗi mới

B hơn CLIP 40,680 và 30,996 điểm. So QprojSR, ảnh đúng ngoài nguồn vào/ra top 200 là 4.347/4.938 và 3.226/3.668. Ảnh nguồn vào/ra 9/9 và 6/6. Sửa/hỏng 17.980.574/39.533.215 và 14.018.161/31.551.995 cặp ngoài nguồn. AP toàn bảng từ nhóm ban đầu sau hạng 1.000 thay đổi −0,408 [−0,646 đến −0,197] và −0,249 [−0,613 đến 0,149]. Ext‑2 dùng AP@200 làm chỉ số chính. Trung vị 37,57 và 38,93 ms mỗi sketch cho 21 hàng. Không tiếp tục thêm phần vượt của CLS. Cần xác định thành phần chung của lỗi giữa các phương pháp trước khi sửa tiếp.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Biên nhận](pilot1/receipt.sha256) · [Hai phía](side_check.csv) · [Hạng sâu](rank_cost.csv) · [Vào ra](crossings.csv) · [Thứ tự](order.csv) · [Chi phí](pilot1/cost.csv)

## Hậu kiểm trên các cặp lấy mẫu trước can thiệp

Dùng đúng 16 cặp ngoài nguồn mỗi sketch đã lưu ở V111. Trong 214 và 187 cặp mà mười hàng cùng xếp sai, B sửa được 3 và 9. Trong 4.350 và 3.553 cặp các hàng đó cùng xếp đúng, B phá 16 và 28. Hiệu ròng mỗi sketch là −0,043 [−0,077 đến −0,013] và −0,075 [−0,171 đến 0,008]. Các số này chỉ ứng với cặp mẫu. Bảng đếm toàn gallery phía trên dùng QprojSR làm mốc.

[Mã](previous_pairs.py) · [Đối chứng cùng cặp](previous_pairs.csv)
