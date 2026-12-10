# Bàn giao phần việc E · Trạng thái đối chiếu

## Phân công

- Vòng 1: E rà K2 ở L3, K1 ở L4 và làm tác giả T ở L5.
- Vòng 2: E rà K1 ở L3, K2 ở L4 và làm tác giả T ở L5.
- QC5 và tổng hợp Gold thuộc phần việc E sau khi nhận đủ đầu vào từ Coach.

## Hồ sơ hiện có

- L3 K2 vòng 1: có `snapshots/r1_L3_K2.csv` và `l3_camera_review_r1_E.csv`. Hồ sơ camera không ghi nhận lỗi đủ căn cứ xác minh trong phạm vi đã rà; đây không phải xác nhận toàn bộ hình học 3D.
- L4 K1 vòng 1: có `snapshots/r1_L4_K1.csv` và `l4_camera_review_r1_E.csv`, với cùng giới hạn rà soát như trên.
- L5 vòng 1: có `snapshots/r0_L5.csv`, `snapshots/r1_L5_T.csv` và `snapshots/r1_L5_K1.csv`. `review_candidates_L5.csv` là danh sách cần kiểm tra, không phải các lỗi đã xác minh.
- `audit_log_r1.csv` và `audit_log_r2.csv` chứa các ghi nhận hiện có. Không thêm lỗi phỏng đoán vào audit.

## Vòng 2 — phần E còn thiếu

Các snapshot E phụ trách chưa có trong repo:

- `snapshots/r2_L3_K1.csv`
- `snapshots/r2_L4_K2.csv`
- `snapshots/r2_L5_T.csv`

CVAT Job 68 (L3) trước đây được nạp lại từ `r1_L3_K2.csv` với 96 cuboid theo yêu cầu đã xác nhận. Thao tác đó chưa được xuất thành snapshot vòng 2 và không hoàn thành các lượt E nêu trên.

## QC5 và Gold

- `docs/qc5.csv` và `docs/qc5-frames.csv` hiện chỉ có dòng tiêu đề; chưa có kết quả kiểm hoặc quyết định lô.
- Chưa có `gold_report.md` hoặc số liệu Gold được Coach cung cấp.
- Không coi các cờ tự tính từ point cloud CVAT là kết quả QC chính thức. Chưa thể xác nhận cổng `checks.py` nếu thiếu Data-VF và các đầu vào tương ứng.

## Giới hạn

Những nhận xét camera ở L3/L4 chỉ phản ánh phạm vi đã rà. Các ứng viên trong `review_candidates_L5.csv` chưa được kết luận nếu thiếu bằng chứng point cloud. Không đưa dữ liệu Gold thô, ảnh camera, ảnh CVAT, ảnh BEV hoặc dữ liệu VF vào hồ sơ này.
