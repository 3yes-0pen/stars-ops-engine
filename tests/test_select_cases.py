import pytest
from select_cases import boundary_distance, step_size

WEIGHTS = {"C01": 1, "C04": 3, "C21": 2, "C29": 5}

@pytest.mark.parametrize("raw, expected", [(3.74, 0.01), (3.60, 0.15), (3.75, 0.0), (3.50, 0.25)])
def test_boundary_distance(raw, expected):
    assert boundary_distance(raw) == pytest.approx(expected)

def test_step_size_with_keeps_improvement():
    stars = {"C01": 3, "C04": 4, "C21": 3, "C29": 4}
    assert step_size(stars, WEIGHTS, "with") == pytest.approx(1 / 11)

def test_step_size_without_drops_improvement():
    stars = {"C01": 3, "C04": 4, "C21": 3, "C29": 4}
    assert step_size(stars, WEIGHTS, "without") == pytest.approx(1 / 6)

def test_step_size_skips_unrated():
    stars = {"C01": float("nan"), "C04": 4, "C21": 3, "C29": 4}
    assert step_size(stars, WEIGHTS, "with") == pytest.approx(2 / 10)