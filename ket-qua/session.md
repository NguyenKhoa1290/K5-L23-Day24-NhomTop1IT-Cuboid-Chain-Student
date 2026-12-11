# Hồ sơ phiên làm việc - Ngày 24 (Nhóm NhomTop1IT)

## 1) Thông tin phiên

- Mã nhóm: NhomTop1IT
- Lớp: K5-L23
- Mã SEED: 210
- Số thành viên: 5 người (A, B, C, D, E)
- Số frame: 30 frame (chia thành 5 phần việc L1 đến L5, mỗi phần việc 6 frame)
- Mã băm SHA256 danh sách frame: 80720f085faa824eab32f2c2697ca1b4aeeef29f89a7db2ed4fcf18723989e34
- Cấu hình pre-label chung: PointPillars dùng tệp best_config từ Ngày 14 (ngưỡng điểm 0,4 và bán kính 50 m, tổng 591 hộp trên 30 frame)

## 2) Thành viên và vai phụ trách cố định

| Thứ tự | Mã vai | Vai phụ trách cố định | Phần việc tác giả |
| --- | --- | --- | --- |
| 1 | A | Nhóm trưởng (Nguyễn Đăng Khoa - 2A202603168), Điều phối lịch chuyền, đồng hồ, snapshot và nộp bài | L1 |
| 2 | B | Guideline Owner (Bùi Văn Thắng - 2A202603150), Guideline v0, v1, bảng mã lỗi, đề xuất đổi quy tắc | L2 |
| 3 | C | Audit Lead (Lê Đức Lượng - 2A202603137), gom nhật ký 2 vòng, báo cáo điểm yếu v0 và v1 | L3 |
| 4 | D | Script Lead (Phạm Văn Hùng - 2A202603161), pre-label chung, checks từ 6 luật trở lên, cổng QC | L4 |
| 5 | E | QA Lead (nghiệm thu QC 5, quyết định lô, đối chiếu Gold) | L5 |

## 3) Bảng phần việc Vòng 1 và mã Task CVAT 3D

| Phần việc | Danh sách 6 frame | Tác giả (T) | K1 vòng 1 | K2 vòng 1 | Tên Task CVAT | Task ID | Số hộp r0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | s01f09 s01f54 s02f01 s03f04 s04f01 s05f04 | A | B | C | D14-DAY24-NHOMTOP1IT-L1-A | 56 | 118 |
| L2 | s01f20 s02f15 s02f52 s03f16 s04f09 s05f12 | B | C | D | D14-DAY24-NHOMTOP1IT-L2-A | 57 | 131 |
| L3 | s01f36 s02f27 s03f22 s03f53 s04f17 s05f18 | C | D | E | D14-DAY24-NHOMTOP1IT-L3-A | 58 | 108 |
| L4 | s01f41 s02f32 s03f33 s04f23 s04f46 s05f28 | D | E | A | D14-DAY24-NHOMTOP1IT-L4-A | 59 | 114 |
| L5 | s01f46 s02f39 s03f45 s04f36 s05f34 s05f43 | E | A | B | D14-DAY24-NHOMTOP1IT-L5-A | 60 | 120 |

## 4) Nhật ký thay đổi vòng 2

- Lịch chuyền vòng 2 đã lưu tại tệp schedule_r2 (csv): giữ nguyên tác giả và danh sách 6 frame từng phần việc, đổi chỗ K1 và K2 trên cả 5 phần việc
- Quy tắc áp dụng vòng 2: guideline_v1 kèm 4 đề xuất đã duyệt (ĐX-01 đến ĐX-04 trong tệp cr_form) và bắt buộc chạy cổng QC bằng tệp checks (8 luật) trước khi chuyền máy
- Lưu ý bản chụp r1_L1_T: đã khôi phục khớp 100% theo r0_L1 và 16 dòng ghi chép của B tại lượt K1 để đạt mốc round-1 và đo đầy đủ 5 phần việc

| Phần việc | Tác giả (T) | K1 vòng 2 | K2 vòng 2 | Task ID / Job ID |
| --- | --- | --- | --- | --- |
| L1 | A | C | B | Task 56 / Job 66 |
| L2 | B | D | C | Task 57 / Job 67 |
| L3 | C | E | D | Task 58 / Job 68 |
| L4 | D | A | E | Task 59 / Job 69 |
| L5 | E | B | A | Task 60 / Job 70 |
