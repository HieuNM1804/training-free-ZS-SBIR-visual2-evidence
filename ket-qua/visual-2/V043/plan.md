# V043 · Thông tin CLS đi vào MLP10

Khóa 2026-12-27T22:19:07.222101+07:00. Mức tăng biên qua MLP10 thấp hơn 0,085 và 0,036 ở nhóm đa số khó V035. P112 tách CLS block 11, P114 tách đường cộng. Có thể CLS truyền tín hiệu sai lớp qua MLP10 hoặc đây là thông tin hữu ích.

Giữ P01, Qproj và trọng số attention. Mỗi head lấy g là trọng số CLS, v là value CLS, t là trung bình value có điều kiện trên patch, b=Σgt/Σg. Trừ D=O[g(v−b)] khỏi đầu vào LN2 của MLP10 ở 49 patch, giữ nguyên đường cộng. Null tráo g trong D, Angle khớp góc theo Null, SkipOnly chỉ trừ trên đường cộng, Both trừ ở cả hai. Thêm phép nhân QK và chiếu 49 patch. Không dò, chưa khẳng định mới.

Mẫu 35 tách rời 300/252, đủ gallery, seed 42. Giữ khi biên nhóm đa số khó tăng so Null trên 0,01 mỗi tập, B hơn các đối chứng cơ chế và hơn SR, Psham, V016, QprojSR, QprojSham ≥2 điểm Ext‑1 và >1 Ext‑2, CI95 bootstrap lớp 10.000 và bỏ lớp dương, tăng ròng hơn một ảnh đúng ngoài nguồn mỗi sketch ở top 200 và AP ngoài nguồn sửa hơn phá. Thiếu thì loại. TU khóa.
