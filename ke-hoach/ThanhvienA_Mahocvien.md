# Kế hoạch công việc cá nhân - Thành viên A (Nhóm trưởng)

## 1) Thông tin cá nhân và vai trò

- Mã vai trong nhóm: A
- Chức vụ: Nhóm trưởng
- Họ và tên: (điền họ và tên)
- Mã học viên: (điền mã học viên)
- Vai phụ trách cố định: Điều phối lịch chuyền và đồng hồ, quản lý fork Public, kiểm soát tên tệp và 35 bản chụp snapshot, kiểm tra cấu trúc hồ sơ bằng labkit, tổng hợp slide và nộp bài
- Phần việc tác giả phụ trách: L1 (6 frame đầu tiên trong gói 30 frame của nhóm)
- Máy chạy CVAT local cho L1: Máy A (địa chỉ http://localhost:8080)
- Tài khoản CVAT local: (điền tên đăng nhập, không ghi mật khẩu vào tệp này)

## 2) Lịch dây chuyền gán và kiểm chéo của A

| Vòng | Lượt 1 - Tác giả (T) | Lượt 2 - Người kiểm 1 (K1) | Lượt 3 - Người kiểm 2 (K2) |
| --- | --- | --- | --- |
| Vòng 1 (15 phút mỗi lượt) | Làm phần L1 tại máy A | Sang máy E kiểm phần L5 (tác giả E) | Sang máy D kiểm phần L4 (tác giả D, K1 là E) |
| Vòng 2 (13 phút mỗi lượt, có cổng QC) | Sửa phần L1 tại máy A | Sang máy D kiểm phần L4 (tác giả D) | Sang máy E kiểm phần L5 (tác giả E, K1 là B) |

Lưu ý khi làm K2 ở Vòng 1 (phần L4) và Vòng 2 (phần L5):
- Bắt buộc soi kỹ ít nhất 3 hộp để bắt cả lỗi mà K1 có thể đã làm hỏng
- Phân biệt rõ cột nguồn lỗi khi ghi nhật ký gồm T (lỗi của tác giả), K1 (lỗi do người kiểm 1 gây thêm) và PL (lỗi từ pre-label chưa ai sửa)

## 3) Chi tiết công việc theo từng mốc thời gian

### Trước giờ thực hành
- Tạo fork Public từ repo Student gốc theo đúng tên quy ước K5-Level-DAY24-NhomTop1IT-CuboidChain và mời B, C, D, E làm collaborator
- Nhắc cả 4 thành viên clone đúng fork của nhóm, kiểm tra Python 3 (từ bản 11 trở lên), bật CVAT 3D local (nhánh 2 từ bản 83 trở lên) và cài cvat-sdk trùng hai số đầu phiên bản với CVAT
- Giải nén gói Data-VF ra ngoài vùng commit (thư mục data hoặc ngoài repo) và chạy lệnh kiểm tra môi trường đến khi báo Sẵn sàng
- Kiểm tra cấu hình best_config (định dạng json) từ Ngày 14 để gửi cho D so sánh ở T2

### Đầu giờ (14:00 đến 14:10) - Điểm danh và mở phiên
- Nhận gói 30 mã frame, mã nhóm và mã SEED từ Coach
- Lưu đủ 30 mã frame theo đúng thứ tự vào tệp frames (định dạng txt) trong thư mục local
- Chạy công cụ session trong thư mục scripts cho 5 mã vai A, B, C, D, E để tạo tệp schedule (định dạng csv) trong thư mục ket-qua
- Ghi mã nhóm, SEED, mã băm SHA256 của danh sách frame, danh sách thành viên (kèm mã học viên và vai phụ trách) và bảng lịch vòng 1 vào tệp session (định dạng md)
- Điền đầy đủ bảng nhóm vào tệp TEAM (định dạng md) rồi lưu bản hoàn chỉnh vào thư mục ket-qua
- Mở trang đồng hồ canh giờ trong thư mục docs để điều phối thời gian cho cả buổi

### T1 (14:10 đến 14:30) - Đồng hành chốt Guideline v0
- Cùng B và cả nhóm thống nhất 5 quy tắc đo được có Rule ID và bảng mã lỗi E1 đến E8
- Hỗ trợ kiểm tra độ dài guideline_v0 không vượt quá 1 trang và không chứa quy tắc cảm tính

### T2 (14:30 đến 14:45) - Pre-label phần việc L1
- Lấy đúng 6 mã frame của phần L1 từ tệp schedule
- Chạy PointPillars cho 6 frame của L1 theo cấu hình best_config chung mà D vừa chốt
- Tạo task CVAT 3D cho L1 (nếu Coach chưa chuẩn bị sẵn), kiểm đủ 6 frame kèm ảnh camera
- Nạp pre-label vào task trống và xuất ngay bản chụp gốc r0_L1 (định dạng csv) vào thư mục ket-qua/snapshots (tuyệt đối không sửa bản r0)
- Kiểm tra xác nhận cả 5 thành viên đã có đủ 5 bản chụp gốc r0_L1 đến r0_L5 trước 14:45

### T3 (14:45 đến 15:30) - Dây chuyền vòng 1 (3 lượt x 15 phút)
- Canh giờ chuẩn 15 phút mỗi lượt và 1 phút chuyển máy cho cả 5 thành viên
- Lượt 1 (14:45 đến 15:00): sửa pre-label phần L1 tại máy A theo guideline_v0 (xóa hộp ma, thêm hộp thiếu, chỉnh hướng, đáy, kích thước, lớp, thuộc tính che khuất), lưu và xuất r1_L1_T (csv) ngay trước khi B sang kiểm
- Lượt 2 (15:01 đến 15:16): sang máy E kiểm phần L5, sửa lỗi tìm được, ghi đầy đủ từng dòng nhật ký gửi C, lưu và xuất r1_L5_K1 (csv)
- Lượt 3 (15:17 đến 15:30): sang máy D kiểm phần L4, bắt cả lỗi do E (K1) gây thêm nếu có, ghi nhật ký rõ nguồn lỗi gửi C, lưu và xuất r1_L4_K2 (csv)
- Sau 15:30: kiểm đủ 20 tệp snapshot (5 bản r0 và 15 bản vòng 1) trong thư mục ket-qua/snapshots và chạy công cụ labkit kiểm tra mốc round-1

### T4 (15:30 đến 16:05) - Hỗ trợ Sprint script
- Kiểm tra tính hợp lệ của 10 tệp bản chụp T và K1 vòng 1 để D chạy đo script_eval không phát sinh lỗi đọc tệp
- Đóng góp ý tưởng và hỗ trợ D thử nghiệm ít nhất 1 luật mới trong tệp checks (py)

### T5 (16:05 đến 16:25) - Điểm yếu cá nhân và đề xuất đổi quy tắc
- Đọc số liệu lỗi của riêng A từ bảng của C, tự chọn đúng 1 điểm yếu có số liệu, 1 hành động đo được và chốt mục tiêu vòng 2 gửi C đưa vào member_report_v0
- Rà soát cùng B để đảm bảo nhóm gửi tối thiểu 3 đề xuất đổi quy tắc đúng khuôn mẫu lên Coach duyệt

### Phút 145 đến 150 (16:25 đến 16:30) - Đổi yêu cầu và phát hành lịch vòng 2
- Đọc kỹ đơn đổi yêu cầu của Coach (Đơn A hoặc Đơn B) và phổ biến nhanh cho cả 5 người
- Chạy công cụ session với tham số vòng 2 để xuất tệp schedule_r2 (định dạng csv) giữ nguyên T và frame, đổi chỗ K1 và K2
- Ghi nhận thay đổi lịch vòng 2 và đơn đổi yêu cầu vào tệp session (md)

### T6 (16:30 đến 17:10) - Dây chuyền vòng 2 có cổng QC (3 lượt x 13 phút)
- Điều phối thời gian 13 phút mỗi lượt và nhắc cả nhóm bắt buộc chạy cổng QC bằng tệp checks (py) trước khi chuyền máy
- Lượt 1: sửa phần L1 tại máy A theo guideline_v1 và áp dụng hành động cải thiện cá nhân, chạy checks kiểm cổng QC, xử lý hết cờ hoặc ghi lý do giữ lại, xuất r2_L1_T (csv)
- Lượt 2: sang máy D kiểm phần L4, ghi nhật ký vòng 2 (đủ cả cột co_bi_script_co) gửi C, chạy cổng QC và xuất r2_L4_K1 (csv)
- Lượt 3: sang máy E kiểm phần L5, ghi nhật ký vòng 2 gửi C, chạy cổng QC và xuất r2_L5_K2 (csv)
- Kiểm đủ 15 tệp snapshot vòng 2 (nâng tổng lên đủ 35 tệp snapshot trong ket-qua/snapshots) và gửi lại số liệu cải thiện vòng 2 cho C

### T7 (17:10 đến 17:20) - Hỗ trợ khóa bản v1 và kiểm mẫu QC 5
- Cùng E khóa bộ 5 bản chụp K2 vòng 2 (r2_L1_K2 đến r2_L5_K2), lịch vòng 2 và guideline_v1
- Thực hiện kiểm chéo 12 cuboid và quét tối thiểu 1 frame của phần việc khác theo phân bổ của E, gửi kết quả ngay để E tổng hợp
- Chạy công cụ labkit kiểm tra mốc qc ngay khi E chốt quyết định xong

### T8 (17:20 đến 17:35) - Đối chiếu Gold
- Tham gia phân tích cùng E và cả nhóm từ bảng số liệu Coach chiếu, đóng góp nhận xét về thao tác kiểm gây thêm lỗi và ca pre-label sai mà cả 3 lượt cùng giữ nguyên

### T9 (17:35 đến 18:00) - Tổng hợp 5 slide, trình bày, Exit ticket và nộp bài
- Phối hợp với B hoàn thiện Slide 2 (dây chuyền, phân vai và sơ đồ lượt chuyền)
- Gom nội dung Slide 1 và Slide 4 từ D, Slide 3 từ C, Slide 5 từ E để ghép thành tệp present (định dạng pdf) đủ 5 slide
- Kiểm tra lần cuối trước khi xuất PDF: mọi kết luận đều có số liệu, tuyệt đối không chèn ảnh camera, ảnh CVAT hay ảnh BEV
- Đại diện nhóm hoặc điều phối lượt trình bày (3 phút trình bày, 1 phút hỏi đáp) và xử lý tình huống khách trả lô
- Chạy công cụ labkit kiểm tra mốc submit, soát kỹ danh sách tệp trong vùng chờ commit của thư mục ket-qua để chắc chắn không lọt dữ liệu cấm, rồi commit và push lên fork Public
- Mở cửa sổ ẩn danh kiểm tra đường dẫn fork Public hiển thị đầy đủ hồ sơ
- Làm bài Exit ticket 3 câu cá nhân và nhắc cả 5 thành viên nộp đúng link fork Public lên hệ thống LMS trước hạn

## 4) Danh sách sản phẩm A chịu trách nhiệm trực tiếp

- Fork Public của nhóm đã mời đủ 5 thành viên làm collaborator
- Tệp TEAM (md), session (md), schedule (csv), schedule_r2 (csv) trong thư mục ket-qua
- Đủ 7 bản chụp của phần việc L1 gồm r0_L1, r1_L1_T, r1_L1_K1, r1_L1_K2, r2_L1_T, r2_L1_K1, r2_L1_K2 (định dạng csv)
- Đủ tổng 35 bản chụp snapshot hợp lệ của toàn nhóm và kết quả vượt qua cả 3 mốc kiểm tra labkit (round-1, qc, submit)
- Tệp trình bày present (định dạng pdf) đủ 5 slide sạch quy chuẩn trong thư mục ket-qua

## 5) Phiếu theo dõi cải thiện cá nhân của A

- Điểm yếu vòng 1 (ghi rõ số liệu và đơn vị đo): Ở vai K1 phần L5 (58 hộp), A bỏ lọt 11 lỗi trên 58 hộp (tương đương 1,90 lỗi bỏ lọt trên 10 hộp, gồm 5 lỗi E2 sai đáy z chiếm 45,5%, 3 lỗi E1 ngược đầu, 2 lỗi E6 hộp ma xe ego, 1 lỗi E3) và phát sinh 7 lỗi K1 gây thêm khi vẽ mới 3 hộp Cyclist ở s01f46 (đảo trục l/w và lệch yaw 90 độ)
- Hành động cải thiện cụ thể ở vòng 2: Chạy bắt buộc cổng QC bằng tệp checks (8 luật) cho mọi phần việc A phụ trách (T phần L1 và K1 phần L4), kiểm tra view Side chạm sát nền đạt ngưỡng ĐX-02 (dưới hoặc bằng 0,20 m) và soi dấu X trắng trên ảnh chiếu 3D camera theo ĐX-03 trước khi bấm Save
- Mục tiêu vòng 2 (khác số vòng 1, cùng đơn vị đo): Giảm tỷ lệ lỗi bị bỏ lọt ở vai K1 (phần L4) từ 1,90 lỗi trên 10 hộp xuống dưới hoặc bằng 0,50 lỗi trên 10 hộp và giảm số lỗi K1 gây thêm từ 7 xuống 0
- Kết quả đo được ở vòng 2 và tỷ lệ đạt mục tiêu: (điền sau khi E hoàn tất K2 phần L4 và chốt audit_log_r2)
- Một việc đã làm tốt và một thay đổi thử ở vòng 2: Đã xử lý sạch 10 ca lỗi ở L4 K2 vòng 1 (đưa checks_starter về 0 cờ) và áp dụng chiếu 7 ảnh camera kết hợp cổng QC 8 luật ở vòng 2 để bắt sạch hộp ma R_DARK và siết đáy ĐX-02

## 6) Bảng tự kiểm cuối buổi của A

- Đã hoàn thành đủ 6 lượt gán và kiểm (3 lượt vòng 1 và 3 lượt vòng 2)
- Đã kiểm đủ 35 tệp snapshot đúng tên và đúng frame phần việc
- Đã chạy công cụ labkit báo đạt ở cả 3 mốc round-1, qc và submit
- Đã kiểm tra không có tệp BIN, PCD, ảnh camera, ảnh BEV, thông tin đăng nhập hay dữ liệu Gold trong danh sách commit
- Đã push thành công lên fork Public, kiểm tra bằng cửa sổ ẩn danh và nộp link lên LMS
- Đã hoàn thành Exit ticket 3 câu cá nhân
