# Kế hoạch công việc cá nhân - Thành viên B (Guideline Owner)

## 1) Thông tin cá nhân và vai trò

- Mã vai trong nhóm: B
- Họ và tên: Bùi Văn Thắng
- Mã học viên: 2A202603150
- Vai phụ trách cố định: Guideline Owner (giữ Guideline v0 và v1, chốt bảng mã lỗi, quản lý đề xuất đổi quy tắc và changelog)
- Phần việc tác giả phụ trách: L2 (6 frame tiếp theo trong gói 30 frame của nhóm)
- Máy chạy CVAT local cho L2: Máy B (địa chỉ http://localhost:8080)
- Tài khoản CVAT local: (không lưu thông tin đăng nhập lên kho Public)

## 2) Lịch dây chuyền gán và kiểm chéo của B

| Vòng | Lượt 1 - Tác giả (T) | Lượt 2 - Người kiểm 1 (K1) | Lượt 3 - Người kiểm 2 (K2) |
| --- | --- | --- | --- |
| Vòng 1 (15 phút mỗi lượt) | Làm phần L2 tại máy B | Sang máy A kiểm phần L1 (tác giả A) | Sang máy E kiểm phần L5 (tác giả E, K1 là A) |
| Vòng 2 (13 phút mỗi lượt, có cổng QC) | Sửa phần L2 tại máy B | Sang máy E kiểm phần L5 (tác giả E) | Sang máy A kiểm phần L1 (tác giả A, K1 là C) |

Lưu ý khi làm K2 ở Vòng 1 (phần L5) và Vòng 2 (phần L1):
- Soi kỹ ít nhất 3 hộp để bắt cả lỗi do K1 gây thêm
- Ghi rõ cột nguồn lỗi là T, K1 hoặc PL kèm Rule ID và bằng chứng quan sát ngắn gọn

## 3) Chi tiết công việc theo từng mốc thời gian

### Trước giờ thực hành
- Chấp nhận lời mời collaborator vào fork Public của A và clone repo về máy
- Kiểm tra Python 3 (từ bản 11 trở lên), bật CVAT 3D local tại http://localhost:8080, cài gói cvat-sdk khớp hai số đầu phiên bản với CVAT và giải nén Data-VF ra ngoài vùng commit
- Xem trước bảng kích thước chuẩn (Bảng 4 mục 3 của Day 13), quy ước che khuất 15 đến 20% và bảng mã lỗi E1 đến E8 để sẵn sàng chủ trì T1
- Chuẩn bị tệp best_config (json) từ Ngày 14 gửi cho D so sánh ở T2

### Đầu giờ (14:00 đến 14:10) - Điểm danh và nhận phần việc
- Gửi họ tên và mã học viên cho A cập nhật vào tệp TEAM và session
- Kiểm tra đúng 6 mã frame thuộc phần L2 trong tệp schedule

### T1 (14:10 đến 14:30) - Chủ trì viết Guideline v0 và chốt mã lỗi
- Dẫn dắt cả nhóm soạn tệp guideline_v0 (định dạng md) đặt trong thư mục ket-qua với yêu cầu tối đa 1 trang
- Đảm bảo cố định đủ 5 lớp VF gồm Car, Truck, Bus, Pedestrian, Cyclist trong bán kính ngang 50 m
- Xây dựng ít nhất 5 quy tắc có Rule ID theo chuẩn R-NhomTop1IT-01 đến R-NhomTop1IT-05 cho 5 chủ đề bắt buộc gồm:
  1) Che khuất (ngưỡng bật thuộc tính occluded theo tỷ lệ 15 đến 20%)
  2) Thưa điểm (ngưỡng số điểm tối thiểu và điều kiện đối chiếu ảnh camera)
  3) Hướng đầu xe (quy ước xác định đầu xe qua ảnh camera và đèn hậu, ngưỡng lệch hướng 30 độ và ngược đầu 90 độ)
  4) Đáy chạm đường (tiêu chí khoảng hở đáy hộp so với mặt đường không vượt quá 0,3 m)
  5) Ranh giới giữa Car và Truck (tiêu chí phân biệt xe bán tải và xe van dựa trên kích thước và hình dáng)
