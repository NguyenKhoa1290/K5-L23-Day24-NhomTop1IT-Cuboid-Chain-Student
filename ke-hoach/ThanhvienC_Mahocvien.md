# Kế hoạch công việc cá nhân - Thành viên C (Audit Lead)

## 1) Thông tin cá nhân và vai trò

- Mã vai trong nhóm: C
- Họ và tên: (điền họ và tên)
- Mã học viên: (điền mã học viên)
- Vai phụ trách cố định: Audit Lead (gom nhật ký kiểm 2 vòng, chạy báo cáo thống kê lỗi, lập báo cáo điểm yếu v0 và v1, tính 7 điểm cải thiện của cả nhóm)
- Phần việc tác giả phụ trách: L3 (6 frame giữa trong gói 30 frame của nhóm)
- Máy chạy CVAT local cho L3: Máy C (địa chỉ http://localhost:8080)
- Tài khoản CVAT local: (điền tên đăng nhập, không ghi mật khẩu vào tệp này)

## 2) Lịch dây chuyền gán và kiểm chéo của C

| Vòng | Lượt 1 - Tác giả (T) | Lượt 2 - Người kiểm 1 (K1) | Lượt 3 - Người kiểm 2 (K2) |
| --- | --- | --- | --- |
| Vòng 1 (15 phút mỗi lượt) | Làm phần L3 tại máy C | Sang máy B kiểm phần L2 (tác giả B) | Sang máy A kiểm phần L1 (tác giả A, K1 là B) |
| Vòng 2 (13 phút mỗi lượt, có cổng QC) | Sửa phần L3 tại máy C | Sang máy A kiểm phần L1 (tác giả A) | Sang máy B kiểm phần L2 (tác giả B, K1 là D) |

Lưu ý khi làm K2 ở Vòng 1 (phần L1) và Vòng 2 (phần L2):
- Soi kỹ ít nhất 3 hộp để tìm cả lỗi do K1 gây thêm
- Giữ đúng box_id của bản chụp trước khi sửa để công cụ script_eval nối khớp chính xác giữa nhật ký và cờ script

## 3) Chi tiết công việc theo từng mốc thời gian

### Trước giờ thực hành
- Chấp nhận lời mời collaborator vào fork Public của A và clone repo về máy
- Kiểm tra Python 3 (từ bản 11 trở lên), bật CVAT 3D local tại http://localhost:8080, cài gói cvat-sdk khớp phiên bản và giải nén Data-VF ra ngoài vùng commit
- Xem trước 2 mẫu nhật ký audit_log_r1 và audit_log_r2 trong thư mục templates để nắm chắc danh sách 13 cột (vòng 1) và 14 cột (vòng 2)
- Chuẩn bị tệp best_config (json) từ Ngày 14 gửi cho D so sánh ở T2

### Đầu giờ (14:00 đến 14:10) - Điểm danh và chuẩn bị biểu mẫu nhật ký
- Gửi họ tên và mã học viên cho A cập nhật vào tệp TEAM và session
- Kiểm tra đúng 6 mã frame thuộc phần L3 trong tệp schedule
- Chuẩn bị sẵn mẫu nhập nhật ký vòng 1 dùng chung để 5 thành viên ghi nhanh và thống nhất cách viết mã vai A, B, C, D, E

### T1 (14:10 đến 14:30) - Thống nhất cách ghi nhật ký theo Guideline v0
- Cùng B và nhóm thống nhất bảng mã lỗi E1 đến E8 (và mã riêng nếu có)
- Nhắc cả nhóm quy tắc điền 13 cột nhật ký vòng 1 gồm: round (1), lat (L1 đến L5), frame (dạng s03f17), box_id (đúng ID trên snapshot đang kiểm), class, tac_gia, nguoi_kiem, luot (2 hoặc 3), ma_loi (E1 đến E8), muc (nang, chinh hoặc nhe), da_sua (co hoặc khong), nguon_loi (T, K1 hoặc PL), ghi_chu (bằng chứng ngắn gọn, có số đo nếu có)

### T2 (14:30 đến 14:45) - Pre-label phần việc L3
- Lấy đúng 6 mã frame của L3, chạy PointPillars theo cấu hình best_config chung do D chốt
- Tạo task CVAT 3D cho L3 (nếu Coach chưa tạo sẵn), kiểm đủ 6 frame và ảnh camera
- Nạp pre-label vào task trống và xuất ngay bản chụp gốc r0_L3 (csv) vào thư mục ket-qua/snapshots

### T3 (14:45 đến 15:30) - Dây chuyền vòng 1 và gom nhật ký vòng 1
- Lượt 1 (14:45 đến 15:00): sửa pre-label phần L3 tại máy C theo guideline_v0, lưu và xuất r1_L3_T (csv)
- Lượt 2 (15:01 đến 15:16): sang máy B kiểm phần L2, ghi nhật ký đầy đủ, lưu và xuất r1_L2_K1 (csv)
- Lượt 3 (15:17 đến 15:30): sang máy A kiểm phần L1, ghi rõ nguồn lỗi (T, K1, PL), lưu và xuất r1_L1_K2 (csv)
- Ngay cuối T3: gom toàn bộ dòng lỗi của 5 thành viên thành tệp audit_log_r1 (định dạng csv) trong thư mục ket-qua
- Soát chất lượng nhật ký trước khi bàn giao cho D chạy T4: kiểm không thiếu cột, không trùng tiêu đề, tối thiểu 90% dòng có đủ mã lỗi, mức độ, nguồn lỗi nhất quán và bằng chứng quan sát, kiểm đúng mã vai khớp với tệp schedule

### T4 (15:30 đến 16:05) - Hỗ trợ Sprint script
- Chạy sớm công cụ audit_report trong thư mục scripts trên audit_log_r1 để cung cấp ngay cho D danh sách mã lỗi xuất hiện nhiều nhất ở vòng 1
- Phối hợp với D đối chiếu các trường hợp lỗi có mã box_id ngoài mẫu (như E5 thiếu vật chưa có hộp) để giải thích rõ trong báo cáo script

### T5 (16:05 đến 16:25) - Chủ trì Báo cáo điểm yếu v0 (member_report_v0)
- Chạy công cụ audit_report với tham số lịch vòng 1 để xuất báo cáo thống kê dạng json làm căn cứ
- Lập tệp member_report_v0 (định dạng md) trong thư mục ket-qua gồm đầy đủ các phần:
  1) Nguồn dữ liệu (tổng số dòng và tổng số lỗi tìm thấy sau lượt 3)
  2) Bảng 1: Mã lỗi theo tác giả (A đến E với từng mã E1 đến E8 và tổng)
  3) Bảng 2: Lỗi bị bỏ lọt theo người kiểm (lỗi K1 bỏ qua mà K2 tìm ra, cộng cột số lỗi gây thêm)
  4) Bảng mỗi người một điểm yếu và một hành động: yêu cầu cả 5 thành viên tự đọc dòng của mình để chốt 1 điểm yếu có số liệu cụ thể, 1 hành động đo được ở vòng 2 và 1 chỉ số mục tiêu rõ ràng (khác số vòng 1, có đơn vị đo chung như tỷ lệ lỗi hoặc số lỗi trên 10 hộp)
  5) Bảng lỗi lặp lại cả nhóm kèm quy tắc gây ra và mã đề xuất đổi quy tắc (chuyển số liệu này cho B điền vào cr_form)
  6) Lưu ý bắt buộc: báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng người
