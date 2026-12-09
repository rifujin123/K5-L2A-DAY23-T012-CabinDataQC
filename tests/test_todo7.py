"""Unit and CAB-L01 regression tests for TODO-7 pose checks."""

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import kiem_cabin as qc


def make_pose():
    """Return 17 visible points with the expected left/right order."""
    points = {
        i: {"x": str(100 + i), "y": str(200 + i), "occluded": "0",
            "outside": "0", "scope": ""}
        for i in range(1, 18)
    }
    points[6]["x"] = "200"   # vai_R
    points[7]["x"] = "100"   # vai_L
    points[12]["x"] = "240"  # hang_R
    points[13]["x"] = "140"  # hang_L
    return points


class Todo7PoseTest(unittest.TestCase):
    def run_check(self, annotations, poses):
        lot = {
            "ten_lop": {1: "person", 2: "child_seat"},
            "anh": {10: annotations},
            "pose": poses,
        }
        with patch.object(qc, "FLAGS", []):
            qc.todo7_bai4_pose(lot)
            return list(qc.FLAGS)

    def test_person_without_pose_is_flagged(self):
        flags = self.run_check([{"id": 54, "category_id": 1}], {})
        self.assertEqual([(f["vi_tri"], f["quy_tac"]) for f in flags],
                         [("ann=54", "thieu_pose")])

    def test_point_cannot_be_occluded_and_outside_at_once(self):
        points = make_pose()
        points[4]["occluded"] = "1"
        points[4]["outside"] = "1"
        flags = self.run_check([{"id": 54, "category_id": 1}], {54: points})
        self.assertEqual([(f["vi_tri"], f["quy_tac"]) for f in flags],
                         [("ann=54", "pose_occ_out")])
        self.assertIn("4", flags[0]["chi_tiet"])

    def test_fewer_than_six_visible_points_needs_uncertain_scope(self):
        points = make_pose()
        for i in range(6, 18):
            points[i]["occluded"] = "1"
        flags = self.run_check([{"id": 69, "category_id": 1}], {69: points})
        self.assertEqual([(f["vi_tri"], f["quy_tac"]) for f in flags],
                         [("ann=69", "pose_thieu_scope")])

    def test_reversed_shoulder_order_is_flagged(self):
        points = make_pose()
        points[7]["x"] = "250"  # vai_L is now to the right of vai_R
        flags = self.run_check([{"id": 54, "category_id": 1}], {54: points})
        self.assertEqual([(f["vi_tri"], f["quy_tac"]) for f in flags],
                         [("ann=54", "pose_dao_lr")])

    def test_valid_pose_and_crossed_wrists_are_not_flagged(self):
        points = make_pose()
        points[10]["x"] = "350"
        points[11]["x"] = "50"
        annotations = [
            {"id": 54, "category_id": 1},
            {"id": 55, "category_id": 2},  # non-person annotations are ignored
        ]
        self.assertEqual(self.run_check(annotations, {54: points}), [])

    def test_cab_l01_matches_the_two_expected_pose_flags(self):
        lot = qc.nap_lo(str(ROOT / "luyen" / "CAB-L01"))
        with patch.object(qc, "FLAGS", []):
            qc.todo7_bai4_pose(lot)
            flags = list(qc.FLAGS)
        actual = {(f["doi_tuong"], f["vi_tri"], f["quy_tac"]) for f in flags}
        self.assertEqual(actual, {
            ("10", "ann=54", "pose_dao_lr"),
            ("12", "ann=69", "pose_thieu_scope"),
        })


if __name__ == "__main__":
    unittest.main()
