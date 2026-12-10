# Báo cáo script kiểm lỗi · Nhóm NhomTop1IT · Vòng 1

- Phụ trách: D (Script Lead). Tệp luật: `ket-qua/checks.py` (8 luật `rule_*`).
- Đo bằng `scripts/script_eval.py --round 1` trên snapshot **T và K1** (không đo trên K2).
- Dữ liệu: `audit_log_r1.csv` (95 dòng), Data-VF của buổi học.

> **Trạng thái: TẠM.** Lần đo này chưa có L1 vì `r1_L1_T.csv` chưa lên fork, nên bỏ 16 dòng audit L1, còn 79 dòng. Có `r1_L1_T.csv` rồi thì chạy lại lệnh ở mục 6 và thay toàn bộ số ở mục 3 và 4.

## 1. Các luật

| Luật | Mã | Điều kiện gắn cờ | Ngưỡng | Lý do chọn ngưỡng |
|---|---|---|---|---|
| `R_DAY` (mẫu) | E2 | Đáy hộp lệch so với mặt đất cục bộ (phân vị 5% của vành 4 m quanh hộp) | > 0,30 m | Guideline E2 / R-NhomTop1IT-04 |
| `R_SIZE` (mẫu) | E3 | l, w hoặc h ngoài Bảng 4.3 nới ±15% | ±15% | Guideline E3 |
| `R_PTS` (mẫu) | E6 | Ít điểm LiDAR trong hộp | < 5 điểm | R-NhomTop1IT-02 |
| `R_EGO` (mới) | E6 | Tâm hộp nằm trên thân xe ghi dữ liệu | \|x\| ≤ 1,2 m và \|y\| ≤ 3,0 m | Thân xe ghi khoảng 4,8 × 1,9 m quanh gốc LiDAR. Vòng 1 có 4 hộp ma Car ở 1,1–1,4 m (L5) |
| `R_OVERLAP` (mới) | E6 | Hai hộp chồng lấn trên mặt bằng, gắn cờ hộp có ID lớn hơn | BEV-IoU > 0,30 | Guideline E6 "hộp chồng lấn". Hộp ID lớn thường là hộp thêm sau, trùng hộp cũ |
| `R_CLUTTER` (mới) | E6 | Hộp nằm trong vật nền liền khối: điểm tràn ra vành 1 m quanh hộp (cùng dải cao, trừ điểm thuộc hộp khác) hoặc nhiều điểm ngay trên nóc | vành/trong > 0,8 hoặc trên nóc/trong > 0,5 | Vật thật đứng trên đường thì quanh hộp gần như trống. Hộp ma trên hàng cây, bồn hoa, tán cây thì không. Ngưỡng 0,8 chọn trên vòng 1 để cân bằng số cờ (xem mục 5) |
| `R_DARK` (mới) | E6 | Car/Truck/Bus có ≥ 20 điểm mà **không điểm nào** có cường độ phản xạ ≥ 1 | max intensity < 1,0 | Xe thật gần như luôn có điểm phản xạ mạnh (biển số, đèn, sơn kim loại); cây, bụi thì không |
| `R_HEADING` (mới) | E1 | Trục dài cụm điểm (PCA mặt bằng, bỏ điểm sát đất) lệch hướng hộp | > 30°, chỉ khi ≥ 80 điểm và cụm đủ dẹt (λ1 ≥ 3·λ2) | Guideline E1 (> 30° là lỗi). Không phân biệt đầu/đuôi nên ngược đầu 180° vẫn phải xem camera |

## 2. Kết quả tổng (tạm, L2–L5)

| Chỉ số | Tử số | Mẫu số | Giá trị |
|---|---|---|---|
| Recall | 33 lỗi audit có cờ khớp | 70 lỗi audit đối chiếu được | **0,471** |
| Precision tối thiểu | 33 cờ khớp audit | 233 cờ | **0,142** |
| Dòng audit ngoài mẫu | 9 dòng E5 (thiếu vật, không có hộp để gắn cờ) | | không tính |

Snapshot đã chạy: `r1_L2..L5_T.csv` và `r1_L2..L5_K1.csv`.

## 3. Theo mã lỗi

| Mã | Audit | Cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) |
|---|---|---|---|---|---|
| E1 | 2 | 12 | 1 | 1/2 = 0,500 | 1/12 = 0,083 |
| E2 | 5 | 81 | 5 | 5/5 = 1,000 | 5/81 = 0,062 |
| E3 | 6 | 11 | 3 | 3/6 = 0,500 | 3/11 = 0,273 |
| E4 | 4 | 0 | 0 | 0/4 = 0,000 | 0/0 = **null** |
| E6 | 47 | 129 | 24 | 24/47 = 0,511 | 24/129 = 0,186 |
| E7 | 1 | 0 | 0 | 0/1 = 0,000 | 0/0 = **null** |
| E8 | 5 | 0 | 0 | 0/5 = 0,000 | 0/0 = **null** |

