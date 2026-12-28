# V062 · Đồng thuận giữa các vùng trên photo

**Loại.** Mẫu 39, 300/252 sketch, đủ hai gallery, seed 42, hai T4 Kaggle qua train.ipynb. Đo 65,488 mAP@all Ext‑1 và 66,860 mAP@200 Ext‑2. So QprojSR −5,025 [−7,222 đến −2,941] và +0,457 [−2,752 đến +3,501]. Thắng 6/25 và 13/21 lớp. Bỏ lớp vẫn âm ở Ext‑1 và đổi dấu ở Ext‑2. So với CLIP gốc +35,464 và +31,089. Chưa xác lập tính mới hay ưu thế trên hai tập.

Trên Ext‑2 mAP@all giảm 2,146 điểm. P@200 chỉ tăng 0,002 điểm. Ngoài ảnh nguồn, 8.687 lượt vào và 8.684 lượt ra top 200. Từ sau 1.000 vào top 200 có 105 lượt và chiều ngược lại 140. Trên Ext‑1 các số này là 11.106, 12.081, 102 và 263. Tăng nhẹ trên mAP@200 chưa chứng minh thu hồi ảnh sâu. Không điều chỉnh c theo kết quả này.

Reverse nhân mọi điểm của một truy vấn theo cùng một hệ số dương. Sai số số thực làm chênh AP tối đa so V016 dưới 0,005 điểm, không thay số ảnh đúng top 200. Trong kiểm tra hoán vị, chỉ CP ở Ext‑2 có hai lần thay hạng đầu ra thô với chỉ số giữ nguyên. Mười mốc trùng từng sketch V046.

Nhánh `research/visual2-patch-coherence`. [Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Điểm](results.csv) · [Chi phí](pilot1/cost.csv). Chạy submit.py và fetch.py với cùng tên lô mới trong visual2. Bảng lô gốc dùng `python -B ket-qua/visual-2/pilot_report.py V062`.
