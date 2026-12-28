# V061 · Cân bằng đóng góp từ vùng lặp

**Loại.** Từ `train.ipynb`, Kaggle 2 × T4, mẫu 39 gồm 300/252 sketch, đủ 17.100 và 12.552 photo, seed 42. Điểm 68,962 và 65,757. So QprojSR −1,551 [−2,383 đến −0,728] và −0,646 [−1,706 đến 0,355]. Thắng 8/25 và 7/21 lớp. Khi bỏ một lớp chênh lệch vẫn âm. So Null tráo hệ số −1,283 / −0,105. Chưa xác nhận cơ chế cải thiện. Phép cân bằng kế thừa từ Jégou và Zisserman.

So QprojSR, ngoài nguồn vào/ra top 200 là 7.041/7.174 và 4.223/4.533. Trong đó đi trực tiếp từ sau 1.000 lên top 200 và ngược lại là 8/41 và 10/32. B qua kiểm tra thứ hạng. Both và CP từng có một lần đổi thứ hạng trong phép kiểm tra đổi thứ tự, cùng chỉ số sau căn ID. Mười mốc khớp từng truy vấn V046.

Nhánh `research/visual2-region-repetition`. [Kế hoạch](plan.md) · [Chi phí cho 21 cách đọc](pilot1/cost.csv) · [Bảng](results.csv) · [Mã](pilot1/code.tgz). Dùng `python -B submit.py <tên_lô_mới>` và `python -B fetch.py <tên_lô_mới>` trong visual2. Phân tích bản gốc từ thư mục gốc bằng `python -B ket-qua/visual-2/pilot_report.py V061`. Tiếp theo kiểm tra hình học điểm số trên cùng cặp.
