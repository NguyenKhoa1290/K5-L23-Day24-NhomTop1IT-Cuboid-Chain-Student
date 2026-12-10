# Báo cáo điểm yếu v0 · Nhóm NhomTop1IT (SEED 210)

- **Phụ trách:** Thành viên C (Audit Lead) · **Phiên bản:** `v0` (chốt sau Vòng 1, trước Vòng 2)
- **Nguồn dữ liệu:** `ket-qua/audit_log_r1.csv` (**115** dòng, **115/115 = 100,0%** đủ mã lỗi, mức độ, nguồn lỗi và bằng chứng), `ket-qua/audit_report_r1.json` và `ket-qua/schedule.csv`.
- **Phân bổ tổng lỗi Vòng 1:** **83** dòng do K1 phát hiện (`luot=2`) và **32** dòng do K2 phát hiện (`luot=3`, gồm **25** lỗi tồn đọng sau K1 và **7** lỗi do K1 gây thêm). Theo nguồn lỗi: **73** lỗi từ pre-label (`PL`), **35** lỗi từ tác giả (`T`), **7** lỗi từ K1 (`K1`). Theo mức độ: **18** nặng (`nang`), **92** chính (`chinh`), **5** nhẹ (`nhe`).

---

## Bảng 1 · Mã lỗi × Tác giả

### 1A. Lỗi do tác giả trực tiếp tạo/bỏ sót (`nguon_loi = T`, khớp `audit_report_r1.json`)

| Tác giả | Phần việc | Số hộp bản T | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng (`T`) | Tỷ lệ (`T` / 100 hộp) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | L1 | 84 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | **3** | 3,57 |
| B | L2 | 71 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | **3** | 4,23 |
| C | L3 | 98 | 0 | 0 | 3 | 0 | 1 | 0 | 0 | 0 | **4** | 4,08 |
| D | L4 | 81 | 0 | 4 | 1 | 1 | 0 | 5 | 0 | 0 | **11** | 13,58 |
| E | L5 | 89 | 1 | 2 | 2 | 1 | 8 | 0 | 0 | 0 | **14** | 15,73 |
| **Tổng** | **L1–L5** | **423** | **2** | **7** | **8** | **2** | **11** | **5** | **0** | **0** | **35** | **8,27** |

### 1B. Toàn bộ lỗi tồn đọng trên phần việc tác giả (`nguon_loi ∈ {T, PL}`, loại trừ 7 lỗi do K1 gây thêm)

| Tác giả | Phần việc | Số hộp bản T | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng (`T+PL`) | Tỷ lệ (`T+PL` / 100 hộp) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | L1 | 84 | 4 | 10 | 2 | 0 | 0 | 0 | 0 | 0 | **16** | 19,05 |
| B | L2 | 71 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | **3** | 4,23 |
| C | L3 | 98 | 0 | 0 | 3 | 0 | 1 | 3 | 0 | 0 | **7** | 7,14 |
| D | L4 | 81 | 0 | 4 | 1 | 2 | 0 | 5 | 0 | 0 | **12** | 14,81 |
| E | L5 | 89 | 4 | 6 | 3 | 2 | 8 | 41 | 1 | 5 | **70** | 78,65 |
| **Tổng** | **L1–L5** | **423** | **9** | **20** | **9** | **4** | **11** | **49** | **1** | **5** | **108** | **25,53** |

---

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm (`K1` bỏ, `K2` mới bắt)

*(Khớp trực tiếp trường `loi_con_ton_sau_k1` trong `ket-qua/audit_report_r1.json`; cột **Gây thêm** đếm các dòng `nguon_loi = K1` do K2 phát hiện.)*

