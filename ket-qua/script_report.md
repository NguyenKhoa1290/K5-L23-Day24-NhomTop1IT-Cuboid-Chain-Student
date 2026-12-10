# Báo cáo script kiểm lỗi · Nhóm NhomTop1IT · Vòng 1 và Vòng 2

- Phụ trách: D (Script Lead). Tệp luật: `ket-qua/checks.py` (8 luật `rule_*`).
- Đo bằng `scripts/script_eval.py --round 1` trên snapshot **T và K1** (không đo trên K2).
- Dữ liệu: `audit_log_r1.csv` (115 dòng), Data-VF của buổi học. Số đo chính thức trong `ket-qua/script_eval_r1.json`, danh sách cờ trong `ket-qua/flags_eval_r1.csv`.

## 1. Các luật

| Luật | Mã | Điều kiện gắn cờ | Ngưỡng | Lý do chọn ngưỡng |
|---|---|---|---|---|
| `R_DAY` (mẫu) | E2 | Đáy hộp lệch so với mặt đất cục bộ (phân vị 5% của vành 4 m quanh hộp) | > 0,30 m | Guideline E2 / R-NhomTop1IT-04 |
| `R_SIZE` (mẫu) | E3 | l, w hoặc h ngoài Bảng 4.3 nới ±15% | ±15% | Guideline E3 |
| `R_PTS` (mẫu) | E6 | Ít điểm LiDAR trong hộp | < 5 điểm | R-NhomTop1IT-02 |
| `R_EGO` (mới) | E6 | Tâm hộp nằm trên thân xe ghi dữ liệu | \|x\| ≤ 1,2 m và \|y\| ≤ 3,0 m | Thân xe ghi khoảng 4,8 × 1,9 m quanh gốc LiDAR. Vòng 1 có 3 hộp ma Car ở 1,1–1,4 m (L5) |
| `R_OVERLAP` (mới) | E6 | Hai hộp chồng lấn trên mặt bằng, gắn cờ hộp có ID lớn hơn | BEV-IoU > 0,30 | Guideline E6 "hộp chồng lấn". Hộp ID lớn thường là hộp thêm sau, trùng hộp cũ |
| `R_CLUTTER` (mới) | E6 | Hộp nằm trong vật nền liền khối: điểm tràn ra vành 1 m quanh hộp (cùng dải cao, trừ điểm thuộc hộp khác) hoặc nhiều điểm ngay trên nóc | vành/trong > 0,8 hoặc trên nóc/trong > 0,5 | Vật thật đứng trên đường thì quanh hộp gần như trống. Hộp ma trên hàng cây, bồn hoa, tán cây thì không. Ngưỡng 0,8 chọn trên vòng 1 để cân bằng số cờ (xem mục 5) |
| `R_DARK` (mới) | E6 | Car/Truck/Bus có ≥ 20 điểm mà **không điểm nào** có cường độ phản xạ ≥ 1 | max intensity < 1,0 | Xe thật gần như luôn có điểm phản xạ mạnh (biển số, đèn, sơn kim loại); cây, bụi thì không |
| `R_HEADING` (mới) | E1 | Trục dài cụm điểm (PCA mặt bằng, bỏ điểm sát đất) lệch hướng hộp | > 30°, chỉ khi ≥ 80 điểm và cụm đủ dẹt (λ1 ≥ 3·λ2) | Guideline E1 (> 30° là lỗi). Không phân biệt đầu/đuôi nên ngược đầu 180° vẫn phải xem camera |

## 2. Kết quả tổng (L1–L5)

| Chỉ số | Tử số | Mẫu số | Giá trị |
|---|---|---|---|
| Recall | 56 lỗi audit có cờ khớp | 103 lỗi audit đối chiếu được | **0,544** |
| Precision tối thiểu | 56 cờ khớp audit | 277 cờ | **0,202** |
| Dòng audit ngoài mẫu | 11 dòng E5 (thiếu vật, không có hộp để gắn cờ) và 1 dòng E2 có ID không nằm trong snapshot tương ứng | | không tính |

Snapshot đã chạy: `r1_L1..L5_T.csv` và `r1_L1..L5_K1.csv` (10 tệp).

## 3. Theo mã lỗi

| Mã | Audit | Cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) |
|---|---|---|---|---|---|
| E1 | 12 | 19 | 1 | 1/12 = 0,083 | 1/19 = 0,053 |
| E2 | 20 | 90 | 20 | 20/20 = 1,000 | 20/90 = 0,222 |
| E3 | 12 | 13 | 9 | 9/12 = 0,750 | 9/13 = 0,692 |
| E4 | 4 | 0 | 0 | 0/4 = 0,000 | 0/0 = **null** |
| E6 | 49 | 155 | 26 | 26/49 = 0,531 | 26/155 = 0,168 |
| E7 | 1 | 0 | 0 | 0/1 = 0,000 | 0/0 = **null** |
| E8 | 5 | 0 | 0 | 0/5 = 0,000 | 0/0 = **null** |