- Rà soát từng câu văn để chắc chắn không có dòng kết luận thiếu số liệu và tuyệt đối không có câu so sánh xếp hạng thành viên

### Phút 145 đến 150 (16:25 đến 16:30) - Chuẩn bị mẫu nhật ký vòng 2
- Cập nhật mẫu nhật ký vòng 2 với cột số 14 là co_bi_script_co (ghi co hoặc khong) và nhắc cả nhóm ghi thêm cột này ở T6
- Lưu lại danh sách mục tiêu vòng 2 đã chốt của 5 thành viên trước khi bắt đầu T6

### T6 (16:30 đến 17:10) - Dây chuyền vòng 2, gom nhật ký và tính điểm cải thiện
- Lượt 1: sửa phần L3 tại máy C theo guideline_v1 và hành động cải thiện cá nhân, chạy cổng QC trước khi chuyền, xuất r2_L3_T (csv)
- Lượt 2: sang máy A kiểm phần L1, ghi nhật ký vòng 2 đủ 14 cột, chạy cổng QC và xuất r2_L1_K1 (csv)
- Lượt 3: sang máy B kiểm phần L2, ghi nhật ký vòng 2 đủ 14 cột, chạy cổng QC và xuất r2_L2_K2 (csv)
- Gom toàn bộ nhật ký vòng 2 thành tệp audit_log_r2 (định dạng csv) trong thư mục ket-qua và rà soát tối thiểu 90% dòng đủ mã lỗi, mức, nguồn lỗi và bằng chứng
- Chạy lại công cụ audit_report với lịch schedule_r2 để lấy số liệu vòng 2
- Soạn tệp member_report_v1 (định dạng md) bằng cách đo lại chỉ số cá nhân của cả 5 người trên cùng định nghĩa, đơn vị và cơ sở so sánh với vòng 1
- Tính tỷ lệ đạt mục tiêu từng người bằng công thức: (số vòng 2 trừ số vòng 1) chia cho (mục tiêu trừ số vòng 1), giới hạn trong khoảng từ 0 đến 1 (nếu giữ nguyên, xấu đi hoặc thiếu số liệu thì tính 0), rồi tính điểm cải thiện dự kiến của nhóm bằng 7 nhân trung bình tỷ lệ của cả 5 người
- Ghi rõ các yếu tố thay đổi giữa hai vòng (vai K1 và K2 đã đổi chỗ, số lượng hộp, thay đổi quy tắc v1) cùng 3 dòng kết luận có số liệu