| Người kiểm (K1) | Phần việc kiểm | Số hộp bản K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Tỷ lệ bỏ lọt (/ 10 hộp) | Gây thêm (`K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | L5 | 58 | 3 | 5 | 1 | 0 | 0 | 2 | 0 | 0 | **11** | 1,90 | **7** |
| B | L1 | 84 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0,00 | **0** |
| C | L2 | 71 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | **2** | 0,28 | **0** |
| D | L3 | 96 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0,00 | **0** |
| E | L4 | 81 | 0 | 4 | 1 | 2 | 0 | 5 | 0 | 0 | **12** | 1,48 | **0** |
| **Tổng** | **L1–L5** | **390** | **3** | **9** | **2** | **2** | **2** | **7** | **0** | **0** | **25** | **0,64** | **7** |

- **Ghi chú bối cảnh đo:** Ở Vòng 1, lượt K2 trên L1 (C) giữ nguyên 84 hộp và lượt K2 trên L3 (E) chỉ rà soát camera overlay (không hiệu chỉnh hình học 3D do giới hạn hiển thị); lượt K1 trên L4 (E) gặp tình trạng point cloud và góc Top/Side tối nên 12 lỗi hình học/hộp ma trên L4 chỉ được K2 (A) phát hiện ở lượt 3. Riêng 7 lỗi `nguon_loi = K1` trên L5 phát sinh khi K1 (A) thêm mới 3 hộp `Cyclist` (`#29075`, `#29076`, `#29077` tại `s01f46`) bị đảo trục `l/w` (`3 E3`), lệch hướng `90°` (`3 E1`) và chìm đáy `-0,44 m` (`1 E2`).

---

## Mỗi người một điểm yếu, một hành động và mục tiêu Vòng 2

*(Mỗi thành viên chốt trước Vòng 2 một chỉ số có đơn vị rõ ràng và mục tiêu khác số Vòng 1 để đo lại trên cùng định nghĩa ở `member_report_v1.md`.)*

| Thành viên | Điểm yếu Vòng 1 (có số liệu & đơn vị) | Hành động đo được ở Vòng 2 | Chỉ số kiểm tra & mục tiêu Vòng 2 |
| --- | --- | --- | --- |
| **A** | Ở vai K1 phần L5 (`58` hộp), bỏ lọt `11/58` hộp = **`1,90` lỗi/10 hộp** (`5 E2`, `3 E1`, `2 E6`, `1 E3`) và gây thêm **`7` lỗi** khi vẽ mới 3 `Cyclist` ở `s01f46` (đảo `l/w`, lệch `yaw 90°`, chìm đáy). | Chạy bắt buộc cổng QC `checks.py` (8 luật) cho L1 (T) và L4 (K1), hạ nguyên khung view Side đạt `≤ 0,20 m` (`ĐX-02`) và soi dấu `X trắng` trên 3D camera (`ĐX-03`) trước khi lưu. | Giảm tỷ lệ lỗi K1 bỏ lọt từ **`1,90` xuống `≤ 0,50` lỗi/10 hộp** (trên L4) và giảm lỗi K1 gây thêm từ **`7` xuống `0`**. |
| **B** | Ở vai tác giả L2 (`71` hộp), còn `3` lỗi mức nặng (`2 E5` thiếu `Cyclist` ở `s03f16` ~21 m và `1 E1` ngược đầu `90,9°` ở `s05f12`), bằng **`4,23` lỗi nặng/100 hộp**. | Quét đủ 7 ảnh camera trong bán kính `≤ 30 m` (`ĐX-04`), soi dấu `X trắng` hướng đầu (`ĐX-03`) và chạy cổng QC `checks.py` trước khi lưu `r2_L2_T.csv`. | Giảm tỷ lệ lỗi nặng (`E1 + E5`) trên L2 từ **`4,23` xuống `≤ 1,35` lỗi nặng/100 hộp** (tối đa `1` lỗi nặng, mục tiêu `0`), đo cùng công thức (số lỗi nặng K1+K2 tìm ÷ số hộp L2 × 100). |
| **C** | Ở vai tác giả L3 (`98` hộp), nhóm lỗi `E3 + E6` gồm `6/98` hộp = **`6,12` lỗi/100 hộp** (`3 E3` hộp rộng quá chuẩn `#29063, #29061, #29051` và `3 E6` hộp ma `Cyclist`); ở vai K1 (L2) bỏ lọt `2` lỗi `E5` nặng (`2,82` lỗi/100 hộp). | Chạy `checks.py` trước khi lưu, kiểm view Top chiều rộng mọi `Truck`/`Bus`/`Car` theo Bảng 4.3 (`ĐX-02`), xóa `Cyclist` không có người lái (`ĐX-01`), và quét đủ 7 camera `≤ 30 m` khi làm K1 (`ĐX-04`). | Giảm tổng lỗi `E3 + E6` trên L3 từ **`6,12` xuống `≤ 2,00` lỗi/100 hộp** (giảm ≥ 67%), đo cùng công thức (tổng `E3 + E6` K1+K2 tìm ÷ số hộp L3 × 100). |
| **D** | Ở vai tác giả L4 (`81` hộp), `E6` (hộp ma) chiếm `5/12` lỗi K2 tìm được, tức `5/81` hộp = **`6,2` lỗi/100 hộp** (`6,17`). | Trước khi lưu, chạy `checks.py` và mở camera kiểm mọi hộp `Cyclist`/`Pedestrian` nằm sát hàng cây hoặc cột (`ĐX-01`). | Giảm `E6` do tác giả để lại ở L4 từ **`6,2` xuống `≤ 2,0` lỗi/100 hộp** (giảm ≥ 60%), đo cùng công thức (số `E6` K1+K2 tìm ÷ số hộp L4 × 100). |
| **E** | Ở vai tác giả L5 (`89` hộp), còn `41` hộp ma `E6` = **`46,07` lỗi/100 hộp** (chủ yếu lỗi `PL` chưa lọc) và `8` lỗi thiếu vật `E5` (`8,99` lỗi/100 hộp); ở vai K1 (L4) bỏ lọt `12/81` hộp (`1,48` lỗi/10 hộp) do giới hạn hiển thị 3D. | Chạy cổng QC `checks.py` (8 luật) kết hợp đối chiếu camera và ảnh BEV để lọc hộp ma vùng ego, nền tối, cây/cột trước khi lưu L5 (`ĐX-01`) và khi kiểm K1 phần L3. | Giảm tỷ lệ hộp ma `E6` trên L5 từ **`46,07` xuống `≤ 10,00` lỗi/100 hộp** (giảm ≥ 78%), đo cùng công thức (số `E6` K1+K2 tìm ÷ số hộp L5 × 100). |

---

## Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc đã gửi (`ket-qua/cr_form.csv`)

| Mã lỗi | Số lần (`audit_log_r1.csv`) | Tỷ trọng (/ 115) | Quy tắc liên quan (`guideline_v0`) | Mã đề xuất đổi quy tắc | Trạng thái |
| --- | ---: | ---: | --- | --- | --- |
| `E6` (Hộp ma) | **49** | 42,6% | `R-NhomTop1IT-02` | `ĐX-01` | `da_duyet` |
| `E2` (Sai đáy z) | **21** | 18,3% | `R-NhomTop1IT-04` | `ĐX-02` | `da_duyet` |
| `E3` (Sai kích thước) | **12** | 10,4% | `R-NhomTop1IT-04` | `ĐX-02` | `da_duyet` |
| `E1` (Sai hướng yaw) | **12** | 10,4% | `R-NhomTop1IT-03` | `ĐX-03` | `da_duyet` |
| `E5` (Thiếu vật) | **11** | 9,6% | `R-NhomTop1IT-02` | `ĐX-04` | `da_duyet` |

*(Ghi chú số liệu: `ket-qua/cr_form.csv` được B chốt tại thời điểm nhật ký có `113` dòng trước khi bổ sung `2` dòng `E5` của lượt L2 K2 từ D, nâng tổng `E5` từ `9` lên `11` và tổng nhật ký lên `115` dòng; cả 4 đề xuất `ĐX-01` đến `ĐX-04` đều đã được duyệt và đưa vào `ket-qua/guideline_v1.md`.)*

---

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình và chất lượng nhãn ở Vòng 2, **không dùng để xếp hạng thành viên**.
