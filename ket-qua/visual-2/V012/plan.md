# V012 · Kiểm tra thông lượng trên V011

Khóa trước khi chạy. Không phải phương pháp mới. Chạy lại đúng 300 và 252 sketch của V011 với toàn bộ gallery, seed 42, cùng 15 hàng, cùng evaluator. Không tính vào mẫu mới. Giữ mỗi GPU cho một split, không tăng số luồng BLAS. Tách chấm CPU khỏi luồng yêu cầu GPU, giới hạn hai tác vụ chấm mỗi split, ghi theo thứ tự. Chỉ tính nhãn sau khi nhận điểm, không đưa kết quả hay nhãn về worker. Mỗi lần suy luận đúng một sketch, giữ batch 64 photo, không đổi mã kiểm tra hay mô hình.

Dự đoán giảm ít nhất 10% thời gian phần sau lập chỉ mục ở split chậm. Khả năng ngược lại do tranh CPU trên bốn lõi. Đo max hai split từ sau kiểm tra cách ly đến khi hoàn thành, đo riêng tổng trừ thời gian lập chỉ mục (gồm khởi tạo và ghi file). Chỉ dùng nếu nhanh hơn và mọi mảng ngoài thời gian, SHA điểm từng sketch, RGB, cấu hình và kiểm tra độc lập đều khớp. Ghi cả hai thời gian, không suy rộng mức tăng từ một lượt. Giữ TU khóa.
