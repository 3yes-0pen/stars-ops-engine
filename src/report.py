import pandas as pd
import engine as E
import loader as L
from what_if import levers, load_effort, search

BOUNDARY = 3.75   # the 3.5 / 4.0 line; the case study demonstrates this boundary only


def crossing_raw(res):
    """Raw score that decides the 3.75 boundary: the larger of the two runs (4+ rule, Tech Notes p. 15)."""
    return max(res["with"]["raw"], res["without"]["raw"])


def baseline(stars, weights, thresholds, cai, published):
    res = E.overall(stars, weights, thresholds, cai)
    cr = crossing_raw(res)
    return {"published": float(published), "reproduced": res["rating"], "chosen": res["chosen"],
            "with_raw": res["with"]["raw"], "without_raw": res["without"]["raw"],
            "crossing_raw": cr, "distance": cr - BOUNDARY}


def load_rates(cid):
    f = pd.read_parquet(L.INTERIM / "fact_measure_2027.parquet",
                        columns=["contract_id", "measure_code", "score"])
    g = f[f["contract_id"] == cid]
    return dict(zip(g["measure_code"], g["score"]))


def lever_table(stars, rates, weights, thresholds, cai, effort, direction):
    base = E.overall(stars, weights, thresholds, cai)
    base_cr = crossing_raw(base)
    rows = []
    for code in levers(stars, effort, direction):
        res = E.overall({**stars, code: stars[code] + direction}, weights, thresholds, cai)
        delta = crossing_raw(res) - base_cr
        crossed = res["rating"] > base["rating"] if direction > 0 else res["rating"] < base["rating"]
        rows.append({"measure": code, "star": stars[code], "rate": rates.get(code),
                     "weight": weights[code], "effort": effort[code],
                     "delta_raw": delta, "delta_per_effort": delta / effort[code],
                     "crosses_alone": crossed})
    out = pd.DataFrame(rows)
    if direction > 0:
        out = out.sort_values(["crosses_alone", "effort", "delta_raw"],
                              ascending=[False, True, False], kind="stable")
    else:
        out = out.sort_values("delta_per_effort", key=lambda s: s.abs(),
                              ascending=False, kind="stable")
    return out.reset_index(drop=True)


def _key(direction):
    return ["effort", "n_moves"] if direction > 0 else ["n_moves", "effort"]


def path_groups(out, direction, top=3):
    """First `top` ranking groups from search(): how many combinations tie at each level."""
    g = (out.groupby(_key(direction), sort=False)
            .agg(tied=("moves", "size"), best_raw=("raw", "max"), example=("moves", "first"))
            .reset_index())
    return g.head(top)


def winner_set(out, direction):
    """All combinations tied at the top ranking key."""
    if out.empty:
        return set()
    k = _key(direction)
    top = out.iloc[0]
    mask = (out[k[0]] == top[k[0]]) & (out[k[1]] == top[k[1]])
    return set(out.loc[mask, "moves"])


def proof(stars, weights, thresholds, cai, moves, direction):
    """Re-run a combination through overall(): the proof line."""
    moved = {**stars, **{c: stars[c] + direction for c in moves}}
    before = E.overall(stars, weights, thresholds, cai)
    after = E.overall(moved, weights, thresholds, cai)
    return {"moves": moves, "before_rating": before["rating"], "after_rating": after["rating"],
            "after_chosen": after["chosen"], "after_with_raw": after["with"]["raw"],
            "after_without_raw": after["without"]["raw"]}


def stability(stars, weights, thresholds, cai, effort, direction):
    """Two scenarios fixed in the spec: all effort equal; winners' effort doubled."""
    base = winner_set(search(stars, weights, thresholds, cai, effort, direction), direction)
    members = {c for moves in base for c in moves}
    scenarios = {"all effort equal": {c: 1 for c in effort},
                 "winner measures' effort doubled": {c: (2 * e if c in members else e)
                                                     for c, e in effort.items()}}
    rows = []
    for name, eff in scenarios.items():
        w = winner_set(search(stars, weights, thresholds, cai, eff, direction), direction)
        rows.append({"scenario": name, "winners": len(w),
                     "example": sorted(w)[0] if w else None,
                     "baseline_winners_kept": f"{len(w & base)} of {len(base)}"})
    return pd.DataFrame(rows)


OUT = L.ROOT / "outputs" / "case_study_2027.md"
PICKS = (("H5106", +1), ("H5496", -1))   # from outputs/case_selection_2027.md


