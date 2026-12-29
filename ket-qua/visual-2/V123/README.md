# V123 · Mức đóng góp của các chiều lớn khi so ảnh

**Loại B làm ứng viên.** Mẫu V122 trên 300/252 sketch, đủ gallery, seed 42, train.ipynb offline hai T4. TU khóa. Bootstrap ghép lớp 10.000 lần. Dùng căn bậc hai giữ dấu rồi chuẩn hóa L2. Một cosine. [Kế hoạch](plan.md).

|Pilot|Ext‑1 @all|Ext‑2 @200|
|---|---:|---:|
|CLIP|29,005|35,372|
|FP|68,030|65,667|
|QprojSR|70,219|67,872|
|Chỉ sketch|70,513|67,703|
|Chỉ photo|70,706|68,370|
|Hai phía B|70,712|68,140|
|V105|70,400|67,648|
|V107|69,917|68,200|

B so V105 Ext‑1 +0,312 [−0,492 đến 1,117], so V107 Ext‑2 −0,060 [−0,993 đến 0,853]. So QprojSR, ảnh đúng ngoài nguồn vào/ra top 200 là 4.600/4.482 và 3.439/3.187. Cặp đồng thuận ngoài nguồn sửa/phá 7.986.886/7.144.160 và 3.358.863/5.928.078.

Giữ photo FAR, sau khi đổi phép chuẩn hóa ở cả hai bên, lợi ích của fixed query trên sketch giảm 3,014 [1,544 đến 4,780] và 1,162 [0,209 đến 2,248]. Bỏ từng lớp còn 2,493–3,287 và 0,877–1,366. So với phép tương tự trong cơ sở Hadamard là 3,749 [2,024 đến 5,767] và 1,181 [−0,076 đến 2,417]. Bằng chứng về cơ sở tọa độ chưa vững ở Ext‑2. Phép này không đo đối sánh ngữ nghĩa. Tám hàng gốc khớp V067. Có 5/1.836 lượt đổi thứ tự với điểm bằng nhau, sai lệch AP dưới 0,00009 điểm. 51 hàng gồm P và RootP trùng để kiểm tra. Chi phí cả lô 222,4 và 176,6 giây.

[CI](power.csv) · [Theo lớp](power_class.csv) · [Điểm](all_modes.csv) · [Mã](pilot1/code.tgz)

## Hậu kiểm ghép trên cùng sketch

Khi bên kia dùng query cố định, chuẩn hóa căn bậc hai làm lợi ích của fixed query giảm mạnh hơn ở đầu đọc CLS so với đầu đọc patch. Hiệu số phía sketch là +2,402 [1,104 đến 3,783] và +1,182 [0,148 đến 2,235]. Phía photo là +1,623 [0,801 đến 2,459] và +0,962 [0,353 đến 1,700]. Cả hai phía vẫn dương khi lần lượt bỏ từng lớp. Đối chứng xoay Hadamard phía sketch trên Ext‑2 có CI [−0,020 đến 2,774]. Đây là phân tích thăm dò sau pilot, chưa chứng minh nguyên nhân phía ngữ nghĩa hoặc cải thiện so với đối chứng mạnh.

[Phép tính](paired_readout.py) · [CI](paired_readout.csv) · [Bỏ lớp](paired_classes.csv)
