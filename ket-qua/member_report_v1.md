# Báo cáo điểm yếu và cải thiện v1 · Nhóm NhomTop1IT (SEED 210)

- **Phụ trách:** Thành viên C (Audit Lead) · **Phiên bản:** `v1` (nộp cuối buổi, sau Vòng 2)
- **Nguồn dữ liệu:** `ket-qua/audit_log_r1.csv` (**115** dòng), `ket-qua/audit_log_r2.csv` (**28** dòng, **28/28 = 100,0%** đủ 14 cột gồm mã lỗi, mức, nguồn lỗi, bằng chứng và `co_bi_script_co`), `ket-qua/audit_report_r2.json`, `ket-qua/schedule_r2.csv`.
- **Tổng quan biến động Vòng 1 → Vòng 2:**
  - Tổng số dòng lỗi giảm từ **115** xuống **28** (**−75,7%**).
  - Lỗi mức nặng (`nang`) giảm từ **18** xuống **0** (**−100,0%**); toàn bộ **28/28** lỗi Vòng 2 ở mức chính (`chinh`).
  - Lỗi do K1 gây thêm (`nguon_loi = K1`) giảm từ **7** xuống **0** (**−100,0%**).
  - Lỗi do tác giả trực tiếp tạo/bỏ sót (`nguon_loi = T`) giảm từ **35** xuống **2** (**−94,3%**); **26/28** (**92,9%**) dòng Vòng 2 là lỗi tồn đọng từ pre-label (`PL`) được phát hiện khi siết ngưỡng `ĐX-01`/`ĐX-02`.
  - Lượt phát hiện Vòng 2: **10** dòng ở lượt 2 (K1) và **18** dòng ở lượt 3 (K2). Có **15/28** dòng (**53,6%**) được cổng QC `checks.py` gắn cờ trước (`co_bi_script_co = co`).

---

## Bảng 1 · Mã lỗi × Tác giả (Vòng 2)

### 1A. Lỗi do tác giả trực tiếp tạo/bỏ sót (`nguon_loi = T`, khớp `audit_report_r2.json`)

| Tác giả | Phần việc | Số hộp bản T (V2) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng (`T`) | Tỷ lệ (`T` / 100 hộp) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | L1 | 83 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0,00 |
| B | L2 | 73 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0,00 |
| C | L3 | 85 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** | 1,18 |
| D | L4 | 76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0,00 |
| E | L5 | 56 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 1,79 |
| **Tổng** | **L1–L5** | **373** | **0** | **1** | **1** | **0** | **0** | **0** | **0** | **0** | **2** | **0,54** |

### 1B. Toàn bộ lỗi tồn đọng trên phần việc tác giả (`nguon_loi ∈ {T, PL}`, Vòng 2)

| Tác giả | Phần việc | Số hộp bản T (V2) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng (`T+PL`) | Tỷ lệ (`T+PL` / 100 hộp) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | L1 | 83 | 0 | 0 | 8 | 0 | 0 | 0 | 0 | 0 | **8** | 9,64 |
| B | L2 | 73 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | **3** | 4,11 |
| C | L3 | 85 | 0 | 2 | 1 | 1 | 0 | 6 | 0 | 0 | **10** | 11,76 |
| D | L4 | 76 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | **4** | 5,26 |
| E | L5 | 56 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | **3** | 5,36 |
| **Tổng** | **L1–L5** | **373** | **0** | **4** | **15** | **1** | **0** | **8** | **0** | **0** | **28** | **7,51** |

---

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm (`K1` bỏ, `K2` mới bắt · Vòng 2)

*(Khớp trực tiếp trường `loi_con_ton_sau_k1` trong `ket-qua/audit_report_r2.json`; cột **Gây thêm** đếm `nguon_loi = K1`.)*

