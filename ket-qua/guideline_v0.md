# Guideline 3D Cuboid v0 · Nhóm NhomTop1IT (SEED 210)

- **Phụ trách:** Thành viên B (Guideline Owner) | **Phiên bản:** `v0` (Vòng 1)
- **Phạm vi & Hệ tọa độ:** 5 lớp VF cố định (`Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`). Cuboid dạng **Shape** theo từng frame (không track, không nội suy). Phạm vi gán & kiểm trong bán kính ngang **≤ 50 m** tính theo tâm hộp `(x, y)`. Trục `+x` sang trái, `+y` ra sau, `+z` hướng lên; `yaw` (rad) tính từ `+x` ngược chiều kim đồng hồ.

## 1. Năm quy tắc đo được (`[R-NhomTop1IT-01]` đến `[R-NhomTop1IT-05]`)

| Rule ID | Chủ đề | Tiêu chí bắt buộc & ngưỡng đo được |
|---|---|---|
| `R-NhomTop1IT-01` | Che khuất (`occluded`) | Bật `occluded=1` khi vật bị che mất **≥ 15%–20%** thể tích/diện tích quan sát được; dưới **15%** đặt `occluded=0`. Hộp vẫn bao trọn phần suy luận theo kích thước chuẩn. |
| `R-NhomTop1IT-02` | Thưa điểm | Vẽ hộp khi vật thấy **≥ 15%–20%** thể tích hoặc có **≥ 5 điểm LiDAR** trong hộp. Nếu **< 5 điểm**, chỉ vẽ khi ảnh camera thấy rõ loại vật và vị trí (ghi chú bằng chứng); nếu không đủ cơ sở suy luận thì bỏ qua và báo ca mơ hồ. |
| `R-NhomTop1IT-03` | Hướng đầu (`yaw`) | Căn trục `+X` (vạch đỏ ngắn) theo hướng di chuyển, hoặc về đầu xe nếu đứng yên (kiểm kính lái, đèn pha, đèn hậu trên camera); `Pedestrian` theo hướng đi/mặt. Sai lệch **≤ 30°** đạt; **30°–90°** = `E1` (`chinh`); **> 90°** = `E1` (`nang`). |
| `R-NhomTop1IT-04` | Đáy & hình học | Đáy hộp (`z - h/2`) chạm mặt đường với `|đáy - z_đất| ≤ 0,30 m` (ưu tiên `≤ 0,20 m`; hạ cả hộp ở view Side). Kích thước `(l, w, h)` trong Bảng 4.3 **± 15%** (riêng `Bus` rộng `2,50–3,10 m`); lệch **> 15%** = `E3` (`chinh`). Tâm lệch **> 0,30 m** = `E7` (`chinh`). |
| `R-NhomTop1IT-05` | Ranh giới 5 lớp | `Car`: sedan, hatchback, wagon, SUV, minivan, van chở người, taxi/cảnh sát thân xe con. `Truck`: **bán tải**, van chở hàng kín thùng sau, xe tải, xe ben, đầu kéo, xe công trình; **rơ-moóc vẽ hộp `Truck` riêng**. `Bus`: buýt thường, nối toa, minibus/xe khách. `Pedestrian`: người đi bộ và **người dắt xe hai bánh**. `Cyclist`: xe đạp/xe máy/xe ba bánh **có người lái** (1 hộp gồm cả người + xe); xe dựng trống **không vẽ**. |

## 2. Bảng 4.3 tóm tắt kích thước tham chiếu (mét)

| Lớp | Loại tiêu biểu | Dài (`l`) | Rộng (`w`) | Cao (`h`) |
|---|---|---|---|---|
| `Car` | Sedan, hatchback / SUV, minivan, van chở người | 3,80 – 5,30 | 1,70 – 2,10 | 1,40 – 2,10 |
| `Truck` | Bán tải (`5,2–6,2 × 1,85–2,10 × 1,8–2,0`) / Tải, đầu kéo, rơ-moóc, công trình | 2,00 – 16,00 | 1,50 – 2,60 | 0,80 – 4,10 |
| `Bus` | Buýt thường (`10,0–12,5`) / Buýt nối toa (`17,0–18,5`) (VF rộng tới `2,90 m`) | 10,00 – 18,50 | 2,50 – 3,10 | 3,00 – 3,50 |
| `Pedestrian` | Trẻ em (`0,3–0,6 × 0,3–0,6 × 0,9–1,4`) / Người lớn | 0,30 – 0,90 | 0,30 – 0,90 | 0,90 – 1,95 |
| `Cyclist` | Xe đạp, xe máy, xe ba bánh có người lái | 1,60 – 3,50 | 0,50 – 1,50 | 1,40 – 2,00 |

## 3. Bảng mã lỗi chuẩn (`E1–E8`)

| Mã | Tên lỗi | Tiêu chí nhận diện có số | Mức mặc định |
|---|---|---|---|
| `E1` | Sai hướng | `yaw` lệch **> 90°** (ngược đầu = `nang`); lệch **30°–90°** = `chinh` | `nang` / `chinh` |
| `E2` | Sai đáy z | Đáy hộp lơ lửng hoặc chìm **> 0,30 m** so với mặt đường | `chinh` |
| `E3` | Sai kích thước | Dài, rộng hoặc cao lệch **> 15%** hoặc ngoài khoảng Bảng 4.3 | `chinh` |
| `E4` | Sai lớp | Nhầm lớp (`Pedestrian ↔ Cyclist` = `nang`; `Car/Truck`, `Bus/Truck` = `chinh`) | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật đủ điều kiện trong **50 m** chưa có hộp (**≤ 30 m** = `nang`, **30–50 m** = `chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma | Hộp không có vật thật (**< 5 điểm** không rõ camera; trùng nền, tường, cây, chồng lấn) | `chinh` |
| `E7` | Lệch tâm | Mắt thường thấy tâm lệch **> 0,30 m**; so Gold có BEV-IoU ∈ **[0,50; 0,70)** | `chinh` |
| `E8` | Sai thuộc tính | Bật/tắt `occluded` sai so với ngưỡng che khuất **15%–20%** | `nhe` |

## 4. Quy trình đổi quy tắc & xử lý ca mơ hồ

- Cấm sửa quy tắc bằng miệng. Mọi thay đổi phải ghi qua `ket-qua/cr_form.csv` và chỉ áp dụng khi `trang_thai = da_duyet`.
- Ca mơ hồ (`UNCERTAIN_CLASS`, `UNCERTAIN_SCOPE`, `ATTRIBUTE_CHECK`, `LOW_VISIBILITY`): không đoán; ghi frame, ID/vị trí và bằng chứng quan sát để chuyển Coach phân xử.
