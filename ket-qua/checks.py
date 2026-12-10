"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---- Luật mới của nhóm NhomTop1IT (T4). Mỗi hàm trả về danh sách mã lỗi. ----

# Thân xe ghi dữ liệu nằm quanh gốc tọa độ LiDAR (khoảng 4,8 m x 1,9 m).
EGO_HALF_X, EGO_HALF_Y = 1.2, 3.0
OVERLAP_IOU = 0.30          # guideline E6: hộp chồng lấn
CLUTTER_RING = 1.0          # m, vành quanh hộp để đo "vật nền" (hàng cây, tường)
CLUTTER_RATIO = 0.8         # số điểm trong vành / số điểm trong hộp
ABOVE_RATIO = 0.5           # số điểm ngay trên nóc / số điểm trong hộp (tán cây, cột)
HEADING_DEG = 30.0          # guideline E1: lệch > 30 độ
HEADING_MIN_PTS = 80
VEHICLES = ("Car", "Truck", "Bus")


def _bev_corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    return [(box["x"] + c * u - s * v, box["y"] + s * u + c * v)
            for u, v in ((box["l"] / 2, box["w"] / 2), (-box["l"] / 2, box["w"] / 2),
                         (-box["l"] / 2, -box["w"] / 2), (box["l"] / 2, -box["w"] / 2))]


def _area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _clip(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        def inside(p):
            return (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0

        def cross(p, q):
            dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], bx - ax, by - ay
            t = ((ax - p[0]) * ey - (ay - p[1]) * ex) / (dx * ey - dy * ex)
            return p[0] + t * dx, p[1] + t * dy
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(cross(p, q))
                out.append(q)
            elif inside(p):
                out.append(cross(p, q))
        if not out:
            return []
    return out


def _bev_iou(a, b):
    inter = _clip(_bev_corners(a), _bev_corners(b))
    inter = _area(inter) if len(inter) >= 3 else 0.0
    return inter / (a["l"] * a["w"] + b["l"] * b["w"] - inter)


def rule_ego(box, ctx):
    """E6: hộp đặt lên chính xe ghi dữ liệu (pre-label hay sinh ở tâm 0-2 m)."""
    return ["E6"] if abs(box["x"]) <= EGO_HALF_X and abs(box["y"]) <= EGO_HALF_Y else []


def rule_overlap(box, ctx):
    """E6: hai hộp chồng lấn BEV-IoU > 0,30; gắn cờ hộp có ID lớn hơn (thường là hộp thêm sau)."""
    for other in ctx.neighbors(box, box["l"] / 2 + 10):
        if other["id"] < box["id"] and _bev_iou(box, other) > OVERLAP_IOU:
            return ["E6"]
    return []


def rule_clutter(box, ctx):
    """E6: hộp nằm trong vật nền liền khối (hàng cây, bồn hoa, tường, tán cây).

    Vật thật đứng trên đường thì quanh hộp gần như trống; hộp ma trên hàng cây thì điểm
    tràn ra vành 1 m xung quanh (cùng dải cao) hoặc ngay trên nóc hộp.
    """
    u, v = ctx.footprint(box)
    z = ctx.points[:, 2]
    half_l, half_w = box["l"] / 2, box["w"] / 2
    in_z = abs(z - box["z"]) <= box["h"] / 2
    in_foot = (u <= half_l) & (v <= half_w)
    n = int(np.count_nonzero(in_foot & in_z))
    if n < 5:
        return []  # rule_pts đã xử lý hộp gần như rỗng
    ring = (u <= half_l + CLUTTER_RING) & (v <= half_w + CLUTTER_RING) & ~in_foot & in_z
    for other in ctx.neighbors(box, box["l"] + 10):  # bỏ điểm thuộc hộp khác (xe đỗ sát nhau)
        uo, vo = ctx.footprint(other)
        ring &= ~((uo <= other["l"] / 2 + 0.2) & (vo <= other["w"] / 2 + 0.2))
    top = box["z"] + box["h"] / 2
    above = in_foot & (z > top) & (z < top + 2.5)
    if (np.count_nonzero(ring) / n > CLUTTER_RATIO
            or np.count_nonzero(above) / n > ABOVE_RATIO):
        return ["E6"]
    return []


DARK_MAX_INTENSITY = 1.0
DARK_MIN_PTS = 20


def rule_dark(box, ctx):
    """E6: hộp xe mà không có điểm phản xạ mạnh nào (biển số, đèn, sơn kim loại).

    Đo trên dữ liệu vòng 1: xe thật hầu như luôn có ít nhất một điểm cường độ >= 1;
    hộp ma trên cây/bụi thì cường độ tối đa thường < 1.
    """
    if box["cls"] not in VEHICLES:
        return []
    pts = ctx.points_in_box(box)
    if len(pts) < DARK_MIN_PTS:
        return []
    return ["E6"] if float(pts[:, 3].max()) < DARK_MAX_INTENSITY else []


def rule_heading(box, ctx):
    """E1: trục dài của cụm điểm (PCA trên mặt bằng) lệch > 30 độ so với hướng hộp.

    Chỉ áp cho Car/Truck/Bus đủ điểm và cụm điểm đủ dẹt; không phân biệt được đầu/đuôi
    (ngược đầu 180 độ phải kiểm bằng camera).
    """
    if box["cls"] not in VEHICLES:
        return []
    pts = ctx.points_in_box(box)
    ground = ctx.ground_z(box)
    if ground is not None:
        pts = pts[pts[:, 2] > ground + 0.3]
    if len(pts) < HEADING_MIN_PTS:
        return []
    xy = pts[:, :2] - pts[:, :2].mean(axis=0)
    eigval, eigvec = np.linalg.eigh(np.cov(xy.T))
    if eigval[1] < 3 * eigval[0]:
        return []  # cụm điểm gần tròn (chỉ thấy một góc xe), không đủ tin cậy
    axis = math.atan2(eigvec[1, 1], eigvec[0, 1])
    diff = abs((box["yaw"] - axis + math.pi / 2) % math.pi - math.pi / 2)
    return ["E1"] if math.degrees(diff) > HEADING_DEG else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
