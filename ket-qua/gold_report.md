# Báo cáo đối chiếu Gold ẩn · Nhóm NhomTop1IT (SEED 210)

- **Phụ trách:** Thành viên E (QA Lead) · Phối hợp phân tích: A, B, C, D
- **Bộ snapshot `v1` đối chiếu Gold:** `ket-qua/snapshots/r2_L1_K2.csv` đến `r2_L5_K2.csv` (khóa tại commit `01eaac6`, SHA256 gộp: `99266291255f9510`, tổng **363** cuboid trong `≤ 50 m`, trùng khớp hoàn toàn bộ dùng cho `ket-qua/qc5.csv` và `ket-qua/decision.md`).
- **Quy định bảo mật dữ liệu:** Tệp này **không chứa dữ liệu Gold thô**; bảng mục 1 chỉ ghi lại số liệu tổng hợp từ bảng Coach chiếu tại T8.

---

## 1. Bảng số liệu đối chiếu Gold từ bảng Coach chiếu (T8)

> **Lưu ý trước khi nộp cuối:** Điền đúng các con số từ bảng Coach chiếu tại T8 vào các ô `[ĐIỀN TỪ BẢNG COACH CHIẾU]` bên dưới (không tự ước lượng).

| Chỉ số chấm Gold (`RUBRIC.md` · tối đa 23 điểm) | Kết quả từ bảng Coach chiếu | Ngưỡng / Thang điểm |
| --- | --- | --- |
| **F1 có trọng số theo lớp** (`BEV-IoU ≥ 0,50`) | `[ĐIỀN TỪ BẢNG COACH CHIẾU]` | 0 điểm nếu ≤ 0,50 → 15 điểm nếu ≥ 0,85 |
| — F1 lớp `Car` (`n_v1 = 300`) | `[ĐIỀN TỪ BẢNG COACH CHIẾU]` | Theo số hộp Gold lớp `Car` |
| — F1 lớp `Truck` (`n_v1 = 12`) | `[ĐIỀN TỪ BẢNG COACH CHIẾU]` | Theo số hộp Gold lớp `Truck` |
| — F1 lớp `Bus` (`n_v1 = 4`) | `[ĐIỀN TỪ BẢNG COACH CHIẾU]` | Theo số hộp Gold lớp `Bus` |
| — F1 lớp `Cyclist` (`n_v1 = 33`) | `[ĐIỀN TỪ BẢNG COACH CHIẾU]` | Theo số hộp Gold lớp `Cyclist` |
| — F1 lớp `Pedestrian` (`n_v1 = 14`) | `[ĐIỀN TỪ BẢNG COACH CHIẾU]` | Theo số hộp Gold lớp `Pedestrian` |
| **Số ca ngược đầu (`yaw` lệch > 90°)** | `[ĐIỀN TỪ BẢNG COACH CHIẾU]` | 4 / 3 / 1 / 0 điểm cho 0 / 1 / 2 / ≥ 3 ca |
| **Sai số đáy trung bình (`m`)** | `[ĐIỀN TỪ BẢNG COACH CHIẾU]` | Mục tiêu `≤ 0,20 m` (cùng sai số kích thước = 4 điểm) |
| **Sai số kích thước trung bình (`%`)** | `[ĐIỀN TỪ BẢNG COACH CHIẾU]` | Mục tiêu `≤ 15%` |
| **Số cặp lệch tâm `E7` (`BEV-IoU ∈ [0,50; 0,70)`)** | `[ĐIỀN TỪ BẢNG COACH CHIẾU]` | Ghi riêng khi đánh giá hình học |
| **Chuyển tiếp theo Gold (`T → K1`, `K1 → K2`)** | `[ĐIỀN TỪ BẢNG COACH CHIẾU]` | Đếm `bắt thật` / `gây thêm (đúng→sai)` / `cùng giữ sai` |

---

## 2. Thống kê quy mô và hiệu suất dây chuyền của nhóm (đo từ bộ snapshot thật)

| Giai đoạn | Tổng hộp `≤ 50 m` | Hộp `≤ 30 m` | Hộp `30–50 m` | Phân bố lớp (`Car / Truck / Bus / Cyc / Ped`) |
| --- | ---: | ---: | ---: | --- |
| `r0` (Pre-label PointPillars) | **591** | 383 | 208 | `469 / 0 / 0 / 107 / 15` |
| `v0` (Sau K2 Vòng 1 · `r1_L*_K2`) | **383** | 275 | 108 | `311 / 12 / 4 / 42 / 14` |
| `v1` (Sau K2 Vòng 2 · `r2_L*_K2`) | **363** | 263 | 100 | `300 / 12 / 4 / 33 / 14` |