### T7 và T8 (17:10 đến 17:35) - Hỗ trợ QC 5 và đối chiếu Gold
- Thực hiện kiểm chéo 12 cuboid và quét tối thiểu 1 frame của phần việc khác theo phân bổ của E
- Đối chiếu nhật ký vòng 1 và vòng 2 cùng E khi Coach mở Gold để tìm ra các ca mà cả 3 lượt không ghi lỗi nhưng Gold chỉ ra vẫn sai

### T9 (17:35 đến 18:00) - Slide trình bày, Exit ticket và nộp bài
- Chuẩn bị bảng số liệu gọn đẹp và nội dung Slide 3 (điểm yếu từng thành viên, hành động đo được và kết quả trước sau vòng 2 có số liệu cụ thể) gửi A ghép vào tệp present (pdf)
- Làm Exit ticket 3 câu cá nhân và nộp link fork Public của nhóm lên hệ thống LMS trước hạn

## 4) Danh sách sản phẩm C chịu trách nhiệm trực tiếp

- Tệp audit_log_r1 (csv) và audit_log_r2 (csv) đạt từ 90% dòng trở lên đủ mã lỗi, mức độ, nguồn lỗi nhất quán và bằng chứng
- Tệp member_report_v0 (md) và member_report_v1 (md) đủ 5 thành viên, có số liệu so sánh cùng cơ sở và tính tỷ lệ đạt mục tiêu cải thiện
- Đủ 7 bản chụp của phần việc L3 gồm r0_L3, r1_L3_T, r1_L3_K1, r1_L3_K2, r2_L3_T, r2_L3_K1, r2_L3_K2 (csv)
- Nội dung và bảng số liệu cho Slide 3 trong tệp present (pdf)

## 5) Phiếu theo dõi cải thiện cá nhân của C

- Điểm yếu vòng 1 (ghi rõ số liệu và đơn vị đo): (điền sau T5)
- Hành động cải thiện cụ thể ở vòng 2: (điền sau T5)
- Mục tiêu vòng 2 (khác số vòng 1, cùng đơn vị đo): (điền sau T5)
- Kết quả đo được ở vòng 2 và tỷ lệ đạt mục tiêu: (điền sau T6)
- Một việc đã làm tốt và một thay đổi thử ở vòng 2: (điền cuối buổi)

## 6) Bảng tự kiểm cuối buổi của C

- Cả hai tệp nhật ký vòng 1 và vòng 2 đều đủ cột, khớp mã vai với lịch chuyền và đạt từ 90% dòng trở lên có đủ bằng chứng
- Báo cáo điểm yếu v0 và v1 không xếp hạng người, mọi kết luận đều có số liệu cụ thể và giữ cùng đơn vị so sánh
- Đã hoàn thành đủ 6 lượt gán và kiểm, xuất đủ 7 bản chụp của L3
- Đã tham gia kiểm mẫu QC 5, hoàn thành Exit ticket cá nhân và nộp link fork Public lên LMS
