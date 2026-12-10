# Phiếu Quyết Định Nghiệm Thu QC 5 · Nhóm NhomTop1IT (SEED 210)

## 1. Thông tin lô đã khóa (`v1`)

| Hạng mục | Giá trị |
| --- | --- |
| **Mã lô & nhóm** | `DAY24-NhomTop1IT-SEED210` (Lớp `K5-L23`, 5 thành viên A–E) |
| **Task / Job CVAT & nguồn manifest** | 5 Task `56–60` (`Job 66–70`, `D14-DAY24-NHOMTOP1IT-L1..L5-A`), 30 frame theo `ket-qua/schedule_r2.csv` (SHA256 frame: `80720f085faa824e...`) |
| **Bộ snapshot `v1` đã khóa** | `ket-qua/snapshots/r2_L1_K2.csv` đến `r2_L5_K2.csv` · Commit khóa: `01eaac6` · SHA256 gộp 5 tệp: `99266291255f9510` |
| **Quy mô lô `v1` (trong ≤ 50 m)** | **363** cuboid (`L1: 81`, `L2: 73`, `L3: 79`, `L4: 74`, `L5: 56`; `≤ 30 m`: **263**, `30–50 m`: **100**; tổng tệp thô gồm 2 hộp > 50 m ở L1 là 365) |
| **Phiên bản Guideline áp dụng** | `ket-qua/guideline_v1.md` (áp dụng 4 đề xuất đã duyệt `ĐX-01` đến `ĐX-04` trong `ket-qua/cr_form.csv`) |
| **Người ký & thời điểm** | **Thành viên E (QA Lead)** · 10/12/2026 (kiểm chéo cùng A, B, C, D) |
| **Đối chiếu đúng phiên bản & phạm vi** | **Đã đối chiếu (`yes`)** — toàn bộ 60 cuboid và 5 frame quét nằm đúng phạm vi `≤ 50 m` trên bộ snapshot `v1` đã khóa |

---

## 2. Kết quả Mẫu Cuboid (`ket-qua/qc5.csv` · Seed lấy mẫu `210`)

- **Phân bổ kiểm chéo (khác tác giả):** E kiểm 12 hộp L1, A kiểm 12 hộp L2, B kiểm 12 hộp L3, C kiểm 12 hộp L4, D kiểm 12 hộp L5.

| Chỉ tiêu Phiếu QC 5 | Giá trị đo được | Ngưỡng yêu cầu | Đánh giá |
| --- | ---: | --- | :---: |
| Số cuboid duy nhất đã kiểm (`boxes`) | **60** | ≥ 60 | Đạt |
| Số cuboid ở phần việc ít mẫu nhất (`minPart`) | **12** *(L1..L5 đều 12)* | ≥ 10 | Đạt |
| Số cuboid thuộc frame bẫy/khó (`traps`) | **18** *(trên `s01f09, s03f16, s01f36, s03f33, s05f43`)* | ≥ 6 | Đạt |
| Bao phủ `Truck`/`Bus` và dải `30–50 m` (`coverage`) | **Có (`yes`)** — **9** `Truck`/`Bus`, **27** hộp dải `30–50 m` | Có nếu lô có | Đạt |
| Lỗi nặng (`severeBoxes`) | **0** | = 0 | Đạt |
| Lỗi chính (`majorBoxes`) | **0** *(0/60 = 0,0%; KTC Wilson 95%: 0,0%–6,0%)* | ≤ 5% (≤ 3/60) | Đạt |
| Lỗi nhẹ (`minorBoxes`) | **0** | Ghi nhận | Đạt |
| Cuboid chờ phân xử (`pendingBoxes`) | **0** | = 0 để Release | Đạt |

