# V060 · Ghép đáp ứng 12 head bằng tích ngoài

**Loại.** Pilot 300/252 sketch, 17.100/12.552 photo, seed 42. B đạt 70,349 / 66,143. So QprojSR −0,164 [−0,671 đến 0,288] và −0,260 [−1,265 đến 0,502]. Thắng 12/25 và 14/21 lớp. So Null +0,043 [−0,202 đến 0,275] và +0,195 [−0,227 đến 0,630]. Đổi profile sketch đều thành phụ thuộc sketch tăng 0,084 trên Ext‑1, giảm 0,037 trên Ext‑2. Không đủ chứng cứ cho tương ứng giữa profile và vùng đúng. Áp dụng bilinear pooling đã có tiền lệ.

So QprojSR, ảnh đúng ngoài nguồn vào/ra 4118/3959 và 2609/2727. Nguồn vào/ra 3/11 và 4/6. Hai kiểm tra đảo vị trí của B trên Ext‑1 có khác hạng khi giữ thứ tự nhập, điểm từng ID sau căn chỉnh cùng bốn chỉ số giữ nguyên. [Đẳng thức](verify_equivalence.py) khớp với sai số 6,94e−17 trong 200 bộ giả. Chỉ mục riêng B tốn 12 lần FP. [Chi phí](pilot1/cost.csv) tính cho 21 cách đọc.

Nhánh `research/visual2-conditional-moment`. Mã khóa trong [code.tgz](pilot1/code.tgz). Dùng `submit.py` và `fetch.py` qua train.ipynb với tên lô chưa dùng. Bảng của lô gốc dùng `python -B ket-qua/visual-2/pilot_report.py V060`. [Kế hoạch](plan.md) · [Điểm](results.csv). Tiếp theo kiểm tra ảnh đi từ ngoài 1000 vào top 200.
