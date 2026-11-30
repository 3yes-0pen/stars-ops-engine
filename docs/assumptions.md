# Assumptions register
Add a row when a choice changes a number. Facts go in evidence_log.md.

| ID | Assumption | Why (what the document says or doesn't) | If wrong | Status |
|---|---|---|---|---|
| A1 | In Tables 8–9 I key only the "With new measures" rows. | The "Without" run is used only for the disaster hold-harmless (Tech Notes p. 9), and those contracts are outside the headline. | The all-in run for disaster contracts would lack its thresholds. Observed: 92 of 92 flagged contracts matched without it, so the backtest is unaffected. | Accepted scope decision. |
| A2 | Disaster-affected = 25 or more on either disaster column, for every data source. | Policy pp. 8–9 uses 25% but handles CAHPS, HOS and HEDIS slightly differently. | Contracts land in the headline or the excluded group wrongly, so n = 411 shifts. | Accepted simplification. The all-in results reported beside the headline cover this. |
| A3 | CAHPS-type measures (C03, C21–C26, D05, D06) are taken as published and not recomputed. | They use percentile and significance rules, not cut points (E4: 87.4% match). | The backtest is unaffected, since it uses published stars. Case studies and the cut-point sensitivity would be wrong about how those measures respond. | Accepted. Verify the list against Attachment K. |
| A4 | The CAI added to a contract's overall rating is the Table 12 value for its published final category (`fac_overall`), and the same value is used in both the with- and without-improvement runs. | p. 17 says CAI adjustments "are performed both with and without the improvement measures included," but Table 12 (p. 19) prints one value per final category, and p. 18 says the value is the same for all contracts in a category. The CAI file has one category per contract and no with/without values. | If CMS applied a different value in the without run, that run is off by the difference between the two values. Because the 4+ rule (p. 15) compares the runs, a contract near a boundary could end up on the wrong run. | Accepted. The data can't test it; backtest misses near the boundary will show whether it matters. |
| A5 | Raw scores above 5.0 are rounded with the same half-star rule, with no cap. | Table 22 (p. 24) defines ratings only up to 5.0 and the Tech Notes give no rule above it. | None in the headline: the 3 contracts above 5.0 round to 5.0 either way. A case study that reports distance from a boundary could differ. | Accepted. |
| A6 | For Puerto Rico-only contracts the adherence weights are set to zero but the measures stay in the count n used by the variance. | The footnote says the weight is set to zero (p. 137) and does not say whether the measures are dropped. | The variance, and so the reward-factor band, could differ for the 5 PR-only contracts. | Accepted, literal reading. D1 closed all four PR-only misses (5 of 5), so no sensitivity run was needed. |

## Not modeled (by design)

Things the engine leaves out on purpose. They do not change a number it computes, so they are not register rows. Where an A-row already covers one, the last column points to it.

| Element | What the engine does | Why | See |
|---|---|---|---|
| Measure cut points (rate to star) | Uses the published star. Rates are context only. | The model moves stars, not rates. How large a rate change a star step needs is not modeled; effort units are the stand-in. | Case-study footer |
| CAHPS scoring | Taken as published. | Percentile and significance rules, not cut points. | A3, E4 |
| Disaster better-of rule (higher of 2026 or 2027 measure star, p. 9) | Inherited through the published stars. | The engine starts from published stars. Contracts with 25% or more affected are outside the headline and both case studies. | A1, A2 |
| New-measures hold-harmless (p. 9) | Not applied. The Tables 8–9 "Without" rows are not keyed. This is a different run from the without-improvement-measures run in the 4+ rule. | Applies only to contracts with 25% or more affected. 92 of 92 flagged contracts still match. | A1 |
| Minimum rated measures (Tables 6–7, pp. 13–14) | Not part of the what-if. | Both picks have a published rating, so they meet the minimums. A one-star move on a rated measure cannot change the count of rated measures, and improvement measures are not counted. | none |
| CAI category assignment (Tables 10–12, pp. 18–19; PR model, Attachment O) | Published final category used and held fixed. | CMS assigns it from the contract's LIS/DE and disability percentages (for Puerto Rico-only contracts, from DE percentage). None of these use measure stars, and the Table 12 values are fixed for the year. | A4 |
| Puerto Rico treatment | One treatment (D1). PR-only contracts reproduce 5 of 5. | No alternative run needed. | A6, D1 |
| Other years, member-level targeting | Out of scope. 2027 only. | Scope. | Case-study spec |