# V022 · V016 trên toàn bộ hai split Sketchy

B là đối chứng V016 với Qproj bên sketch và P01 bên photo. Đo lại để xác định mốc toàn tập. Không nhận đóng góp mới.

[Kế hoạch](plan.md) · [Mã](full1/code.tgz) · [Chi phí](full1/cost.csv) · [Ví dụ](full1/examples.csv) · [Biên nhận](full1/receipt.sha256)

Nhánh `research/visual2-full-asymmetry`. Bảy mốc trùng với V003 trên từng ID đã đối chiếu. Chỉ số chính là mAP@all ở Ext‑1 và mAP@200 ở Ext‑2. CI bootstrap 10.000 lần theo lớp, seed 42. Cả hai tập đã dùng để phát triển. Chi phí tính cho toàn bộ các hàng cùng lượt, không suy thành độ trễ riêng của B. Ví dụ chọn hai cực trị sau khi chấm.

[Biên, ảnh nguồn, top 200 và phần AP mất](full1/diagnostics.csv). Các tệp triples.csv trong từng split dùng 16 cặp ngẫu nhiên ngoài nguồn mỗi sketch. Q và P so với FP. CQ và CP thay riêng từng phía so với CLS. Novelty chưa xác lập.

## Ext‑1 · 14179 sketch · 25 lớp · 17100 photo

SR → B sửa 1,172,647,393 cặp, phá 1,180,947,908 cặp. Có 3,640 cặp hòa ít nhất một phía. Số truy vấn tăng, bằng, giảm lần lượt là [7146, 1, 7032].

|Cấu hình|AP toàn bảng|P@100|AP@200|P@200|CI95 chỉ số chính|
|---|---:|---:|---:|---:|---:|
|CLIP|30.1607|41.4144|42.3407|41.9061|[23.737, 36.757]|
|FP|69.1590|76.8542|77.4215|75.9194|[63.843, 74.402]|
|Qproj|70.1856|77.7676|78.3249|76.8985|[64.873, 75.324]|
|P01|70.3262|78.1375|78.6779|77.2318|[64.957, 75.523]|
|Psham|70.3526|77.9253|78.4948|77.0130|[65.030, 75.544]|
|SR|70.4133|77.9417|78.5040|77.0453|[65.120, 75.590]|
|IR|70.4053|77.9527|78.5178|77.0536|[65.107, 75.580]|
|B|71.0416|78.8759|79.4414|77.9971|[65.550, 76.318]|
|Q|70.1856|77.7676|78.3249|76.8985|[64.873, 75.324]|
|P|70.3262|78.1375|78.6779|77.2318|[64.957, 75.523]|
|CQ|65.6990|74.9402|75.8387|73.4101|[59.607, 71.558]|
|CP|50.2020|63.0750|63.5524|61.5563|[42.542, 57.783]|
|QrotP01|70.1611|78.1070|78.6585|77.1765|[64.674, 75.492]|
|QprojSR|71.2054|78.8280|79.3943|77.9669|[65.793, 76.386]|
|QprojSham|71.1419|78.8354|79.3993|77.9563|[65.710, 76.338]|

|B trừ|Δ chính|CI95|Lớp thắng|Khoảng bỏ mỗi lớp|
|---|---:|---:|---:|---:|
|CLIP|+40.881|[+35.953, +45.982]|25|[+39.819, +41.922]|
|FP|+1.883|[+0.727, +3.136]|19|[+1.485, +2.126]|
|Qproj|+0.856|[+0.198, +1.548]|19|[+0.658, +1.000]|
|P01|+0.715|[+0.022, +1.492]|14|[+0.463, +0.848]|
|Psham|+0.689|[-0.287, +1.778]|13|[+0.344, +0.903]|
|SR|+0.628|[-0.319, +1.666]|13|[+0.301, +0.842]|
|IR|+0.636|[-0.292, +1.669]|14|[+0.301, +0.845]|
|Q|+0.856|[+0.198, +1.548]|19|[+0.658, +1.000]|
|P|+0.715|[+0.022, +1.492]|14|[+0.463, +0.848]|
|CQ|+5.343|[+2.838, +7.926]|21|[+4.644, +5.822]|
|CP|+20.840|[+15.769, +26.210]|25|[+19.394, +21.760]|
|QrotP01|+0.880|[+0.157, +1.672]|17|[+0.649, +1.015]|
|QprojSR|-0.164|[-0.593, +0.202]|12|[-0.220, -0.023]|
|QprojSham|-0.100|[-0.539, +0.300]|13|[-0.175, +0.034]|

[Theo lớp](full1/split1/classes.csv) · [Bỏ từng lớp](full1/split1/leave.csv) · [Cách ly](full1/split1/proof/result.json) · [Theo truy vấn](full1/split1/14179.npz)

## Ext‑2 · 12694 sketch · 21 lớp · 12552 photo

SR → B sửa 774,706,070 cặp, phá 921,919,680 cặp. Có 2,999 cặp hòa ít nhất một phía. Số truy vấn tăng, bằng, giảm lần lượt là [6136, 2332, 4226].

