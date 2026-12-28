# V065 · Độ đồng thuận theo cặp

**Loại phương pháp.** Pilot 300/252 sketch trên toàn gallery, seed 42. B đạt 70,206 và 65,963. So QprojSR −0,307 [−0,789 đến 0,134] và −0,440 [−1,279 đến 0,203]. Thắng 10/25 và 12/21 lớp. Bỏ từng lớp vẫn giảm. So CLIP gốc tăng 40,183 và 30,192. So V016 giảm 0,156 và 0,034. Chưa có lợi thế so với đối chứng tráo chuẩn. Không có lượt ảnh ngoài nguồn sau hạng 1000 vào top 200. So QprojSR, 4.117/4.026 và 2.728/2.963 lượt vào/ra top 200.

So V016, chênh lệch lặp sai lớp giữa nhóm ảnh đúng mới vào và nhóm giữ vị trí chỉ còn 0,49 và 1,52 điểm phần trăm. V062 có nhiều lượt thay đổi hơn. Để kiểm soát điều này, ở mỗi sketch giữ số lượt bằng mức nhỏ hơn giữa hai phương pháp trong từng nhóm ảnh sai mới vào, ảnh đúng mới vào và ảnh đúng còn giữ. Lấy kỳ vọng chính xác khi chọn đều độc lập giữa các sketch. Ảnh nguồn của truy vấn được loại khỏi hai nhóm đúng. Hậu kiểm trên cùng mẫu, dùng 10.000 lượt bootstrap ghép theo lớp sau tính xác suất. Chênh lệch V065 trừ V062 là −2,12 [−4,17 đến −0,18] và −4,37 [−9,13 đến −0,63]. Giảm lặp sai lớp chưa đủ để tăng mAP. Chưa xác lập novelty.

`research/visual2-pair-coherence`. [Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Điểm](results.csv) · [Chi phí](pilot1/cost.csv) · [Tần suất](recurrence.csv) · [Cùng số lượt](matched_volume.csv). Chạy `recurrence.py` và `matched_volume.py` sau `pilot_report.py V065`.