- Kiểm tra mọi quy tắc đều có con số đo được, tuyệt đối không viết câu cảm tính kiểu vẽ cho đẹp hoặc cho gọn
- Chốt bảng mã lỗi E1 đến E8 với cả nhóm, nếu phát hiện tình huống lặp lại đặc thù thì thống nhất thêm tối đa 2 mã riêng (E9, E10) kèm tiêu chí và mức độ ngay trong guideline_v0
- Tổ chức cả nhóm gán thử nhanh 2 frame bằng pre-label tạm để ghi nhận các trường hợp mơ hồ

### T2 (14:30 đến 14:45) - Pre-label phần việc L2
- Lấy đúng 6 mã frame của L2, chạy PointPillars theo cấu hình best_config chung do D chốt
- Tạo task CVAT 3D cho L2 (nếu Coach chưa tạo sẵn), kiểm đủ 6 frame và ảnh camera
- Nạp pre-label vào task trống và xuất ngay bản chụp gốc r0_L2 (csv) vào thư mục ket-qua/snapshots

### T3 (14:45 đến 15:30) - Dây chuyền vòng 1 (3 lượt x 15 phút)
- Lượt 1 (14:45 đến 15:00): sửa pre-label phần L2 tại máy B theo guideline_v0, lưu và xuất r1_L2_T (csv)
- Lượt 2 (15:01 đến 15:16): sang máy A kiểm phần L1, ghi nhận lỗi kèm mã lỗi, Rule ID liên quan và bằng chứng vào nhật ký gửi C, lưu và xuất r1_L1_K1 (csv)
- Lượt 3 (15:17 đến 15:30): sang máy E kiểm phần L5, bắt cả lỗi K1 gây thêm nếu có, ghi nhật ký gửi C, lưu và xuất r1_L5_K2 (csv)
- Ghi chú nhanh các quy tắc gây tranh cãi hoặc lặp lỗi nhiều trong quá trình kiểm để dùng cho T5

### T4 (15:30 đến 16:05) - Hỗ trợ Sprint script
- Cung cấp các ngưỡng đo lường từ guideline_v0 cho D viết luật trong tệp checks (py) khớp với quy định của nhóm
- Đối chiếu các ví dụ ca lỗi từ nhật ký vòng 1 để kiểm chứng luật mới bắt đúng tiêu chí

### T5 (16:05 đến 16:25) - Chủ trì đề xuất đổi quy tắc (cr_form)
- Đọc bảng lỗi của cá nhân B từ báo cáo của C, tự chọn 1 điểm yếu có số liệu, 1 hành động đo được và mục tiêu vòng 2 gửi C
- Nhận bảng lỗi lặp lại toàn nhóm từ C để xác định các quy tắc trong v0 còn mơ hồ hoặc gây sai nhiều
- Soạn ít nhất 3 đề xuất đổi quy tắc vào tệp cr_form (định dạng csv) trong thư mục ket-qua với đầy đủ các cột: de_xuat_id (ĐX-01, ĐX-02, ĐX-03), rule_id, clip_frame (ví dụ mã frame và số hộp làm bằng chứng), quy_tac_hien_tai (nguyên văn v0), de_nghi (đúng khuôn: Khi kịch bản xảy ra, thì lớp hoặc thuộc tính hoặc hình học phải đạt hành vi và tiêu chí đo được), bang_chung (số liệu cụ thể từ nhật ký vòng 1), trang_thai và nguoi_duyet
- Trình các đề xuất cho Coach duyệt trong 5 phút và cập nhật chính xác trạng thái da_duyet, cho_duyet hoặc tu_choi cùng tên người duyệt

