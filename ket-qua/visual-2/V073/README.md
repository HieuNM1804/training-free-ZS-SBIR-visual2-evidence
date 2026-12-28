# V073 · Tách nội dung và mẫu số ở LayerNorm cuối

Loại. Trên 300/252 sketch, B đạt 68,772 và 65,015, hơn CLIP 38,749 và 29,244. So với FP là −0,048 và +0,845. So với QprojSR là −1,740 [−3,144 đến −0,352] và −1,388 [−3,339 đến +0,717]. Ảnh đúng ngoài nguồn vào/ra top 200 là 7.790/8.598 và 5.541/6.462. Sửa/hỏng 33.589.931/57.825.801 và 25.173.042/35.659.200 cặp ngoài nguồn.

Opposite khớp V072 ở chỉ số, ảnh nguồn, biên và hạng sâu từng sketch. Chặn tử số làm giảm 9,970 và 7,484 điểm. Khi tử đã bị chặn, đổi mẫu số khôi phục 3,780 và 2,556. Tương tác dương 3,828 và 1,711 điểm. Không xác lập lợi ích độc lập của phép đổi tỷ lệ.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Chi phí](pilot1/cost.csv) · [Lỗi](pilot1/examples.csv) · [Kiểm định](separate.csv) · [Biên nhận](pilot1/receipt.sha256)