| Người kiểm (K1) | Phần việc kiểm (V2) | Số hộp bản K1 (V2) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Tỷ lệ bỏ lọt (/ 10 hộp) | Gây thêm (`K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | L4 *(V1: L5)* | 74 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | **2** | 0,27 | **0** |
| B | L5 *(V1: L1)* | 56 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0,18 | **0** |
| C | L1 *(V1: L2)* | 83 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | **5** | 0,60 | **0** |
| D | L2 *(V1: L3)* | 73 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | **3** | 0,41 | **0** |
| E | L3 *(V1: L4)* | 85 | 0 | 0 | 0 | 1 | 0 | 6 | 0 | 0 | **7** | 0,82 | **0** |
| **Tổng** | **L1–L5** | **371** | **0** | **1** | **10** | **1** | **0** | **6** | **0** | **0** | **18** | **0,49** | **0** |

---

## Bảng 3 · Kết quả cải thiện Vòng 1 → Vòng 2 và tính 7 điểm cải thiện

Công thức theo `RUBRIC.md`: $\text{Tỷ lệ đạt} = \operatorname{clip}\!\left(\frac{\text{số vòng 2} - \text{số vòng 1}}{\text{mục tiêu} - \text{số vòng 1}},\; 0,\; 1\right)$. Giữ nguyên, xấu đi hoặc thiếu số đo tính `0`. Điểm nhóm = $7 \times \text{trung bình 5 thành viên}$.

| Thành viên | Chỉ số & đơn vị (giữ nguyên như `v0`) | Số Vòng 1 | Mục tiêu Vòng 2 | Kết quả Vòng 2 (tử số / mẫu số) | Tỷ lệ đạt mục tiêu |
| --- | --- | ---: | ---: | --- | ---: |
| **A** | Lỗi K1 bỏ lọt (`/ 10 hộp`) & lỗi K1 gây thêm | `1,90` *(11/58)* · gây thêm `7` | `≤ 0,50` · gây thêm `0` | **`0,27`** *(2/74 trên L4)* · gây thêm **`0`** | **100,0%** (`1,000`) |
| **B** | Tỷ lệ lỗi nặng `E1 + E5` trên L2 (`/ 100 hộp`) | `4,23` *(3/71)* | `≤ 1,35` | **`0,00`** *(0/73 trên L2)* | **100,0%** (`1,000`) |
| **C** | Tổng lỗi `E3 + E6` trên L3 (`/ 100 hộp`) | `6,12` *(6/98)* | `≤ 2,00` | **`8,24`** *(7/85 trên L3: 1 `E3` + 6 `E6` từ `PL`)* | **0,0%** (`0,000`) |
| **D** | Tỷ lệ hộp ma `E6` trên L4 (`/ 100 hộp`) | `6,17` *(5/81)* | `≤ 2,00` | **`2,63`** *(2/76 trên L4, cả 2 từ `PL`)* | **84,9%** (`0,849`) |
| **E** | Tỷ lệ hộp ma `E6` trên L5 (`/ 100 hộp`) | `46,07` *(41/89)* | `≤ 10,00` | **`0,00`** *(0/56 trên L5)* | **100,0%** (`1,000`) |
| **Trung bình nhóm** | **5 thành viên (A–E)** | — | — | **4/5 thành viên cải thiện mạnh (3 đạt 100%)** | **77,0%** (`0,770`) |

- **Điểm cải thiện dự kiến của nhóm:** $7 \times \frac{1{,}000 + 1{,}000 + 0{,}000 + 0{,}849 + 1{,}000}{5} = 7 \times 0{,}7698 = \mathbf{5{,}39 / 7{,}00}$ điểm.
- **Giải thích minh bạch ca của C:** Trên L3, lỗi `E3` do chính tác giả gây ra (`nguon_loi = T`) thực tế giảm từ **3,06** (`3/98`) xuống **1,18** lỗi/100 hộp (`1/85`, đạt `−61,4%`), và C đã chủ động xóa **11** hộp ma ở `r2_L3_T.csv`. Tuy nhiên, theo đúng định nghĩa đã chốt ở `v0` (gộp cả `PL`), tỷ lệ `E3 + E6` tăng từ `6,12` lên `8,24` lỗi/100 hộp do ở Vòng 2 người kiểm K2 đổi từ E sang **D** có đối chiếu đủ 7 camera + cờ `R_CLUTTER`/`R_DARK` nên bắt thêm **6** hộp ma pre-label ẩn trên bồn cây mà Vòng 1 chưa rà hết.

---

## Các yếu tố thay đổi giữa hai vòng (căn cứ diễn giải số liệu)

1. **Đổi vai K1/K2 theo `ket-qua/schedule_r2.csv`:** Tác giả và 6 frame mỗi phần việc giữ nguyên, nhưng K1 và K2 đổi chỗ hoàn toàn (`L1: B/C → C/B`, `L2: C/D → D/C`, `L3: D/E → E/D`, `L4: E/A → A/E`, `L5: A/B → B/A`), giúp phát hiện các nhóm lỗi trước đây bị bỏ sót chéo (ví dụ D bắt 6 hộp ma `PL` trên L3 và B bắt 5 lỗi cắt nóc `E3` trên L1).
2. **Thay đổi quy mô hộp:** Tổng số hộp đầu vào lượt T giảm từ **423** (Vòng 1) xuống **373** (Vòng 2, **−11,8%**), và bản chốt cuối K2 (`v1`) còn **365** hộp (`L1: 83`, `L2: 73`, `L3: 79`, `L4: 74`, `L5: 56`), phản ánh việc lọc bỏ hàng loạt hộp ma `E6` từ pre-label.
3. **Nâng cấp `guideline_v1.md` & cổng QC `checks.py`:** Áp dụng 4 đề xuất đã duyệt (`ĐX-01` đến `ĐX-04`) và cổng QC 8 luật khiến nhóm lỗi chuyển dịch rõ rệt: từ nhóm lỗi thô (`E6 = 49`, `E2 = 21`, `E1 = 12`, `E5 = 11` ở Vòng 1) sang lỗi tinh về chiều cao cắt nóc SUV/van (`E3 = 15/28 = 53,6%` ở Vòng 2) sau khi hạ đáy chạm mặt đường.

---

## Kết luận có số liệu

1. **Áp dụng `guideline_v1.md` và cổng QC `checks.py` giúp giảm 75,7% tổng lỗi kiểm chéo** (từ **115** xuống **28** dòng), triệt tiêu **100%** lỗi mức nặng (`18 → 0`), **100%** lỗi thiếu vật `E5` (`11 → 0`), **100%** lỗi sai hướng `E1` (`12 → 0`) và **100%** lỗi do K1 gây thêm (`7 → 0`).
2. **Mức cải thiện cá nhân đạt trung bình 77,0% mục tiêu (5,39/7,00 điểm)** với **3/5** thành viên đạt **100%** mục tiêu (A: `1,90 → 0,27` lỗi/10 hộp; B: `4,23 → 0,00` lỗi nặng/100 hộp; E: `46,07 → 0,00` hộp ma/100 hộp) và D đạt **84,9%** (`6,17 → 2,63` hộp ma/100 hộp).
3. **Đổi chỗ K1/K2 kết hợp cổng QC 8 luật chứng minh hiệu quả phát hiện lỗi tinh:** **15/28** (**53,6%**) lỗi Vòng 2 có cờ script đi kèm, và **15/28** (**53,6%**) lỗi Vòng 2 là lỗi cắt nóc `E3` phát sinh khi hạ đáy hộp theo `ĐX-02` mà chưa nâng lại chiều cao theo cụm điểm mái xe.

---

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm đánh giá hiệu quả cải tiến quy trình qua hai vòng kiểm chéo, **không dùng để xếp hạng thành viên**.