### Phút 145 đến 150 (16:25 đến 16:30) - Cập nhật Guideline v1
- Tiếp nhận đơn đổi yêu cầu từ Coach (Đơn A về phạm vi 30 m và siết sai số kích thước 5% cho Car, Truck, Bus và 10% cho Pedestrian, Cyclist, hoặc Đơn B tách Cyclist thành hai hộp)
- Bổ sung đề xuất cho đơn đổi yêu cầu của Coach vào tệp cr_form (csv)
- Xuất tệp guideline_v1 (định dạng md) trong thư mục ket-qua, trong đó mục Changelog ghi rõ mã đề xuất đã duyệt cho từng thay đổi
- Thông báo rõ cho cả nhóm quy tắc nào đã duyệt để áp dụng ở Vòng 2 và quy tắc nào còn chờ duyệt (tuyệt đối không áp dụng đề xuất chờ duyệt, nếu gặp hộp mơ hồ phải đánh dấu chờ phân xử khi làm QC 5)

### T6 (16:30 đến 17:10) - Dây chuyền vòng 2 có cổng QC (3 lượt x 13 phút)
- Lượt 1: sửa phần L2 tại máy B theo guideline_v1 và hành động cải thiện của riêng B, chạy cổng QC bằng tệp checks (py) trước khi chuyền, xuất r2_L2_T (csv)
- Lượt 2: sang máy E kiểm phần L5, ghi nhật ký vòng 2 đủ cột co_bi_script_co gửi C, chạy cổng QC và xuất r2_L5_K1 (csv)
- Lượt 3: sang máy A kiểm phần L1, ghi nhật ký vòng 2 gửi C, chạy cổng QC và xuất r2_L1_K2 (csv)
- Gửi lại kết quả đo cải thiện vòng 2 cho C hoàn thiện báo cáo v1

### T7 và T8 (17:10 đến 17:35) - Hỗ trợ QC 5 và đối chiếu Gold
- Thực hiện kiểm chéo 12 cuboid và quét tối thiểu 1 frame của phần việc khác theo phân công của E, đối chiếu chặt với guideline_v1 (ghi rõ Rule ID trên từng lỗi phát hiện)
- Cùng E và cả nhóm phân tích bảng Gold của Coach để xem quy tắc nào trong guideline_v1 vẫn còn điểm yếu

### T9 (17:35 đến 18:00) - Slide trình bày, Exit ticket và nộp bài
- Phối hợp với A hoàn thiện nội dung Slide 2 (dây chuyền, phân vai và sơ đồ lượt chuyền kèm tóm tắt thay đổi từ v0 sang v1)
- Chuẩn bị trả lời câu hỏi về quy trình quản lý guideline và cách xử lý khi khách thay đổi yêu cầu
- Hoàn thành Exit ticket 3 câu cá nhân và nộp đường dẫn fork Public của nhóm lên hệ thống LMS trước hạn

## 4) Danh sách sản phẩm B chịu trách nhiệm trực tiếp

- Tệp guideline_v0 (md) tối đa 1 trang và có ít nhất 5 Rule ID đo được
- Tệp cr_form (csv) có ít nhất 3 đề xuất đổi quy tắc kèm bằng chứng số liệu và trạng thái duyệt rõ ràng
- Tệp guideline_v1 (md) kèm changelog gắn mã đề xuất đã duyệt
- Đủ 7 bản chụp của phần việc L2 gồm r0_L2, r1_L2_T, r1_L2_K1, r1_L2_K2, r2_L2_T, r2_L2_K1, r2_L2_K2 (csv)
- Phần nội dung đóng góp cho Slide 2 trong tệp present (pdf)

## 5) Phiếu theo dõi cải thiện cá nhân của B

Số liệu đối chiếu trực tiếp từ `ket-qua/member_report_v0.md` (sau vòng 1) và `ket-qua/member_report_v1.md` (sau vòng 2).

