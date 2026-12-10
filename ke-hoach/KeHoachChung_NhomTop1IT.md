# Kế hoạch chung của nhóm 5 người (Ngày 24 - Dây chuyền cuboid)

## 1) Thông tin chung của nhóm

- Tên kho lưu trữ mẫu: K5-L23-Day24-NhomTop1IT-Cuboid-Chain-Student
- Tên fork Public khi nộp bài: K5-Level-DAY24-NhomTop1IT-CuboidChain (thay Level bằng mã lớp, viết liền không dấu, mở chế độ Public và mời đủ 5 thành viên làm collaborator)
- Mã nhóm: NhomTop1IT
- Lớp: (điền mã lớp)
- Mã phiên và SEED: (điền khi Coach công bố đầu giờ)
- Quy mô gói dữ liệu: 30 frame (6 frame mỗi thành viên), chia thành 5 phần việc từ L1 đến L5
- Thời lượng thực hành: 240 phút (từ 14:00 đến 18:00)

## 2) Danh sách thành viên, mã học viên và phân vai cố định

| Mã vai | Họ và tên | Mã học viên | Chức vụ và vai phụ trách cố định | Phần việc tác giả | Tệp kế hoạch riêng |
| --- | --- | --- | --- | --- | --- |
| A | (điền họ tên) | (điền mã học viên) | Nhóm trưởng, Điều phối lịch chuyền, quản lý snapshot, kiểm tra cấu trúc và nộp bài | L1 (6 frame) | ThanhvienA_Mahocvien (md) |
| B | (điền họ tên) | (điền mã học viên) | Guideline Owner (Phụ trách Guideline và Mã lỗi) | L2 (6 frame) | ThanhvienB_Mahocvien (md) |
| C | (điền họ tên) | (điền mã học viên) | Audit Lead (Phụ trách Nhật ký kiểm và Báo cáo điểm yếu) | L3 (6 frame) | ThanhvienC_Mahocvien (md) |
| D | (điền họ tên) | (điền mã học viên) | Script Lead (Phụ trách Pre-label chung, Script kiểm lỗi và Cổng QC) | L4 (6 frame) | ThanhvienD_Mahocvien (md) |
| E | (điền họ tên) | (điền mã học viên) | QA Lead (Phụ trách Nghiệm thu QC 5 và Đối chiếu Gold) | L5 (6 frame) | ThanhvienE_Mahocvien (md) |

Quy ước sử dụng mã học viên và mã vai:
- Thông tin họ tên và mã học viên dùng để điểm danh, quản lý nhóm, đối chiếu link nộp fork Public trên LMS và bài Exit ticket cuối buổi
- Trong toàn bộ lịch chuyền, nhật ký lỗi và báo cáo điểm yếu, nhóm dùng thống nhất mã vai A, B, C, D, E để công cụ tự động đối chiếu chính xác

## 3) Ma trận dây chuyền gán và kiểm chéo (Vòng 1 và Vòng 2)

Nguyên tắc bắt buộc:
- Vai phụ trách cố định không thay thế việc gán và kiểm, cả 5 thành viên đều phải làm đủ 3 lượt Tác giả (T), Người kiểm 1 (K1) và Người kiểm 2 (K2)
- Task của phần việc nào đặt cố định trên CVAT local tại máy của tác giả phần việc đó, K1 và K2 sang trực tiếp máy tác giả để kiểm và xuất bản chụp, không chuyển task sang máy khác
- Ở Vòng 2, giữ nguyên tác giả và 6 frame của từng phần việc, đổi chỗ K1 và K2 khớp đúng đầu ra của công cụ session vòng 2

### Phân vai theo từng phần việc

| Phần việc | Máy chạy CVAT | Tác giả (T) | Vòng 1: K1 | Vòng 1: K2 | Vòng 2: K1 | Vòng 2: K2 |
| --- | --- | --- | --- | --- | --- | --- |
| L1 (6 frame) | Máy A | A | B | C | C | B |
| L2 (6 frame) | Máy B | B | C | D | D | C |
| L3 (6 frame) | Máy C | C | D | E | E | D |
| L4 (6 frame) | Máy D | D | E | A | A | E |
| L5 (6 frame) | Máy E | E | A | B | B | A |

