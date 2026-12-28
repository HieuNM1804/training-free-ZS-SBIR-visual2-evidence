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
