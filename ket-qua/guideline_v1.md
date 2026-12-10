# Guideline 3D Cuboid v1 · Nhóm NhomTop1IT (SEED 210)

- **Phụ trách:** Thành viên B (Guideline Owner) | **Phiên bản:** `v1` (áp dụng cho **Vòng 2** & nghiệm thu **QC 5**)
- **Phạm vi & Hệ tọa độ:** 5 lớp VF cố định (`Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`). Cuboid dạng **Shape** theo từng frame (không track, không nội suy). Phạm vi gán & kiểm trong bán kính ngang **≤ 50 m** tính theo tâm hộp `(x, y)` (ưu tiên quét không bỏ sót **≤ 30 m**). Trục `+x` sang trái, `+y` ra sau, `+z` hướng lên; `yaw` (rad) tính từ `+x` ngược chiều kim đồng hồ.

## Changelog (`v0` → `v1`)

| Mã đề xuất | Rule ID | Trạng thái | Thay đổi áp dụng ở Vòng 2 |
| --- | --- | --- | --- |
| `ĐX-01` | `R-NhomTop1IT-02` | `da_duyet` | Bắt buộc lọc hộp ma `E6` vùng thân xe ego (`|x| ≤ 1,2 m, |y| ≤ 3,0 m`), hộp chồng lấn `BEV-IoU ≥ 0,30`, và vật nền (cây, trụ, biển, tủ điện, xe hai bánh dựng trống) qua camera + `checks.py`. |
| `ĐX-02` | `R-NhomTop1IT-04` | `da_duyet` | Siết thao tác kéo nguyên khung ở view Side chạm sát nền mục tiêu `|đáy - z_đất| ≤ 0,20 m` (tối đa `0,30 m`), kiểm `rule_day`/`rule_size` của `checks.py` để đạt 100% đúng Bảng 4.3 `±15%` và không đảo trục `l/w`. |
| `ĐX-03` | `R-NhomTop1IT-03` | `da_duyet` | Bắt buộc kiểm tra dấu `X trắng` (đầu xe) trên chiếu 3D camera + hướng làn ở view Top cho mọi hộp sửa/vẽ mới (nhất là xe cùng/ngược chiều và `Cyclist`), đạt `0` ca ngược đầu `> 90°`. |
| `ĐX-04` | `R-NhomTop1IT-02` | `da_duyet` | Bắt buộc quét đủ 7 camera (`7 Cam 3D`) trong bán kính ưu tiên `≤ 30 m` ở lượt T để đạt `0` lỗi thiếu vật `E5` mức nặng. |

- **Đề xuất chưa duyệt (`cho_duyet`):** không có (nếu phát sinh đơn đổi yêu cầu mới của Coach, ghi thêm vào `ket-qua/cr_form.csv` trước khi áp dụng).

## 1. Năm quy tắc đo được (`[R-NhomTop1IT-01]` đến `[R-NhomTop1IT-05]`)

