# V066 · Cực trị từng kênh theo vùng ảnh

**Loại sau pilot.** Với cùng sketch Qproj, tách hai dấu và lấy cực đại theo 49 patch trên photo làm mất 6,775 và 2,158 điểm so với tách dấu sau khi cộng các patch (Angle). Mỗi ảnh có một vector 1.024 chiều, chấm một cosine. Phép này không tìm patch tốt nhất cho từng cặp sketch và photo.

|Chỉ số|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B|62,908|63,394|
|So QprojSR, CI95|−7,605 [−9,350 đến −5,889]|−3,009 [−6,012 đến +0,038]|
|Lớp tăng so QprojSR|1/25|6/21|
|So V016|−7,454|−2,603|
|So Null|−0,357|−0,310|
|So CLIP|+32,885|+27,623|

So QprojSR, có 14.188/15.325 và 9.212/11.009 lượt ảnh đúng ngoài nguồn vào/ra top 200. Giữa sau hạng 1.000 và top 200, có 287/1.403 và 271/1.314 lượt vào/ra. Số cặp ngoài nguồn sửa/hỏng lần lượt là 58.828.498/177.358.533 và 41.334.549/98.977.736. Ảnh nguồn vào/ra 27/30 và 18/22 lượt. Hai split đều mất ròng.

Nhánh `research/visual2-directional-envelope`. Seed 42, bootstrap ghép theo lớp 10.000 lần. Hai T4 xử lý 300 và 252 sketch, giữ đủ gallery. Dựng chỉ mục 67,35 và 47,15 giây. Trung vị 35,26 và 35,02 ms cho toàn bộ 21 cấu hình trên mỗi truy vấn. Chưa chạy toàn bộ sketch. TU khóa.

[Kế hoạch](plan.md) · [Kết quả](results.csv) · [Đối chiếu 1](pilot1/split1/paired.csv) · [Đối chiếu 2](pilot1/split2/paired.csv) · [Mã](pilot1/code.tgz) · [Chi phí](pilot1/cost.csv) · [Ví dụ](pilot1/examples.csv) · [Biên nhận](pilot1/receipt.sha256)
