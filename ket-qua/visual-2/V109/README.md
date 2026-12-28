# V109 · Thay đổi cosine theo photo

Chạy lại 21 hàng của V108, các mã băm của 552 bảng điểm và chỉ số từng sketch đều khớp. Hai T4 trên `train.ipynb` offline, seed 42, TU khóa. Giữ Qproj sketch, tính Δ bằng cosine với FP photo trừ cosine với SR photo. Chỉ dùng nhãn ở evaluator sau khi nhận điểm. Loại 12 ảnh nguồn mỗi lớp. Lấy trung bình từng lớp photo và bootstrap lớp 10.000 lần. Khoảng tin cậy có điều kiện trên tập truy vấn đã đo.

Trong nhóm V108 chọn FP, Δ đúng lớp −0,01447 và −0,01412, sai lớp +0,00797 và +0,00425. Bác dự đoán cả hai âm. Trên mọi photo ngoài nguồn, biên đúng trừ sai giảm 0,02488 [0,01859 đến 0,03118] và 0,02009 [0,01375 đến 0,02655]. Đây là đơn vị cosine.

Tương quan trong lớp giữa Δ đúng và sai đạt 0,369 [0,267 đến 0,473] và 0,464 [0,348 đến 0,570]. Bỏ một lớp còn 0,349 đến 0,391 và 0,445 đến 0,494. Hai nửa lớp sai có tương quan 0,882 và 0,817. Có thành phần dịch chung nhưng chưa rõ có thể loại nó mà giữ được biên không. Chưa có ứng viên mới.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm tra](photo_shift.py) · [Bảng](photo_shift.csv) · [Đối chứng](side_check.csv) · [Biên nhận](pilot1/receipt.sha256)
