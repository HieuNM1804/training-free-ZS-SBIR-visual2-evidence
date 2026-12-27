# V054 · Ưu thế của ảnh thường xuất hiện trong top 200

**Loại giả thuyết ưu thế chung bằng ít nhất nửa ưu thế đúng lớp.** V016 ưu tiên ảnh thường xuất hiện chủ yếu khi ảnh đúng lớp. Dùng V048 phân nhóm H (ít nhất 6 trên 12 lượt) và L (0 trên 12). Từ V022 giữ 12.454 và 11.112 sketch khác nguồn. Đủ bốn trường hợp có 10.900 và 8.236 sketch. Lớp butterfly Ext‑1 không đủ trường hợp.

P đo chênh biên cosine khi ảnh đúng thuộc H so với L. N đo chênh theo hướng ưu tiên H khi ảnh sai. Đối thủ ghép ngẫu nhiên, 16 bộ ba mỗi sketch. CI95 bootstrap lớp 10.000 lần seed 42, nhóm đã cố định.

|Tập|Mốc|P|N|N − P/2 [CI95]|Bỏ từng lớp|
|---|---|---:|---:|---|---|
|1|CLIP|0,0693|0,0340|-0,0006 [-0,0061 đến 0,0049]|-0,0019 đến 0,0009|
|1|Psham|0,1417|-0,0120|-0,0829 [-0,0929 đến -0,0733]|-0,0853 đến -0,0806|
|1|SR|0,1440|-0,0114|-0,0833 [-0,0933 đến -0,0738]|-0,0857 đến -0,0811|
|1|V016|0,1485|-0,0047|-0,0789 [-0,0890 đến -0,0691]|-0,0813 đến -0,0767|
|2|CLIP|0,0744|0,0410|0,0039 [-0,0022 đến 0,0101]|0,0027 đến 0,0054|
|2|Psham|0,1475|0,0004|-0,0734 [-0,0858 đến -0,0616]|-0,0754 đến -0,0697|
|2|SR|0,1486|0,0012|-0,0731 [-0,0853 đến -0,0615]|-0,0751 đến -0,0694|
|2|V016|0,1481|0,0035|-0,0706 [-0,0829 đến -0,0588]|-0,0725 đến -0,0669|

Khi ghép ảnh sai cùng lớp với nhau, N còn −0,0002 và +0,0149. N − P/2 vẫn âm trên cả hai tập. Xáo H/L trong từng lớp làm P còn +0,0042 và −0,0030, CI95 chứa 0. CLIP sang V016 sửa 12.550 và 8.036 cặp, phá 1.470 và 1.201, không có hòa trong số 68.913 và 44.260 lượt đủ nhóm hai phía. Đây là hậu kiểm, không thêm điểm mAP hay phương pháp mới. Không dùng tần suất xuất hiện để sửa điểm.

Chạy `python -B test.py` khoảng một giây CPU. Hai lần khớp SHA‑256 ba bảng. [Kế hoạch](plan.md) · [Mã](test.py) · [Tổng hợp](summary.csv) · [Lớp](classes.csv) · [Đảo dấu](flips.csv).
