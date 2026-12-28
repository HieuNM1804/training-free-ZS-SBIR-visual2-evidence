# V108 · Chọn FP hoặc SR theo CLS trước block cuối

**Loại.** Đủ gallery, mẫu 300 và 252 sketch của V107. Hai T4 qua `train.ipynb` offline, CLIP ViT-B/32 đóng băng, seed 42, TU khóa. CI95 ghép theo lớp 10.000 lần. Trong 756 phép kiểm thứ tự, một ở Null và hai ở Reverse đổi hai vị trí, cả bốn chỉ số không đổi.

|Hàng|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|
|B = P chỉ photo|71,651|67,567|
|Q chỉ sketch|71,351|67,339|
|Hai phía|70,878|67,389|
|Cùng góc|71,421|67,443|
|Đảo quyết định|70,874|66,474|

B hơn CLIP 41,846 và 31,764. So QprojSR −0,455 [−1,118 đến 0,149] và −0,032 [−0,796 đến 0,856]. Thắng 7/25 và 8/21 lớp. Bỏ từng lớp còn −0,569 đến −0,241 và −0,306 đến 0,091. So QprojSham −0,469 và −0,092, CI đều chứa 0. Quy tắc chọn FP cho 7.971/17.100 và 5.177/12.552 photo. Ở sketch hàng Q trùng SR về điểm, không coi là bằng chứng độc lập.

Ngoài nguồn, top 200 có 5.708/5.901 và 3.627/3.608 lượt đúng vào/ra. Sửa/hỏng 17.012.212/18.386.443 và 10.575.401/12.659.107 cặp. Nhóm photo chuyển sang FP mất ròng 12,41 và 8,55 lượt đúng mỗi sketch. Nhóm giữ SR tăng 11,77 và 8,63. Các ảnh cạnh tranh vị trí nên thay đổi ở từng nhóm không phải điểm của một mô hình độc lập. Chưa có đóng góp mới.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Biên nhận](pilot1/receipt.sha256) · [Hai phía](side_check.csv) · [Chọn](choice.csv) · [Vào ra](entrants.csv) · [Chi phí](pilot1/cost.csv)

## Tần suất xuất hiện ở lớp đúng và lớp sai

Bỏ cả 12 nguồn mỗi lớp. Chỉ xét photo có số lần xuất hiện trong top 200 thay đổi ròng ở cả hai nhóm sketch đúng lớp và sai lớp. Trong nhóm chuyển sang FP, 726/984 và 678/846 photo đổi cùng chiều. Ghép cùng lớp, cùng đường đọc và cùng tổng tần suất ban đầu, tỷ lệ cùng chiều vượt kỳ vọng tráo ID 5,82 và 9,34 điểm phần trăm. Nếu ghép riêng cả tần suất đúng và sai ban đầu, chênh còn 2,56 và 2,83 điểm phần trăm. Chỉ 103 và 65 ảnh thuộc nhóm có đủ cả hai dấu ở hai biến. Ở SR chỉ có 0 và 2. Kiểm tra có điều kiện trên truy vấn đã xét, lấy lại mẫu theo lớp photo. Chưa kết luận về sự dịch chuyển cosine trên toàn bộ gallery.

[Mã](joint_direction.py) · [Các mức ghép](joint_direction.csv)
