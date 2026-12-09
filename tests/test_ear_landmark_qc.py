"""Kiểm chứng TODO-4/5 của 2A202603079 bằng tọa độ mô phỏng độc lập."""
import copy
import sys
import unittest
from collections import defaultdict
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import kiem_cabin as qc
from cabin_chuan import EAR_DIEM, SKELETON


def points(left=0.30, right=0.30, group="F1"):
    rows = []
    for name, ids in SKELETON.items():
        for pid in ids:
            x = 10 + pid if name.endswith("trai") else 70 + pid
            rows.append(dict(group=group, skeleton=name, point_id=str(pid),
                             x=str(x), y="50", occluded="0", outside="0"))
    by_id = {int(p["point_id"]): p for p in rows}
    for eye, value, offset in (("mattrai", left, 20), ("matphai", right, 80)):
        cfg = EAR_DIEM[eye]
        a, b = cfg["khoe"]
        by_id[a].update(x=str(offset), y="0")
        by_id[b].update(x=str(offset + 10), y="0")
        for i, (upper, lower) in enumerate(cfg["cap"]):
            for pid, y in ((upper, -value * 5), (lower, value * 5)):
                by_id[pid].update(x=str(offset + 3 + i * 4), y=str(y))
    return rows


def lot(spec=None, clip="test", first=100):
    data = {"frames": defaultdict(list), "diem": {}}
    for index, (label, left, right) in enumerate(spec or [("open", .3, .3)]):
        frame = first + index
        data["frames"][clip].append(dict(frame=str(frame), eye=label))
        data["diem"][(clip, frame)] = points(left, right)
    return data


def check(function, data):
    with patch.object(qc, "FLAGS", []):
        function(data)
        return list(qc.FLAGS)


class EarTest(unittest.TestCase):
    def test_five_deliberately_wrong_cases(self):
        # 5 bộ SAI: hai mắt thấp, riêng trái, riêng phải, 6 frame, EAR bằng 0.
        for left, right, length in ((.05, .05, 5), (.05, .3, 5), (.3, .05, 5),
                                    (.05, .05, 6), (0, 0, 5)):
            with self.subTest(left=left, right=right, length=length):
                data = lot([("open", .3, .3)] * 20 + [("open", left, right)] * length)
                flags = check(qc.todo4_dms_ear, data)
                self.assertEqual(len(flags), 1)
                self.assertEqual(flags[0]["quy_tac"], "ear_vs_nhan")
                self.assertEqual(flags[0]["vi_tri"], f"120-{119+length}")

    def test_five_valid_cases(self):
        cases = [
            lot([("open", .3, .3)] * 25),
            lot([("open", .3, .3)] * 20 + [("open", .05, .05)] * 4),
            lot([("open", .12, .12)] * 25),  # kính: mức mở thấp là hợp lệ
            lot([("open", .3, .3)] * 20 + [("closed", .05, .05)] * 5),
            lot([("open", .3, .3)] * 20 + [("open", .135, .135)] * 5),
        ]
        for i, data in enumerate(cases):
            with self.subTest(case=i):
                self.assertEqual(check(qc.todo4_dms_ear, data), [])

    def test_each_eye_has_its_own_baseline(self):
        data = lot([("open", .3, .1)] * 20 + [("open", .3, .04)] * 5)
        flags = check(qc.todo4_dms_ear, data)
        self.assertEqual(len(flags), 1)
        self.assertIn("matphai", flags[0]["chi_tiet"])
        self.assertNotIn("mattrai:", flags[0]["chi_tiet"])

    def test_each_clip_has_its_own_baseline(self):
        data = lot([("open", .3, .3)] * 20 + [("open", .05, .05)] * 5, clip="A")
        second = lot([("open", .10, .10)] * 25, clip="B")
        data["frames"].update(second["frames"])
        data["diem"].update(second["diem"])
        self.assertEqual([r["doi_tuong"] for r in check(qc.todo4_dms_ear, data)], ["A"])

    def test_gap_or_missing_points_breaks_a_run(self):
        for kind in ("gap", "missing", "blank_y", "outside"):
            with self.subTest(kind=kind):
                data = lot([("open", .3, .3)] * 20 + [("open", .05, .05)] * 5)
                if kind == "gap":
                    data["frames"]["test"].pop(22)
                    data["diem"].pop(("test", 122))
                elif kind == "missing":
                    data["diem"].pop(("test", 122))
                else:
                    for row in data["diem"][("test", 122)]:
                        row["y" if kind == "blank_y" else "outside"] = "" if kind == "blank_y" else "1"
                self.assertEqual(check(qc.todo4_dms_ear, data), [])

    def test_missing_one_eye_does_not_hide_other_eye(self):
        data = lot([("open", .3, .3)] * 20 + [("open", .05, .05)] * 5)
        for key, rows in data["diem"].items():
            data["diem"][key] = [p for p in rows if int(p["point_id"]) not in SKELETON["mattrai"]]
        flags = check(qc.todo4_dms_ear, data)
        self.assertEqual(len(flags), 1)
        self.assertIn("matphai", flags[0]["chi_tiet"])

    def test_no_open_frames_or_no_points_is_safe(self):
        for data in (lot([("closed", .05, .05)] * 10), lot([("open", 0, 0)] * 10)):
            self.assertEqual(check(qc.todo4_dms_ear, data), [])
        data = lot([("open", .3, .3)] * 10)
        data["diem"].clear()
        self.assertEqual(check(qc.todo4_dms_ear, data), [])