def md_table(df, digits=4):
    cols = list(df.columns)
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, float):
                v = "" if pd.isna(v) else f"{v:.{digits}f}"
            cells.append(str(v))
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def footer():
    return ["### Held fixed and not modeled", "",
            "- Held fixed: reward-factor thresholds, the contract's CAI category, every other measure's star, and the improvement stars (C29, D04). Improvement stars would probably move in the same direction as the other measures, so the size of any change is likely understated.",
            "- Levers excluded: C29 and D04 (a star but no published rate), D02 and D03 (dropped by the engine; C27 and C28 count instead), unrated measures, and any move outside 1 to 5 stars.",
            "- Effort units (1 to 5, by measure category) are an assumption, not data and not dollars. See data/reference/effort_assumptions.csv.",
            "- How large a rate change a star step requires is not modeled. Rates are as published; for some measures, such as readmissions, lower is better.",
            "- Timing: the 2027 ratings use 2025 HEDIS data and spring 2026 CAHPS, so this is a retrospective sensitivity analysis. Actions taken now affect 2028 and later ratings.",
            "- Year: 2027 only. No member-level targeting.",
            "- These two contracts were chosen by the frozen rule in docs/case_study_spec.md: the closest to 3.75 on each side. They are the most boundary-sensitive contracts, not typical ones.",
            ""]


def render(cid, direction, contracts, stars, weights, thresholds, effort):
    cai = E.cai_value(contracts.loc[cid, "fac_overall"])
    s = stars[cid]
    b = baseline(s, weights, thresholds, cai, contracts.loc[cid, "overall"])
    lt = lever_table(s, load_rates(cid), weights, thresholds, cai, effort, direction)
    out = search(s, weights, thresholds, cai, effort, direction)
    stab = stability(s, weights, thresholds, cai, effort, direction)

    side = "below" if b["distance"] < 0 else "above"
    matches = "yes" if b["published"] == b["reproduced"] else "NO"
    kind = "move up" if direction > 0 else "cushion"
    lines = [f"## {cid} | published {b['published']} | reproduced {b['reproduced']} "
             f"(matches published: {matches}) | {kind}", "",
             "### Baseline", "",
             f"Crossing raw {b['crossing_raw']:.4f}, {abs(b['distance']):.4f} {side} 3.75. "
             f"With run {b['with_raw']:.4f}, without run {b['without_raw']:.4f}; today's rating comes "
             f"from the {b['chosen']} run. At the 3.75 line the rating is 4.0 if either run reaches "
             f"3.75 (4+ rule), so the larger run decides.", "",
             "### Lever table (top 10)", ""]
    cols = ["measure", "star", "rate", "weight", "effort", "delta_raw", "delta_per_effort", "crosses_alone"]
    t = lt.head(10)[cols].copy()
    t["star"] = t["star"].astype(int)
    t["rate"] = t["rate"].map(lambda x: "" if pd.isna(x) else f"{x:g}")
    lines += md_table(t) + ["", "### Cheapest path", ""]
    if out.empty:
        lines += ["No combination of at most 3 moves changes the rating.", ""]
    else:
        g = path_groups(out, direction).copy()
        g["example"] = g["example"].map(", ".join)
        lines += md_table(g)
        win = sorted(winner_set(out, direction))
        cats = load_categories()
        members = sorted({c for m in win for c in m})
        counts = {}
        for c in members:
            counts[cats[c]] = counts.get(cats[c], 0) + 1
        mix = ", ".join(f"{n} {k}" for k, n in counts.items())
        lines += ["", f"Tied at the top: {len(win)} combinations drawing on {len(members)} measures ({mix}). "
            "Examples: " + "; ".join(", ".join(m) for m in win[:3]) + ".", ""]
        p = proof(s, weights, thresholds, cai, win[0], direction)
        lines += [f"Proof: re-running {', '.join(p['moves'])} through overall() moves the rating "
                  f"{p['before_rating']} to {p['after_rating']} (run chosen: {p['after_chosen']}; "
                  f"with raw {p['after_with_raw']:.4f}, without raw {p['after_without_raw']:.4f}).", ""]

    stab["example"] = stab["example"].map(lambda m: ", ".join(m) if m else "")
    lines += ["### Stability", ""] + md_table(stab) + [""]
    return lines + footer()


def main():
    contracts = L.load_contracts()
    stars, weights, thresholds = L.load_stars(), L.load_weights(), L.load_thresholds()
    effort = load_effort()
    parts = ["# Case study 2027: two contracts chosen by the frozen rule", ""]
    for cid, direction in PICKS:
        parts += render(cid, direction, contracts, stars, weights, thresholds, effort)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(parts) + "\n")
    print("wrote", OUT)

def load_categories():
    w = pd.read_csv(L.REFERENCE / "weights_2027.csv")
    return dict(zip(w["measure_code"], w["weight_category"]))


if __name__ == "__main__":
    main()