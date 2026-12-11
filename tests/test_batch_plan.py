"""Synthetic threshold/coverage regressions; these are not observed lab results."""
import copy
import math
from types import SimpleNamespace
import unittest

import numpy as np

from src import batch_checks as bc


def metrics(**changes):
    value = dict(n=12, n_frames=2, median_edges=[4.4, 1.8, 1.5],
        outside_rate=0., median_base=-1.74, n_ground_valid=12, n_ground_frames=2,
        median_delta_ground=0., median_abs_delta_ground=0., n_xy_valid=12,
        n_xy_frames=2, median_xy=[0., 0.], median_xy_norm=0., xy_same_direction_rate=0.,
        n_yaw_pairs=12, n_yaw_frames=2, yaw_reverse_rate=0.)
    value.update(changes)
    return value


def context(subject, cls="Car", controls=None):
    empty = metrics(n=0, n_frames=0, n_ground_valid=0, n_xy_valid=0, n_yaw_pairs=0)
    target = {c: copy.deepcopy(empty) for c in bc.SIZES}
    target[cls] = subject
    all_metrics = {"lo1": target}
    for i, control in enumerate(controls if controls is not None else [metrics(), metrics()], 2):
        peers = {c: copy.deepcopy(empty) for c in bc.SIZES}
        peers[cls] = control
        all_metrics[f"lo{i}"] = peers
    return SimpleNamespace(metrics=target, lot_name="lo1", all_metrics=all_metrics)


class ApprovedPlanTest(unittest.TestCase):
    def test_h1_signed_and_absolute_do_not_imply_same_direction(self):
        ctx = context(metrics(median_base=-1.4, median_delta_ground=0., median_abs_delta_ground=.5))
        e = bc.batch_rule_base([], ctx)["evidence"]["classes"]["Car"]
        self.assertTrue(e["alert"])
        self.assertFalse(e["numeric_criteria_met"])
        ctx.metrics["Car"].update(median_delta_ground=.4, n_ground_valid=9)
        e = bc.batch_rule_base([], ctx)["evidence"]["classes"]["Car"]
        self.assertFalse(e["sufficient_numeric_sample"])

    def test_h2_peer_deviation_alerts_even_inside_physical_table(self):
        ctx = context(metrics(median_edges=[5.2, 1.8, 1.5]))
        e = bc.batch_rule_size([], ctx)["evidence"]["classes"]["Car"]
        self.assertTrue(e["branch_a"])
        self.assertFalse(e["branch_b"])
        self.assertTrue(e["alert"])

    def test_h2_physical_branch_works_without_peers(self):
        ctx = context(metrics(n=4, median_edges=[6., 1.8, 1.5], outside_rate=.75), controls=[])
        e = bc.batch_rule_size([], ctx)["evidence"]["classes"]["Car"]
        self.assertTrue(e["branch_b"])
        self.assertTrue(e["alert"])
        self.assertFalse(e["numeric_criteria_met"])
        ctx.metrics["Car"]["outside_rate"] = .50
        self.assertFalse(bc.batch_rule_size([], ctx)["flag"])

    def test_xy_requires_valid_count_frames_and_direction(self):
        ctx = context(metrics(median_xy=[.4, 0.], median_xy_norm=.4, xy_same_direction_rate=.7))
        self.assertTrue(bc.batch_rule_xy([], ctx)["flag"])
        ctx.metrics["Car"]["n_xy_frames"] = 1
        self.assertFalse(bc.batch_rule_xy([], ctx)["flag"])

    def test_yaw_strict_peer_difference_and_insufficient_controls(self):
        ctx = context(metrics(yaw_reverse_rate=.75), cls="Cyclist",
                      controls=[metrics(yaw_reverse_rate=.5), metrics(yaw_reverse_rate=.5)])
        self.assertFalse(bc.batch_rule_yaw([], ctx)["flag"])
        ctx.all_metrics["lo2"]["Cyclist"]["yaw_reverse_rate"] = 0.
        ctx.all_metrics["lo3"]["Cyclist"]["yaw_reverse_rate"] = 0.
        self.assertTrue(bc.batch_rule_yaw([], ctx)["flag"])
        ctx.metrics["Cyclist"]["n_yaw_pairs"] = 9
        self.assertFalse(bc.batch_rule_yaw([], ctx)["flag"])

    def test_unchecked_codes_and_missing_ground_are_not_zero_errors(self):
        rows = [{"delta_ground": None, "codes": []}]
        for code in ("E1", "E2", "E4", "E5", "E7", "E8"):
            self.assertIsNone(bc.coverage(code, rows)["flagged"])
            self.assertIsNone(bc.coverage(code, rows)["rate"])
        self.assertEqual(bc.coverage("E3", rows)["evaluated"], 1)

    def test_signed_ground_and_yaw_wrap_use_correct_denominators(self):
        boxes = [dict(frame="s01f00", box_id="p1", x=0., y=0., z=0., l=4.4, w=1.8, h=1.5,
                      label="Cyclist", yaw=math.radians(179)),
                 dict(frame="s01f20", box_id="p2", x=0., y=0., z=0., l=4.4, w=1.8, h=1.5,
                      label="Cyclist", yaw=math.radians(179)),
                 dict(frame="s02f00", box_id="p3", x=0., y=0., z=0., l=4.4, w=1.8, h=1.5,
                      label="Cyclist", yaw=math.radians(179))]
        fake = SimpleNamespace(points_in=lambda b: np.empty((0, 4)),
            ground_z=lambda b: {"p1": -1.25, "p2": -.25, "p3": None}[b["box_id"]],
            neighbors=lambda b, r: [dict(x=1., y=0., label="Car", box_id="p9", yaw=math.radians(-179))])
        measured, rows = bc.measure(boxes, fake, "lo1")
        result = measured["Cyclist"]
        self.assertEqual((result["n_ground_valid"], result["n_ground_missing"]), (2, 1))
        self.assertEqual(result["median_delta_ground"], 0.)
        self.assertEqual(result["median_abs_delta_ground"], .5)
        self.assertEqual(result["yaw_reverse_rate"], 0.)
        self.assertTrue(all(abs(r["yaw_delta_deg"]-2) < 1e-8 for r in rows))


if __name__ == "__main__":
    unittest.main()
