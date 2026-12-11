"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
Three Day 24 box screens and four lot screens implement the approved audit_plan.md.
Every alert is exploratory; this script never confirms defects or chooses a correction.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}
        self._inside = {}
        self._ground = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        key = (box["frame"], box["box_id"])
        if key in self._inside:
            return self._inside[key]
        pts, u, v = self.footprint(box)
        self._inside[key] = pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]
        return self._inside[key]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        key = (box["frame"], box["box_id"])
        if key in self._ground:
            return self._ground[key]
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            self._ground[key] = None
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            self._ground[key] = None
            return None
        self._ground[key] = ground
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def med(values):
    return float(statistics.median(values)) if values else None


def enough(n, frames):
    return n >= 10 and frames >= 2


def coverage(code, rows):
    """Flags are screening results, never confirmed annotation errors."""
    reasons = {"E1": "not_implemented", "E4": "manual_required",
               "E5": "not_measurable_from_boxes", "E7": "not_implemented", "E8": "manual_required"}
    if code in reasons:
        return {"status": reasons[code], "flagged": None, "evaluated": None,
                "rate": None, "not_evaluated": len(rows)}
    evaluated = [r for r in rows if code != "E2" or r["delta_ground"] is not None]
    count = sum(code in r["codes"] for r in evaluated)
    return {"status": "screened" if evaluated else "no_valid_sample",
            "flagged": count if evaluated else None, "evaluated": len(evaluated),
            "rate": count / len(evaluated) if evaluated else None,
            "not_evaluated": len(rows) - len(evaluated)}


def measure(boxes, ctx, lot_name):
    rows = []
    rules = [(name, f) for name, f in globals().items() if name.startswith("rule_") and callable(f)]
    for box in boxes:
        points = ctx.points_in(box)
        ground = ctx.ground_z(box)
        delta = base(box) - ground if ground is not None else None
        # Arithmetic centroid of visible in-box points, not an estimated true object centre.
        xy = [float(box[k] - np.mean(points[:, i])) for i, k in enumerate(("x", "y"))] if len(points) >= 12 else None
        cars = [b for b in ctx.neighbors(box, 8) if b["label"] == "Car"] if box["label"] == "Cyclist" else []
        nearest = min(cars, key=lambda b: (math.hypot(b["x"]-box["x"], b["y"]-box["y"]), b["box_id"])) if cars else None
        yaw_delta = abs(math.atan2(math.sin(box["yaw"]-nearest["yaw"]),
                                   math.cos(box["yaw"]-nearest["yaw"]))) if nearest else None
        codes = [(code, name) for name, rule in rules for code in rule(box, ctx)]
        rows.append({"lot": lot_name, "frame": box["frame"], "box_id": box["box_id"],
                     "pp_id": box.get("pp_id"), "class": box["label"], "base": base(box),
                     "edges": [box[k] for k in "lwh"], "delta_ground": delta,
                     "n_points": len(points), "xy": xy,
                     "outside_edges": [not low <= box[k] <= high for k, (low, high) in zip("lwh", SIZES[box["label"]])],
                     "yaw_delta_deg": math.degrees(yaw_delta) if yaw_delta is not None else None,
                     "nearest_car": nearest["box_id"] if nearest else None,
                     "codes": [c for c, _ in codes], "rules": codes})
    classes = {}
    for cls in SIZES:
        group = [r for r in rows if r["class"] == cls]
        ground = [r for r in group if r["delta_ground"] is not None]
        xy = [r for r in group if r["xy"] is not None]
        pairs = [r for r in group if r["yaw_delta_deg"] is not None]
        vector = [med([r["xy"][i] for r in xy]) for i in (0, 1)] if xy else None
        same = sum(sum(r["xy"][i]*vector[i] for i in (0, 1)) > 0 for r in xy) / len(xy) if xy else None
        classes[cls] = {
            "n": len(group), "n_frames": len({r["frame"] for r in group}),
            "median_edges": [med([r["edges"][i] for r in group]) for i in range(3)],
            "outside_count": sum(any(r["outside_edges"]) for r in group),
            "outside_rate": sum(any(r["outside_edges"]) for r in group)/len(group) if group else None,
            "median_base": med([r["base"] for r in group]),
            "n_ground_valid": len(ground), "n_ground_frames": len({r["frame"] for r in ground}),
            "n_ground_missing": len(group)-len(ground),
            "median_delta_ground": med([r["delta_ground"] for r in ground]),
            "median_abs_delta_ground": med([abs(r["delta_ground"]) for r in ground]),
            "n_xy_valid": len(xy), "n_xy_frames": len({r["frame"] for r in xy}),
            "median_xy": vector, "median_xy_norm": math.hypot(*vector) if vector else None,
            "xy_same_direction_rate": same,
            "n_yaw_pairs": len(pairs), "n_yaw_frames": len({r["frame"] for r in pairs}),
            "yaw_reverse_count": sum(r["yaw_delta_deg"] > 135 for r in pairs),
            "yaw_reverse_rate": sum(r["yaw_delta_deg"] > 135 for r in pairs)/len(pairs) if pairs else None,
            "E": {f"E{i}": coverage(f"E{i}", group) for i in range(1, 9)},
        }
    return classes, rows


