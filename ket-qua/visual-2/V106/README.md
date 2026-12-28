# V106 · Lỗi lặp theo photo

Pilot 300 và 252 sketch, 12 nguồn khác nhau mỗi lớp, đủ gallery, hai T4 qua `train.ipynb` offline, seed 42. ViT-B/32 thị giác đóng băng. TU khóa. Khớp từng truy vấn với V104 và V105, 828 kiểm tra thứ tự khớp. Chỉ ghép ID và nhãn sau khi chấm. Không có phương pháp mới ở lượt này.

Ngoài nguồn, 45.158/51.153 và 40.922/46.581 lượt sau hạng 1.000 của QprojSR vẫn sau 1.000 ở cả V104 và V105. Tỷ lệ 88,28% [85,30 đến 90,73] và 87,85% [82,77 đến 91,35]. FP đưa 8,72% và 8,45% số lượt đó về top 1.000, chỉ 17 và 11 lượt vào top 200. CI95 của tỷ lệ FP đều chứa 10%. Nhóm giao chiếm 17,599 và 21,372 điểm mất mAP@all của QprojSR. Không áp dụng phân rã cho mAP@200.

Loại cả hai nguồn khỏi từng cặp sketch cùng lớp. Với một lượt bị bỏ sót chung, sketch khác cũng bỏ sót photo đó trong 48,05% và 54,10% lượt. Kỳ vọng khi tráo ID photo trong lớp là 29,63% và 35,31%. Chênh +18,42 [13,24 đến 24,77] và +18,79 [12,39 đến 27,28] điểm phần trăm. Tất cả lớp cùng dấu, bỏ từng lớp còn 17,27 đến 20,15 và 17,11 đến 20,67. Bootstrap 10.000 lần theo lớp. Liên hệ này chưa xác định nguyên nhân.

[Đề cương](plan.md) · [Đối chiếu](overlap.py) · [Số liệu](overlap.csv) · [Tập trung lỗi](concentration.csv) · [Mã](pilot1/code.tgz) · [Biên nhận](pilot1/receipt.sha256)

## Giữ riêng từng sketch để kiểm tra độ lặp

Trong lớp, bỏ cả 12 photo nguồn. Với mỗi sketch, đánh dấu một photo khó nếu cả ba cách đọc xếp nó sau hạng 1.000 ở ít nhất 6 trong 11 sketch khác. Đo lại trên sketch được giữ riêng rồi lấy trung bình. Đây là hậu kiểm trong cùng mẫu phát triển. Không dùng thông tin nhóm để truy hồi.

Ở Ext‑1, tỷ lệ cả ba cách đọc cùng bỏ sót là 72,85% trong nhóm khó và 15,56% ở phần còn lại, chênh 57,29 điểm phần trăm [48,95 đến 64,92]. Ở Ext‑2 là 70,74% và 17,49%, chênh 53,25 [44,12 đến 62,03]. Tất cả lớp cùng dấu. Với QprojSR chỉ 1,63% và 2,75% nhóm khó vào top 200. Nhãn nhóm được định nghĩa từ lỗi lặp nên chưa chứng minh nguyên nhân thuộc về encoder photo.

[Mã](held_out.py) · [Chênh lệch theo phương pháp và bỏ từng lớp](held_out.csv)

## Độ nhạy theo cách xác định ảnh khó

FP so với QprojSR trên nhóm khó do ba hàng xác định, tăng tỷ lệ vào top 1.000 thêm 7,712 và 4,707 điểm phần trăm, nhưng mất 2,297 và 1,812 điểm phần trăm trên phần còn lại. Đóng góp mAP@all ở nhóm khó tăng 0,380 và 0,176 điểm. Ở nhóm còn lại giảm 2,533 và 2,047. Tuy nhiên khi đánh dấu ảnh khó bằng riêng CLIP gốc trên 11 sketch khác, tỷ lệ vào top 1.000 của FP so QprojSR giảm 1,609 và 1,605 điểm phần trăm, CI95 chứa 0. Định nghĩa ban đầu có QprojSR và các biến thể của chính nó. Không suy ra lợi thế FP tổng quát từ một cách chia. Phân tích này chưa tách phía photo và sketch.

[Mã](paired_tail.py) · [Kết quả ghép](paired_tail.csv)
