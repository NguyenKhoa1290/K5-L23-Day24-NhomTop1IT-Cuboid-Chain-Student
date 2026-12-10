# Kế hoạch công việc cá nhân - Thành viên E (QA Lead)

## 1) Thông tin cá nhân và vai trò

- Mã vai trong nhóm: E
- Họ và tên: (điền họ và tên)
- Mã học viên: (điền mã học viên)
- Vai phụ trách cố định: QA Lead (rút mẫu nghiệm thu từ 60 cuboid trở lên, điều phối quét frame tìm E5, lập Phiếu QC 5 và ký quyết định lô, chủ trì tổng hợp đối chiếu Gold và tính hiệu suất)
- Phần việc tác giả phụ trách: L5 (6 frame cuối cùng trong gói 30 frame của nhóm)
- Máy chạy CVAT local cho L5: Máy E (địa chỉ http://localhost:8080)
- Tài khoản CVAT local: (điền tên đăng nhập, không ghi mật khẩu vào tệp này)

## 2) Lịch dây chuyền gán và kiểm chéo của E

| Vòng | Lượt 1 - Tác giả (T) | Lượt 2 - Người kiểm 1 (K1) | Lượt 3 - Người kiểm 2 (K2) |
| --- | --- | --- | --- |
| Vòng 1 (15 phút mỗi lượt) | Làm phần L5 tại máy E | Sang máy D kiểm phần L4 (tác giả D) | Sang máy C kiểm phần L3 (tác giả C, K1 là D) |
| Vòng 2 (13 phút mỗi lượt, có cổng QC) | Sửa phần L5 tại máy E | Sang máy C kiểm phần L3 (tác giả C) | Sang máy D kiểm phần L4 (tác giả D, K1 là A) |

Lưu ý khi làm K2 ở Vòng 1 (phần L3) và Vòng 2 (phần L4):
- Soi kỹ ít nhất 3 hộp để bắt cả lỗi do K1 gây thêm và ghi chính xác cột nguồn lỗi (T, K1 hoặc PL)
- Ghi chú trước các frame khó, frame thưa điểm hoặc frame có Truck và Bus để phục vụ lập hạn ngạch QC 5 nhanh chóng ở T7

## 3) Chi tiết công việc theo từng mốc thời gian

### Trước giờ thực hành
- Chấp nhận lời mời collaborator vào fork Public của A và clone repo về máy
- Kiểm tra Python 3 (từ bản 11 trở lên), bật CVAT 3D local tại http://localhost:8080, cài gói cvat-sdk khớp phiên bản và giải nén Data-VF ra ngoài vùng commit
- Mở thử trang Phiếu QC 5 (tệp qc5 định dạng html) và đọc kỹ 2 biểu mẫu mẫu qc5 và qc5-frames (định dạng csv) trong thư mục docs để thao tác thật nhanh trong 10 phút của T7
- Chuẩn bị tệp best_config (json) từ Ngày 14 gửi cho D so sánh ở T2

### Đầu giờ (14:00 đến 14:10) - Điểm danh và nhận phần việc
- Gửi họ tên và mã học viên cho A cập nhật vào tệp TEAM và session
- Kiểm tra đúng 6 mã frame thuộc phần L5 trong tệp schedule và ghi lại danh sách frame khó nếu Coach chỉ định

### T1 (14:10 đến 14:30) - Đồng hành chốt Guideline v0
- Tham gia cùng B chốt 5 quy tắc đo được và bảng mã lỗi E1 đến E8, chú ý đặc biệt ranh giới lỗi nặng và lỗi chính (nhất là E1 ngược đầu quá 90 độ, E4 nhầm Pedestrian với Cyclist và E5 thiếu vật trong 30 m) để chấm QC 5 thống nhất

### T2 (14:30 đến 14:45) - Pre-label phần việc L5
- Lấy đúng 6 mã frame của L5, chạy PointPillars theo cấu hình best_config chung do D chốt
- Tạo task CVAT 3D cho L5 (nếu Coach chưa tạo sẵn), kiểm đủ 6 frame và ảnh camera
- Nạp pre-label vào task trống và xuất ngay bản chụp gốc r0_L5 (csv) vào thư mục ket-qua/snapshots

### T3 (14:45 đến 15:30) - Dây chuyền vòng 1 (3 lượt x 15 phút)
- Lượt 1 (14:45 đến 15:00): sửa pre-label phần L5 tại máy E theo guideline_v0, lưu và xuất r1_L5_T (csv)
- Lượt 2 (15:01 đến 15:16): sang máy D kiểm phần L4, ghi nhật ký đầy đủ gửi C, lưu và xuất r1_L4_K1 (csv)
- Lượt 3 (15:17 đến 15:30): sang máy C kiểm phần L3, ghi rõ nguồn lỗi (T, K1, PL) gửi C, lưu và xuất r1_L3_K2 (csv)

### T4 (15:30 đến 16:05) - Phối hợp Sprint script và kiểm định cờ
- Hỗ trợ D viết 1 luật mới trong tệp checks (py)
- Chủ động mở các cờ không khớp audit bằng công cụ bev_viz trên máy cục bộ (tuyệt đối không commit ảnh) để kiểm tra bằng mắt, giúp D phân biệt chính xác đâu là cờ báo nhầm và đâu là lỗi thật bị bỏ sót

### T5 (16:05 đến 16:25) - Điểm yếu cá nhân và chuẩn bị kế hoạch QC 5
- Đọc bảng lỗi của riêng E từ báo cáo của C, chọn đúng 1 điểm yếu có số liệu, 1 hành động đo được và mục tiêu vòng 2 gửi C
- Chuẩn bị sẵn cấu trúc 2 tệp qc5 và qc5-frames (định dạng csv) và xác nhận danh sách frame khó Coach giao để tiết kiệm tối đa thời gian ở T7

### Phút 145 đến 150 (16:25 đến 16:30) - Cập nhật tiêu chuẩn nghiệm thu theo Guideline v1
- Cập nhật ngay yêu cầu mới của Coach (Đơn A hoặc Đơn B) và các đề xuất đã duyệt từ B vào bộ tiêu chí kiểm QC 5
- Ghi nhớ quy tắc đánh dấu ambiguous_pending bằng yes với những hộp còn mơ hồ do đề xuất đổi quy tắc đang chờ duyệt

### T6 (16:30 đến 17:10) - Dây chuyền vòng 2 có cổng QC (3 lượt x 13 phút)
- Lượt 1: sửa phần L5 tại máy E theo guideline_v1 và hành động cải thiện cá nhân, vượt cổng QC bằng tệp checks rồi xuất r2_L5_T (csv)
- Lượt 2: sang máy C kiểm phần L3, ghi nhật ký vòng 2 đủ cột co_bi_script_co gửi C, vượt cổng QC rồi xuất r2_L3_K1 (csv)
- Lượt 3: sang máy D kiểm phần L4, ghi nhật ký vòng 2 gửi C, vượt cổng QC rồi xuất r2_L4_K2 (csv)
- Gửi lại kết quả cải thiện vòng 2 của E cho C hoàn thiện báo cáo v1

### T7 (17:10 đến 17:20) - Chủ trì Nghiệm thu QC 5 và ký quyết định (10 phút)
- Khóa bộ 5 bản chụp K2 vòng 2 (r2_L1_K2 đến r2_L5_K2), lịch vòng 2, guideline_v1 và mốc commit trước khi kiểm
- Bốc mẫu ngẫu nhiên (ghi rõ mã seed) từ đúng bộ bản chụp v1 đã khóa, đảm bảo đủ tất cả hạn ngạch sau:
  1) Tổng tối thiểu 60 cuboid duy nhất trong bán kính 50 m của cả nhóm
  2) Tối thiểu 10 cuboid cho mỗi phần việc L1, L2, L3, L4, L5
  3) Tối thiểu 6 cuboid thuộc các frame khó do Coach chỉ định
  4) Tối thiểu 1 hộp Truck hoặc Bus nếu gói dữ liệu có
  5) Bao phủ cả dải khoảng cách trên 30 đến 50 m nếu có hộp