def peers(ctx, cls, count="n", frames="n_frames"):
    return [(name, classes[cls]) for name, classes in ctx.all_metrics.items()
            if name != ctx.lot_name and enough(classes[cls][count], classes[cls][frames])]


def outcome(kind, classes):
    flagged = [cls for cls, e in classes.items() if e["alert"]]
    return {"flag": bool(flagged), "type": kind if flagged else "L-NONE",
            "evidence": {"classes": classes, "alert_classes": flagged,
                         "status": "exploratory_only", "human_confirmation": "pending"}}


def batch_rule_base(lot, ctx):
    evidence = {}
    for cls, m in ctx.metrics.items():
        if not m["n"]:
            continue
        controls = peers(ctx, cls, "n_ground_valid", "n_ground_frames")
        control = med([p["median_delta_ground"] for _, p in controls]) if len(controls) >= 2 else None
        ref_delta = m["median_base"] - REF_BASE[cls]
        signed, absolute = m["median_delta_ground"], m["median_abs_delta_ground"]
        alert = abs(ref_delta) > .25 or (signed is not None and abs(signed) > .30) or (absolute is not None and absolute > .30)
        sufficient = enough(m["n_ground_valid"], m["n_ground_frames"]) and control is not None
        evidence[cls] = dict(m, reference_base=REF_BASE[cls], delta_reference=ref_delta,
            peer_lots=[name for name, _ in controls], peer_median_ground_delta=control,
            peer_delta=abs(signed-control) if signed is not None and control is not None else None,
            sufficient_numeric_sample=sufficient, alert=alert,
            numeric_criteria_met=bool(sufficient and abs(ref_delta) > .25 and abs(signed) > .30 and abs(signed-control) > .20))
    result = outcome("L-Z", evidence)
    # Retain the starter's summary key for its existing regression tests/readers.
    result["evidence"].update({f"median_base_{c.lower()}": e["median_base"] for c, e in evidence.items()})
    return result


def batch_rule_size(lot, ctx):
    evidence = {}
    for cls, m in ctx.metrics.items():
        if not m["n"]:
            continue
        controls = peers(ctx, cls)
        control = [med([p["median_edges"][i] for _, p in controls]) for i in range(3)] if len(controls) >= 2 else None
        relative = [abs(v/r-1) for v, r in zip(m["median_edges"], control)] if control else None
        sufficient = enough(m["n"], m["n_frames"])
        branch_a = bool(sufficient and relative and any(d > .15 for d in relative))
        median_outside = any(not low <= v <= high for v, (low, high) in zip(m["median_edges"], SIZES[cls]))
        branch_b = m["outside_rate"] > .50 and median_outside
        evidence[cls] = dict(m, peer_lots=[name for name, _ in controls], peer_median_edges=control,
            edge_relative_deltas=relative, branch_a=branch_a, branch_b=branch_b,
            sufficient_numeric_sample=sufficient and control is not None,
            numeric_criteria_met=bool(sufficient and control is not None and (branch_a or branch_b)),
            alert=branch_a or branch_b)
    return outcome("L-SIZE", evidence)