- Điểm yếu vòng 1 (ghi rõ số liệu và đơn vị đo): ở vai tác giả L2 (71 hộp), còn 3 lỗi mức nặng (2 lỗi `E5` thiếu `Cyclist` ở `s03f16` ~21 m và 1 lỗi `E1` ngược đầu `90,9°` ở `s05f12`), bằng **4,23 lỗi nặng/100 hộp**.
- Hành động cải thiện cụ thể ở vòng 2: quét đủ 7 ảnh camera trong bán kính `≤ 30 m` (`ĐX-04`), soi dấu `X trắng` hướng đầu trên 3D camera (`ĐX-03`) và chạy bắt buộc cổng QC `checks.py` (8 luật) trước khi lưu `r2_L2_T.csv`.
- Mục tiêu vòng 2 (khác số vòng 1, cùng đơn vị đo): giảm tỷ lệ lỗi nặng (`E1 + E5`) trên L2 từ 4,23 xuống **≤ 1,35 lỗi nặng/100 hộp** (tối đa 1 lỗi nặng, mục tiêu 0), đo theo cùng công thức (số lỗi nặng K1+K2 tìm được ÷ số hộp L2 × 100).
- Kết quả đo được ở vòng 2 và tỷ lệ đạt mục tiêu: **0,00 lỗi nặng/100 hộp** (0/73 trên L2; tổng lỗi `nguon_loi = T` trên L2 cũng bằng 0/73; chỉ còn 3 lỗi `E3` cắt nóc từ `PL` được C bắt ở K2). Tỷ lệ đạt mục tiêu: `(4,23 − 0,00) / (4,23 − 1,35)` cắt ngưỡng về **100,0% (`1,000`)**. Ở vai kiểm chéo vòng 2: K1 trên L5 chỉ bỏ lọt 1 lỗi `E2` (`0,18` lỗi/10 hộp) và `0` lỗi gây thêm; K2 trên L1 bắt được `5` lỗi `E3` cắt nóc (`#28462, #28515, #28537, #28539, #28551`).
- Một việc đã làm tốt và một thay đổi thử ở vòng 2:
  - Làm tốt: hoàn thiện `guideline_v0.md`, `cr_form.csv` (4 đề xuất `ĐX-01` đến `ĐX-04` dựa trên số liệu audit vòng 1, 4/4 `da_duyet`), `guideline_v1.md` kèm changelog; ở L5 K2 vòng 1 bắt 18 lỗi (gồm 7 lỗi do K1 gây thêm trên 3 hộp `Cyclist`) và ở L1 K2 vòng 2 bắt 5 lỗi `E3` cắt nóc.
  - Thay đổi áp dụng ở vòng 2 và tiếp tục duy trì: quét đủ 7 camera `≤ 30 m` + cổng QC 8 luật trước khi chuyền máy đã xóa sạch lỗi nặng trên L2 (`4,23 → 0,00`); khi hạ đáy hộp theo `ĐX-02` (`≤ 0,20 m`) cần kiểm tra đồng thời mặt cắt bên theo cụm điểm mái xe để không phát sinh lỗi `E3` cắt nóc.

## 6) Bảng tự kiểm cuối buổi của B

- [x] Guideline v0 (`ket-qua/guideline_v0.md`) tối đa 1 trang, đủ 5 lớp và đủ 5 Rule ID (`R-NhomTop1IT-01` đến `R-NhomTop1IT-05`) có tiêu chí đo được.
- [x] Mọi thay đổi trong Guideline v1 (`ket-qua/guideline_v1.md`) đều gắn mã đề xuất đã duyệt (`ĐX-01` đến `ĐX-04`) trong `ket-qua/cr_form.csv`, không sửa quy tắc bằng miệng.
- [x] Đã hoàn thành đủ 6 lượt gán và kiểm (V1: L2 T, L1 K1, L5 K2; V2: L2 T, L5 K1, L1 K2) và xuất đủ 7 bản chụp của L2 (`r0_L2`, `r1_L2_T/K1/K2`, `r2_L2_T/K1/K2`).
- [x] Đã tham gia kiểm mẫu QC 5: 12 hộp trên L3 (`QC-25` đến `QC-36` trong `ket-qua/qc5.csv`) và quét toàn frame `s03f53` (`QF-03` trong `ket-qua/qc5-frames.csv`).
- [ ] Hoàn thành Exit ticket 3 câu cá nhân (chờ Coach phát trên lớp).
- [ ] Tự nộp link fork Public của nhóm lên LMS trước hạn.
