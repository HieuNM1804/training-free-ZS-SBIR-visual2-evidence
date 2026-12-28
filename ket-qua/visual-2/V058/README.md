# V058 · Đọc thêm vùng xen kẽ trên sketch

**Loại.** Mẫu 39 gồm 300 và 252 sketch, gallery đầy đủ. Seed 42. Từ 49 lên 169 vị trí, mAP@all Ext‑1 đạt 68,577 và mAP@200 Ext‑2 đạt 62,736. So QprojSR giảm 1,935 [−3,333 đến −0,634] và 3,667 [−6,322 đến −1,084]. Thắng 8/25 và 6/21 lớp. Bỏ từng lớp vẫn giảm ít nhất 1,509 và 3,057. Giảm 1,785 và 3,261 so V016. Chưa xác lập tính mới.

So QprojSR, top 200 thêm/mất 6025/6977 và 4031/5964 ảnh đúng ngoài nguồn. Nguồn vào/ra 11/16 và 9/11. So Reverse chỉ bớt 0,090 điểm mất AP trong ô sâu trên Ext‑1, dưới 0,2 đã khóa. Hai tập qua kiểm tra. Khi đảo thứ tự chẵn lẻ trong kiểm tra Ext‑2, duy nhất CQ đổi chỗ hai vị trí ngoài top 200. Điểm từng ID, thứ hạng sau căn ID và bốn chỉ số giữ nguyên. Không có lỗi ở B. Mười mốc so khớp chính xác V046 trên từng truy vấn. Chi phí tính chung 21 cách đọc.

Nhánh `research/visual2-interleaved-patches`. Từ visual2 chạy `python -B submit.py pilot1` rồi `python -B fetch.py pilot1` qua train.ipynb. Từ thư mục gốc chạy `python -B ket-qua/visual-2/pilot_report.py V058`. [Kế hoạch](plan.md) · [Mã khóa](pilot1/code.tgz) · [Chi phí](pilot1/cost.csv) · [Kết quả](results.csv). Tiếp theo kiểm tra cách gộp trên 49 vùng cố định.