`null` ở E4, E7, E8 nghĩa là bộ luật **không có luật nào cho các mã này** nên không có cờ nào để tính precision. E4 (sai lớp) và E8 (occluded) cần ảnh camera, LiDAR không đủ để phân định. E7 chỉ có 1 dòng audit.
E1 có recall thấp (1/12) vì phần lớn lỗi E1 trong audit là **ngược đầu 180°**. Trục cụm điểm vẫn trùng trục hộp nên `R_HEADING` không thấy được; luật này chỉ bắt được hộp xoay lệch khoảng 90°.

## 4. Theo luật

| Luật | Cờ | Khớp audit | Precision tối thiểu (tử/mẫu) |
|---|---|---|---|
| R_EGO | 7 | 5 | 5/7 = 0,714 |
| R_SIZE | 13 | 9 | 9/13 = 0,692 |
| R_DAY | 90 | 20 | 20/90 = 0,222 |
| R_CLUTTER | 74 | 15 | 15/74 = 0,203 |
| R_DARK | 94 | 17 | 17/94 = 0,181 |
| R_HEADING | 19 | 1 | 1/19 = 0,053 |
| R_PTS | 1 | 0 | 0/1 = 0,000 |
| R_OVERLAP | 0 | 0 | 0/0 = null (không có cặp hộp chồng lấn > 0,30 trong T/K1) |

