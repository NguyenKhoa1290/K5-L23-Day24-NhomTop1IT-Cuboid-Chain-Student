# Báo cáo và Kế hoạch công việc cá nhân - Thành viên A (Nhóm trưởng)

## 1) Thông tin cá nhân và vai trò

- Mã vai trong nhóm: A
- Chức vụ: Nhóm trưởng
- Họ và tên: Nguyễn Đăng Khoa
- Mã học viên: 2A202603168
- Lớp và nhóm: K5-L23, nhóm NhomTop1IT (mã SEED 210)
- Vai phụ trách cố định: Điều phối lịch chuyền và đồng hồ, quản lý fork Public, kiểm soát tên tệp và 35 bản chụp snapshot, chạy kiểm tra cấu trúc hồ sơ bằng labkit, tổng hợp 5 slide trình bày và nộp bài
- Phần việc tác giả phụ trách: L1 (Task 56 / Job 66, gồm 6 frame: s01f09, s01f54, s02f01, s03f04, s04f01, s05f04)
- Máy chạy CVAT local cho L1: Máy A (địa chỉ http://localhost:8080, tài khoản cục bộ riêng và không lưu thông tin đăng nhập lên kho công khai)

## 2) Lịch dây chuyền gán và kiểm chéo đã thực hiện của A

| Vòng | Lượt 1 - Tác giả (T) | Lượt 2 - Người kiểm 1 (K1) | Lượt 3 - Người kiểm 2 (K2) |
| --- | --- | --- | --- |
| Vòng 1 (15 phút mỗi lượt) | Phần L1 tại Task 56 / Job 66 (84 hộp) | Phần L5 tại Task 60 / Job 70 (tác giả E, 58 hộp) | Phần L4 tại Task 59 / Job 69 (tác giả D, K1 là E, 76 hộp) |
| Vòng 2 (13 phút mỗi lượt, có cổng QC) | Phần L1 tại Task 56 / Job 66 (83 hộp) | Phần L4 tại Task 59 / Job 69 (tác giả D, 74 hộp) | Phần L5 tại Task 60 / Job 70 (tác giả E, K1 là B, 56 hộp) |

## 3) Tổng hợp kết quả thực hiện chi tiết theo từng chặng

### Chuẩn bị và mở phiên (14:00 đến 14:45)
- Thiết lập kho fork Public của nhóm NhomTop1IT, mời đủ 5 thành viên A đến E làm collaborator, kiểm tra môi trường Python 3 (bản 11), PointPillars trên GPU và giải nén gói Data-VF vào thư mục data được Git bỏ qua
- Nhận mã SEED 210, chốt gói 30 frame không trùng (tránh các frame thưa, mã băm SHA256 là 80720f085faa824eab32f2c2697ca1b4aeeef29f89a7db2ed4fcf18723989e34) và tạo lịch chuyền vòng 1 (tệp schedule), tệp session cùng bảng nhóm TEAM
- Chạy PointPillars theo cấu hình best_config chung cho cả 5 phần việc (tổng 591 hộp pre-label), tạo đủ 5 task CVAT 3D độc lập (Task 56 đến 60, Job 66 đến 70), nạp 100% pre-label không bỏ sót hộp nào và xuất đủ 5 bản chụp gốc r0_L1 đến r0_L5 (riêng L1 có 118 hộp gốc)
- Xây dựng công cụ chiếu cuboid 3D lên đủ 7 góc ảnh camera kèm bản đồ BEV đặt trong thư mục local (tách biệt hoàn toàn với vùng nộp ket-qua) để hỗ trợ cả nhóm soi ngược đầu, sai lớp và hộp ma nhanh hơn

### Dây chuyền Vòng 1 (T3) và hỗ trợ T4 đến T5
- Lượt 1 (Tác giả L1): Sửa pre-label từ 118 hộp r0 xuống 84 hộp (0 track), hoàn thiện khôi phục bản chụp r1_L1_T khớp tuyệt đối theo r0_L1 và 16 dòng ghi chép của B tại lượt K1 (chỉ phát sinh 3 lỗi nguồn T gồm 1 E2 và 2 E3)
- Lượt 2 (K1 phần L5): Kiểm 89 hộp bản r1_L5_T của E, xóa 39 hộp ma E6, vẽ thêm 8 vật thiếu E5 và chỉnh sửa 9 hộp, xuất r1_L5_K1 (58 hộp) kèm 59 dòng nhật ký lỗi đầy đủ 13 cột gửi C
- Lượt 3 (K2 phần L4): Kiểm 81 hộp bản r1_L4_K1, soi phóng to từng ảnh camera và đám mây điểm để xử lý dứt điểm 10 ca lỗi (xóa 5 hộp ma vào thân cây, bụi cây, trụ đá, cột đèn và tủ điện, sửa 1 ca nhầm người đi bộ sang Cyclist mức nặng E4, đổi 1 xe van chở hàng kín thùng sang Truck theo R-NhomTop1IT-05 và chỉnh 3 hộp sai đáy z), xuất r1_L4_K2 (76 hộp, đưa cảnh báo sơ bộ checks_starter từ 7 cờ xuống 0 cờ) kèm 12 dòng nhật ký lượt 3 gửi C
- Soát đủ 20 bản chụp Vòng 1 (5 r0 và 15 bản Vòng 1), chạy kiểm tra labkit đạt 100% mốc round-1 và mở khóa cho D chạy script_eval đầy đủ trên cả 5 phần L1 đến L5 (Recall tổng đạt 56 trên 103 bằng 0,544 và Precision tối thiểu đạt 56 trên 277 bằng 0,202)
- Lập lịch Vòng 2 (tệp schedule_r2 giữ nguyên T và frame, đổi chỗ K1 và K2 trên cả 5 phần việc) và cập nhật 4 đề xuất đã duyệt (ĐX-01 đến ĐX-04) vào tệp session

### Dây chuyền Vòng 2 có cổng QC (T6)
- Lượt 1 (Tác giả L1, Job 66): Áp dụng Guideline v1 và chạy cổng QC checks (8 luật), xóa thêm 1 hộp ma Cyclist trong bụi cây dải phân cách (s01f09 #28456), siết đáy 7 hộp chạm sát nền đạt 100% mục tiêu ĐX-02 (dưới hoặc bằng 0,20 m), xuất r2_L1_T (83 hộp, trong đó 81 hộp trong 50 m, đạt 0 lỗi nguồn tác giả T ở Vòng 2)
- Lượt 2 (K1 phần L4, Job 69): Kiểm 76 hộp bản r2_L4_T của D qua cổng QC 8 luật, xóa 2 hộp ma E6 thực thụ do luật R_DARK bắt trúng (s03f33 #28852 và #28859, ghi co_bi_script_co bằng co), siết đáy thêm 3 hộp đạt ngưỡng ĐX-02, xuất r2_L4_K1 (74 hộp, 0 cờ từ R_DAY, R_SIZE, R_PTS, R_EGO, R_OVERLAP và R_HEADING) và khởi tạo tệp audit_log_r2 đủ 14 cột
- Lượt 3 (K2 phần L5, Job 70): Phối hợp hoàn tất kiểm vòng 2 và khóa bộ 5 bản chụp K2 vòng 2 (bản nhãn v1 tại commit 01eaac6, SHA256 gộp 99266291255f9510, tổng 363 cuboid trong 50 m)
- Đo chi phí sửa pre-label trên phần L1 (từ r0 118 hộp sang v1 83 hộp): 49 giữ nguyên (41,5%), 24 chỉnh sửa (20,3%), 45 xóa hộp ma (38,1%) và 10 vẽ mới, chi phí sửa đạt 35,5 so với vẽ tay 83 (tiết kiệm 57,2%, cao hơn mức trung bình toàn nhóm 54,4%)

### Nghiệm thu QC 5, Đối chiếu Gold và Trình bày (T7 đến T9)
- Tham gia kiểm chéo QC 5 theo phân bổ của E: trực tiếp kiểm 12 cuboid thuộc phần việc L2 (khác tác giả) và quét frame tìm E5, ghi nhận 0 trên 12 lỗi, cùng nhóm đạt 100% hạn ngạch QC 5 (60 cuboid, 0 lỗi nặng, 0 lỗi chính, 5 trên 5 frame không có E5) và ký xác nhận quyết định **RELEASE**
- Phối hợp phân tích 3 bài học lớn có số liệu trong tệp gold_report (giảm 83,7% lỗi E6, triệt tiêu 100% lỗi K1 gây thêm và minh chứng đồng thuận cao không đồng nghĩa với đúng qua 8 hộp ma bồn cây cùng 15 ca cắt nóc lọt qua Vòng 1)
- Tổng hợp toàn bộ số liệu thật từ 5 thành viên để thiết kế và xuất tệp ket-qua/present (pdf) đủ 5 slide khổ ngang 16:9 chỉ dùng bảng, biểu đồ và sơ đồ vector (tuyệt đối không chèn ảnh camera, ảnh CVAT hay ảnh BEV), soát trực quan từng trang không lỗi bố cục
- Chạy kiểm tra công cụ labkit đạt 100% cả 3 mốc (round-1, qc, submit), rà soát xác nhận 0 tệp cấm (BIN, PCD, ảnh camera, ảnh BEV hay Gold thô) trong vùng commit và push sạch lên nhánh main của fork Public

## 4) Danh sách sản phẩm A chịu trách nhiệm đã bàn giao

- Kho fork Public NhomTop1IT đã mở công khai và mời đủ 5 thành viên
- Tệp TEAM (md), session (md), schedule (csv) và schedule_r2 (csv) trong thư mục ket-qua
- Đủ 7 bản chụp của phần việc L1 (r0_L1, r1_L1_T, r1_L1_K1, r1_L1_K2, r2_L1_T, r2_L1_K1, r2_L1_K2) và kiểm soát đủ tổng 35 bản chụp hợp lệ của toàn nhóm
- Đóng góp trực tiếp 71 dòng nhật ký vòng 1 (59 dòng L5 K1 và 12 dòng L4 K2) cùng khởi tạo tệp audit_log_r2 vòng 2
- Tệp trình bày ket-qua/present (pdf) đủ 5 slide sạch quy chuẩn (commit b17ab0e) và kết quả vượt qua cả 3 mốc labkit (round-1, qc, submit)

## 5) Phiếu theo dõi cải thiện cá nhân của A (đối khớp member_report_v1)

- Điểm yếu vòng 1 (ghi rõ số liệu và đơn vị đo): Ở vai K1 phần L5 (58 hộp), A bỏ lọt 11 lỗi trên 58 hộp (tương đương **1,90 lỗi bỏ lọt trên 10 hộp**, gồm 5 lỗi E2 sai đáy z chiếm 45,5%, 3 lỗi E1 ngược đầu chiếm 27,3%, 2 lỗi E6 hộp ma xe ego và 1 lỗi E3) và phát sinh **7 lỗi K1 gây thêm** khi vẽ mới 3 hộp Cyclist ở s01f46 (đảo trục l/w và lệch yaw 90 độ)
- Hành động cải thiện cụ thể ở vòng 2: Chạy bắt buộc cổng QC bằng tệp checks (8 luật) cho mọi phần việc A phụ trách (T phần L1 và K1 phần L4), kéo nguyên khung ở view Side chạm sát nền đạt ngưỡng ĐX-02 (dưới hoặc bằng 0,20 m) và soi dấu X trắng trên ảnh chiếu 3D camera theo ĐX-03 trước khi bấm Save
- Mục tiêu vòng 2 (khác số vòng 1, cùng đơn vị đo): Giảm tỷ lệ lỗi bị bỏ lọt ở vai K1 (phần L4) từ **1,90 lỗi trên 10 hộp** xuống **dưới hoặc bằng 0,50 lỗi trên 10 hộp** và giảm số lỗi K1 gây thêm từ **7 xuống 0**
- Kết quả đo được ở vòng 2 và tỷ lệ đạt mục tiêu: Trên phần L4 (74 hộp bản K1), chỉ còn **2 lỗi bỏ lọt trên 74 hộp** (tương đương **0,27 lỗi trên 10 hộp**, giảm 85,8%) và **0 lỗi K1 gây thêm** (giảm 100%), đồng thời lỗi nguồn tác giả T trên L1 giảm từ 3 xuống 0 -> **Đạt 100,0% mục tiêu (hệ số 1,000, góp phần đưa mức cải thiện toàn nhóm đạt 77,0% tương đương 5,39 trên 7,00 điểm)**
- Một việc đã làm tốt và một thay đổi đã áp dụng thành công ở vòng 2: Đã xử lý triệt để các ca lỗi khó trên L4 ở cả hai vòng và kết hợp cổng QC 8 luật với chiếu 7 góc camera giúp bắt trúng 2 hộp ma ẩn R_DARK, siết đáy đạt ĐX-02 và xóa sạch lỗi K1 gây thêm về 0

## 6) Bảng tự kiểm cuối buổi của A

- [x] Đã hoàn thành đủ 6 lượt gán và kiểm (3 lượt vòng 1 và 3 lượt vòng 2)
- [x] Đã kiểm đủ 35 tệp snapshot đúng tên và đúng frame từng phần việc
- [x] Đã chạy công cụ labkit báo Đủ cấu trúc hồ sơ ở cả 3 mốc round-1, qc và submit
- [x] Đã kiểm tra xác nhận 0 tệp BIN, PCD, ảnh camera, ảnh BEV, thông tin đăng nhập hay dữ liệu Gold trong vùng commit của ket-qua
- [x] Đã xuất và push thành công tệp ket-qua/present (pdf) đủ 5 slide lên fork Public
- [ ] Mở đường dẫn fork Public trong cửa sổ ẩn danh xác nhận hiển thị đầy đủ, hoàn tất Exit ticket 3 câu cá nhân và nộp link lên LMS trước 23:59
