import pytest
import pandas as pd 
from what_if import search
from report import baseline, lever_table, path_groups, md_table, stability

W = {"C01": 1, "C04": 3, "C29": 5}
EFFORT = {"C01": 1, "C04": 4}
NO_REWARD = {"mean_p65": 99, "mean_p85": 99, "var_p30": 0, "var_p70": 0}
TH = {"with": NO_REWARD, "without": NO_REWARD}
STARS = {"C01": 4, "C04": 4, "C29": 3}


def test_baseline_uses_larger_run():
    b = baseline(STARS, W, TH, 0.0, 4.0)
    assert b["with_raw"] == pytest.approx(31 / 9)
    assert b["without_raw"] == pytest.approx(4.0)
    assert b["crossing_raw"] == pytest.approx(4.0)
    assert b["reproduced"] == 4.0


def test_lever_table_cushion_direction():
    t = lever_table(STARS, {}, W, TH, 0.0, EFFORT, direction=-1).set_index("measure")
    assert t.loc["C04", "crosses_alone"]
    assert not t.loc["C01", "crosses_alone"]
    assert t.loc["C01", "delta_raw"] == pytest.approx(-0.25)

def test_path_groups_ranks_by_effort():
    out = search({"C01": 3, "C04": 3, "C21": 3}, {"C01": 1, "C04": 3, "C21": 2}, TH, 0.0,
                 {"C01": 1, "C04": 4, "C21": 2}, direction=+1, max_moves=2)
    g = path_groups(out, +1)
    assert g["effort"].tolist() == [2, 3, 4]


def test_path_groups_reports_ties():
    w = {"C04": 3, "C21": 2, "C22": 2}
    out = search({"C04": 3, "C21": 3, "C22": 3}, w, TH, 0.0,
                 {"C04": 4, "C21": 2, "C22": 2}, direction=+1, max_moves=1)
    assert path_groups(out, +1).iloc[0]["tied"] == 2


def test_md_table_formats_floats_and_blanks():
    df = pd.DataFrame({"a": [1.23456], "b": [float("nan")]})
    assert md_table(df, digits=2) == ["| a | b |", "|---|---|", "| 1.23 |  |"]


def test_stability_counts_kept_winners():
    w = {"C04": 3, "C21": 2, "C22": 2}
    s = stability({"C04": 3, "C21": 3, "C22": 3}, w, TH, 0.0,
                  {"C04": 4, "C21": 2, "C22": 2}, +1)
    assert s["winners"].tolist() == [3, 3]
    assert s["baseline_winners_kept"].tolist() == ["2 of 2", "2 of 2"]