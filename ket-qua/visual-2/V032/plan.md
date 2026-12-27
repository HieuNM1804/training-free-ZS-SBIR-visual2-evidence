# V032 · Khi ảnh đúng đi qua hạng 1.000

Khóa 2026-12-27T20:06:57.325107+07:00. Chạy lại mẫu 27 của V031 để đo, không thêm mẫu hoặc tuyển phương pháp. Giữ nguyên worker, evaluator KD, RGB, chỉ mục, 21 cấu hình, 300 và 252 sketch, seed 42. So SHA điểm và tất cả các trường cũ trừ thời gian. Chỉ phân tích nếu toàn bộ khớp. TU khóa.

V031 BothPaths lợi 0,350 điểm ở phần tổn thất Ext‑1 đến hạng 1.000 và mất 0,499 ở phần còn lại. Nếu phần mất do ảnh đúng từ đầu bảng trượt xuống, net AP mất ngoài nguồn do vượt qua mốc 1.000 sẽ lớn hơn phần mất trên các ảnh nằm sâu cả hai lần. Dự đoán chênh ít nhất 0,10 điểm, CI95 ghép theo lớp dương và bỏ từng lớp cùng dấu. Nếu không thì loại giải thích này. Đối chứng chỉ value, chỉ key, QprojSR, QprojSham. Không diễn giải nhân quả từ nhóm chọn theo thứ hạng.

Theo dõi từng ID đúng sau chấm trong các khoảng 1–200, 201–1.000, sau 1.000, tách nguồn. Ghi L trước và sau, L=m/(Rr) với m số âm phía trên. Chia ΔL cũ trừ mới cho thay đổi m và 1/r bằng trung bình hai thứ tự thay. Cặp sửa/phá đếm theo cosine gốc, L dùng hạng KD. Bootstrap 10.000 lần, seed 42. Chi phí tăng ở evaluator CPU, không đổi inference. Kiểm tra hai split, không dùng công thức này cho AP@200.