- Chia nhanh để cả 5 người cùng làm song song trong 6 phút: mỗi người kiểm chéo 12 cuboid (không phải phần mình làm tác giả) và quét tối thiểu 1 frame của người khác (ưu tiên frame thưa hoặc chưa có hộp, tổng tối thiểu 5 frame toàn nhóm) để tìm lỗi thiếu vật E5
- Gom kết quả đầy đủ vào 2 tệp qc5 (csv) và qc5-frames (csv) trong thư mục ket-qua (mỗi hộp tính đúng 1 lần theo mức lỗi cao nhất đã xác minh, riêng E5 trong 30 m là mức nặng, trên 30 đến 50 m là mức chính)
- Mở trang Phiếu QC 5 trong thư mục docs, nhập tổng số liệu từ hai nhật ký và áp dụng đúng thứ tự 6 bước quyết định:
  1) Có bất kỳ lỗi nặng nào trong mẫu cuboid hoặc có ít nhất 1 lỗi E5 nặng (trong 30 m) đã xác minh ở lượt quét frame -> chọn Rework
  2) Số liệu mâu thuẫn, dòng ngoài phạm vi hoặc thiếu thông tin bắt buộc -> chọn Hold để sửa phiếu và kiểm lại
  3) Còn thiếu hạn ngạch mẫu cuboid -> chọn Hold để kiểm tiếp
  4) Tỷ lệ lỗi chính vượt quá 5% số cuboid đã kiểm (ví dụ từ 4 trên 60 trở lên) -> chọn Rework
  5) Quét chưa đủ danh sách frame hoặc còn ca chờ phân xử ở một trong hai nhật ký -> chọn Hold
  6) Đạt tất cả điều kiện trên -> chọn Release