- **Giảm hộp ma qua 2 vòng:** Tổng số hộp trong 50 m giảm **228** hộp (**−38,6%**, từ `591 → 363`), trong đó dải `≤ 30 m` giảm **120** hộp (`383 → 263`, **−31,3%**) và dải `30–50 m` giảm **108** hộp (`208 → 100`, **−51,9%**), đồng thời bổ sung/chuyển lớp đúng **12** `Truck` và **4** `Bus` (vốn bằng `0` ở pre-label `r0`).
- **Hiệu suất dây chuyền 2 vòng:**
  - Tổng thời lượng gán và kiểm của dây chuyền: `45 phút` (Vòng 1 · T3) + `40 phút` (Vòng 2 · T6) = **85 phút đồng hồ** (`425 phút-người` cho 5 thành viên).
  - Hiệu suất toàn nhóm = `363 × 60 / 85` = **256,2 cuboid/giờ**; hiệu suất bình quân mỗi thành viên = `363 × 60 / 425` = **51,2 cuboid/giờ/người**.

---

## 3. Ba nhận xét có số liệu (đối chiếu nhật ký `audit_log_r1/r2` và kết quả Gold)

1. **Tác động của lọc hộp ma và rà soát 5 lớp đối với chất lượng lô:**
   - Pre-label `r0` có `0` hộp `Truck` và `0` hộp `Bus`, đồng thời sinh dày đặc hộp ma `E6` trên bồn cây, cột đèn và thân xe ego (`49/115 = 42,6%` tổng lỗi Vòng 1). Nhờ áp dụng `guideline_v1.md` (`ĐX-01`, `ĐX-04`) và cổng QC `checks.py`, số lỗi `E6` giảm **83,7%** (`49 → 8`), lỗi mức nặng giảm **100%** (`18 → 0`) và số hộp `≤ 30 m` ổn định ở `263` hộp (đối chiếu chi tiết theo lớp với F1 Gold tại Mục 1).
2. **Thao tác kiểm thực tế có thể gây thêm lỗi (`đúng → sai`) và biện pháp phòng tránh:**
   - Trong `audit_log_r1.csv`, nhóm ghi nhận **7/115** lỗi (**6,1%**) mang nguồn `nguon_loi = K1` tại `L5 / s01f46` (`#29075`, `#29076`, `#29077`): khi K1 thêm mới 3 hộp `Cyclist` bằng tay nhưng không kiểm tra trục dài/rộng và mũi tên hướng, dẫn tới đảo trục `l/w` (`3 E3`), lệch hướng `90°` (`3 E1`) và chìm đáy `-0,44 m` (`1 E2`).
   - Ngoài ra, ở Vòng 2 xuất hiện **15/28** lỗi (**53,6%**) cắt nóc `E3` do thao tác hạ nguyên khung chạm mặt đường theo `ĐX-02` nhưng giữ nguyên chiều cao `h` thấp từ pre-label (`1,40–1,50 m`) trên xe SUV/van (`h` thực `1,65–2,02 m`).
   - **Biện pháp phòng tránh đã chứng minh hiệu quả:** Bắt buộc chạy cổng QC `checks.py` (`rule_size`, `rule_day`, `rule_clutter`) và kiểm view Side đỉnh mái + dấu `X trắng` 3D camera trước khi lưu; kết quả Vòng 2 giảm số lỗi K1 gây thêm từ **7 xuống 0** (**−100%**).
3. **Minh chứng cho nguyên tắc "đồng thuận cao không đồng nghĩa với đúng":**
   - Ở Vòng 1, toàn bộ 5 phần việc có **25** lỗi tồn đọng qua lượt K1 và nhiều hộp ma pre-label trên bồn cây (`L3`: 6 hộp `#29187, #29191, #29200, #29201, #29215, #29229`; `L4`: 2 hộp `#28852, #28859`) cùng **15** hộp cắt nóc SUV đã đi qua cả 3 lượt Vòng 1 mà không ai sửa vì cả nhóm giữ nguyên chiều cao `h` từ pre-label. Chỉ khi đổi người kiểm chéo theo `schedule_r2.csv`, kết hợp `R_DARK`/`R_CLUTTER` và chiếu 7 camera ở Vòng 2 (cũng như đối chiếu với bảng Gold ẩn của Coach tại Mục 1), các ca "đồng thuận sai" này mới lộ ra.