Precision là **cận dưới**: cờ không khớp audit có thể là lỗi thật mà cả hai người kiểm đều bỏ sót (ví dụ ở mục 5).
Ví dụ: 2 cờ `R_EGO` "không khớp" (r1_L5_T #29016, #29035) thực ra là đúng hai hộp ma mà K2 mới xóa; dòng audit của chúng được nối với snapshot K1 nên chỉ tính khớp một lần. Cả 7/7 cờ R_EGO đều là hộp ma thật.

## 5. Ví dụ từ dữ liệu thật

**Cờ bắt đúng**
1. `R_EGO` · r1_L5_T s02f39 #28959 Car, tâm cách gốc 1,1 m. Đây là hộp ma đặt lên chính xe ghi dữ liệu, audit xác nhận E6. Cả 5 hộp kiểu này trong audit vòng 1 đều bị bắt.
2. `R_SIZE` · r1_L3_T s05f18 #29063 Truck rộng 4,07 m, ngoài khoảng 1,27–2,99 m. K1 thu về 2,60 m theo cụm điểm, audit E3.
3. `R_CLUTTER` + `R_DARK` · r1_L5_T s02f39 #28953 Car ở 21,3 m. Hai luật độc lập cùng gắn cờ: điểm tràn ra vành quanh hộp và không có điểm phản xạ mạnh. Audit E6 (hộp ma).
4. (thêm) `R_HEADING` · r1_L2_T s05f12 #29068 Truck có yaw 180° trong khi trục cụm điểm khoảng 90°. K1 xoay lại, audit E1.

**Cờ nhầm**
1. `R_HEADING` · r1_L2_K1 s04f09 #28647 Car sau hàng rào. LiDAR chỉ thấy một góc chữ L (mặt sau và một phần sườn), nên trục PCA lệch so với thân xe, trong khi hộp song song với xe bên cạnh và đúng hướng. Hướng cải tiến: chỉ dùng PCA khi thấy được cả cạnh dài.
2. `R_DAY` · r1_L3_T s01f36 #28711 Car ở 43 m. Đáy hộp −1,93 m, điểm thấp nhất của xe −1,77 m, mặt đất ước lượng −1,61 m. Ở xa, ít điểm mặt đường nên phân vị 5% lấy nhầm mép vỉa hè, làm ước lượng mặt đất bị nâng lên. Thực tế hộp chỉ chìm khoảng 0,16 m, vẫn trong dung sai. `R_DAY` chiếm 70/221 cờ không khớp, là một trong hai nguồn cờ nhầm lớn nhất (cùng `R_DARK`, 77 cờ).

**Cờ không khớp audit nhưng là lỗi thật:** r1_L3_T s01f36 #28712 Car. `R_CLUTTER` gắn cờ, và khi xem lại BEV và camera cam05 thì vị trí đó chỉ có hàng cây ven đường, không có xe. Đây là hộp ma mà cả K1 lẫn K2 bỏ sót. Đã báo lại để đưa vào nhật ký.

## 6. Cách chạy lại

```powershell
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
```

## 7. Giới hạn và việc tiếp theo

- Ngưỡng `R_CLUTTER` và `R_DARK` được chọn trên chính dữ liệu vòng 1 nên số đo vòng 1 có thể lạc quan. Vòng 2 là lần kiểm chứng độc lập.
- `R_DAY` và `R_DARK` gây nhiều cờ nhầm nhất. Đề xuất ở vòng 2: chỉ ước lượng mặt đất từ điểm nằm trên mặt đường, hoặc nâng ngưỡng cho hộp ở xa hơn 35 m (cần qua `cr_form` nếu đổi quy tắc).
- Cổng QC vòng 2: chạy `python ket-qua/checks.py <snapshot vừa lưu> --data-vf ... --out ket-qua/flags.csv` trước khi chuyền máy.

## 8. Vòng 2

Đo bằng `scripts/script_eval.py --round 2 --schedule ket-qua/schedule_r2.csv` với **cùng `checks.py`** của vòng 1 (không chỉnh ngưỡng giữa hai vòng). Dữ liệu: `audit_log_r2.csv` (28 dòng). Số đo trong `ket-qua/script_eval_r2.json`, danh sách cờ trong `ket-qua/flags_eval_r2.csv`.

| Chỉ số | Vòng 1 | Vòng 2 |
|---|---|---|
| Recall | 56/103 = **0,544** | 7/28 = **0,250** |
| Precision tối thiểu | 56/277 = **0,202** | 7/130 = **0,054** |
| Cờ trên snapshot T và K1 | 277 | 130 |
| Cờ còn lại sau cổng QC (chạy trên snapshot K2) | 99 cờ / 383 hộp (`r1_L*_K2`) | 53 cờ / 363 hộp (`r2_L*_K2`, bản v1) |

Cờ còn lại trên bản v1 theo phần việc: L1 15, L2 14, L3 15, L4 3, L5 6. Ở các lượt D kiểm (L2 K1, L3 K2, L4 T), D xem từng cờ trên BEV, mặt cắt bên và camera. Các cờ giữ lại là xe thật sau hàng rào cây, xe ở xa thưa điểm, người ở trạm xe buýt. Cờ của các lượt khác do người kiểm lượt đó quyết định.

### Theo mã lỗi (vòng 2)

| Mã | Audit | Cờ | Khớp | Recall | Precision tối thiểu |
|---|---|---|---|---|---|
| E6 | 8 | 104 | 7 | 7/8 = 0,875 | 7/104 = 0,067 |
| E3 | 15 | 0 | 0 | 0/15 = 0,000 | null (không có cờ) |
| E2 | 4 | 10 | 0 | 0/4 = 0,000 | 0/10 = 0,000 |
| E4 | 1 | 0 | 0 | 0/1 = 0,000 | null |
| E1 | 0 | 16 | 0 | null (không có lỗi) | 0/16 = 0,000 |

### Vì sao recall vòng 2 giảm

1. **Loại lỗi đổi.** Vòng 1 có nhiều hộp ma (E6 49/103) và đáy sai (E2 20/103), là hai loại bộ luật bắt tốt. Sau khi áp ĐX-01 và ĐX-02, vòng 2 gần như hết hai loại này. Lỗi còn lại chủ yếu là **E3 cắt nóc** (15/28): khi hạ đáy hộp xuống đất theo ĐX-02 mà giữ nguyên `h`, nóc hộp thấp hơn nóc xe 0,23–0,43 m.
2. **`R_SIZE` không thấy lỗi cắt nóc.** Nó chỉ so `h` với Bảng 4.3 nới ±15% (Car 1,19–2,42 m). Hộp `h = 1,45 m` vẫn nằm trong khoảng, dù thấp hơn xe thật 20%. Lỗi nằm ở **tương quan giữa hộp và điểm**, không ở kích thước tuyệt đối.
3. **E6 vẫn bắt tốt:** 7/8, gồm 5/6 hộp ma ở L3 lượt K2 và 2/2 hộp ma ở L4 lượt K1. Hộp duy nhất bị sót (L3 #29201, Cyclist trên bụi cây thưa điểm) không có cờ nào; D tìm ra khi xem camera.

### Bài học về `R_CLUTTER`

Nhánh "nhiều điểm ngay trên nóc" của `R_CLUTTER` được viết để bắt hộp ma dưới tán cây (E6). Ở vòng 2, nó lại gắn cờ đúng các hộp **bị cắt nóc**: L2 #28613, #28690 và L4 #28882 đều có cờ `R_CLUTTER` trước khi người kiểm sửa thành E3. Người kiểm (trong đó có D) đã đọc các cờ này là "nghi hộp ma", thấy xe thật nên bỏ qua, và bỏ sót lỗi E3. **Cùng một tín hiệu có thể là hai lỗi khác nhau.** Khi `R_CLUTTER` gắn cờ một xe thật, phải xem tiếp mặt cắt bên để kiểm nóc hộp.

### Đề xuất luật cho vòng sau (chưa đưa vào `checks.py`)

`rule_roof` (E3): gắn cờ Car/Truck/Bus khi có ≥ 5 điểm trong 90% mặt bằng hộp, nằm trong 0,6 m ngay trên nóc, và phân vị 98% độ cao của chúng cao hơn nóc > 0,15 m.

| Thử trên | Cờ | Khớp E3 audit vòng 2 |
|---|---|---|
| Snapshot T và K1 vòng 2 (644 hộp xe) | 68 | 14/15 (recall E3 0,93; precision tối thiểu 14/68 = 0,21) |

Luật này được thiết kế **sau khi** đã xem audit vòng 2, nên số trên là lạc quan và không được tính vào số đo chính thức. Nhóm giữ `checks.py` như vòng 1 để hai vòng so sánh được với nhau. Vòng sau cần đo lại luật này trên dữ liệu mới.

### Cách chạy lại (vòng 2)

```sh
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "DUONG_DAN_DATA_VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
```
