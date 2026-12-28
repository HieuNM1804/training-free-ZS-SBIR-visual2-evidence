# Lô V058–V066 · Sketchy phát triển

**Chưa có phương pháp vượt QprojSR trên cả hai split.** Một lượt lặp lại V062 để phân tích, tám phép thử riêng. Cùng 300 sketch Ext‑1 và 252 sketch Ext‑2, 12 mỗi lớp, toàn bộ 17.100 và 12.552 photo. Seed 42, `train.ipynb`, hai T4. TU khóa. Không dùng các con số pilot này thay cho [đánh giá toàn bộ V046](STATUS-V046.md).

|Thử nghiệm|Ext‑1 mAP@all|Δ QprojSR|Ext‑2 mAP@200|Δ QprojSR|
|---|---:|---:|---:|---:|
|QprojSR|70,513|—|66,403|—|
|[V058](V058/README.md)|68,577|-1,935|62,736|-3,667|
|[V059](V059/README.md)|69,401|-1,112|65,803|-0,600|
|[V060](V060/README.md)|70,349|-0,164|66,143|-0,260|
|[V061](V061/README.md)|68,962|-1,551|65,757|-0,646|
|[V062](V062/README.md)|65,488|-5,025|66,860|0,457|
|[V063](V063/README.md)|70,360|-0,152|65,998|-0,405|
|[V064](V064/README.md)|65,488|-5,025|66,860|0,457|
|[V065](V065/README.md)|70,206|-0,307|65,963|-0,440|
|[V066](V066/README.md)|62,908|-7,605|63,394|-3,009|

V062 và bản lặp V064 tăng 0,457 điểm trên Ext‑2 với CI95 từ −2,752 tới +3,500. Mất 5,025 điểm trên Ext‑1. V066 đưa 287 và 271 lượt ảnh đúng ngoài nguồn từ sau hạng 1.000 vào top 200 nhưng đẩy 1.403 và 1.314 lượt theo chiều ngược lại.

[Bảng chi tiết](summary_058_066.csv) · [Đối chiếu mẫu, chỉ số và bootstrap](summary_058_066.py) · [Chênh lệch P109 và P148, hậu nghiệm](review_cls.csv) · [Mã phân tích](review_cls.py)
