from what_if import search

WEIGHTS = {"C01": 1, "C04": 3, "C21": 2}
EFFORT = {"C01": 1, "C04": 4, "C21": 2}
NO_REWARD = {"mean_p65": 99, "mean_p85": 99, "var_p30": 0, "var_p70": 0}
TH = {"with": NO_REWARD, "without": NO_REWARD}


def test_cheapest_crossing_move_wins():
    out = search({"C01": 3, "C04": 3, "C21": 3}, WEIGHTS, TH, 0.0, EFFORT, direction=+1, max_moves=2)
    best = out.iloc[0]
    assert best["moves"] == ("C21",)
    assert best["effort"] == 2
    assert best["rating"] == 3.5


def test_non_crossing_moves_are_excluded():
    out = search({"C01": 3, "C04": 3, "C21": 3}, WEIGHTS, TH, 0.0, EFFORT, direction=+1, max_moves=1)
    assert ("C01",) not in out["moves"].tolist()


def test_star_cap_respected():
    out = search({"C01": 5, "C04": 3, "C21": 3}, WEIGHTS, TH, 0.0, EFFORT, direction=+1, max_moves=2)
    assert all("C01" not in m for m in out["moves"])


def test_cushion_needs_both_runs_to_fall():
    stars = {"C01": 4, "C04": 4, "C29": 3}
    weights = {"C01": 1, "C04": 3, "C29": 5}
    effort = {"C01": 1, "C04": 4}
    out = search(stars, weights, TH, 0.0, effort, direction=-1, max_moves=1)
    assert out["moves"].tolist() == [("C04",)]