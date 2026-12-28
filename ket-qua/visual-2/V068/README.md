# V068 · Loại can thiệp query ở block 10

Pilot 300 và 252 sketch, đủ gallery. B đạt 68,731 mAP@all và 64,360 mAP@200, hơn CLIP 38,708 và 28,589. So FP là −0,089 [−0,335 đến +0,140] và +0,190 [−0,050 đến +0,413]. So QprojSR là −1,781 [−3,229 đến −0,354] và −2,043 [−3,944 đến −0,150]. Đổi riêng sketch cho 68,756 và 64,294, riêng photo 68,811 và 64,249. Can thiệp chỉ key đạt 68,804 và 64,093, chỉ value 68,723 và 64,402. Chưa vượt đối chứng khớp góc. Đổi query ở block 11 cho đúng điểm FP.

So FP, ảnh đúng ngoài nguồn vào/ra top 200 là 1.314/1.358 và 974/866 lượt. Cặp sửa/hỏng là 7.978.660/8.653.093 và 4.675.152/6.306.949. Không tiếp tục điều chỉnh block 10. Hai T4 xử lý lần lượt sau V067 trên từng GPU, 21 cấu hình. Seed 42, 10.000 bootstrap lớp. TU khóa.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm tra](test_relay.py) · [Chi phí](pilot1/cost.csv) · [Lỗi](pilot1/examples.csv) · [Bảng điểm](results.csv) · [Biên nhận](pilot1/receipt.sha256)
