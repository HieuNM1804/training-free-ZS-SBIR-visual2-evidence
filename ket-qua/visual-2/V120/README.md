# V120 · Tách đường patch qua CLS10 về chính nó

**Loại.** Pilot 300 và 252 sketch, toàn gallery, seed 42, train.ipynb offline hai T4. TU khóa. B đạt 72,104 và 67,618, hơn CLIP 42,299 và 31,815. So QprojSR là −0,002 [−0,014 đến 0,010] và +0,019 [0,001 đến 0,039]. Không vượt Null. So V105 Ext‑1 và V107 Ext‑2 là −0,147 và −0,412. Bootstrap theo lớp 10.000 lần. Ảnh đúng ngoài nguồn vào/ra top 200 là 66/62 và 46/50. Cặp đồng thuận ngoài nguồn sửa/phá 812/700 và 173/594. Cả 1.080 kiểm tra thứ tự đều khớp.

[Kế hoạch](plan.md) · [Bảng điểm](results.csv) · [CI và bỏ lớp](band.csv) · [Mã](pilot1/code.tgz) · [Chi phí](pilot1/cost.csv)
