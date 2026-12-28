# Sketchy visual-2

[Nhật ký V001–V076](ket-qua/visual-2/INDEX.md) · [Kiểm định 54 lượt](ket-qua/visual-2/checked.csv) · [Báo cáo](ket-qua/visual-2/V067/README.md)

Đây là hồ sơ phát triển trên Sketchy. Mỗi lượt lưu code.tgz, plan, log, receipt.sha256, kết quả theo lớp và theo sketch. Các tệp NPZ nằm trong results.zip của từng lượt. Bảng archive-index.json ghi SHA-256 để kiểm tra khi khôi phục. Các thư mục .method-worktrees chỉ lưu mã Python của visual2. Không kèm dữ liệu ảnh, trọng số hay cache mô hình.

## Đọc tạm trên máy đã đăng nhập GitHub CLI

Chạy `python -B ket-qua/visual-2/read_git.py V057/pilot1` để kiểm tra một lượt. Dùng `with open_run("V057/pilot1") as folder` trong Python để đọc tệp. Thư mục tạm tự xóa sau khi dùng. Trong workspace nghiên cứu có các worktree gốc, `verify_runs.py` tự lấy lại ZIP còn thiếu để kiểm định.
