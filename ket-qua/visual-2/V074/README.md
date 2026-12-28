# V074 · Hiệu kích hoạt ẩn MLP cuối

Loại trên mẫu 300/252 sketch, toàn gallery. B đạt 58,492 mAP@all và 54,362 mAP@200, hơn CLIP 28,469 và 18,590. So FP giảm 10,327 và 9,809. So QprojSR giảm 12,020 [−16,855 đến −7,693] và 12,042 [−17,286 đến −7,633], chỉ thắng 2/25 và 1/21 lớp. Ảnh đúng ngoài nguồn vào/ra top 200 là 12.831/20.865 và 8.981/15.263. Cặp ngoài nguồn sửa/hỏng là 64.929.694/191.725.740 và 44.194.299/108.891.734.

Đối chứng Amplitude hơn B 4,909 [2,567 đến 7,420] và 5,470 [3,030 đến 7,897] nhưng kém FP 5,418 và 4,338. Cổng không giúp cả hai split. Dừng thay đầu ra bằng đáp ứng ẩn độc lập. Tìm tín hiệu bổ sung ở cách dựng token.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm tra](test_hidden.py) · [Chi phí](pilot1/cost.csv) · [Ví dụ](pilot1/examples.csv) · [Biên nhận](pilot1/receipt.sha256)
