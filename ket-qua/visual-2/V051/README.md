# V051 · Mức lặp của lỗi sâu khi vẽ lại cùng chủ thể

Trên V016, bình phương chênh lệch tổn thất sau hạng 1.000 trung bình giảm khoảng một phần tư khi hai sketch cùng ảnh nguồn so với hai nguồn khác nhau cùng lớp. Kết quả tương tự trên QprojSR. Mọi cận trên đều dưới 50%. Cùng nguồn vẫn có biến thiên lớn. So sánh này không tách được nguyên nhân từ cách vẽ và cách mã hóa.

|Mốc|Ext‑1 giảm, CI95 (%)|Ext‑2 giảm, CI95 (%)|
|---|---:|---:|
|V016|24,49 [18,11 đến 30,93]|22,35 [16,94 đến 28,95]|
|QprojSR|24,34 [17,96 đến 30,86]|21,99 [16,64 đến 28,52]|
|CLIP|30,58 [23,42 đến 37,68]|24,15 [18,59 đến 30,86]|

Dùng AP toàn bảng để phân tích cả hai tập. V016 cùng chiều trên 25/25 và 21/21 lớp. Bỏ từng lớp còn 22,44–26,14% và 20,21–24,10%. Từ 26.873 sketch của V022 đã đối chiếu V046, giữ 14.178 và 12.694 truy vấn do một nguồn chỉ có một sketch. Mỗi lớp và từng nguồn trong lớp có trọng số đều. Bootstrap theo lớp 10.000 lần, seed 42.

Trong mẫu V048, cùng ID ảnh đúng tiếp tục ở sau hạng 1.000 chiếm 54,86% khối lượng lỗi sâu khi ghép cùng nguồn và 35,00% nếu khác nguồn ở Ext‑1. Ext‑2 là 67,11% và 68,00%. Chỉ 27 và 16 truy vấn, thuộc 13 và 8 nguồn. Chưa thể kết luận về ID ảnh cụ thể.

Chạy `python -B source.py` trong thư mục này mất khoảng 1 giây CPU, không dùng GPU. Hai lần khớp SHA các bảng. [Kế hoạch](plan.md) · [Mã](source.py) · [Đầu vào](inputs.csv) · [Kết quả](estimates.csv) · [Từng lớp](classes.csv) · [ID](ids.csv).
