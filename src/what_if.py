from itertools import combinations
import pandas as pd
import engine as E
import loader as L


def load_effort():
    """Measure code -> effort units, via the weight category (assumption file)."""
    w = pd.read_csv(L.REFERENCE / "weights_2027.csv")[["measure_code", "weight_category"]]
    e = pd.read_csv(L.REFERENCE / "effort_assumptions.csv")[["weight_category", "effort_units"]]
    m = w.merge(e, on="weight_category")   # inner join: improvement measures have no row, so they drop out
    return dict(zip(m["measure_code"], m["effort_units"]))


def levers(stars, effort, direction):
    """Measures that can move one star in `direction`: rated, has effort, not dropped, stays in 1-5."""
    out = []
    for code, star in stars.items():
        if pd.isna(star) or code in E.SHARED_DROPPED or code not in effort:
            continue
        if 1 <= star + direction <= 5:
            out.append(code)
    return sorted(out)


def search(stars, weights, thresholds, cai, effort, direction, max_moves=3):
    """Every combination of up to max_moves one-star moves that changes the rating in `direction`."""
    base = E.overall(stars, weights, thresholds, cai)["rating"]
    rows = []
    for k in range(1, max_moves + 1):
        for combo in combinations(levers(stars, effort, direction), k):
            moved = {**stars, **{c: stars[c] + direction for c in combo}}
            res = E.overall(moved, weights, thresholds, cai)
            crossed = res["rating"] > base if direction > 0 else res["rating"] < base
            if crossed:
                rows.append({"moves": combo, "n_moves": k,
                             "effort": sum(effort[c] for c in combo),
                             "raw": max(res["with"]["raw"], res["without"]["raw"]),
                             "rating": res["rating"]})
    cols = ["moves", "n_moves", "effort", "raw", "rating"]
    if not rows:
        return pd.DataFrame(columns=cols)
    out = pd.DataFrame(rows, columns=cols)
    if direction > 0:
        out = out.sort_values(["effort", "n_moves", "raw"], ascending=[True, True, False])
    else:
        out = out.sort_values(["n_moves", "effort", "raw"], ascending=[True, True, True])
    return out.reset_index(drop=True)


def main():
    contracts = L.load_contracts()
    stars, weights, thresholds = L.load_stars(), L.load_weights(), L.load_thresholds()
    effort = load_effort()
    for cid, direction in (("H5106", +1), ("H5496", -1)):
        cai = E.cai_value(contracts.loc[cid, "fac_overall"])
        out = search(stars[cid], weights, thresholds, cai, effort, direction=direction)
        print("\n==", cid, "direction", direction, "|", len(out), "crossing combinations")
        print(out.head(5).to_string())
        if out.empty:
            continue
        c = out.iloc[0]["moves"]
        moved = {**stars[cid], **{m: stars[cid][m] + direction for m in c}}
        before = E.overall(stars[cid], weights, thresholds, cai)
        after = E.overall(moved, weights, thresholds, cai)
        for name, r in (("before", before), ("after", after)):
            print(name, "chosen", r["chosen"], "rating", r["rating"], "raw", round(r["raw"], 6),
                  "| with raw", round(r["with"]["raw"], 6), "r", r["with"]["r"],
                  "| without raw", round(r["without"]["raw"], 6), "r", r["without"]["r"])


if __name__ == "__main__":
    main()