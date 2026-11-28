import pandas as pd
import engine as E
import loader as L
OUT = L.ROOT / "outputs" / "case_selection_2027.md"

def boundary_distance(raw):
    """Distance from raw to the nearest .25 / .75 boundary."""
    d = (raw - 0.25) % 0.5
    return min(d, 0.5 - d)

def step_size(stars_c, weights, chosen):
    """min weight / total weight over the rated measures in the chosen run."""
    drop = set(E.SHARED_DROPPED)
    if chosen == "without":
        drop |= set(E.IMPROVEMENT)
    w = [weights[m] for m, s in stars_c.items() if m not in drop and not pd.isna(s)]
    return min(w) / sum(w)

def main():
    contracts = L.load_contracts()
    stars, weights, thresholds = L.load_stars(), L.load_weights(), L.load_thresholds()
    results = L.run_all(contracts, stars, weights, thresholds, contracts.index)
    d = results.join(contracts[["overall", "headline"]])

    d = d[d["headline"] & (d["rating"] == d["overall"])].copy()      # headline and reproduced exactly
    d["step"] = [step_size(stars[c], weights, d.at[c, "chosen"]) for c in d.index]
    d["dist"] = d["raw"].map(boundary_distance)
    d["gap"] = d["raw"] - 3.75

    near = d["gap"].abs() <= 0.2                                     # relevance
    robust = d["dist"] >= d["step"]                                  # robustness
    q = d[near & robust].copy()
    q = q.reindex(q["gap"].abs().sort_values().index)                # closest to 3.75 first

    below, above = q[q["gap"] < 0], q[q["gap"] >= 0]
    if len(below) and len(above):
        picks = pd.concat([below.head(1), above.head(1)])
    else:
        picks = q.head(2)

    lines = ["# Case selection 2027", "",
             "Rule and interpretation: docs/case_study_spec.md (fixed before this ran).", "",
             "## Funnel", "",
             f"- Headline contracts reproduced exactly: {len(d)}",
             f"- Within 0.2 of 3.75 (relevance): {int(near.sum())}",
             f"- At least one star step from a rounding boundary (robustness): {int(robust.sum())}",
             f"- Both (qualifying): {len(q)}", "",
             "## Qualifying contracts (closest to 3.75 first)", "",
             "| Contract | Raw | Gap to 3.75 | Distance to boundary | Star step | Run chosen | Rating |",
             "|---|---|---|---|---|---|---|"]
    for cid, r in q.iterrows():
        lines.append(f"| {cid} | {r['raw']:.4f} | {r['gap']:+.4f} | {r['dist']:.4f} | "
                     f"{r['step']:.4f} | {r['chosen']} | {r['rating']} |")
    lines += ["", "## Picks (picking rule in the spec)", ""]
    if picks.empty:
        lines.append("No contract qualifies. Stop and report (spec, picking rule).")
    for cid, r in picks.iterrows():
        side = "below" if r["gap"] < 0 else "above"
        lines.append(f"- {cid}: raw {r['raw']:.4f}, {abs(r['gap']):.4f} {side} 3.75, rating {r['rating']}")

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    print("wrote", OUT)
    
if __name__ == "__main__":
    main()