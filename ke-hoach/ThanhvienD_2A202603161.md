# Kế hoạch công việc cá nhân - Thành viên D (Script Lead)

## 1) Thông tin cá nhân và vai trò

- Mã vai trong nhóm: D
- Họ và tên: Phạm Văn Hùng
- Mã học viên: 2A202603161
- Vai phụ trách cố định: Script Lead (chọn cấu hình pre-label chung ở T2, phát triển tệp checks từ 6 luật trở lên, chạy đo recall và precision, viết báo cáo script, vận hành cổng QC vòng 2)
- Phần việc tác giả phụ trách: L4 (6 frame thứ tư trong gói 30 frame của nhóm)
- Máy chạy CVAT local cho L4: Máy D (địa chỉ http://localhost:8080)
- Tài khoản CVAT local: (điền tên đăng nhập, không ghi mật khẩu vào tệp này)

## 2) Lịch dây chuyền gán và kiểm chéo của D

| Vòng | Lượt 1 - Tác giả (T) | Lượt 2 - Người kiểm 1 (K1) | Lượt 3 - Người kiểm 2 (K2) |
| --- | --- | --- | --- |
| Vòng 1 (15 phút mỗi lượt) | Làm phần L4 tại máy D | Sang máy C kiểm phần L3 (tác giả C) | Sang máy B kiểm phần L2 (tác giả B, K1 là C) |
| Vòng 2 (13 phút mỗi lượt, có cổng QC) | Sửa phần L4 tại máy D | Sang máy B kiểm phần L2 (tác giả B) | Sang máy C kiểm phần L3 (tác giả C, K1 là E) |

Lưu ý khi làm K2 ở Vòng 1 (phần L2) và Vòng 2 (phần L3):
- Kiểm kỹ cả lỗi mới phát sinh do K1 sửa sai và ghi rõ nguồn lỗi (T, K1 hoặc PL)
- Ghi chú lại các kiểu lỗi hình học có thể tự động hóa bằng luật Python để triển khai ngay ở T4

## 3) Chi tiết công việc theo từng mốc thời gian

### Trước giờ thực hành
- Chấp nhận lời mời collaborator vào fork Public của A và clone repo về máy
- Kiểm tra môi trường Day 14 chạy PointPillars tự kiểm tra báo TẤT CẢ OK và kiểm tra Python 3 (từ bản 11 trở lên), CVAT 3D local, gói cvat-sdk khớp phiên bản
- Đọc trước mã nguồn các tệp checks_starter, script_eval, bev_viz và prelabel trong thư mục scripts để sẵn sàng viết luật nhanh trong 35 phút của T4
- Chuẩn bị tệp best_config (json) tốt nhất từ Ngày 14 của riêng mình

### Đầu giờ (14:00 đến 14:10) - Điểm danh và nhận phần việc
- Gửi họ tên và mã học viên cho A cập nhật vào tệp TEAM và session
- Kiểm tra đúng 6 mã frame thuộc phần L4 trong tệp schedule
- Thu thập các tệp best_config (json) của các thành viên để chuẩn bị so sánh ở T2

### T1 (14:10 đến 14:30) - Hỗ trợ Guideline v0 về tiêu chí đo được
- Tham gia cùng B chốt 5 quy tắc có số đo rõ ràng để có thể chuyển hóa thành ngưỡng trong script kiểm lỗi ở T4

### T2 (14:30 đến 14:45) - Chủ trì chọn cấu hình pre-label chung và tạo task L4
- Chạy công cụ pp_compare trên 1 frame để chọn cấu hình best_config có chi phí sửa thấp nhất làm cấu hình chung cho cả 5 người (nếu chưa ai có thì thống nhất dùng cấu hình mặc định)
- Gửi tệp cấu hình chung cho A, B, C, E và hỗ trợ kỹ thuật nếu ai gặp lỗi chuyển BIN sang PCD hoặc nạp pre-label lên CVAT
- Chạy PointPillars cho 6 frame của phần L4, tạo task CVAT 3D (nếu Coach chưa tạo sẵn), nạp pre-label vào task trống và xuất ngay bản chụp gốc r0_L4 (csv) vào ket-qua/snapshots

### T3 (14:45 đến 15:30) - Dây chuyền vòng 1 (3 lượt x 15 phút)
- Lượt 1 (14:45 đến 15:00): sửa pre-label phần L4 tại máy D theo guideline_v0, lưu và xuất r1_L4_T (csv)
- Lượt 2 (15:01 đến 15:16): sang máy C kiểm phần L3, ghi nhật ký lỗi gửi C, lưu và xuất r1_L3_K1 (csv)
- Lượt 3 (15:17 đến 15:30): sang máy B kiểm phần L2, ghi nhật ký rõ nguồn lỗi gửi C, lưu và xuất r1_L2_K2 (csv)
- Ngay cuối T3: chạy công cụ prelabel tính chi phí sửa (0,3 x xóa + 1 x thêm + 0,5 x sửa) giữa r0 và K2 vòng 1 trên một phần việc đại diện để có số liệu accept, edit, delete, missed cho Slide 1

### T4 (15:30 đến 16:05) - Chủ trì Sprint script (35 phút)
- Chép tệp checks_starter từ thư mục scripts sang thành tệp checks (định dạng py) trong thư mục ket-qua (giữ 3 luật mẫu là R_DAY, R_SIZE và R_PTS)
- Nhận thống kê mã lỗi phổ biến vòng 1 từ C và điều phối nhóm (A, B, E hỗ trợ) viết thêm ít nhất 3 hàm luật mới bắt đầu bằng tiền tố rule_ (nâng tổng số luật lên từ 6 luật trở lên), ưu tiên các luật sát thực tế như:
  1) Luật kiểm hai hộp chồng lấn quá 0,3 IoU trên mặt bằng để bắt E6 hộp trùng
  2) Luật kiểm hướng hộp lệch bất thường so với trục phân bố điểm hoặc ngược chiều dòng xe cùng hướng để bắt E1
  3) Luật kiểm tâm hộp lệch rõ so với trọng tâm cụm điểm bên trong để bắt E7
  4) Luật kiểm hộp ma nằm sát mặt đất hoặc mật độ điểm thấp bất thường kết hợp kích thước để bắt E6 (và kiểm tra riêng dải chiều rộng Bus 2,90 m để giảm cờ báo nhầm)