`null` ở E4, E7, E8 nghĩa là bộ luật **không có luật nào cho các mã này** nên không có cờ nào để tính precision. E4 (sai lớp) và E8 (occluded) cần ảnh camera, LiDAR không đủ để phân định. E7 chỉ có 1 dòng audit.

## 4. Theo luật

| Luật | Cờ | Khớp audit | Precision tối thiểu (tử/mẫu) |
|---|---|---|---|
| R_EGO | 7 | 3 | 3/7 = 0,429 |
| R_SIZE | 11 | 3 | 3/11 = 0,273 |
| R_CLUTTER | 70 | 15 | 15/70 = 0,214 |
| R_DARK | 73 | 15 | 15/73 = 0,205 |
| R_HEADING | 12 | 1 | 1/12 = 0,083 |
| R_DAY | 81 | 5 | 5/81 = 0,062 |
| R_PTS | 0 | 0 | 0/0 = null (mọi hộp đều có ≥ 5 điểm) |
| R_OVERLAP | 0 | 0 | 0/0 = null (không có cặp hộp chồng lấn > 0,30 trong T/K1) |

Precision là **cận dưới**: cờ không khớp audit có thể là lỗi thật mà cả hai người kiểm đều bỏ sót (ví dụ ở mục 5).

## 5. Ví dụ từ dữ liệu thật

**Cờ bắt đúng**
1. `R_EGO` · r1_L5_T s02f39 #28959 Car, tâm cách gốc 1,1 m. Đây là hộp ma đặt lên chính xe ghi dữ liệu, audit xác nhận E6. Cả 4/4 hộp kiểu này trong vòng 1 đều bị bắt.
2. `R_SIZE` · r1_L3_T s05f18 #29063 Truck rộng 4,07 m, ngoài khoảng 1,27–2,99 m. K1 thu về 2,60 m theo cụm điểm, audit E3.
3. `R_CLUTTER` + `R_DARK` · r1_L5_T s02f39 #28953 Car ở 21,3 m. Hai luật độc lập cùng gắn cờ: điểm tràn ra vành quanh hộp và không có điểm phản xạ mạnh. Audit E6 (hộp ma).
4. (thêm) `R_HEADING` · r1_L2_T s05f12 #29068 Truck có yaw 180° trong khi trục cụm điểm khoảng 90°. K1 xoay lại, audit E1.

**Cờ nhầm**
1. `R_HEADING` · r1_L2_K1 s04f09 #28647 Car sau hàng rào. LiDAR chỉ thấy một góc chữ L (mặt sau và một phần sườn), nên trục PCA lệch so với thân xe, trong khi hộp song song với xe bên cạnh và đúng hướng. Hướng cải tiến: chỉ dùng PCA khi thấy được cả cạnh dài.
2. `R_DAY` · r1_L3_T s01f36 #28711 Car ở 43 m. Đáy hộp −1,93 m, điểm thấp nhất của xe −1,77 m, mặt đất ước lượng −1,61 m. Ở xa, ít điểm mặt đường nên phân vị 5% lấy nhầm mép vỉa hè, làm ước lượng mặt đất bị nâng lên. Thực tế hộp chỉ chìm khoảng 0,16 m, vẫn trong dung sai. `R_DAY` chiếm 76/200 cờ không khớp, là nguồn cờ nhầm lớn nhất.

**Cờ không khớp audit nhưng là lỗi thật:** r1_L3_T s01f36 #28712 Car. `R_CLUTTER` gắn cờ, và khi xem lại BEV và camera cam05 thì vị trí đó chỉ có hàng cây ven đường, không có xe. Đây là hộp ma mà cả K1 lẫn K2 bỏ sót. Đã báo lại để đưa vào nhật ký.

## 6. Cách chạy lại (khi đủ snapshot L1)

```powershell
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
```

## 7. Giới hạn và việc tiếp theo

- Ngưỡng `R_CLUTTER` và `R_DARK` được chọn trên chính dữ liệu vòng 1 nên số đo vòng 1 có thể lạc quan. Vòng 2 là lần kiểm chứng độc lập.
- `R_DAY` gây nhiều cờ nhầm nhất. Đề xuất ở vòng 2: chỉ ước lượng mặt đất từ điểm nằm trên mặt đường, hoặc nâng ngưỡng cho hộp ở xa hơn 35 m (cần qua `cr_form` nếu đổi quy tắc).
- Cổng QC vòng 2: chạy `python ket-qua/checks.py <snapshot vừa lưu> --data-vf ... --out ket-qua/flags.csv` trước khi chuyền máy.

## 8. Vòng 2 (điền sau T6)

| Chỉ số | Vòng 1 | Vòng 2 |
|---|---|---|
| Recall | | |
| Precision tối thiểu | | |
| Số cờ còn lại sau cổng QC | | |
