# V071 · Loại moment bậc hai của vùng

Mẫu phát triển 300/252 sketch, toàn gallery, seed 42. B đạt 70,788 mAP@all Ext‑1, 78,679 mAP@200, 78,110 P@100. Ext‑2 đạt 65,170 mAP@200 và 62,504 P@200. So CLIP tăng 40,764 và 29,399. So QprojSR, CI95 ghép lớp 10.000 lần cho +0,275 [−0,470 đến +1,037], 13/25 lớp, và −1,233 [−2,452 đến −0,168], 6/21 lớp. Bỏ lần lượt từng lớp cho +0,086 tới +0,406 và −1,455 tới −0,799. So QprojSham là +0,350 và −1,346. So Null là +0,226 và −0,130. Không có bằng chứng đủ mạnh để giữ cơ chế.

So QprojSR sửa/hỏng 26.987.183/24.675.420 và 18.490.619/14.075.094 cặp ngoài nguồn. Vào/ra top 200 là 4.429/4.450 và 2.885/3.452 lượt đúng ngoài nguồn, 8/11 và 5/8 lượt nguồn. Cả hai split không có lượt ngoài nguồn từ sau 1.000 lên top 200. Trên Ext‑2, chỉ nhóm vẫn sau 1.000 đã sửa ròng 5.069.299 cặp, nhiều hơn tổng tăng ròng. Không lấy số cặp sâu làm đại diện AP@200.

[Phương pháp](plan.md) · [Mã](pilot1/code.tgz) · [Chi phí](pilot1/cost.csv) · [Ví dụ](pilot1/examples.csv) · [Theo hạng](depth.csv) · [Kiểm tra](test_support.py) · [Biên nhận](pilot1/receipt.sha256)
