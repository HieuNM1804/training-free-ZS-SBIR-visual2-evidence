# V116 · Tách độ lớn và hướng giữa các patch

**Loại cả hai can thiệp.** Cùng mẫu với V115, 300 sketch Ext‑1 và 252 sketch Ext‑2, 12 mỗi lớp, toàn bộ 17.100 và 12.552 photo. CLIP ViT‑B/32 đóng băng, offline trên `train.ipynb`, hai T4, seed 42. TU khóa. Chưa có căn cứ cho đóng góp mới.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|
|V105|72,252|67,892|
|V107|71,586|68,030|
|Full, V115|5,501|5,666|
|B, giữ chuẩn|5,380|5,605|
|Radius, giữ hướng|6,020|8,515|
|Chỉ photo, giữ chuẩn|4,802|10,627|
|Cả hai, giữ chuẩn|5,394|6,893|

Chuẩn là chuẩn Frobenius chung sau khi trừ trung bình của 49 patch, không phải chuẩn từng vector. B chỉ đổi sketch. So CLIP, B mất 24,425 và 30,198 điểm. So QprojSR mất 66,726 [58,904 đến 73,962] và 61,994 [52,217 đến 71,067]. B không thắng lớp nào. Bỏ lần lượt từng lớp vẫn mất ít nhất 65,557 và 60,497 điểm. P@100 và mAP@200 Ext‑1 của B là 4,130 và 4,887. P@200 Ext‑2 là 4,909.

B trừ Radius bằng −0,640 [−3,350 đến 2,296] và −2,910 [−10,731 đến 5,359]. B thấp hơn mốc phục hồi một nửa 33,423 và 31,027 điểm, cả hai CI95 loại 0. Bootstrap ghép theo lớp 10.000 lần. Không xác lập nguyên nhân chi phối. Full khớp V115 từng sketch về điểm, số ảnh đúng, biên và hạng nguồn.

Theo thứ tự KD, so QprojSR, B đưa 2.203 và 1.774 ảnh đúng ngoài nguồn vào top 200, đẩy 47.140 và 31.702 ra. Ảnh nguồn vào/ra là 0/122 và 3/91. Trong các cặp đồng thuận ngoài nguồn của V114, B sửa 59.683.514 và 29.013.865 lượt, phá 1.546.459.168 và 769.716.588 lượt.

[Đề cương](plan.md) · [Mã](../../../.method-worktrees/visual2-patch-radius/visual2/image/experiments/one_sketch/paths.py) · [Kiểm thử biến đổi](test_radius.py) · [Phân tích](factorial.py) · [Kiểm thử phân tích](test_factorial.py)

## Đo trên CLIP sau pilot

Trong top 200, hai sketch khác lớp có trung bình 125,58 và 140,06 ảnh chung với B. QprojSR có 1,33 và 3,77. Ở 972 kiểm tra thứ tự, chỉ Reverse của Ext‑2 khi đảo gallery thay hai vị trí trong top 512. Cùng điểm theo ID, top 100, top 200 và cả bốn chỉ số.

Chạy `python -IBu trace.py 1` và `python -IBu trace.py 2` từ thư mục trace01 trên hai T4 riêng. V115 tăng chuẩn giữa patch sau block đầu theo trung vị 23,46 và 24,19 lần. Có 297/300 và 245/252 sketch tăng hơn 10 lần. Cosine âm ở 299/300 và 251/252. Khi khôi phục từ chính tensor gốc, sai số tỉ lệ chuẩn dưới 3×10⁻⁷ qua 11 block. Cả hai thay đổi riêng lẻ đều làm mất khả năng phân biệt. Dừng chỉnh QuickGELU. Bước tiếp là kiểm tra tín hiệu phân biệt có sẵn trong patch cuối dưới ràng buộc không thay đổi encoder.

[Trace](trace.py) · [Ext‑1](trace01/layers1.csv) · [Ext‑2](trace01/layers2.csv). Mỗi hàng gồm chỉ số sketch, bảy tỉ số và cosine theo biến row trong mã, rồi 11 block × 4 nhánh (Full, B, Radius, khôi phục) × 3 số (cosine CLS, cosine patch đã trừ trung bình, tỉ số chuẩn patch). Đo sau pilot, không dùng làm đầu vào truy hồi.

[Bảng điểm](results.csv) · [Hiệu ghép](factorial.csv) · [Lỗi](common.csv) · [Giao top 200](class_pairs.csv) · [Thứ tự](order.csv) · [Chi phí](pilot1/cost.csv) · [Mã và cấu hình](pilot1/code.tgz) · [SHA‑256](pilot1/receipt.sha256)
