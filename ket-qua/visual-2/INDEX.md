# Nhật ký visual‑2

Cập nhật 29/12/2026. [V067–V080](STATUS-V080.md) · [Lô V058–V066](STATUS-V066.md) · [Kết quả tới V057](STATUS-V052.md) · [Pilot V047](V047/README.md) · [Báo cáo V046](STATUS-V046.md) · [Báo cáo V038](STATUS-V038.md) · [Tiến độ V031](STATUS-V031.md) · [Tiến độ V030](STATUS-V030.md) · [Tiến độ V029](STATUS-V029.md) · [Tiến độ V028](STATUS-V028.md) · [Tiến độ V026](STATUS-V026.md). [Giao thức](GOAL-visual.md) · [Lịch sử Sketchy](history.csv). Các worktree `visual2-*` cùng xuất phát từ P120 `7ee6c8f5203f671a52f20676eb41a09d3bffa725`, nhánh tương ứng `research/visual2-*`. Không dùng checkout chung để chạy. Khóa TU. Từ V058 chỉ dùng `train.ipynb`. Lần chạy mới phải dùng tên chưa tồn tại. Chưa có ứng viên đủ điều kiện.

|Mã và kế hoạch|Nhánh|Quyết định và bước tiếp|
|---|---|---|
|[V125](V125/README.md)|visual2-head-energy|Pilot 71,868 / 70,191. [CI](V125/band.csv)|
|[V124](V124/README.md)|visual2-query-agreement|Pilot 70,849 / 67,800. [CI](V124/contrast.csv)|
|[V123](V123/README.md)|visual2-power-match|Pilot 70,712 / 68,140. [CI](V123/power.csv)|
|[V122](V122/README.md)|visual2-common-scale|Pilot 65,749 / 65,533. [CI](V122/matching.csv)|
|[V121](V121/README.md)|visual2-residual-factor|Pilot 67,134 / 64,875. [CI](V121/factor.csv)|
|[V120](V120/README.md)|visual2-cls-edge|Pilot 72,104 / 67,618. [CI](V120/band.csv)|
|[V119](V119/README.md)|visual2-mean-write|Pilot 72,150 / 67,649. [CI](V119/band.csv)|
|[V118](V118/README.md)|visual2-head-mass|Pilot 68,941 / 66,386. [CI](V118/band.csv)|
|[V117](V117/README.md)|visual2-neuron-pool|Pilot 68,038 / 65,063. Loại GeM MLP11. [CI](V117/band.csv)|
|[V116](V116/README.md)|visual2-patch-radius|Loại. Pilot giữ chuẩn 5,380 / 5,605 và giữ hướng 6,020 / 8,515. Full tái lập V115. Đo lại trên 552 sketch.|
|[V001](V001/README.md)|visual2-context|Loại. B kém SR 6,47 và 5,72 điểm trên hai mẫu. Điểm âm tăng nhiều hơn dương. Kiểm tra đường kênh riêng ở V002. [Lô](V001/pilot1/launch.json)|
|[V002](V002/README.md)|visual2-neuron|Loại. B kém SR 0,94 và 0,99 điểm trên hai mẫu khác V001. Chuyển sang xác minh số đo toàn tập. [Lô](V002/pilot1/launch.json)|
|[V003](V003/plan.md)|visual2-reference|[Đã tái lập 7 mốc](V003/README.md). SR 70,4133 và 66,1201. Psham 70,3526 và 66,2345. Không chênh rõ. [Biên nhận](V003/full1/receipt.sha256).|
|[V004](V004/README.md)|visual2-influence|Loại. B kém SR 4,17 và 2,50 điểm. Mẫu thứ ba. [Sửa số học](V004/amendment.md) trước pilot2. Giữ đủ lô ở pilot2. Chuyển sang kiểm tra hình học đầu đọc.|
|[V005](V005/README.md)|visual2-coherence|Loại. B kém SR 0,892 [−1,592, −0,190] và 1,084 [−2,289, −0,028] trên mẫu thứ tư. Kiểm tra nguồn nhiễu ở block sớm hơn. [Đính chính](V005/correction.md).|
|[V006](V006/README.md)|visual2-multiplicity|Loại. So SR giảm 1,812 [−2,632, −0,928] và 1,345 [−2,833, −0,133] trên mẫu thứ năm. Đo phần lỗi chung trên bảy hàng V003.|
|[V007](V007/README.md)|visual2-polarity|Loại. B so SR −3,080 [−4,506, −1,860] và −2,496 [−4,214, −0,873]. Giảm cả ở nhóm dưới 50. Đo độ ổn định theo ảnh nguồn trước khi can thiệp khác.|
|[V008](V008/README.md)|visual2-completion|Loại. B so SR -29,327 [-33,676, -25,187] và -16,724 [-20,824, -12,249]. Linear giảm mạnh so FP. Kiểm tra loại suy các hướng khuếch đại trước khi tái sử dụng.|
|[V009](V009/README.md)|visual2-tight|Loại. So SR −5,424 [−9,483, −1,925] và −10,284 [−16,320, −5,216]. Nhánh Linear trùng FP trong sai số. Kiểm tra biến thiên hai miền ở tầng sớm.|
|[V010](V010/README.md)|visual2-common-query|Loại. B so SR −3,626 [−5,444, −1,821] và −3,343 [−5,538, −1,234]. Mất ròng 1.612 và 1.734 dương trong top 200. Đối chiếu lỗi theo mức khó và tín hiệu hình học.|
|[V011](V011/README.md)|visual2-position|Loại. B so với SR -1,036 [-1,863, -0,300] và -1,216 [-2,481, -0,103]. Mất ròng 807 và 768 ảnh đúng trong top 200.|
|[V012](V012/speed.md)|visual2-throughput|Giữ 2 luồng chấm mỗi GPU. Trên 552 truy vấn của V011, tổng sau kiểm tra giảm 13,71%, điểm trùng hoàn toàn.|
|[V013](V013/README.md)|visual2-denominator|Loại. B so với SR -1,402 [-2,218, -0,548] và -0,904 [-2,159, +0,241]. Mất ròng 857 và 373 ảnh đúng trong top 200.|
|[V014](V014/README.md)|visual2-embedding|Loại. B so SR −64,080 [−70,420, −57,490] và −54,859 [−63,849, −45,678]. Không tách được khỏi Null.|
|[V015](V015/README.md)|visual2-write-direction|Loại. B so SR −0,950 [−1,544, −0,419] và −1,625 [−3,549, −0,117]. Mất ròng 460 và 961 ảnh đúng trong top 200.|
|[V016](V016/README.md)|visual2-asymmetry|Loại. So SR +0,777 [−0,133, +1,762] và +1,464 [−0,395, +3,717]. Thêm ròng 627 và 659 ảnh đúng trong top 200.|
|[V017](V017/README.md)|visual2-supported|Loại. So SR -0,072 [-0,694, +0,530] và +0,452 [-0,352, +1,258]. Top 200 thêm ròng 132 và 235 ảnh đúng.|
|[V018](V018/README.md)|visual2-readout-metric|Loại. So SR -0,889 [-2,037, +0,242] và -0,711 [-2,404, +0,924]. Mất ròng 548 và 551 ảnh đúng top 200.|
|[V019](V019/README.md)|visual2-dual-norm|Loại. So SR +0,098 [-0,955, +1,226] và +1,221 [-0,682, +3,189]. Thêm ròng 390 và 686 ảnh đúng top 200.|
|[V020](V020/README.md)|visual2-patch-vote|Loại. So SR +0,849 [-0,225, +2,253] và +0,438 [-1,391, +2,339]. Thêm ròng 655 và 214 ảnh đúng top 200.|
|[V021](V021/README.md)|visual2-reciprocal|Loại. So SR -1,914 [-3,801, -0,240] và -1,708 [-4,036, +0,193]. Mất ròng 653 và 940 ảnh đúng top 200.|
|[V022](V022/README.md)|visual2-full-asymmetry|Toàn tập V016 đạt 71,042 và 66,689. So SR +0,628 [−0,319, +1,666] và +0,569 [−0,798, +1,940]. Giữ làm đối chứng, chưa đạt ngưỡng.|
|[V023](V023/README.md)|visual2-sink-value|Loại. So SR +0,8561 [-0,1638, +2,0378] và +0,9720 [-0,6526, +2,7208]. Bốn chỉ số trùng V016 trên 542/552 sketch.|
|[V024](V024/README.md)|visual2-channel-contrast|Loại. So V016 −1,725 [−2,794, −0,701] và −1,397 [−3,558, +0,588].|
|[V025](V025/README.md)|visual2-mean-effect|Loại. So V016 +0,332 [−1,125, +1,625] và +0,854 [−0,509, +2,335]. Không vượt Uniform rõ ràng.|
|[V026](V026/README.md)|visual2-photo-workers|[Giữ 8 luồng đọc và 2 luồng chấm mỗi split](V026/speed.md). Giảm còn 2 luồng đọc chỉ nhanh hơn 0,087%.|
|[V027](V027/README.md)|visual2-ln-contrast|Loại. So V016 −0,337 [−1,531, 0,707] và −0,531 [−2,383, 1,123]. Mất ròng 284 và 537 ảnh đúng trong top 200.|
|[V028](V028/README.md)|visual2-photo-response|Loại. So V016 −0,212 [−1,123, 0,928] và −0,239 [−1,629, 1,135]. Không vượt tráo trọng số.|
|[V029](V029/README.md)|visual2-patch-scatter|Loại. So V016 −5,96 [−8,90, −3,40] và −5,26 [−8,70, −1,88]. Phân tích tiếp biến thiên ở sketch. [Lô](V029/pilot2/launch.json)|
|[V030](V030/README.md)|visual2-gate-crossing|Loại. So V016 −1,926 [−3,137, −0,765] và −0,419 [−1,462, +0,647]. Cần tách tác dụng của vị trí và tín hiệu chung. [Lô](V030/pilot1/launch.json)|
|[V031](V031/README.md)|visual2-gate-readout|Loại. So V016 −0,129 [−1,181 đến 0,930] và +0,898 [−0,068 đến 1,947]. BothPaths tăng trên Ext‑2. [Lô](V031/pilot1/launch.json)|
|[V032](V032/README.md)|visual2-rank-transition|Lặp V031 khớp. Mất 0,230 điểm trong nhóm luôn nằm sâu so với 0,064 vì đi qua hạng 1.000. [Lô](V032/replay1/launch.json)|
|[V033](V033/README.md)|visual2-gate-normalization|Loại. So V016 −0,126 và +0,295. [Lô](V033/pilot1/launch.json)|
|[V034](V034/README.md)|visual2-gate-transfer|Loại. So V016 −1,053 và −0,221. [Lô](V034/pilot1/launch.json)|
|[V035](V035/README.md)|visual2-sketch-depth|Biên tăng ít hơn ở nhóm khó. Loại B10. [Lô](V035/pilot1/launch.json)|
|[V036](V036/README.md)|visual2-neighborhood-response|Loại. Không hơn đối chứng vùng xa. [Lô](V036/pilot1/launch.json)|
|[V037](V037/README.md)|visual2-moment-response|Loại. So V016 +0,523 và +0,630. [Lô](V037/pilot1/launch.json)|
|[V038](V038/README.md)|visual2-shared-misses|Lặp V037. Chỉ 23,0% và 24,3% số lượt vào top 200 so V016 là mới so cả 15 hàng. [Lô](V038/replay1/launch.json)|
|[V039](V039/README.md)|visual2-rank-support|Lặp V038. So cùng hạng chỉ còn +4,70 và +7,06 điểm phần trăm. [Lô](V039/replay1/launch.json)|
|[V040](V040/README.md)|visual2-write-reversal|Loại. So V016 +0,097 và +0,240. [Lô](V040/pilot1/launch.json)|
|[V041](V041/README.md)|visual2-write-sign|Tất cả 27.048 hệ số âm. [Lô](V041/replay1/launch.json)|
|[V042](V042/README.md)|visual2-patch-reversal|Loại. So V016 −0,114 và −0,345. [Lô](V042/pilot1/launch.json)|
|[V043](V043/README.md)|visual2-cls-mlp-input|Loại. So V016 −1,123 và −2,682. [Lô](V043/pilot1/launch.json)|
|[V044](V044/README.md)|visual2-repeated-negatives|Loại. 12,74% và 20,31% phần mất AP ngoài nguồn. [Lô](V044/replay1/launch.json)|
|[V045](V045/README.md)|visual2-prefix-ceiling|Sửa lý tưởng 200 hạng đầu chỉ lên 72,781 Ext‑1. [Lô](V045/replay1/launch.json)|
|[V046](V046/README.md)|visual2-full-prefix-test|Khớp toàn tập. Giới hạn K=200 là 73,772 trên Ext‑1.|
|[V047](V047/README.md)|visual2-self-contribution|Loại. So với V016 tăng 0,113 Ext‑1 và giảm 0,262 Ext‑2. Hai CI chứa 0. [Lô](V047/pilot1/launch.json)|
|[V048](V048/README.md)|visual2-deep-overlap|22 cách đọc chỉ tìm lại 4,37% và 4,45% khối lượng lỗi sâu. [Lô](V048/replay1/launch.json)|
|[V049](V049/README.md)|visual2-first-value|Loại. So V016 giảm 1,378 và 0,624. [Lô](V049/pilot1/launch.json)|
|[V050](V050/README.md)|visual2-opposed-updates|Loại. So V016 tăng 0,008 và 0,018. [Lô](V050/pilot1/launch.json)|
|[V051](V051/README.md)|Hậu kiểm V022 và V048|Cùng nguồn giảm bình phương chênh lệch tổn thất sâu 24,49% và 22,35%.|
|[V052](V052/README.md)|visual2-position-pair|Loại. So V016 giảm 0,549 và tăng 0,554. [Lô](V052/pilot1/launch.json)|
|[V053](V053/README.md)|Hậu kiểm V048|Số ảnh đúng trùng trong top 200 cao gấp 2,25 và 1,90 lần kỳ vọng khi giữ số hit từng sketch.|
|[V054](V054/README.md)|Hậu kiểm V022 và V048|Ưu thế biên 0,148 khi đúng lớp ở cả hai tập.|
|[V055](V055/README.md)|visual2-read-write-pair|Loại. So V016 giảm 8,043 và 6,069. Cùng mẫu V052. [Lô](V055/pilot1/launch.json)|
|[V056](V056/README.md)|visual2-frame-residual|Loại. So Recon giảm 0,947 và 1,688. Mẫu V052. [Lô](V056/pilot1/launch.json)|
|[V057](V057/README.md)|visual2-cls-competition|Loại. So V016 giảm 0,057 và tăng 0,147. [Lô](V057/pilot1/launch.json)|
|[V058](V058/README.md)|visual2-interleaved-patches|Loại. So QprojSR −1,935 và −3,667. [Lô](V058/pilot1/launch.json)|
|[V059](V059/README.md)|visual2-signed-evidence|Loại. So QprojSR −1,112 và −0,600. [Lô](V059/pilot1/launch.json)|
|[V060](V060/README.md)|visual2-conditional-moment|Loại. So QprojSR −0,164 và −0,260. [Lô](V060/pilot1/launch.json)|
|[V061](V061/README.md)|visual2-region-repetition|Loại. So QprojSR −1,551 và −0,646. [Lô](V061/pilot1/launch.json)|
|[V062](V062/README.md)|visual2-patch-coherence|Loại. So QprojSR −5,025 và +0,457. [Lô](V062/pilot1/launch.json)|
|[V063](V063/README.md)|visual2-filter-centroid|Loại. So QprojSR −0,152 và −0,405. [Lô](V063/pilot1/launch.json)|
|[V064](V064/README.md)|visual2-coherence-recurrence|Tái lập V062. Ảnh đúng mới vào cũng vào sai lớp nhiều hơn 11,86 và 15,59 điểm phần trăm. [Lô](V064/pilot1/launch.json)|
|[V065](V065/README.md)|visual2-pair-coherence|Loại. So QprojSR −0,307 và −0,440. [Lô](V065/pilot1/launch.json)|
|[V066](V066/README.md)|visual2-directional-envelope|Loại. So QprojSR −7,605 và −3,009. [Lô](V066/pilot1/launch.json)|
|[V067](V067/README.md)|visual2-fp-factorial|Full. FAR−AR +11,101 và +7,023. [Lô](V067/full2/launch.json)|
|[V068](V068/README.md)|visual2-query10-relay|Loại. B−FP −0,089 và +0,190. [Lô](V068/pilot1/launch.json)|
|[V069](V069/README.md)|visual2-content-reread|Loại. B−FP −6,748 và −2,096. [Lô](V069/pilot1/launch.json)|
|[V070](V070/README.md)|visual2-readout-components|Loại. [Lô](V070/pilot2/launch.json)|
|[V071](V071/README.md)|visual2-tangent-support|Loại. [Lô](V071/pilot1/launch.json)|
|[V072](V072/README.md)|visual2-channel-tail|Loại. [Lô](V072/pilot1/launch.json)|
|[V073](V073/README.md)|visual2-tail-denominator|Loại. [Lô](V073/pilot1/launch.json)|
|[V074](V074/README.md)|visual2-hidden-increment|Loại. [Lô](V074/pilot1/launch.json)|
|[V075](V075/README.md)|visual2-position-quantiles|Loại. [Lô](V075/pilot1/launch.json)|
|[V076](V076/README.md)|visual2-shared-column|Loại. [Lô](V076/pilot1/launch.json)|
|[V077](V077/README.md)|visual2-repeated-pair|Loại. So QprojSR −0,311 và −0,446. [Lô](V077/pilot1/launch.json)|
|[V078](V078/README.md)|visual2-order-mass|Loại. Thứ tự không đủ giải thích chênh FP và NP. [Lô](V078/pilot1/launch.json)|
|[V079](V079/README.md)|visual2-affine-query|Loại. So FP −6,204 và −2,257. [Lô](V079/pilot1/launch.json)|
|[V080](V080/README.md)|visual2-head-quantiles|Loại. So QprojSR −2,089 và −2,219. [Lô](V080/pilot1/launch.json)|
|[V081](V081/README.md)|visual2-repeat-values|Loại. So QprojSR −3,858 và −4,919. [Lô](V081/pilot1/launch.json)|
|[V082](V082/README.md)|visual2-repeat-cross|Loại. So QprojSR −3,679 và −4,061. [Lô](V082/pilot1/launch.json)|
|[V083](V083/README.md)|visual2-repeat-sign|Loại. So QprojSR −3,717 và −3,647. [Lô](V083/pilot1/launch.json)|
|[V084](V084/README.md)|visual2-permutation-covariance|Loại. [Lô](V084/pilot1/launch.json)|
|[V085](V085/README.md)|visual2-cross-head-moment|Loại. [Lô](V085/pilot1/launch.json)|
|[V086](V086/README.md)|visual2-cls-transition|Loại. [Lô](V086/pilot1/launch.json)|
|[V087](V087/README.md)|visual2-source-replication|Lặp V085 và V086 trên nguồn khác. [Lô](V087/pilot1/launch.json)|
|[V088](V088/README.md)|visual2-relative-cross|Loại vị trí tương đối trong tích chéo của attention đầu. [Lô](V088/pilot1/launch.json)|
|[V089](V089/README.md)|visual2-edge-separation|Loại sửa góc trước MLP10. [Lô](V089/pilot1/launch.json)|
|[V090](V090/README.md)|visual2-mean-rotation|Loại phép quay chung, giữ chẩn đoán co góc có ghép. [Lô](V090/pilot1/launch.json)|
|[V091](V091/README.md)|visual2-patch-azimuth|Tách góc và hướng tiếp tuyến MLP10. Loại phương án truy hồi. [Lô](V091/pilot1/launch.json)|
|[V092](V092/README.md)|visual2-matched-azimuth|Không còn ưu thế khi ghép độ dịch chuyển. [Lô](V092/pilot1/launch.json)|
|[V093](V093/README.md)|visual2-cls-prior|Loại thay query CLS cố định theo độ sâu. [Lô](V093/pilot1/launch.json)|
|[V094](V094/README.md)|visual2-detail-sign|Loại thay dấu tích chi tiết trong attention đầu. [Lô](V094/pilot1/launch.json)|
|[V095](V095/README.md)|visual2-unique-choice|Loại điều kiện chọn riêng patch. [Lô](V095/pilot1/launch.json)|
|[V096](V096/README.md)|visual2-conditional-mlp|Loại phương sai riêng trước MLP10. [Lô](V096/pilot1/launch.json)|
|[V097](V097/README.md)|visual2-relative-moment|Loại bố cục quanh tâm khi chuẩn toàn vector. [Lô](V097/pilot1/launch.json)|
|[V098](V098/README.md)|visual2-layout-norm|Loại bố cục khi cố định chuẩn photo. [Lô](V098/pilot1/launch.json)|
|[V099](V099/README.md)|visual2-distance-support|Loại tương quan khoảng cách với nội dung. [Lô](V099/pilot1/launch.json)|
|[V100](V100/README.md)|visual2-position-prior|Loại trừ thiên lệch vị trí ở đầu đọc cuối. [Lô](V100/pilot1/launch.json)|
|[V101](V101/README.md)|visual2-query-factor|Loại hướng cố định với chuẩn tự nhiên. [Lô](V101/pilot1/launch.json)|
|[V102](V102/README.md)|visual2-norm-replay|Lặp FP−Q trên nguồn khác, loại giả thuyết độ lớn riêng từng head. [Lô](V102/pilot1/launch.json)|
|[V103](V103/README.md)|visual2-isotropic-write|Loại phép chiếu từ MLP11, kiểm tra tương đương khi chiếu photo. [Lô](V103/pilot1/launch.json)|
|[V104](V104/README.md)|visual2-opposite-read|Loại chiếu theo các patch ít được chọn. [Lô](V104/pilot1/launch.json)|
|[V105](V105/README.md)|visual2-spatial-gate|Loại thay đổi phân bố nhận CLS theo vị trí. [Lô](V105/pilot1/launch.json)|
|[V106](V106/README.md)|visual2-joint-tail|Lặp lỗi theo photo. [Lô](V106/pilot1/launch.json)|
|[V107](V107/README.md)|visual2-shared-mass|Loại giới hạn chú ý theo hai block cuối. [Lô](V107/pilot1/launch.json)|
|[V108](V108/README.md)|visual2-cls-choice|Loại chọn FP hoặc SR theo hướng CLS. [Lô](V108/pilot1/launch.json)|
|[V109](V109/README.md)|visual2-cosine-shift|Đo dịch cosine khi đổi SR và FP. [Lô](V109/pilot1/launch.json)|
|[V110](V110/README.md)|visual2-axis-control|Loại giữ tọa độ theo hướng từ trọng số. [Lô](V110/pilot1/launch.json)|
|[V111](V111/README.md)|visual2-joint-errors|Đếm cặp sai chung trên toàn gallery. [Lô](V111/pilot1/launch.json)|
|[V112](V112/README.md)|visual2-cls-excess|Loại phần MLP cuối vượt khoảng patch. [Lô](V112/pilot1/launch.json)|
|[V113](V113/README.md)|visual2-forced-orders|Cận AP nếu giữ cặp đồng thuận. [Lô](V113/pilot1/launch.json)|
|[V114](V114/README.md)|visual2-full-consensus|Cận toàn bộ hai split. [Lô](V114/full1/launch.json)|
|[V115](V115/README.md)|visual2-first-gate|Loại thay cổng MLP1. [Lô](V115/pilot1/launch.json)|

[Độ lặp theo lớp](V013/recurrence.md) · [Độ lặp theo nguồn](V003/source.md) · [Giới hạn chọn hàng V003 sau chấm](V003/bound.md).

Trong từng `split1` và `split2`, xem `summary.csv`, `paired.csv`, `classes.csv`, `leave.csv`, `proof/`, biên nhận `*.json` và kết quả theo truy vấn `*.npz`. Phép thử nghiệm trên hai tập phát triển. Mỗi split tính bootstrap theo cụm lớp 10.000 lần, seed 42. CI của split1 ứng với AP toàn bảng, split2 ứng với AP@200.

[Danh sách nhánh](refs.csv). Các nhánh liên quan có thể chứa thí nghiệm dùng chữ. Chỉ tái sử dụng hàng đã kiểm tra nguồn. Không ghép số cao nhất ở hai split.
