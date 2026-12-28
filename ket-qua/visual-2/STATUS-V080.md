# Sketchy V067–V080 · Chưa đạt 80/80

CLIP ViT-B/32 thị giác đóng băng, seed 42, train.ipynb offline trên hai T4. TU khóa. Mỗi split là một tập phát triển. [Quy tắc](GOAL-visual.md).

## [Toàn bộ 14.179 và 12.694 sketch](V067/README.md)

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|30.161|36.176|
|AR|48.085|56.022|
|FAR|59.186|63.045|
|NP|63.739|62.153|
|FP|69.159|64.692|
|QprojSR|71.205|66.759|
|QprojSham|71.142|66.876|

FP vượt AR 21,074 và 8,670 điểm. Chênh khi đổi riêng query từ NP sang FP còn 5,420 và 2,539. [Ảnh đúng ngoài nguồn](V067/source_delta.csv) chiếm 99,76% và 99,28% số lượt đúng tăng ròng trong top 200. [Cận sau khi bỏ nguồn](V067/drop_source.csv) dùng mAP@200 cho cả hai. [QprojSR so với đối chứng giả](V067/metric_check.csv) có CI95 chứa 0 ở cả hai split. [Tiền lệ](V067/sources.md).

## Mẫu 300 và 252 sketch với toàn gallery

B là phép thử ghi trước của mỗi lô. Hiệu tính với QprojSR trên cùng mẫu, bootstrap ghép theo lớp 10.000 lần xem từng báo cáo.

|Lô|B Ext‑1|B Ext‑2|Δ Ext‑1|Δ Ext‑2|
|---|---:|---:|---:|---:|
|[V068](V068/README.md)|68.731|64.360|-1.781|-2.043|
|[V069](V069/README.md)|62.071|62.075|-8.441|-4.329|
|[V070](V070/README.md)|66.740|64.810|-3.772|-1.594|
|[V071](V071/README.md)|70.788|65.170|0.275|-1.233|
|[V072](V072/README.md)|62.630|59.242|-7.882|-7.162|
|[V073](V073/README.md)|68.772|65.015|-1.740|-1.388|
|[V074](V074/README.md)|58.492|54.362|-12.020|-12.042|
|[V075](V075/README.md)|60.329|54.688|-10.183|-11.715|
|[V076](V076/README.md)|70.436|65.375|-0.076|-1.028|
|[V077](V077/README.md)|70.201|65.958|-0.312|-0.446|
|[V078](V078/README.md)|66.651|63.332|-3.862|-3.072|
|[V079](V079/README.md)|62.616|61.913|-7.897|-4.490|
|[V080](V080/README.md)|68.424|64.184|−2.089|−2.219|