- Chạy công cụ script_eval với tham số vòng 1 và lịch schedule (csv) trên thư mục snapshots và audit_log_r1 (lưu ý công cụ tự động chạy trên bản chụp T và K1 của cả 5 phần việc, tuyệt đối không đánh giá trên bản chụp K2)
- Xuất tệp kết quả đo json và tệp danh sách cờ đánh dấu khớp hay không khớp với audit
- Phối hợp với E chạy công cụ bev_viz trên các cờ không khớp audit (lưu ảnh vào thư mục cục bộ hoặc ket-qua/bev vốn đã bị gitignore, tuyệt đối không commit lên fork) để xác định cờ nào là cờ báo nhầm và cờ nào là lỗi thật người kiểm bỏ sót
- Soạn tệp script_report (định dạng md) trong thư mục ket-qua gồm:
  1) Mô tả đầy đủ 6 luật trở lên (3 luật mẫu và các luật mới của nhóm kèm ngưỡng và lý do chọn)
  2) Bảng recall và precision tối thiểu theo từng mã lỗi kèm đầy đủ tử số và mẫu số (giữ nguyên giá trị null nếu mẫu số bằng 0 và giải thích rõ nguyên nhân)
  3) Bảng số cờ và precision tối thiểu theo từng luật kèm tử số và mẫu số
  4) Phân tích tối đa 3 ví dụ cờ bắt đúng và 2 ví dụ cờ nhầm từ dữ liệu thật (nếu luật mới thiếu ca thật thì ghi rõ số ca thật và bổ sung ca tự tạo minh họa tách riêng ngoài số đo chính thức)
  5) Nếu sử dụng AI gợi ý mã nguồn khi Coach cho phép, ghi rõ cách nhóm đã tự kiểm chứng lại từng luật

### T5 (16:05 đến 16:25) - Điểm yếu cá nhân và đề xuất kỹ thuật
- Đọc bảng lỗi của riêng D từ báo cáo của C, chọn đúng 1 điểm yếu có số liệu, 1 hành động đo được và mục tiêu vòng 2 gửi C
- Góp ý cùng B về các ngưỡng kích thước hoặc chiều cao đáy còn gây cờ nhầm hàng loạt để đưa vào đề xuất đổi quy tắc nếu cần

