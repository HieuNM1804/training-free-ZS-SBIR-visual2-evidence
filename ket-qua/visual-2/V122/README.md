# V122 · Hệ số chung và phép đối sánh

**Loại B.** Đủ gallery, 300/252 sketch, 12 nguồn mỗi lớp, kiểm tra không trùng nguồn V121 trong từng split. Seed 42, hai T4, train.ipynb offline. TU khóa. CI95 ghép theo lớp 10.000 lần. Hai split dùng phát triển.

|Pilot|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,005|35,372|
|FP|68,030|65,667|
|FF0 hai phía (B)|65,749|65,533|
|Chỉ sketch từ FAR|60,159|65,759|
|Chỉ photo từ FAR|58,975|66,104|
|Null|53,702|56,248|
|Angle|58,014|59,428|
|V105|70,400|67,648|
|V107|69,917|68,200|

B kém V105 4,651 điểm trên Ext‑1 [−6,530 đến −2,701], thắng 3/25 lớp, bỏ lớp còn −5,115 đến −4,153. Kém V107 2,667 trên Ext‑2 [−4,759 đến −0,532], thắng 5/21, bỏ lớp còn −3,320 đến −2,158. So QprojSR, ảnh đúng ngoài nguồn vào/ra top 200 là 9.796/11.078 và 7.247/8.551. Cặp đồng thuận ngoài nguồn sửa/phá là 28.528.949/77.577.590 và 12.473.690/52.081.723.

Khi giữ photo FAR, tương tác giữa hệ số chung của 12 head sketch và residual là +1,156 [0,671 đến 1,693] và +0,846 [−0,112 đến 1,927]. Phần riêng từng head +0,027 và −0,032. Khi giữ sketch FAR, phần chung phía photo +0,406 và +0,428. Dự đoán CI dương cả hai split thất bại. Dừng hướng chỉnh hệ số. 14 hàng trùng khớp từng sketch với V067. Trong 2.412 lượt kiểm thứ tự, 8 lượt khác hai vị trí, sai lệch AP@all tối đa 0,000006 điểm, AP@200 không đổi. Hai lô mất 247,1 và 194,2 giây.

## Đối chiếu đề xuất 4.3 của reviewer

Hậu kiểm AP đã lưu của V067, P376, P567, đủ 14.179 và 12.694 sketch. Không dùng chữ để suy luận trong V122. Giữ 49 patch và residual CLS. Đổi riêng sketch từ AR sang FAR, photo FAR cố định.

|Hiệu ứng|Ext‑1 @all|Ext‑2 @200|
|---|---:|---:|
|So ảnh trực tiếp|+5,772|+3,914|
|Qua ngữ nghĩa trong P376|−0,191 [−1,084 đến 0,643]|−0,795 [−2,168 đến 0,727]|
|Chênh lệch hai hiệu ứng|+5,963 [4,516 đến 7,602]|+4,709 [3,004 đến 6,351]|

Chênh lệch dương 25/25 và 17/21 lớp. Bỏ lớp còn 5,559–6,218 và 4,392–5,151. Chưa chứng minh đảo dấu hoặc tăng mAP so đối chứng mạnh. Phía ảnh có bốn ô NN, NF, FN, FF. P376 chỉ có NF và FF cùng điều kiện. CLS gốc của P557 còn tự chú ý nên không thay thế được AR. P567 đo can thiệp khác. Tương quan Pearson trong từng lớp giữa chênh lệch hai hiệu ứng và bất đối xứng P567 sau chuẩn hóa, trung bình đều lớp, là 0,125 [0,035 đến 0,201] và 0,006 [−0,068 đến 0,080]. Chưa đủ bằng chứng hai hiện tượng có chung nguyên nhân.

[Đối chiếu](matching.csv) · [Mã hậu kiểm dùng kho cũ](matching.py) · [Kế hoạch](plan.md) · [67 hàng](all_modes.csv) · [CI](band.csv) · [Hệ số](scale.csv) · [Theo lớp](scale_class.csv) · [Chi phí](pilot1/cost.csv) · [Mã](pilot1/code.tgz)

## Dư địa và số sketch cải thiện

Hậu kiểm bổ sung bằng AP có sẵn trên cùng photo FAR. Tỷ lệ lỗi giảm bằng hiệu mAP chia cho 100 trừ mAP khi dùng query tự nhiên. Chênh lệch giữa ảnh và ngữ nghĩa còn +13,201 điểm phần trăm [9,605 đến 16,927] và +12,799 [6,770 đến 20,127]. Cách chuẩn hóa này chưa loại mọi ảnh hưởng của mốc ban đầu. Tỷ lệ sketch cải thiện là 85,87% và 68,01% bên ảnh, 58,71% và 33,13% bên ngữ nghĩa. Ở Ext‑1 qua ngữ nghĩa, 8.325 sketch tốt lên đóng góp +1,334 điểm, 5.854 sketch kém đi làm mất 1,525 điểm. Không thể kết luận đổi query làm hại tất cả sketch.

[Mã](headroom.py) · [Khoảng tin cậy](headroom.csv) · [Sửa và phá](gain_detail.csv)
