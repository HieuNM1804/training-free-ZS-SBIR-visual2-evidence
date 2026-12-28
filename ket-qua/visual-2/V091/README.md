# V091 · Đóng góp của từng thành phần trong MLP10

**Loại phương án truy hồi.** Pilot mẫu 39, 300 và 252 sketch, 17.100 và 12.552 photo, 2 T4 trên train.ipynb, seed 42. TU khóa. V090 và V091 khớp từng ID, nhãn, chỉ số của 11 đối chứng và số đo ghép của 22 bước.

|Góc tới hướng chung|Hướng tiếp tuyến|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---|---:|---:|
|Trước|Trước, qua phép quay V090|54,168|53,343|
|Trước|Sau, B|69,353|65,681|
|Sau|Trước, Equal|58,570|56,766|
|Sau|Sau, QprojSR|70,513|66,403|

Dùng chung hướng trung bình sau MLP10, tâm và chuẩn từng patch sau MLP10. Trước và sau chỉ hai thành phần góc riêng. Hiệu B trừ Equal đạt +10,783 [6,363 đến 15,045] và +8,915 [4,759 đến 13,405]. Thắng 20/25 và 16/21 lớp. Bỏ lần lượt từng lớp còn +10,092 đến +11,866 và +7,616 đến +9,639. Khi giữ góc sau, khôi phục hướng tiếp tuyến thật tăng 11,943 và 9,637. Tương tác −3,243 và −2,701. Phép tách này phụ thuộc lựa chọn trục và cách vận chuyển hướng. Chưa xác nhận tính mới hay cải thiện trước đối chứng mạnh.

B hơn CLIP 39,330 và 29,910, kém QprojSR 1,159 [hiệu −1,903 đến −0,470] và 0,722 [−1,505 đến +0,077]. So QprojSham −1,084 và −0,835. Chỉ sửa photo đạt 69,682 và 66,078. Sửa cả hai đạt 68,405 và 65,286. Bootstrap ghép 10.000 lần theo lớp. So QprojSR, top 200 ngoài nguồn vào/ra 2.692/3.513 và 1.987/2.419. Số cặp sửa/hỏng 13.397.702/28.706.112 và 10.837.692/13.821.902. Khớp 756/756 kiểm tra thứ tự. [V092](../V092/README.md) lặp lại mức chênh trên nguồn khác nhưng bác bỏ ưu thế của hướng tiếp tuyến khi ghép độ dịch chuyển ở từng patch.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_polar.py) · [Hiệu ghép](factors.csv) · [Tính lại](factors.py) · [Thứ tự](order.csv) · [Phân rã APall](rank_cost.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
