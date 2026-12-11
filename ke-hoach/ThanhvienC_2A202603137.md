# Kế hoạch công việc cá nhân - Thành viên C (Audit Lead)

## 1) Thông tin cá nhân và vai trò

- Mã vai trong nhóm: C
- Họ và tên: Lê Đức Lượng
- Mã học viên: 2A202603137
- Vai phụ trách cố định: Audit Lead (gom nhật ký kiểm 2 vòng, chạy báo cáo thống kê lỗi, lập báo cáo điểm yếu v0 và v1, tính 7 điểm cải thiện của cả nhóm)
- Phần việc tác giả phụ trách: L3 (6 frame giữa trong gói 30 frame của nhóm)
- Máy chạy CVAT local cho L3: Máy C (địa chỉ http://localhost:8080)
- Tài khoản CVAT local: (không lưu thông tin đăng nhập lên kho Public)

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

Số liệu đối chiếu trực tiếp từ `ket-qua/member_report_v0.md` (sau vòng 1) và `ket-qua/member_report_v1.md` (sau vòng 2).

- Điểm yếu vòng 1 (ghi rõ số liệu và đơn vị đo): Ở vai tác giả phần L3 (`98` hộp ở `r1_L3_T.csv`), nhóm lỗi `E3 + E6` gồm `6/98` hộp = **6,12 lỗi/100 hộp** (`3 E3` hộp rộng quá chuẩn `#29063, #29061, #29051` do tác giả vẽ và `3 E6` hộp ma `Cyclist` từ `PL`); ở vai K1 phần L2 (`71` hộp) bỏ lọt `2` lỗi `E5` nặng (`0,28` lỗi/10 hộp).
- Hành động cải thiện cụ thể ở vòng 2: Chạy bắt buộc cổng QC `checks.py` (8 luật) trước khi lưu, kiểm view Top chiều rộng mọi hộp `Truck`/`Bus`/`Car` theo Bảng 4.3 (`ĐX-02`), xóa `Cyclist` dựng trống/hộp ma trên bồn cây (`ĐX-01`), và kiểm mặt cắt bên đỉnh mái khi làm kiểm chéo (`ĐX-02`, `ĐX-04`).
- Mục tiêu vòng 2 (khác số vòng 1, cùng đơn vị đo): Giảm tổng lỗi `E3 + E6` trên L3 từ `6,12` xuống **≤ 2,00 lỗi/100 hộp** (giảm ≥ 67%), đo theo cùng công thức (tổng `E3 + E6` do K1+K2 tìm được ÷ số hộp L3 × 100).
- Kết quả đo được ở vòng 2 và tỷ lệ đạt mục tiêu: Theo đúng định nghĩa gộp `T + PL` đã chốt ở `v0`, L3 vòng 2 ghi nhận `7/85` hộp = **8,24 lỗi/100 hộp** (`1 E3` cắt nóc từ `T` ở `#28791` và `6 E6` hộp ma từ `PL` được K2 là D phát hiện khi đối chiếu 7 camera + `R_DARK`), nên tỷ lệ đạt mục tiêu tính chặt bằng **0,0% (`0,000`)**. Xét riêng lỗi do chính tác giả (`nguon_loi = T`), tỷ lệ `E3` giảm **61,4%** (từ `3,06` xuống `1,18` lỗi/100 hộp) và C đã chủ động xóa `11` hộp ma ở `r2_L3_T.csv`. Ở vai kiểm chéo vòng 2: C bắt `3` lỗi `E3` cắt nóc trên L1 (`#28483, #28529, #28549`, xóa cờ `R_PTS` và `R_CLUTTER`), bắt `3` lỗi `E3` cắt nóc trên L2 (`#28613, #28647, #28690`), và giữ `0` lỗi K1 gây thêm.
- Một việc đã làm tốt và một thay đổi thử ở vòng 2:
  - Làm tốt: Gom, chuẩn hóa và kiểm chứng đầy đủ hai vòng nhật ký `audit_log_r1.csv` (`115` dòng, `100%` đủ bằng chứng) và `audit_log_r2.csv` (`28` dòng, `100%` đủ 14 cột); xuất `audit_report_r1/r2.json`, hoàn thiện `member_report_v0.md`, `member_report_v1.md` (tính trung thực điểm cải thiện nhóm `77,0% = 5,39/7,00`, không xếp hạng thành viên) và bảng số liệu Slide 3 trong `present.pdf`; hoàn thành đủ 6 lượt gán/kiểm CVAT và xử lý dứt điểm lỗi cắt nóc `E3` ở L1, L2.
  - Thay đổi áp dụng ở vòng 2 và tiếp tục duy trì: Dùng `checks.py` làm cổng QC trước khi chuyền máy đã xóa `11` hộp ma trên L3 và `0` lỗi nặng ở vòng 2; bài học duy trì cho các vòng sau là luôn kết hợp chiếu đủ 7 camera (để bắt nốt hộp ma `R_DARK` trên bồn cây) và kiểm đồng thời đỉnh mái ở mặt cắt bên mỗi khi hạ đáy hộp theo `ĐX-02`.

## 6) Bảng tự kiểm cuối buổi của C

- [x] Cả hai tệp nhật ký `ket-qua/audit_log_r1.csv` (`115` dòng) và `ket-qua/audit_log_r2.csv` (`28` dòng) đều đủ cột (`13` và `14` cột), khớp mã vai với `schedule.csv`/`schedule_r2.csv` và đạt `100%` (≥ `90%`) dòng có đủ mã lỗi, mức, nguồn lỗi và bằng chứng.
- [x] Báo cáo điểm yếu `ket-qua/member_report_v0.md` và `ket-qua/member_report_v1.md` đủ 5 thành viên A–E, không xếp hạng người, mọi kết luận đều có số liệu cụ thể và giữ nguyên định nghĩa/đơn vị so sánh.
- [x] Đã hoàn thành đủ 6 lượt gán và kiểm (V1: L3 T, L2 K1, L1 K2; V2: L3 T, L1 K1, L2 K2), xuất đủ 7 bản chụp của L3 (`r0_L3`, `r1_L3_T/K1/K2`, `r2_L3_T/K1/K2`) và vượt qua cả 3 mốc `python -m labkit` (`round-1`, `qc`, `submit`).
- [x] Đã tham gia kiểm mẫu QC 5: 12 hộp trên L4 (`QC-37` đến `QC-48` trong `ket-qua/qc5.csv`) và quét toàn frame `s03f33` (`QF-04` trong `ket-qua/qc5-frames.csv`).
- [x] Đã đóng góp đầy đủ số liệu và nội dung Slide 3 trong `ket-qua/present.pdf` (chỉ dùng bảng và biểu đồ, không chèn ảnh camera/CVAT/BEV).
- [ ] Hoàn thành Exit ticket 3 câu cá nhân (chờ Coach phát trên lớp).
- [ ] Tự nộp link fork Public của nhóm lên LMS trước hạn.