| Rule ID | Chủ đề | Tiêu chí bắt buộc & ngưỡng đo được (v1) |
| --- | --- | --- |
| `R-NhomTop1IT-01` | Che khuất (`occluded`) | Bật `occluded=1` khi vật bị vật khác che mất **≥ 15%–20%** thể tích/diện tích quan sát được; dưới **15%** đặt `occluded=0`. Hộp vẫn bao trọn phần suy luận theo kích thước chuẩn. |
| `R-NhomTop1IT-02` | Thưa điểm, hộp ma & quét sót (`ĐX-01`, `ĐX-04`) | Vẽ hộp khi vật thấy **≥ 15%–20%** thể tích hoặc có **≥ 5 điểm LiDAR** trong hộp (nếu **< 5 điểm**, chỉ vẽ khi ảnh camera thấy rõ loại vật và vị trí). **Cấm giữ hộp ma** trong vùng thân xe ego (`|x| ≤ 1,2 m, |y| ≤ 3,0 m`), hộp chồng lấn `BEV-IoU ≥ 0,30`, hoặc hộp trùng cây/cột/biển/tủ điện/xe hai bánh dựng trống. Tác giả phải quét đủ 7 camera trong `≤ 30 m` để đạt **0 lỗi `E5` nặng**. |
| `R-NhomTop1IT-03` | Hướng đầu (`yaw`) (`ĐX-03`) | Căn trục `+X` (vạch đỏ ngắn / dấu `X trắng` trên chiếu 3D) theo hướng di chuyển, hoặc về đầu xe nếu đứng yên (đối chiếu kính lái, đèn pha, đèn hậu trên camera và hướng làn ở view Top); `Pedestrian` theo hướng đi/mặt. Sai lệch **≤ 30°** đạt; **30°–90°** = `E1` (`chinh`); **> 90°** = `E1` (`nang`, mục tiêu **0 ca**). |
| `R-NhomTop1IT-04` | Đáy & hình học (`ĐX-02`) | Kéo nguyên khung ở view Side chạm sát hàng điểm nền đạt **`|đáy - z_đất| ≤ 0,20 m`** (ngưỡng lỗi `> 0,30 m` = `E2`). Kích thước `(l, w, h)` trong Bảng 4.3 **± 15%** (riêng `Bus` rộng `2,50–3,10 m`), không đảo chiều `l/w`; lệch **> 15%** = `E3` (`chinh`). Tâm lệch **> 0,30 m** = `E7` (`chinh`). |
| `R-NhomTop1IT-05` | Ranh giới 5 lớp | `Car`: sedan, hatchback, wagon, SUV, minivan, van chở người, taxi/cảnh sát thân xe con. `Truck`: **bán tải**, van chở hàng kín thùng sau, xe tải, xe ben, đầu kéo, xe công trình; **rơ-moóc vẽ hộp `Truck` riêng**. `Bus`: buýt thường, nối toa, minibus/xe khách. `Pedestrian`: người đi bộ và **người dắt xe hai bánh**. `Cyclist`: xe đạp/xe máy/xe ba bánh **có người lái** (1 hộp gồm cả người + xe); xe dựng trống **không vẽ**. |

## 2. Cổng QC bắt buộc ở Vòng 2 (`ket-qua/checks.py`)

- Sau mỗi lượt lưu (`T`, `K1`, `K2`) ở Vòng 2, **bắt buộc** xuất snapshot `r2_L<n>_*.csv` và chạy `ket-qua/checks.py` trước khi chuyền máy.
- Mọi cờ từ `rule_day`, `rule_size`, `rule_pts` và các luật mới (ego, overlap, clutter, heading) phải được xử lý hoặc ghi rõ lý do giữ lại vào cột `co_bi_script_co` của `ket-qua/audit_log_r2.csv`.

## 3. Bảng 4.3 tóm tắt kích thước tham chiếu (mét) & Mã lỗi chuẩn (`E1–E8`)

| Lớp | Dài (`l`) | Rộng (`w`) | Cao (`h`) |
| --- | --- | --- | --- |
| `Car` | 3,80 – 5,30 | 1,70 – 2,10 | 1,40 – 2,10 |
| `Truck` | 2,00 – 16,00 | 1,50 – 2,60 | 0,80 – 4,10 |
| `Bus` | 10,00 – 18,50 | 2,50 – 3,10 | 3,00 – 3,50 |
| `Pedestrian` | 0,30 – 0,90 | 0,30 – 0,90 | 0,90 – 1,95 |
| `Cyclist` | 1,60 – 3,50 | 0,50 – 1,50 | 1,40 – 2,00 |

- **`E1`** Sai hướng (`> 90°` = `nang`, `30°–90°` = `chinh`) · **`E2`** Sai đáy z (`> 0,30 m` = `chinh`) · **`E3`** Sai kích thước (`> 15%` = `chinh`) · **`E4`** Sai lớp (`Ped↔Cyc` = `nang`, còn lại `chinh`) · **`E5`** Thiếu vật (`≤ 30 m` = `nang`, `30–50 m` = `chinh`) · **`E6`** Hộp ma (`chinh`) · **`E7`** Lệch tâm (`> 0,30 m` = `chinh`) · **`E8`** Sai `occluded` (`nhe`).
- Cấm sửa quy tắc bằng miệng; mọi thay đổi phải đi qua `ket-qua/cr_form.csv` với trạng thái `da_duyet`.
