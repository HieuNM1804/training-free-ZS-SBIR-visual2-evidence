# V113 · Cận trên khi bảo toàn các cặp đồng thuận

**Trên mẫu Ext‑1, muốn đạt 80 phải đảo ít nhất một thứ tự mà mười cách đọc cùng cho ra.** Mẫu gồm 300 và 252 sketch, 12 nguồn mỗi lớp, toàn bộ gallery, hai T4 qua `train.ipynb` offline, seed 42, CLIP ViT-B/32 đóng băng. TU khóa. Không có cấu hình mới. Từng bảng điểm khớp SHA với V111, 900 phép kiểm thứ tự khớp. Nhãn chỉ dùng sau khi chấm.

|Đại lượng|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|QprojSR cùng mẫu|72,106|67,599|
|Chọn tốt nhất trong 10 hàng từng sketch bằng nhãn|74,819|72,279|
|Cận trên giữ mọi thứ tự đồng thuận|78,901|81,283|
|CI95 theo lớp của cận|73,162–84,302|75,551–86,656|
|Bỏ từng lớp|78,058–80,042|80,430–82,642|
|Số lần bỏ lớp còn dưới 80|24/25|0/21|

Bootstrap 10.000 lần theo lớp. Cận có thể lỏng. Không suy ra đạt được 81,283 hay áp dụng trực tiếp các cận này cho toàn bộ Sketchy. Phép chọn tốt nhất dùng nhãn và không được dùng trong truy hồi. Các hàng là FP, Qproj, SR, QprojSR, QprojSham và B của V104, V105, V107, V108, V110. Phép tính gồm cả ảnh nguồn và cho phép phá hòa. Giữ mọi cặp đúng–sai có điểm KD khác nhau và cùng thứ tự trong cả mười hàng.

## Công thức

Có R ảnh đúng và M ảnh sai. Với mỗi ảnh đúng, a và b đếm ảnh sai bắt buộc đứng trước và sau. Với mỗi ảnh sai, D và E đếm ảnh đúng bắt buộc đứng sau và trước. Mọi so sánh dùng điểm KD và đồng thuận nghiêm ngặt.

Ở hạng r của ảnh đúng thứ j đã có r−j ảnh sai trước nó. Số này ít nhất bằng phần tử nhỏ thứ j của a, vì j ảnh đúng đầu đều có a không quá r−j. Mỗi ảnh sai có D > R−j cũng phải ở trước, nếu không chỉ còn R−j ảnh đúng có thể ở sau nó. Cộng j với số lớn hơn giữa hai cận dưới được L_j. Tương tự, lấy phần tử nhỏ thứ j của M−b và số ảnh sai có E < j, cộng j với số nhỏ hơn được U_j. Do đó L_j ≤ r ≤ U_j.

Trung bình j/L_j chặn trên AP toàn bảng. Số hit trong 200 hạng đầu nằm giữa số U_j ≤ 200 và số L_j ≤ 200. Tối đa hóa trung bình j/L_j trên các độ dài tiền tố trong khoảng này, cho 0 nếu rỗng. Các hạng lý tưởng chưa chắc đạt được đồng thời. Kiểm tra 453.175 trường hợp hoán vị và ngưỡng, thêm 535.813 trường hợp chỉ ràng buộc cặp đúng–sai. Trung vị 60,88 và 67,27 ms cho 25 hàng mỗi sketch.

[Kế hoạch](plan.md) · [Cận](ceiling.csv) · [Mã](pilot1/code.tgz) · [Kiểm tra](test_cross_only.py) · [Tái lập](ceiling.py) · [Biên nhận](pilot1/receipt.sha256)