|Cấu hình|AP toàn bảng|P@100|AP@200|P@200|CI95 chỉ số chính|
|---|---:|---:|---:|---:|---:|
|CLIP|24.7020|34.5893|36.1764|33.6572|[27.845, 44.792]|
|FP|56.2934|63.3772|64.6915|61.5314|[57.355, 71.687]|
|Qproj|57.2931|64.2178|65.5044|62.4603|[57.934, 72.623]|
|P01|57.7484|64.8700|66.1566|63.1892|[59.100, 73.030]|
|Psham|57.5787|64.9596|66.2345|63.2236|[59.511, 72.732]|
|SR|57.5742|64.8283|66.1201|63.1121|[59.305, 72.727]|
|IR|57.5392|64.8145|66.0901|63.0858|[59.256, 72.700]|
|B|58.3970|65.4612|66.6886|63.7536|[59.433, 73.695]|
|Q|57.2931|64.2178|65.5044|62.4603|[57.934, 72.623]|
|P|57.7484|64.8700|66.1566|63.1892|[59.100, 73.030]|
|CQ|54.1772|62.4455|63.6529|60.3297|[56.944, 70.441]|
|CP|41.1123|51.2491|51.7434|49.3922|[43.758, 59.912]|
|QrotP01|57.3526|64.6031|65.9061|62.8612|[58.725, 72.845]|
|QprojSR|58.3982|65.5233|66.7591|63.8474|[59.635, 73.581]|
|QprojSham|58.4165|65.6581|66.8764|63.9670|[59.790, 73.650]|

|B trừ|Δ chính|CI95|Lớp thắng|Khoảng bỏ mỗi lớp|
|---|---:|---:|---:|---:|
|CLIP|+30.512|[+23.025, +37.650]|19|[+29.366, +32.341]|
|FP|+1.997|[+0.175, +3.898]|15|[+1.417, +2.372]|
|Qproj|+1.184|[-0.056, +2.444]|14|[+0.772, +1.473]|
|P01|+0.532|[-0.635, +1.692]|13|[+0.245, +0.833]|
|Psham|+0.454|[-0.940, +1.864]|12|[+0.064, +0.717]|
|SR|+0.569|[-0.798, +1.940]|14|[+0.197, +0.842]|
|IR|+0.599|[-0.749, +1.960]|13|[+0.226, +0.870]|
|Q|+1.184|[-0.056, +2.444]|14|[+0.772, +1.473]|
|P|+0.532|[-0.635, +1.692]|13|[+0.245, +0.833]|
|CQ|+3.036|[-0.311, +6.385]|14|[+2.266, +4.089]|
|CP|+14.945|[+8.237, +21.637]|18|[+13.324, +16.701]|
|QrotP01|+0.782|[-0.553, +2.108]|14|[+0.474, +1.165]|
|QprojSR|-0.070|[-0.791, +0.505]|13|[-0.192, +0.192]|
|QprojSham|-0.188|[-1.033, +0.554]|13|[-0.337, +0.067]|

[Theo lớp](full1/split2/classes.csv) · [Bỏ từng lớp](full1/split2/leave.csv) · [Cách ly](full1/split2/proof/result.json) · [Theo truy vấn](full1/split2/12694.npz)

## Sai khác thứ hạng khi đổi gallery

Không ghi nhận trên mẫu kiểm tra 512 photo.

## Quyết định và hậu kiểm

Giữ B làm đối chứng, chưa đủ tiêu chí cơ chế mới. Trên Ext‑1, số cặp đảo sai nhiều hơn số sửa đúng, nhưng các cặp sửa đúng có trọng số AP cao hơn. Chênh lệch hai khối lượng là +0,922 điểm. Thay đổi trọng số các cặp còn sai cùng phần hòa đóng góp −0,294, tổng +0,628. Chỉ phân rã AP toàn bảng. [Phép tính](analysis_full.py) · [CI theo lớp](analysis_full.csv).

Khi cả 15 hàng đều dưới 50 AP, xác suất bản vẽ khác cùng nguồn cũng thuộc nhóm này cao hơn bản vẽ khác nguồn cùng lớp 14,58 điểm phần trăm ở Ext‑1 và 10,37 ở Ext‑2. Nếu chỉ chọn nhóm bằng CLIP gốc dưới 50 AP, chênh lệch còn 2,14 và 2,79. Loại đúng một truy vấn không có bản vẽ cùng nguồn khỏi so sánh này. Điểm chính dùng đủ mọi truy vấn. Đây là tương quan hậu kiểm. [Mã](source_repeat.py) · [Theo nhóm](source_repeat.csv) · [Theo lớp](source_class.csv).

## Ảnh nguồn trong top 200

[Chương trình](source_recall.py) · [Dữ liệu](source_recall.csv). V016 còn tìm được ảnh nguồn ở top 200 cho 495/3.212 sketch khó ở Ext‑1 và 380/3.047 ở Ext‑2. Khi đó mAP chính vẫn chỉ đạt 29,131 và 24,696. Độ chênh cosine giữa các ảnh đúng ngoài nguồn và ảnh sai là 0,167 và 0,151. Ở các sketch ngoài nhóm khó có nguồn trong top 200, độ chênh là 0,385 và 0,337. Nhóm khó có cả 15 AP chính dưới 50. Cách chia này chọn theo kết quả, chỉ dùng để mô tả.
