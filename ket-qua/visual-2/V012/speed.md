# V012 · Thời gian trên hai Tesla T4

**Giữ cấu hình chấm song song cho các pilot tiếp theo.** Cùng 300 và 252 sketch như V011. Mỗi split có một tiến trình GPU riêng và hai luồng CPU chấm điểm. Giới hạn hai tác vụ chờ ghi mỗi split. Giữ batch photo 64 và một sketch trong mỗi yêu cầu. Đọc điểm xong mới cấp nhãn cho evaluator, sinh cặp bằng seed 42 ở luồng chính, ghi theo đúng thứ tự. Không đổi cách suy luận.

|Split|Lượt|Lập chỉ mục (s)|Phần còn lại (s)|Tổng sau kiểm tra (s)|Trung vị yêu cầu (ms)|
|---|---|---:|---:|---:|---:|
|Ext‑1|[V011](../V011/pilot1/cost.csv)|68,13|51,40|119,53|23,60|
|Ext‑1|[V012](speed2/cost.csv)|74,15|29,00|103,15|30,30|
|Ext‑2|V011|48,97|40,76|89,74|23,33|
|Ext‑2|V012|51,11|26,98|78,08|31,49|

Với hai split chạy song song, lấy thời gian lớn hơn của hai tiến trình. Giảm 13,71% tổng sau kiểm tra và 43,58% phần ngoài lập chỉ mục, vượt ngưỡng 10% đặt trước. Phần ngoài lập chỉ mục có cả khởi tạo, suy luận, chấm và ghi file. Tổng loại thời gian kiểm tra cách ly, truyền tệp và mở notebook. Thời gian lập chỉ mục và độ trễ từng yêu cầu tăng. Chỉ đo một lượt hoàn chỉnh mỗi cấu hình, chưa suy ra mức tăng cho toàn tập.

[Đối chiếu](compare.py) khớp SHA điểm 552 truy vấn, toàn bộ 15 hàng, RGB, cấu hình và mọi mảng lưu ngoài thời gian. [Lượt đầu](speed1/failure.md) lỗi ghi file, loại. [Lượt hai](speed2/receipt.sha256) đã kiểm tra đủ hai split. Không cộng mẫu mới. [Chi tiết](README.md).
