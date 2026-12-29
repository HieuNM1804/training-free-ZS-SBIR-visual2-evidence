# V125 · Đối chứng cường độ từng head trên nguồn khác

**Loại Energy (B).** Pilot 300/252 sketch, 12 nguồn mỗi lớp, đủ gallery. Không trùng nguồn V124 trong mỗi split. Hai T4, train.ipynb offline, seed 42. TU khóa. Không xác lập novelty. CI95 ghép theo lớp 10.000 lần.

|Cấu hình|Ext‑1 @all|Ext‑2 @200|
|---|---:|---:|
|CLIP|31,399|38,540|
|FP|69,629|67,800|
|QprojSR|71,245|69,161|
|Chỉ sketch|71,551|69,587|
|Chỉ photo|71,726|69,989|
|Energy hai phía|71,868|70,191|
|RootB|71,611|70,212|
|Sum|71,354|70,352|

So CLIP tăng 40,469 và 31,651. So QprojSR tăng 0,623 [0,365 đến 0,896] và 1,030 [−0,002 đến 2,021]. So đối chứng cao nhất cùng mẫu, Ext‑1 hơn P 0,142 [−0,054 đến 0,323], thắng 17/25 lớp, bỏ lớp còn 0,104 đến 0,211. Ext‑2 kém Sum 0,161 [−1,303 đến 0,910], thắng 10/21, bỏ lớp −0,374 đến 0,185. Sum bình phương sau khi cộng, Energy cộng bình phương từng head. Khoảng tin cậy từng đối chiếu chưa hiệu chỉnh việc chọn hàng cao nhất.

So QprojSR, ngoài nguồn top 200 vào/ra 3.332/3.028 và 2.735/2.112. Cặp đồng thuận ngoài nguồn sửa/phá 5.245.668/3.484.629 và 2.554.904/3.050.089. Có 9/2.376 lượt kiểm đổi thứ tự khi hòa, sai lệch AP tối đa dưới 0,00009 điểm. Thời gian cả lô 241,86 và 189,23 giây.

[Kế hoạch](plan.md) · [Điểm](all_modes.csv) · [CI](band.csv) · [Theo lớp](contrast_class.csv) · [Các cặp](common.csv) · [Mã](pilot1/code.tgz)

## Lỗi theo nguồn ảnh

Trên pilot, nếu dùng nhãn để chọn riêng từng sketch trong 66 hàng, điểm đạt 76,544 và 82,940. Có 61/300 và 28/252 sketch có AP dưới 50 ở mọi hàng. Đây là giới hạn khi chỉ chọn một hàng đã có. [Mã](ceiling.py) · [Bảng](ceiling.csv) · [Cùng nguồn](sibling.csv).

Trên toàn tập dùng 10 hàng chung V114, ghép nguồn từ V022. Có 3.162 và 3.333 sketch dưới 50 ở cả 10 hàng. Một sketch Ext‑1 thiếu bản vẽ khác cùng nguồn. Loại chính sketch đang xét, tỷ lệ bản vẽ khác cũng dưới 50 là 43,73% và 47,22% khi cùng nguồn, 29,16% và 37,49% khi cùng lớp khác nguồn. Chênh lệch 14,57 [11,06 đến 18,43] và 9,73 [7,84 đến 12,38] điểm phần trăm. Dương ở 24/25 và 21/21 lớp, bỏ lớp còn 13,74–15,43 và 8,94–10,17. Mỗi sketch một trọng số. Đây là liên hệ hậu kiểm. [Mã](sibling_full.py) · [CI](sibling_full.csv).