### Phút 145 đến 150 (16:25 đến 16:30) - Cập nhật luật script theo đơn đổi yêu cầu
- Sửa ngay ngưỡng trong tệp checks (py) khớp với đơn đổi yêu cầu của Coach (ví dụ với Đơn A, điều chỉnh phạm vi kiểm còn 30 m và siết ngưỡng sai số kích thước R_SIZE còn 5% cho Car, Truck, Bus và 10% cho Pedestrian, Cyclist)
- Kiểm tra chạy thử tệp checks (py) không phát sinh lỗi trước khi mở Vòng 2

### T6 (16:30 đến 17:10) - Vận hành cổng QC và chạy Dây chuyền vòng 2
- Hướng dẫn và hỗ trợ cả 5 thành viên chạy tệp checks (py) trên bản vừa lưu trước khi chuyền máy ở mọi lượt (phần việc còn cờ phải sửa hết hoặc ghi lý do giữ lại hợp lệ mới được chuyền)
- Lượt 1: sửa phần L4 tại máy D theo guideline_v1 và hành động cải thiện cá nhân, vượt cổng QC rồi xuất r2_L4_T (csv)
- Lượt 2: sang máy B kiểm phần L2, ghi nhật ký vòng 2 đủ cột co_bi_script_co gửi C, vượt cổng QC rồi xuất r2_L2_K1 (csv)
- Lượt 3: sang máy C kiểm phần L3, ghi nhật ký vòng 2 gửi C, vượt cổng QC rồi xuất r2_L3_K2 (csv)
- Sau khi C gom xong audit_log_r2: chạy lại script_eval với tham số vòng 2 và lịch schedule_r2, cập nhật bảng so sánh vòng 1 và vòng 2 cùng số cờ còn lại sau cổng QC vào cuối tệp script_report (md)
- Gửi lại kết quả đo cải thiện vòng 2 của D cho C hoàn thiện báo cáo v1

### T7 và T8 (17:10 đến 17:35) - Hỗ trợ QC 5 và đối chiếu Gold
- Thực hiện kiểm chéo 12 cuboid và quét tối thiểu 1 frame của phần việc khác theo phân bổ của E
- Đối chiếu kết quả Gold ở T8 để nhận xét luật nào trong checks cần cải thiện thêm nếu tiếp tục dự án

### T9 (17:35 đến 18:00) - Slide trình bày, Exit ticket và nộp bài
- Chuẩn bị số liệu và nội dung cho Slide 1 (gói frame và kết quả pre-label gồm accept, edit, delete, missed trên 1 phần việc) và Slide 4 (luật bắt tốt nhất, bảng recall và precision kèm tử số và mẫu số) gửi A ghép vào tệp present (pdf)
- Làm Exit ticket 3 câu cá nhân và nộp đường dẫn fork Public của nhóm lên hệ thống LMS trước hạn

## 4) Danh sách sản phẩm D chịu trách nhiệm trực tiếp

- Cấu hình pre-label chung cho cả nhóm ở T2 và số liệu chi phí sửa pre-label cho Slide 1
- Tệp checks (py) trong thư mục ket-qua có tối thiểu 6 luật chạy không lỗi trên toàn bộ dữ liệu nhóm
- Tệp script_report (md) trong thư mục ket-qua đủ bảng recall, precision kèm tử số và mẫu số, phân tích cờ đúng và cờ nhầm và kết quả cổng QC vòng 2
- Đủ 7 bản chụp của phần việc L4 gồm r0_L4, r1_L4_T, r1_L4_K1, r1_L4_K2, r2_L4_T, r2_L4_K1, r2_L4_K2 (csv)
- Nội dung Slide 1 và Slide 4 trong tệp present (pdf)

## 5) Phiếu theo dõi cải thiện cá nhân của D

Số liệu lấy từ `ket-qua/member_report_v0.md` (sau vòng 1) và `ket-qua/member_report_v1.md` (sau vòng 2).

