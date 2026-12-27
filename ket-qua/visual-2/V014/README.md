# V014 · Pilot trên toàn gallery

Loại. Cả B lẫn đối chứng chiếu theo hướng dịch vòng làm giảm mạnh AP. B so với Null có CI95 chứa 0 cả hai split. Không thể quy kết cho vị trí. Top 200 mất ròng 42.453 và 27.106 ảnh đúng. Lượt lấy kết quả đầu quá thời gian, đã đối chiếu done.json và lấy lại chính lô đó. Kiểm tra đường tính không chiếu và kích thước nhiễu tại đầu vào.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Chi phí](pilot1/cost.csv) · [Ví dụ](pilot1/examples.csv) · [Biên nhận](pilot1/receipt.sha256)

Nhánh `research/visual2-embedding`. Bảy mốc trùng với V003 trên từng ID đã đối chiếu. Chỉ số chính là mAP@all ở Ext‑1 và mAP@200 ở Ext‑2. CI bootstrap 10.000 lần theo lớp, seed 42. Cả hai tập đã dùng để phát triển. Chi phí tính cho toàn bộ các hàng cùng lượt, không suy thành độ trễ riêng của B. Ví dụ chọn hai cực trị sau khi chấm.

[Biên, ảnh nguồn, top 200 và phần AP mất](pilot1/diagnostics.csv). Các tệp triples.csv trong từng split dùng 16 cặp ngẫu nhiên ngoài nguồn mỗi sketch. Q và P so với FP. CQ và CP thay riêng từng phía so với CLS. Novelty chưa xác lập.

## Ext‑1 · 300 sketch · 25 lớp · 17100 photo

SR → B sửa 68,761,880 cặp, phá 1,299,235,025 cặp. Có 323 cặp hòa ít nhất một phía. Số truy vấn tăng, bằng, giảm lần lượt là [3, 0, 297].

|Cấu hình|AP toàn bảng|P@100|AP@200|P@200|CI95 chỉ số chính|
|---|---:|---:|---:|---:|---:|
|CLIP|30.8123|42.3167|43.1156|42.9750|[23.703, 38.222]|
|FP|70.7645|78.6500|79.0972|77.8400|[64.105, 77.165]|
|Qproj|71.4877|79.2233|79.7805|78.5667|[64.816, 77.804]|
|P01|71.6901|79.8333|80.4328|78.9650|[64.914, 78.090]|
|Psham|71.7127|79.5500|80.1136|78.6283|[64.767, 78.161]|
|SR|71.7766|79.5167|80.1064|78.6800|[64.884, 78.206]|
|IR|71.7671|79.4400|80.0971|78.7200|[64.863, 78.194]|
|B|7.6964|8.3200|9.5438|7.9250|[5.515, 11.031]|
|Q|9.6194|8.7267|10.3572|8.7500|[7.244, 12.216]|
|P|43.0117|68.8233|70.3724|63.5117|[36.218, 49.671]|
|CQ|8.6699|8.4400|10.0076|8.2683|[6.845, 10.730]|
|CP|26.4211|47.7367|49.9685|42.7033|[21.009, 31.962]|
|Null|7.6427|7.9667|9.0373|7.9367|[5.452, 11.212]|
|Angle|7.8834|8.0567|9.2038|7.9267|[5.431, 11.868]|
|Unscaled|7.7090|8.2400|9.4292|7.8267|[5.512, 11.098]|

|B trừ|Δ chính|CI95|Lớp thắng|Khoảng bỏ mỗi lớp|
|---|---:|---:|---:|---:|
|CLIP|-23.116|[-29.470, -16.994]|1|[-24.149, -21.348]|
|FP|-63.068|[-69.277, -56.640]|0|[-64.563, -61.902]|
|Qproj|-63.791|[-69.943, -57.429]|0|[-65.415, -62.656]|
|P01|-63.994|[-70.321, -57.512]|0|[-65.622, -62.854]|
|Psham|-64.016|[-70.368, -57.393]|0|[-65.719, -62.884]|
|SR|-64.080|[-70.420, -57.490]|0|[-65.780, -62.949]|
|IR|-64.071|[-70.422, -57.482]|0|[-65.774, -62.939]|
|Q|-1.923|[-3.783, +0.259]|5|[-2.680, -1.583]|
|P|-35.315|[-42.365, -28.278]|0|[-36.744, -33.798]|
|CQ|-0.973|[-2.426, +0.900]|6|[-1.684, -0.647]|
|CP|-18.725|[-24.022, -13.389]|2|[-19.708, -17.540]|
|Null|+0.054|[-0.614, +0.692]|13|[-0.083, +0.228]|
|Angle|-0.187|[-0.984, +0.383]|11|[-0.276, +0.120]|
|Unscaled|-0.013|[-0.122, +0.099]|12|[-0.053, +0.018]|

[Theo lớp](pilot1/split1/classes.csv) · [Bỏ từng lớp](pilot1/split1/leave.csv) · [Cách ly](pilot1/split1/proof/result.json) · [Theo truy vấn](pilot1/split1/00300.npz)

