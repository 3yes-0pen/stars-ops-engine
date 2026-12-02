# Roadmap
 
What I would add next, in the order I would do it. None of this is built yet.
 
**Rule for every item:** state the pass bar before running anything, and log anything changed afterward in `docs/deviations.md`. The v1 result is only worth trusting because it followed that rule.
 
## 1. Backtest a second year
 
Run the same engine on 2026 and report the result against bars frozen first.
 
- Why first: the rules were written from the 2027 Technical Notes and tested on 2027 only. A second year is the first out-of-sample test, and it is the main thing the v1 claim cannot show.
- Work: key that year's weights, thresholds and CAI tables from its Technical Notes (differences are listed in `docs/rules_by_year.md`), freeze the bars in a new tagged preregistration, then run.
- The 2025 and 2026 data tables and Technical Notes are already pinned in `docs/provenance.md`.
- Also test the disaster mechanism that `docs/diagnose_layer0_2027.txt` leaves open: 127 of the 135 star mismatches are in disaster-flagged contracts, and the better-of-two-years explanation needs the prior year's data.
## 2. More case studies
 
- Choose contracts by a rule written before looking at any results, as `docs/case_study_spec.md` does for the first two.
- The v1 rule measures distance to 3.75 on the run CMS chose. For H5496 that is not the binding run: its real room is 0.0579, wider than the +0.0161 the rule saw, so a rule based on the larger run would pick a different contract on the above side. Write that version of the rule and compare.
- The first two are the closest to the boundary, not typical. Add at least one contract far from a boundary and one in a different rating band.
## 3. Trends and drift
 
Depends on item 1. The question has to be settled first; candidates:
 
- Does the engine's match rate hold from year to year?
- How far do contracts' Overall scores move between years, and how much of that is a rule change rather than performance?
- Do cut points move enough to change which measures are cheapest to improve?
## 4. Interactive app
 
A small web app, built after items 1 and 2 are settled.
 
- First version: pick a contract; see its baseline, the lever table, the cheapest path with its tied set, and the limitations. Every contract shows whether the engine matches the published rating. Data comes from a committed derived file, not a live rebuild.
- Later version: enter your own contract's measure stars. That needs input checks (all rated measures present, CAI category chosen) and has no published rating to compare against, so it must say it is unvalidated for that input.
## 5. Documentation
 
- A short rating-flow explainer in my own words: how a rate becomes a measure star, and how measure stars become the Overall rating.
## Known open items
 
- H5141, the one unexplained miss (E15 in `docs/evidence_log.md`).
- Cut points are not modeled in the engine; published stars are taken as given.
- Add a test that what-if levers never include unrated measures.
## Not planned with public data
 
Member-level targeting (which members, populations or measures to act on first). CMS publishes contract-level results only; member-level data is not public. The engine answers "which measures move this contract's rating" and cannot answer "which members".