- Điểm yếu vòng 1 (ghi rõ số liệu và đơn vị đo): ở vai tác giả L4 (81 hộp), lỗi hộp ma `E6` chiếm 5/12 lỗi mà K1 và K2 tìm được, tức 5/81 hộp = **6,17 lỗi E6/100 hộp**.
- Hành động cải thiện cụ thể ở vòng 2: trước khi lưu, chạy cổng QC `checks.py` (8 luật). Mở camera kiểm mọi hộp có cờ, nhất là hộp Cyclist và Pedestrian sát hàng cây hoặc cột (`ĐX-01`). Ghi lý do giữ lại cho từng cờ.
- Mục tiêu vòng 2 (khác số vòng 1, cùng đơn vị đo): giảm `E6` do tác giả để lại trên L4 từ 6,17 xuống **≤ 2,00 lỗi/100 hộp**. Công thức không đổi: số `E6` mà K1 và K2 tìm được ÷ số hộp L4 × 100.
- Kết quả đo được ở vòng 2 và tỷ lệ đạt mục tiêu: **2,63 lỗi E6/100 hộp** (2/76, #28852 và #28859 ở s03f33, cả hai từ pre-label, do A tìm ở K1). Tỷ lệ đạt (6,17 − 2,63) / (6,17 − 2,00) = **84,9%**. Chưa đạt hẳn mục tiêu ≤ 2,00. Ngoài E6, K2 còn tìm thêm 2 lỗi E3 cắt nóc trên L4 (#28882, #28906), nên tổng lỗi L4 vòng 2 là 4/76 = 5,26 lỗi/100 hộp.
- Một việc đã làm tốt và một thay đổi thử ở vòng 2:
  - Làm tốt: ở lượt K2 phần L3, kết hợp cờ `checks.py` với mặt cắt bên và 7 camera, D tìm và sửa 7 lỗi (6 hộp ma E6, 1 hộp Car đặt lên người đi xe máy điện, E4) mà hai lượt trước để lọt. D cũng kiểm lại hướng đầu của hộp mới sửa bằng camera.
  - Thay đổi thử: thêm bước xem **mặt cắt bên** (điểm theo chiều cao) cho mọi xe có cờ `R_CLUTTER`. Bài học từ L2 K1: cờ `R_CLUTTER` trên xe thật thường báo hộp bị cắt nóc (E3), không phải hộp ma. Từ đó D đề xuất luật `rule_roof` cho vòng sau (xem mục 8 của `ket-qua/script_report.md`).

## 6) Bảng tự kiểm cuối buổi của D

- [x] Tệp checks (py) có từ 6 luật trở lên, chạy trơn tru hết dữ liệu vòng 1 và vòng 2 không lỗi: `ket-qua/checks.py` có 8 luật, chạy không lỗi trên toàn bộ snapshot `r1_*` và `r2_*`.
- [x] Báo cáo script đo trên bản chụp T và K1 (không đo trên K2), đủ tử số và mẫu số, giải thích rõ giá trị null nếu có: `ket-qua/script_report.md`, vòng 1 (0,544 / 0,202) và vòng 2 (0,250 / 0,054); null ở E4, E7, E8 và `R_OVERLAP` đã giải thích. Có thêm bảng cổng QC từng cờ cho 3 lượt của D ở vòng 2 (mục 9).
- [x] Không commit ảnh BEV dựng ra khi kiểm tra cờ lên fork Public: ảnh BEV và camera chỉ để ở máy, không nằm trong `ket-qua/`.
- [x] Đã hoàn thành đủ 6 lượt gán và kiểm, xuất đủ 7 bản chụp của L4: `r0_L4`, `r1_L4_T/K1/K2`, `r2_L4_T/K1/K2`. Các lượt của D: V1 L4 T, L3 K1, L2 K2; V2 L4 T, L2 K1, L3 K2.
- [x] Đã tham gia kiểm mẫu QC 5: 12 hộp L5 (QC-49 đến QC-60) và quét frame s05f34 (QF-05). D soát lại 3 hộp có cờ và các hộp pre-label đã xóa trong 30 m, và đồng ý kết luận "không phát hiện E5".
- [ ] Hoàn thành Exit ticket cá nhân: chờ Coach phát.
- [ ] Nộp link fork Public lên LMS: sau khi A push `present.pdf`.