## Ext‑2 · 252 sketch · 21 lớp · 12552 photo

SR → B sửa 48,194,079 cặp, phá 639,569,320 cặp. Có 168 cặp hòa ít nhất một phía. Số truy vấn tăng, bằng, giảm lần lượt là [15, 3, 234].

|Cấu hình|AP toàn bảng|P@100|AP@200|P@200|CI95 chỉ số chính|
|---|---:|---:|---:|---:|---:|
|CLIP|25.2612|36.8571|38.6187|34.8016|[29.716, 47.577]|
|FP|56.7799|64.0873|65.1886|62.2143|[56.588, 73.452]|
|Qproj|57.5187|64.6032|65.9375|62.9405|[57.290, 74.184]|
|P01|57.6739|64.7857|66.2639|63.2381|[57.906, 74.393]|
|Psham|57.6031|64.9484|66.3425|63.3175|[58.412, 74.031]|
|SR|57.5844|64.8373|66.2197|63.2103|[58.212, 74.016]|
|IR|57.5553|64.7540|66.2394|63.1925|[58.232, 74.049]|
|B|9.3151|9.9762|11.3605|9.4286|[6.136, 17.974]|
|Q|10.3797|9.4524|10.4249|9.3413|[5.814, 15.488]|
|P|38.3015|53.7540|55.5080|50.2500|[47.310, 63.885]|
|CQ|9.8585|9.3095|10.4638|8.9861|[5.917, 15.561]|
|CP|24.7817|39.6825|41.9001|35.9901|[34.467, 49.279]|
|Null|9.7638|10.4286|12.2223|10.2897|[5.784, 20.638]|
|Angle|10.1151|10.8651|12.4053|10.5516|[5.946, 21.024]|
|Unscaled|9.3613|9.8135|11.1431|9.3492|[5.918, 17.819]|

|B trừ|Δ chính|CI95|Lớp thắng|Khoảng bỏ mỗi lớp|
|---|---:|---:|---:|---:|
|CLIP|-27.258|[-35.884, -19.043]|1|[-28.667, -25.207]|
|FP|-53.828|[-62.942, -44.643]|0|[-55.543, -52.048]|
|Qproj|-54.577|[-63.733, -45.218]|0|[-56.550, -52.821]|
|P01|-54.903|[-64.119, -45.579]|0|[-56.597, -53.092]|
|Psham|-54.982|[-63.919, -45.844]|0|[-56.680, -53.198]|
|SR|-54.859|[-63.849, -45.678]|0|[-56.552, -53.064]|
|IR|-54.879|[-63.885, -45.673]|0|[-56.563, -53.079]|
|Q|+0.936|[-3.762, +5.545]|13|[-0.349, +2.274]|
|P|-44.147|[-53.276, -35.040]|0|[-46.021, -42.424]|
|CQ|+0.897|[-2.678, +4.487]|9|[+0.107, +1.747]|
|CP|-30.540|[-38.452, -22.648]|1|[-32.326, -29.070]|
|Null|-0.862|[-4.067, +2.681]|11|[-2.041, -0.012]|
|Angle|-1.045|[-3.966, +1.738]|11|[-1.828, -0.053]|
|Unscaled|+0.217|[-0.108, +0.586]|14|[+0.092, +0.299]|

[Theo lớp](pilot1/split2/classes.csv) · [Bỏ từng lớp](pilot1/split2/leave.csv) · [Cách ly](pilot1/split2/proof/result.json) · [Theo truy vấn](pilot1/split2/00252.npz)

## Sai khác thứ hạng khi đổi gallery

Ext‑2 3-0.json Null Δmax=0.0 {'topk': {'100': {'positions': 0, 'entered': [], 'left': []}, '200': {'positions': 0, 'entered': [], 'left': []}, '512': {'positions': 2, 'entered': [], 'left': []}}, 'metrics_delta': [0.0, 0.0, 0.0, 0.0], 'exact': False}
Ext‑2 5-0.json Null Δmax=0.0 {'topk': {'100': {'positions': 0, 'entered': [], 'left': []}, '200': {'positions': 0, 'entered': [], 'left': []}, '512': {'positions': 2, 'entered': [], 'left': []}}, 'metrics_delta': [0.0, 0.0, 0.0, 0.0], 'exact': False}

## Kiểm tra lại đường tính

Trên 512 photo và hai sketch kiểm tra của mỗi split, bỏ chiếu và truyền nguyên nội dung vào đường tính V014 cho kết quả bằng FP từng bit. Đối chiếu lại 9 bảng điểm mỗi split với lượt gốc cho kết quả trùng khớp. Cả 12 tiến trình kiểm tra đều từ chối gói hai sketch. Ext‑2 còn đổi chỗ hai phần tử bằng điểm của Null trong hai lần hoán vị, không làm đổi các chỉ số. [Biên nhận](control/identity1/inspect-1798362164372004100.json) · [Mã chạy](control/identity1/code.tgz).