- Lưu văn bản quyết định vào tệp decision (định dạng md) hoặc tệp qc5 (định dạng pdf) trong thư mục ket-qua (không chèn ảnh camera, ảnh CVAT hay ảnh BEV) kèm căn cứ số liệu và tên người ký

### T8 (17:20 đến 17:35) - Chủ trì Đối chiếu Gold (15 phút)
- Ghi chép chính xác toàn bộ số liệu từ bảng chiếu Gold của Coach (tuyệt đối không lưu dữ liệu Gold vào kho lưu trữ) gồm: F1 từng lớp, F1 có trọng số, số ca ngược đầu quá 90 độ, sai số đáy trung bình, sai số kích thước trung bình, bảng chuyển tiếp T sang K1 và K1 sang K2 (số ca bắt thật, gây thêm và bỏ lọt)
- Phối hợp với C và cả nhóm soạn tệp gold_report (định dạng md) trong thư mục ket-qua gồm đầy đủ bảng số liệu đã ghi và 3 nhận xét bắt buộc có số liệu:
  1) Loại lỗi nào vẫn còn sót sau bản nhãn v1 và chiếm tỷ lệ bao nhiêu
  2) Một thao tác kiểm thực tế có thể gây thêm lỗi (đúng thành sai) kèm biện pháp phòng tránh cụ thể
  3) Một ca pre-label sai mà cả 3 lượt cùng giữ nguyên không ghi nhật ký nhưng đối chiếu Gold cho thấy sai (minh chứng cho nguyên tắc đồng thuận cao không đồng nghĩa với đúng)
- Tính hiệu suất làm việc của nhóm (tổng số cuboid trong 5 bản chụp v1 nhân 60, chia cho tổng số phút gán và kiểm của cả hai vòng) và thống kê riêng số hộp trong 30 m trước và sau để phục vụ diễn giải kết quả

### T9 (17:35 đến 18:00) - Slide trình bày, Exit ticket và nộp bài
- Chuẩn bị nội dung Slide 5 (quyết định QC 5 kèm căn cứ số liệu, hiệu suất và một bài học lớn từ đối chiếu Gold) gửi A ghép vào tệp present (pdf)
- Sẵn sàng giải trình căn cứ quyết định Release, Hold hoặc Rework trong phần hỏi đáp và tình huống khách trả lô
- Hoàn thành Exit ticket 3 câu cá nhân và nộp đường dẫn fork Public của nhóm lên hệ thống LMS trước hạn

## 4) Danh sách sản phẩm E chịu trách nhiệm trực tiếp

- Tệp qc5 (csv) đủ tối thiểu 60 cuboid và đủ mọi hạn ngạch bắt buộc, kèm mã seed lấy mẫu
- Tệp qc5-frames (csv) quét tối thiểu 1 frame mỗi phần việc (tổng tối thiểu 5 frame)
- Tệp decision (md) hoặc qc5 (pdf) có quyết định khớp hai nhật ký, căn cứ số liệu và người ký
- Tệp gold_report (md) đầy đủ số liệu từ bảng chiếu của Coach kèm 3 nhận xét có số liệu
- Đủ 7 bản chụp của phần việc L5 gồm r0_L5, r1_L5_T, r1_L5_K1, r1_L5_K2, r2_L5_T, r2_L5_K1, r2_L5_K2 (csv)
- Nội dung Slide 5 trong tệp present (pdf)

## 5) Phiếu theo dõi cải thiện cá nhân của E

- Điểm yếu vòng 1 (ghi rõ số liệu và đơn vị đo): (điền sau T5)
- Hành động cải thiện cụ thể ở vòng 2: (điền sau T5)
- Mục tiêu vòng 2 (khác số vòng 1, cùng đơn vị đo): (điền sau T5)
- Kết quả đo được ở vòng 2 và tỷ lệ đạt mục tiêu: (điền sau T6)
- Một việc đã làm tốt và một thay đổi thử ở vòng 2: (điền cuối buổi)

## 6) Bảng tự kiểm cuối buổi của E

- Bộ 5 bản chụp K2 vòng 2 dùng cho QC 5 trùng khớp hoàn toàn với bộ Coach dùng để đối chiếu Gold
- Phiếu QC 5 đủ hạn ngạch tối thiểu 60 cuboid, đủ quét frame từng phần việc và quyết định khớp chặt hai nhật ký
- Tệp gold_report chỉ chứa số liệu từ bảng chiếu và nhận xét, không chứa dữ liệu Gold thô
- Đã hoàn thành đủ 6 lượt gán và kiểm, xuất đủ 7 bản chụp của L5
- Đã hoàn thành Exit ticket cá nhân và nộp link fork Public lên LMS
