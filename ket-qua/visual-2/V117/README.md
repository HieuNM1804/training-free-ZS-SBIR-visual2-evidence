# V117 · Gộp đáp ứng thưa ở MLP11

**Loại.** Pilot 300 và 252 sketch, 12 mỗi lớp, đủ 17.100 và 12.552 photo. Hai T4 trên `train.ipynb`, chặn mạng, seed 42, TU khóa. Chưa xác lập tính mới.

|Phương pháp|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|V105|72,252|67,892|
|V107|71,586|68,030|
|Chỉ sketch so với FP|69,595|66,263|
|Chỉ photo so với FP|68,332|65,136|
|Sau chiếu|69,615|65,793|
|Tráo kênh|68,484|65,397|
|Khớp góc|69,328|65,625|
|Cả hai, trước chiếu|68,038|65,063|

B hơn CLIP 38,233 và 29,260 điểm. Ext‑1 P@100 76,530 và mAP@200 77,307. Ext‑2 P@200 61,145. So QprojSR, B mất 4,068 [2,585 đến 5,675] và 2,536 [0,428 đến 4,823]. So V105 ở Ext‑1 mất 4,213 [2,645 đến 6,008], thắng 4/25 lớp. So V107 ở Ext‑2 mất 2,967 [0,478 đến 5,788], thắng 4/21. Bỏ từng lớp vẫn mất ít nhất 3,644 và 2,047 điểm. Bootstrap ghép lớp 10.000 lần.

So QprojSR, ảnh đúng ngoài nguồn vào/ra top 200 là 9.025/11.343 và 6.031/7.700. Trong các cặp đồng thuận V114 ngoài nguồn, sửa/phá 9.263.639/35.406.126 và 4.974.891/27.067.981. 11.212/106.273 lượt ảnh đúng ngoài nguồn hạng 201–1.000 ở Ext‑1 rơi sâu hơn 1.000, mất 1,350 điểm APall. Nhóm ở lại khoảng này mất 1,525 điểm. Cả nhóm ban đầu mất 2,899 [1,996 đến 3,874].

## Kiểm tra

Mười mốc cùng mẫu khớp V114. Giới hạn tuyến tính p=1 sai khác tối đa 0,00055 điểm APall mỗi truy vấn so FP do thứ tự tính, ba chỉ số còn lại khớp. Trong 972 kiểm tra, hàng P của Ext‑2 (5-0) đổi hai vị trí trong top 512. Tập ảnh, điểm theo ID, thứ tự top 100 và top 200 cùng các chỉ số giữ nguyên. Chi phí trung vị 64,8 và 65,6 ms mỗi sketch cho 27 hàng. Không chỉnh số mũ tiếp. Phép thử sau cần phân biệt các ảnh bị rớt hạng với ảnh chỉ đổi chỗ trong nhóm bằng biên trước khi đổi cách đọc.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [SHA‑256](pilot1/receipt.sha256) · [Hạng và CI](band.csv) · [Từng phía](side_check.csv) · [Lỗi chung](common.csv) · [Độ nhạy](order.csv) · [Chi phí](pilot1/cost.csv)