### Lịch di chuyển theo từng lượt của từng thành viên

| Thành viên | Vòng 1 - Lượt 1 (T) | Vòng 1 - Lượt 2 (K1) | Vòng 1 - Lượt 3 (K2) | Vòng 2 - Lượt 1 (T) | Vòng 2 - Lượt 2 (K1) | Vòng 2 - Lượt 3 (K2) |
| --- | --- | --- | --- | --- | --- | --- |
| A | L1 (máy A) | L5 (sang máy E) | L4 (sang máy D) | L1 (máy A) | L4 (sang máy D) | L5 (sang máy E) |
| B | L2 (máy B) | L1 (sang máy A) | L5 (sang máy E) | L2 (máy B) | L5 (sang máy E) | L1 (sang máy A) |
| C | L3 (máy C) | L2 (sang máy B) | L1 (sang máy A) | L3 (máy C) | L1 (sang máy A) | L2 (sang máy B) |
| D | L4 (máy D) | L3 (sang máy C) | L2 (sang máy B) | L4 (máy D) | L2 (sang máy B) | L3 (sang máy C) |
| E | L5 (máy E) | L4 (sang máy D) | L3 (sang máy C) | L5 (máy E) | L3 (sang máy C) | L4 (sang máy D) |

## 4) Lộ trình phối hợp theo khung giờ 240 phút

| Khung giờ | Chặng | Chủ trì | Phối hợp cả nhóm | Đầu ra và mốc kiểm tra |
| --- | --- | --- | --- | --- |
| 14:00 đến 14:10 | Điểm danh, mở phiên, chia phần việc | A | B, C, D, E chốt mã học viên, kiểm 6 frame được giao | Tệp session (md), schedule (csv), TEAM (md) |
| 14:10 đến 14:30 | T1: Guideline v0 và mã lỗi | B | Cả nhóm chốt 5 quy tắc đo được, mã E1 đến E8, gán thử 2 frame | Tệp guideline_v0 (md) tối đa 1 trang |
| 14:30 đến 14:45 | T2: Pre-label PointPillars | D | 5 người chọn chung best_config, nạp pre-label và xuất r0 | 5 task CVAT, 5 bản chụp r0_L1 đến r0_L5 (csv) |
| 14:45 đến 15:30 | T3: Dây chuyền vòng 1 (3 lượt x 15 phút) | A canh giờ, C gom audit | 5 người làm T, K1, K2, xuất snapshot ngay khi xong mỗi lượt | 15 bản chụp vòng 1 (csv), audit_log_r1 (csv), chạy labkit mốc round-1 |
| 15:30 đến 16:05 | T4: Sprint script (35 phút) | D | A, B, C, E hỗ trợ thêm tối thiểu 3 luật mới và kiểm cờ bev_viz | Tệp checks (py) từ 6 luật trở lên, script_report (md) |
| 16:05 đến 16:25 | T5: Điểm yếu v0 và đề xuất đổi quy tắc | C (báo cáo), B (đề xuất) | Mỗi người chốt 1 điểm yếu, 1 hành động, 1 mục tiêu vòng 2 | Tệp member_report_v0 (md), cr_form (csv) tối thiểu 3 đề xuất |
| 16:25 đến 16:30 | Đơn đổi yêu cầu và đổi lịch vòng 2 | A (lịch), B (guideline), D (script) | Cả nhóm tiếp nhận Đơn A hoặc Đơn B của Coach | Tệp schedule_r2 (csv), guideline_v1 (md), cập nhật checks (py) |
| 16:30 đến 17:10 | T6: Dây chuyền vòng 2 có cổng QC | A canh giờ, C gom audit, D hỗ trợ QC | Bắt buộc chạy checks trước khi chuyền máy, đo lại mục tiêu | 15 bản chụp vòng 2 (csv), audit_log_r2 (csv), member_report_v1 (md) |
| 17:10 đến 17:20 | T7: Phiếu QC 5 và quyết định | E | Mỗi người kiểm chéo 12 cuboid và quét 1 frame của người khác | Tệp qc5 (csv), qc5-frames (csv), decision (md) hoặc qc5 (pdf), chạy labkit mốc qc |
| 17:20 đến 17:35 | T8: Mở Gold ẩn | E | Cả nhóm ghi bảng chiếu Coach và viết 3 nhận xét có số liệu | Tệp gold_report (md) |
| 17:35 đến 17:55 | T9: Trình bày 5 slide và xử lý tình huống | A | Trình bày 3 phút, hỏi đáp 1 phút, xử lý tình huống khách trả lô | Tệp present (pdf) đủ 5 slide, chạy labkit mốc submit |
| 17:55 đến 18:00 | Exit ticket và nộp bài | Cả 5 người | Tự làm 3 câu trắc nghiệm cá nhân, A push fork, 5 người nộp LMS | Phiếu Exit ticket cá nhân và link fork Public trên LMS |

