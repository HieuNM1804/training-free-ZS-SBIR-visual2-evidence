# V063 · Vị trí theo trọng tâm bộ lọc

**Loại.** Mẫu 39 seed 42, 300/252 sketch. Đạt 70,360 và 65,998, cao hơn CLIP gốc 40,337 và 30,226. So QprojSR −0,152 [−0,616 đến 0,256] và −0,405 [−1,370 đến 0,325], thắng 11/25 và 12/21 lớp. Bỏ một lớp, Δ từ −0,218 đến 0,003 và −0,553 đến −0,036. So V016 −0,002 và +0,001. Không phân biệt được với tráo vị trí hoặc đảo dấu. Chưa có bằng chứng cho đóng góp mới.

Ảnh đúng ngoài nguồn vào/ra top 200 so V016 là 32/31 và 24/21, so QprojSR là 3931/3821 và 2500/2663. Mười đối chứng trùng từng sketch với V046. [Bảng](results.csv) · [Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Chi phí](pilot1/cost.csv).

Nhánh `research/visual2-filter-centroid`. Dùng submit.py và fetch.py với tên lô mới qua train.ipynb. Từ thư mục gốc phân tích lô gốc bằng `python -B ket-qua/visual-2/pilot_report.py V063`.