- **Ghi chú xử lý cờ `checks.py` trong 60 mẫu:** Có **4/60** hộp trong mẫu còn cờ tự động (`L2 #28663 Pedestrian`, `L4 #28856 Pedestrian` cờ `R_CLUTTER` do đứng cạnh tường; `L2 #29067 Truck`, `L5 #29021 Car` cờ `R_HEADING` do chỉ thấy mặt sau/trước nên PCA xoay trục ngang). Cả 4 ca đã kiểm chứng bằng cụm điểm BEV/Side đều là vật thật đúng hình học và đúng hướng làn, không phải lỗi.

---

## 3. Kết quả Quét Frame tìm thiếu vật `E5` (`ket-qua/qc5-frames.csv`)

- **Nguyên tắc chọn danh sách quét:** Chốt trước **5 frame** (1 frame/phần việc), ưu tiên frame thưa hộp nhất mỗi phần việc để rà lỗi bỏ sót `E5`: `L1: s02f01 (7 hộp)`, `L2: s02f52 (6 hộp)`, `L3: s03f53 (8 hộp)`, `L4: s03f33 (4 hộp)`, `L5: s05f34 (4 hộp)`.

| Chỉ tiêu Quét Frame | Giá trị đo được | Ngưỡng yêu cầu | Đánh giá |
| --- | ---: | --- | :---: |
| Số frame trong danh sách quét (`planned`) | **5** | ≥ 1 mỗi phần việc | Đạt |
| Số frame đã quét (`scanned`) | **5 / 5** | = `planned` | Đạt |
| Đủ ≥ 1 frame mỗi phần việc (`frameCoverage`) | **Có (`yes`)** | Có | Đạt |
| Số frame có `E5` xác minh (`e5Frames`) | **0 / 5** | 0 lỗi nặng | Đạt |
| Phát hiện `E5` nặng (`≤ 30 m`, `severeE5`) | **0** | = 0 | Đạt |
| Phát hiện `E5` chính (`30–50 m`, `majorE5`) | **0** | Ghi nhận xử lý | Đạt |
| Phát hiện chờ phân xử (`pendingE5`) | **0** | = 0 để Release | Đạt |
| Hai CSV khớp phạm vi, không trùng, có bằng chứng (`logs`) | **Có (`yes`)** | Có | Đạt |

---

## 4. Quyết định lô theo luật `docs/qc5.html`

- **QUYẾT ĐỊNH CHÍNH THỨC:** **`RELEASE`**
- **Căn cứ số liệu khớp hàm `decide()` của Phiếu QC 5:**
  1. Phạm vi và phiên bản đã xác minh (`scope = yes`, `logs = yes`, 2 CSV không trùng ID và đúng 5 snapshot `v1` khóa tại commit `01eaac6`).
  2. **0** lỗi nặng trong mẫu cuboid (`0/60`) và **0** lỗi `E5` nặng trong lượt quét frame (`0/5`).
  3. Đủ mọi hạn ngạch mẫu (`60 ≥ 60`, `minPart = 12 ≥ 10`, `traps = 18 ≥ 6`, đủ `9` `Truck`/`Bus` và `27` hộp dải `30–50 m`).
  4. Tỷ lệ lỗi chính trong mẫu cuboid = **0/60 (0,0%)**, khoảng tin cậy Wilson 95%: **0,0%–6,0%** (đạt ngưỡng quy ước ≤ 5%).
  5. Quét đủ **5/5** frame theo danh sách (`0/5` frame có `E5`), **0** ca chờ phân xử ở cả hai nhật ký.
- **Lưu ý thống kê & việc tiếp theo:** Với cỡ mẫu `n = 60`, khoảng tin cậy Wilson 95% của `0/60` vẫn có cận trên `6,0%`; lô được bàn giao để Coach đối chiếu với Gold ẩn ở T8 trên đúng bộ 5 tệp `r2_L1_K2.csv` đến `r2_L5_K2.csv` (SHA256 `99266291255f9510`).

- **Người ký duyệt:** Thành viên **E** (QA Lead) · Xác nhận đồng bộ hồ sơ: **A** (Nhóm trưởng), **C** (Audit Lead).