## 5) Bảng mã lỗi chung (E1 đến E8)

| Mã lỗi | Tên lỗi | Cách nhận diện nhanh | Mức mặc định |
| --- | --- | --- | --- |
| E1 | Sai hướng | Yaw lệch quá 90 độ là ngược đầu (mức nặng), lệch 30 đến 90 độ là lệch hướng (mức chính) | Nặng hoặc chính |
| E2 | Sai đáy z | Đáy hộp lơ lửng hoặc chìm quá 0,3 m so với mặt đường | Chính |
| E3 | Sai kích thước | Dài, rộng hoặc cao lệch quá 15% so với vật hoặc ngoài bảng kích thước chuẩn Day 13 | Chính |
| E4 | Sai lớp | Nhầm Car/Truck, Bus/Truck hoặc Pedestrian/Cyclist (riêng nhầm Pedestrian với Cyclist là mức nặng) | Nặng hoặc chính |
| E5 | Thiếu vật | Vật có đủ điểm hoặc thấy rõ trên camera trong 50 m mà chưa có hộp (trong 30 m là mức nặng, trên 30 đến 50 m là mức chính) | Nặng hoặc chính |
| E6 | Hộp ma | Hộp không có vật thật (ít điểm, trùng mặt đất, tường, cây hoặc hộp chồng lấn) | Chính |
| E7 | Lệch tâm | Kiểm bằng mắt thấy tâm lệch rõ quá 0,3 m so với cụm điểm (đo với Gold có BEV-IoU từ 0,50 đến dưới 0,70) | Chính |
| E8 | Sai thuộc tính che khuất | Thuộc tính occluded bật hoặc tắt sai so với ngưỡng 15 đến 20% của Day 13 | Nhẹ |

Nhóm có thể bổ sung tối đa 2 mã lỗi riêng (E9 và E10) ở T1 nếu cần, bắt buộc kèm tiêu chí nhận diện và mức độ trong guideline_v0

## 6) Danh mục hồ sơ nộp trong thư mục ket-qua và người phụ trách

