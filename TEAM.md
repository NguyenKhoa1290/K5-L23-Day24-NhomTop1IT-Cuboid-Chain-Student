# TEAM - Ngày 24

- Mã nhóm: NhomTop1IT
- Lớp: K5-L23

Dùng mã vai A đến E thống nhất theo từng vòng, T là tác giả, K1 và K2 là hai người kiểm khác nhau

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | A | B | C | C | B |
| L2 | B | C | D | D | C |
| L3 | C | D | E | E | D |
| L4 | D | E | A | A | E |
| L5 | E | A | B | B | A |

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi | B |
| Gom audit và snapshot | C (gom audit và điểm yếu), A (điều phối lịch chuyền, đồng hồ, snapshot và nộp bài) |
| Sprint script | D |
| Nghiệm thu QC 5 | E |

Mỗi người ghi một việc đã làm và một thay đổi sẽ thử ở vòng 2, đưa phần tự đánh giá và số liệu vào báo cáo riêng của nhóm

- Thành viên A (Nguyễn Đăng Khoa - 2A202603168): Đã điều phối đủ 35 snapshot, xử lý sạch 10 ca lỗi ở L4 K2 vòng 1 và tổng hợp present (pdf) 5 slide, ở vòng 2 áp dụng cổng QC 8 luật kết hợp chiếu 7 camera giúp giảm lỗi K1 bỏ lọt từ 1,90 xuống 0,27 lỗi trên 10 hộp và lỗi K1 gây thêm từ 7 xuống 0 (đạt 100% mục tiêu)
- Thành viên B (Bùi Văn Thắng - 2A202603150): Đã soạn guideline_v0, 4 đề xuất đã duyệt (ĐX-01 đến ĐX-04 trong cr_form) và guideline_v1 kèm changelog, xuất đủ 7 snapshot L2, bắt 18 lỗi ở L5 K2 vòng 1 và 5 lỗi E3 cắt nóc ở L1 K2 vòng 2. Ở vòng 2 áp dụng quét đủ 7 camera trong 30 m (ĐX-04), soi dấu X trắng (ĐX-03) và cổng QC checks.py giúp giảm tỷ lệ lỗi nặng E1+E5 trên L2 từ 4,23 (3/71) xuống 0,00 lỗi nặng/100 hộp (0/73, đạt 100% mục tiêu ≤ 1,35), tỷ lệ K1 bỏ lọt trên L5 còn 0,18 lỗi/10 hộp (1/56) và 0 lỗi gây thêm. Thay đổi tiếp tục duy trì: khi hạ đáy hộp theo ĐX-02 (≤ 0,20 m) thì luôn đối chiếu mặt cắt bên theo cụm điểm mái xe để tránh lỗi E3 cắt nóc.
- Thành viên C (Lê Đức Lượng - 2A202603137): Đã gom và chuẩn hóa 2 vòng nhật ký audit_log_r1 (115 dòng, 100% đủ bằng chứng) và audit_log_r2 (28 dòng, 100% đủ 14 cột), lập báo cáo điểm yếu member_report_v0 và member_report_v1 (mức đạt cải thiện nhóm 77,0% = 5,39/7,00 điểm, không xếp hạng), đóng góp số liệu Slide 3 cho present (pdf), xuất đủ 7 snapshot L3 và hoàn tất 6 lượt gán/kiểm (V2 bắt 6 lỗi E3 cắt nóc ở L1 và L2, 0 lỗi K1 gây thêm; lỗi E3 do tác giả T trên L3 giảm 61,4% từ 3,06 xuống 1,18/100 hộp và xóa 11 hộp ma, còn tổng E3+E6 gộp PL là 8,24/100 hộp sau khi K2 là D soi 7 cam bắt thêm 6 hộp ma PL). Thay đổi tiếp tục duy trì: kết hợp cổng QC checks.py với đối chiếu đủ 7 camera (lọc hộp ma R_DARK trên bồn cây) và kiểm đỉnh mái ở mặt cắt bên mỗi khi hạ đáy hộp theo ĐX-02.
- Thành viên D (Phạm Văn Hùng - 2A202603161): Đã viết checks.py 8 luật (recall vòng 1 0,544, vòng 2 0,250, đủ tử số và mẫu số trong script_report), xuất đủ 7 snapshot L4 và ở lượt K2 phần L3 vòng 2 sửa 7 lỗi mà hai lượt trước để lọt (6 hộp ma E6, 1 sai lớp E4); E6 tác giả trên L4 giảm từ 6,17 xuống 2,63 lỗi trên 100 hộp (đạt 84,9% mục tiêu). Thay đổi sẽ thử: khi R_CLUTTER gắn cờ một xe thật thì xem mặt cắt bên để bắt lỗi E3 cắt nóc, và đưa luật đề xuất rule_roof vào checks.py