class LandmarkTest(unittest.TestCase):
    def test_five_deliberately_wrong_cases(self):
        for case, rule in (("duplicate", "trung_point_id"), ("missing", "thieu_skeleton"),
                           ("occ_out", "occ_va_out"), ("eyes", "dao_trai_phai"),
                           ("brows", "dao_trai_phai")):
            with self.subTest(case=case):
                data = lot()
                rows = data["diem"][("test", 100)]
                if case == "duplicate":
                    rows.append(copy.deepcopy(rows[20]))
                elif case == "missing":
                    rows[:] = [p for p in rows if p["skeleton"] != "songmui"]
                elif case == "occ_out":
                    rows[33].update(occluded="1", outside="1")
                else:
                    left, right = (("mattrai", "matphai") if case == "eyes"
                                   else ("longmaytrai", "longmayphai"))
                    for p in rows:
                        if p["skeleton"] == left:
                            p["x"] = str(float(p["x"]) + 200)
                        elif p["skeleton"] == right:
                            p["x"] = str(float(p["x"]) - 200)
                flags = check(qc.todo5_bai3_cau_truc, data)
                self.assertEqual(len(flags), 1)
                self.assertEqual(flags[0]["quy_tac"], rule)

    def test_five_valid_cases(self):
        for case in ("normal", "occluded", "outside", "outside_skeleton", "two_groups"):
            with self.subTest(case=case):
                data = lot()
                rows = data["diem"][("test", 100)]
                if case == "occluded":
                    rows[33]["occluded"] = "1"
                elif case == "outside":
                    rows[33].update(outside="1", x="", y="")
                elif case == "outside_skeleton":
                    for p in rows:
                        if p["skeleton"] == "moitrong":
                            p.update(outside="1", x="", y="")
                elif case == "two_groups":
                    rows.extend(points(group="F2"))
                self.assertEqual(check(qc.todo5_bai3_cau_truc, data), [])

    def test_absent_frame_landmarks_are_reported(self):
        data = lot()
        data["diem"].clear()
        flags = check(qc.todo5_bai3_cau_truc, data)
        self.assertEqual(len(flags), 1)
        self.assertEqual(flags[0]["quy_tac"], "thieu_skeleton")
        self.assertIn("mattrai", flags[0]["chi_tiet"])

    def test_consecutive_frames_merge_but_gap_does_not(self):
        data = lot([("open", .3, .3)] * 4)
        for frame in (100, 101, 103):
            data["diem"][("test", frame)].append(copy.deepcopy(data["diem"][("test", frame)][20]))
        flags = check(qc.todo5_bai3_cau_truc, data)
        self.assertEqual([r["vi_tri"] for r in flags], ["100-101", "103-103"])

    def test_missing_skeleton_is_checked_for_each_group(self):
        data = lot()
        data["diem"][("test", 100)].extend(p for p in points(group="F2") if p["skeleton"] != "songmui")
        flags = check(qc.todo5_bai3_cau_truc, data)
        self.assertEqual(len(flags), 1)
        self.assertIn("group=F2", flags[0]["chi_tiet"])


if __name__ == "__main__":
    unittest.main()
