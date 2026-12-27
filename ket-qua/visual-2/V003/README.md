# V003 · Tái lập toàn tập

Giữ SR và Psham làm mốc thăm dò. Chênh lệch giữa hai cách đọc có CI chứa 0. Tái lập bảy hàng, không đề xuất cơ chế mới. V004 kiểm tra ảnh hưởng của từng patch.

[Kế hoạch](plan.md) · [Mã](full1/code.tgz) · [Chi phí](full1/cost.csv) · [Ví dụ](full1/examples.csv) · [Biên nhận](full1/receipt.sha256)

Nhánh `research/visual2-reference`. Bảy mốc trùng với V003 trên từng ID đã đối chiếu. Chỉ số chính là mAP@all ở Ext‑1 và mAP@200 ở Ext‑2. CI bootstrap 10.000 lần theo lớp, seed 42. Cả hai tập đã dùng để phát triển. Chi phí tính cho toàn bộ các hàng cùng lượt, không suy thành độ trễ riêng của B. Ví dụ chọn hai cực trị sau khi chấm.

## Ext‑1 · 14179 sketch · 25 lớp · 17100 photo

CLIP → SR sửa 27,132,101,776 cặp, phá 3,169,797,672 cặp. Có 26,997 cặp hòa ít nhất một phía. Số truy vấn tăng, bằng, giảm lần lượt là [13661, 0, 518].

|Cấu hình|AP toàn bảng|P@100|AP@200|P@200|CI95 chỉ số chính|
|---|---:|---:|---:|---:|---:|
|CLIP|30.1607|41.4144|42.3407|41.9061|[23.737, 36.757]|
|FP|69.1590|76.8542|77.4215|75.9194|[63.843, 74.402]|
|Qproj|70.1856|77.7676|78.3249|76.8985|[64.873, 75.324]|
|P01|70.3262|78.1375|78.6779|77.2318|[64.957, 75.523]|
|Psham|70.3526|77.9253|78.4948|77.0130|[65.030, 75.544]|
|SR|70.4133|77.9417|78.5040|77.0453|[65.120, 75.590]|
|IR|70.4053|77.9527|78.5178|77.0536|[65.107, 75.580]|

|SR trừ|Δ chính|CI95|Lớp thắng|Khoảng bỏ mỗi lớp|
|---|---:|---:|---:|---:|
|CLIP|+40.253|[+35.467, +45.254]|25|[+39.237, +41.327]|
|FP|+1.254|[+0.586, +1.930]|19|[+1.048, +1.401]|
|Qproj|+0.228|[-0.460, +0.889]|14|[+0.100, +0.382]|
|P01|+0.087|[-0.372, +0.592]|12|[-0.054, +0.180]|
|Psham|+0.061|[-0.025, +0.148]|16|[+0.041, +0.081]|
|IR|+0.008|[-0.045, +0.051]|16|[+0.001, +0.026]|

[Theo lớp](full1/split1/classes.csv) · [Bỏ từng lớp](full1/split1/leave.csv) · [Cách ly](full1/split1/proof/result.json) · [Theo truy vấn](full1/split1/14179.npz)

## Ext‑2 · 12694 sketch · 21 lớp · 12552 photo

CLIP → SR sửa 16,558,941,175 cặp, phá 2,601,658,780 cặp. Có 17,591 cặp hòa ít nhất một phía. Số truy vấn tăng, bằng, giảm lần lượt là [10949, 181, 1564].

|Cấu hình|AP toàn bảng|P@100|AP@200|P@200|CI95 chỉ số chính|
|---|---:|---:|---:|---:|---:|
|CLIP|24.7020|34.5893|36.1764|33.6572|[27.845, 44.792]|
|FP|56.2934|63.3772|64.6915|61.5314|[57.355, 71.687]|
|Qproj|57.2931|64.2178|65.5044|62.4603|[57.934, 72.623]|
|P01|57.7484|64.8700|66.1566|63.1892|[59.100, 73.030]|
|Psham|57.5787|64.9596|66.2345|63.2236|[59.511, 72.732]|
|SR|57.5742|64.8283|66.1201|63.1121|[59.305, 72.727]|
|IR|57.5392|64.8145|66.0901|63.0858|[59.256, 72.700]|

|SR trừ|Δ chính|CI95|Lớp thắng|Khoảng bỏ mỗi lớp|
|---|---:|---:|---:|---:|
|CLIP|+29.944|[+22.896, +36.641]|20|[+28.892, +31.664]|
|FP|+1.429|[+0.313, +2.754]|15|[+0.899, +1.609]|
|Qproj|+0.616|[-0.883, +2.064]|12|[+0.255, +0.919]|
|P01|-0.036|[-0.689, +0.799]|8|[-0.337, +0.072]|
|Psham|-0.114|[-0.454, +0.107]|14|[-0.145, +0.037]|
|IR|+0.030|[-0.046, +0.111]|12|[+0.012, +0.048]|

[Theo lớp](full1/split2/classes.csv) · [Bỏ từng lớp](full1/split2/leave.csv) · [Cách ly](full1/split2/proof/result.json) · [Theo truy vấn](full1/split2/12694.npz)

## Sai khác thứ hạng khi đổi gallery

Không ghi nhận trên mẫu kiểm tra 512 photo.