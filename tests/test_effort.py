import pandas as pd
from loader import REFERENCE

def test_effort_covers_lever_categories_and_is_in_range():
    weights = pd.read_csv(REFERENCE / "weights_2027.csv")
    effort = pd.read_csv(REFERENCE / "effort_assumptions.csv")
    lever_categories = set(weights["weight_category"]) - {"Improvement Measure"}
    assert set(effort["weight_category"]) == lever_categories
    assert effort["effort_units"].between(1, 5).all()
    assert effort["rationale"].notna().all()

def test_effort_is_not_just_the_weights():
    weights = pd.read_csv(REFERENCE / "weights_2027.csv").drop_duplicates("weight_category")
    effort = pd.read_csv(REFERENCE / "effort_assumptions.csv")
    merged = weights.merge(effort, on="weight_category")
    assert (merged["weight"] / merged["effort_units"]).nunique() > 1