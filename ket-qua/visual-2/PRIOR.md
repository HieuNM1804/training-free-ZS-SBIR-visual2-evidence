# Từ tiền lệ đến phép kiểm tra

Ngày 27/12/2026. [Nguồn và SHA‑256](references.csv) trỏ tới các bài gốc, bản văn đối chiếu nằm trong `.review/screen32`. Kết quả của bài không đưa vào bảng Sketchy. Mỗi thí nghiệm kế thừa đúng một cách đọc FP của P108/P120. Thay đổi cụ thể nằm ở `paths.py` trong từng gói chạy.

|Nguồn|Phần liên quan|Phản biện và phép tách|
|---|---|---|
|Sain và cộng sự 2303.13440|Học prompt để giảm lệch giữa sketch và photo.|Không phù hợp zero-data. Dùng bốn trạng thái gốc, chỉ sketch, chỉ photo và cả hai.|
|CLIP Surgery 2304.05653 và ClearCLIP 2407.12442|Tách nội dung, residual, self-attention, FFN để phục hồi định vị.|Cải thiện phân đoạn chưa suy ra cải thiện AP. FP chọn bằng query cố định, loại đường CLS ở đầu ra. Đây là đối chứng có sẵn.|
|Gandelsman 2310.05916 và 2406.04341|Phân rã tuyến tính theo head và patch, ảnh hưởng gián tiếp của neuron qua attention.|V002 đổi phần logit của chính neuron, V005 kiểm tra đồng thuận, V007 phân rã đóng góp, V008–009 khảo sát hướng ghi. Không dùng miêu tả chữ. Linear ở V009 kiểm tra tái dựng.|
|TraceCLIP 2607.26107|Tách đóng góp patch vào CLS và dùng quan hệ địa phương.|V004 hạ trọng số theo độ nhạy, V007 xét triệt tiêu theo trục. Không dùng topology gate. Cả hai đều giảm AP.|
|Is CLIP Cross-Eyed? 2604.05971|Giả thuyết tập trung quá mức ở giữa.|V010 kiểm tra thành phần query chung. Xóa phần chung làm giảm AP, chưa kiểm tra riêng thiên lệch tâm.|
