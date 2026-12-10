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
- Thành viên D (Phạm Văn Hùng - 2A202603161): Đã viết checks.py 8 luật (recall vòng 1 0,544, vòng 2 0,250, đủ tử số và mẫu số trong script_report), xuất đủ 7 snapshot L4 và ở lượt K2 phần L3 vòng 2 sửa 7 lỗi mà hai lượt trước để lọt (6 hộp ma E6, 1 sai lớp E4); E6 tác giả trên L4 giảm từ 6,17 xuống 2,63 lỗi trên 100 hộp (đạt 84,9% mục tiêu). Thay đổi sẽ thử: khi R_CLUTTER gắn cờ một xe thật thì xem mặt cắt bên để bắt lỗi E3 cắt nóc, và đưa luật đề xuất rule_roof vào checks.py