| Mốc | Tệp hồ sơ trong thư mục ket-qua | Người chịu trách nhiệm chính |
| --- | --- | --- |
| Đầu buổi và Vòng 1 | TEAM (md), session (md), schedule (csv) | A |
| Vòng 1 | guideline_v0 (md) | B |
| Vòng 1 | audit_log_r1 (csv) | C |
| Vòng 1 | 20 bản chụp trong ket-qua/snapshots: r0_L1 đến r0_L5 và r1_L1 đến r1_L5 (T, K1, K2) | A kiểm đủ, 5 người tự xuất phần mình |
| T4 và T5 | checks (py), script_report (md) | D |
| T5 | member_report_v0 (md) | C |
| T5 | cr_form (csv) | B |
| Vòng 2 | schedule_r2 (csv) | A |
| Vòng 2 | guideline_v1 (md) | B |
| Vòng 2 | audit_log_r2 (csv), member_report_v1 (md) | C |
| Vòng 2 | 15 bản chụp trong ket-qua/snapshots: r2_L1 đến r2_L5 (T, K1, K2) | A kiểm đủ, 5 người tự xuất phần mình |
| T7 QC 5 | qc5 (csv), qc5-frames (csv), decision (md) hoặc qc5 (pdf) | E |
| T8 Gold | gold_report (md) | E |
| T9 Trình bày | present (pdf) đủ 5 slide | A tổng hợp, cả nhóm đóng góp nội dung |

Tổng số bản chụp (snapshot) của nhóm 5 người là 35 tệp csv trong thư mục ket-qua/snapshots (7 tệp mỗi phần việc)

## 7) Phân công biên soạn 5 slide trình bày (tệp present định dạng pdf)

Lưu ý: nếu thiếu thời gian, Coach có thể chỉ gọi trình bày 3 slide nhưng hồ sơ nộp vẫn bắt buộc đủ 5 slide, chỉ dùng bảng, biểu đồ và sơ đồ, tuyệt đối không chèn ảnh camera, ảnh chụp CVAT hay ảnh BEV

- Slide 1 (Gói frame và kết quả pre-label gồm accept, edit, delete, missed trên một phần việc): D chuẩn bị số liệu
- Slide 2 (Dây chuyền, phân vai 5 người và sơ đồ lượt chuyền): A và B chuẩn bị
- Slide 3 (Điểm yếu, hành động và kết quả trước sau vòng 2 có số liệu): C chuẩn bị
- Slide 4 (Script kiểm lỗi: luật bắt tốt nhất, bảng recall và precision kèm tử số và mẫu số): D chuẩn bị
- Slide 5 (Quyết định QC 5 và một bài học lớn từ đối chiếu Gold): E chuẩn bị
- Tổng hợp, chuẩn hóa số liệu và xuất PDF: A phụ trách

## 8) Thang điểm 100 và quy định bảo vệ điểm số

### Phân bổ thang điểm
- Đối chiếu Gold (từ bộ 5 bản chụp K2 vòng 2 đã khóa ở T7): 23 điểm (15 điểm F1 có trọng số, 4 điểm hướng đầu, 4 điểm sai đáy và kích thước)
- Sprint script và cổng QC: 15 điểm
- Điểm yếu, hành động và mức cải thiện của 5 thành viên: 15 điểm (8 điểm phân tích và 7 điểm cải thiện)
- Nhật ký kiểm và mã lỗi: 12 điểm
- Guideline v0 sang v1: 10 điểm
- Nghiệm thu QC 5: 10 điểm
- Trình bày 5 slide: 8 điểm
- Exit ticket cá nhân (3 câu trắc nghiệm): 7 điểm

### Các lỗi bị trừ điểm hoặc vi phạm quy chế cần tránh tuyệt đối
- Kết luận thiếu số liệu: trừ 5 điểm mỗi câu (tối đa trừ 10 điểm)
- Đổi quy tắc ngoài quy trình (tự sửa bằng miệng không qua cr_form đã duyệt): trừ 5 điểm
- Xếp hạng người kiểm trong báo cáo điểm yếu: trừ 5 điểm
- Sử dụng dữ liệu Gold từ nguồn ngoài buổi: loại toàn bộ 23 điểm phần đối chiếu Gold
- Đưa tệp cấm lên fork Public: tuyệt đối không commit tệp BIN, PCD, ảnh camera, ảnh BEV trong ket-qua/bev, ảnh chụp màn hình CVAT, thông tin đăng nhập CVAT hay dữ liệu Gold
- Đo script sai bản chụp: không đo recall và precision trên bản chụp K2, chỉ đo trên bản chụp T và K1 của đủ 5 phần việc