def batch_rule_xy(lot, ctx):
    evidence = {}
    for cls, m in ctx.metrics.items():
        if not m["n"]:
            continue
        controls = peers(ctx, cls, "n_xy_valid", "n_xy_frames")
        control = [med([p["median_xy"][i] for _, p in controls]) for i in (0, 1)] if len(controls) >= 2 else None
        delta = math.dist(m["median_xy"], control) if control is not None and m["median_xy"] is not None else None
        sampled = enough(m["n_xy_valid"], m["n_xy_frames"])
        local = bool(sampled and m["median_xy_norm"] > .30 and m["xy_same_direction_rate"] >= .70)
        evidence[cls] = dict(m, peer_lots=[name for name, _ in controls], peer_median_xy=control,
            peer_vector_delta=delta, sufficient_numeric_sample=sampled and control is not None,
            numeric_criteria_met=bool(local and delta is not None and delta > .20),
            alert=bool(local and (delta is None or delta > .20)),
            limitation="Visible surface/sensor direction/occlusion bias; vector is NOT a correction parameter.")
    return outcome("L-XY", evidence)


def batch_rule_yaw(lot, ctx):
    cls = "Cyclist"
    m = ctx.metrics[cls]
    if not m["n"]:
        return outcome("L-YAW", {})
    controls = peers(ctx, cls, "n_yaw_pairs", "n_yaw_frames")
    control = med([p["yaw_reverse_rate"] for _, p in controls]) if len(controls) >= 2 else None
    delta = m["yaw_reverse_rate"]-control if m["yaw_reverse_rate"] is not None and control is not None else None
    sampled = enough(m["n_yaw_pairs"], m["n_yaw_frames"])
    local = sampled and m["yaw_reverse_rate"] > .50
    return outcome("L-YAW", {cls: dict(m, peer_lots=[name for name, _ in controls], peer_reverse_rate=control,
        peer_rate_delta=delta, sufficient_numeric_sample=sampled and control is not None,
        numeric_criteria_met=bool(local and delta is not None and delta > .30),
        alert=bool(local and (delta is None or delta > .30)),
        limitation="Need camera direction confirmation on at least two boxes; opposing traffic can explain the signal.")})


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}", pp_id=raw.get("pp_id")))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots, details=None):
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    measured, contexts, by_lot = {}, {}, {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        measured[name], rows = measure(boxes, ctx, name)
        contexts[name], by_lot[name] = ctx, boxes
        if details is not None:
            details.extend(rows)
        for row in rows:
            flags.extend((name, row["frame"], row["box_id"], row["class"], code, rule) for code, rule in row["rules"])
        # Cross-lot comparisons only need aggregates; release large point arrays now.
        ctx._points.clear()
        ctx._inside.clear()
    for name, boxes in by_lot.items():
        ctx = contexts[name]
        ctx.lot_name, ctx.metrics, ctx.all_metrics = name, measured[name], measured
        entries = []
        hypotheses = {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            hypotheses[rule_name] = {"flag": result["flag"], "type": result["type"],
                                     "classes": result["evidence"].get("classes", {})}
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        if not entries:
            entries = [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {
                "status": "no_threshold_alert_not_a_quality_verdict", "human_confirmation": "pending"}}]
        entries[0]["evidence"]["measurements"] = measured[name]
        entries[0]["evidence"]["hypotheses"] = hypotheses
        entries[0]["evidence"]["limitations"] = [
            "Screening flags only; no human audit/QC or correction has been performed.",
            "Unimplemented/manual E codes are null, not zero errors.",
            "Missing/insufficient sample or fewer than two eligible peer lots is not a negative result.",
            "Peer baseline is the median of eligible other-lot class medians (equal lot weights).",
            "LiDAR and original prelabels stay local; only derived numeric label statistics are exported."]
        report.extend(entries)
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    parser.add_argument("--review-details", type=Path, help="optional local derived box metrics for T4 selection (not a review log)")
    args = parser.parse_args()
    try:
        details = [] if args.review_details else None
        report, flags, table = run(find_lots(args.data, args.fixed), details)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    if args.review_details:
        args.review_details.write_text(json.dumps(details, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
