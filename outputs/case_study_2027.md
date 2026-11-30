# Case study 2027: two contracts chosen by the frozen rule

## H5106 | published 3.5 | reproduced 3.5 (matches published: yes) | move up

### Baseline

Crossing raw 3.7368, 0.0132 below 3.75. With run 3.7180, without run 3.7368; today's rating comes from the with run. At the 3.75 line the rating is 4.0 if either run reaches 3.75 (4+ rule), so the larger run decides.

### Lever table (top 10)

| measure | star | rate | weight | effort | delta_raw | delta_per_effort | crosses_alone |
|---|---|---|---|---|---|---|---|
| C01 | 4 | 77 | 1 | 2 | 0.0147 | 0.0074 | True |
| C02 | 3 | 70 | 1 | 2 | 0.0147 | 0.0074 | True |
| C03 | 3 | 65 | 1 | 2 | 0.0147 | 0.0074 | True |
| C06 | 1 | 43 | 1 | 2 | 0.0147 | 0.0074 | True |
| C10 | 2 | 40 | 1 | 2 | 0.0147 | 0.0074 | True |
| C11 | 2 | 71 | 1 | 2 | 0.0147 | 0.0074 | True |
| C13 | 2 | 60 | 1 | 2 | 0.0147 | 0.0074 | True |
| C15 | 1 | 49 | 1 | 2 | 0.0147 | 0.0074 | True |
| C16 | 4 | 47 | 1 | 2 | 0.0147 | 0.0074 | True |
| C18 | 4 | 89 | 1 | 2 | 0.0147 | 0.0074 | True |

### Cheapest path

| effort | n_moves | tied | best_raw | example |
|---|---|---|---|---|
| 2 | 1 | 15 | 3.7515 | C01 |
| 3 | 1 | 6 | 3.7809 | C12 |
| 4 | 1 | 9 | 3.7809 | C04 |

Tied at the top: 15 combinations drawing on 15 measures (15 Process Measure). Examples: C01; C02; C03.

Proof: re-running C01 through overall() moves the rating 3.5 to 4.0 (run chosen: without; with raw 3.7308, without raw 3.7515).

### Stability

| scenario | winners | example | baseline_winners_kept |
|---|---|---|---|
| all effort equal | 30 | C01 | 15 of 15 |
| winner measures' effort doubled | 6 | C12 | 0 of 15 |

### Held fixed and not modeled

- Held fixed: reward-factor thresholds, the contract's CAI category, every other measure's star, and the improvement stars (C29, D04). Improvement stars would probably move in the same direction as the other measures, so the size of any change is likely understated.
- Levers excluded: C29 and D04 (a star but no published rate), D02 and D03 (dropped by the engine; C27 and C28 count instead), unrated measures, and any move outside 1 to 5 stars.
- Effort units (1 to 5, by measure category) are an assumption, not data and not dollars. See data/reference/effort_assumptions.csv.
- How large a rate change a star step requires is not modeled. Rates are as published; for some measures, such as readmissions, lower is better.
- Timing: the 2027 ratings use 2025 HEDIS data and spring 2026 CAHPS, so this is a retrospective sensitivity analysis. Actions taken now affect 2028 and later ratings.
- Year: 2027 only. No member-level targeting.
- These two contracts were chosen by the frozen rule in docs/case_study_spec.md: the closest to 3.75 on each side. They are the most boundary-sensitive contracts, not typical ones.

## H5496 | published 4.0 | reproduced 4.0 (matches published: yes) | cushion

### Baseline

Crossing raw 3.8079, 0.0579 above 3.75. With run 3.7661, without run 3.8079; today's rating comes from the with run. At the 3.75 line the rating is 4.0 if either run reaches 3.75 (4+ rule), so the larger run decides.

### Lever table (top 10)

| measure | star | rate | weight | effort | delta_raw | delta_per_effort | crosses_alone |
|---|---|---|---|---|---|---|---|
| C12 | 5 | 96 | 3 | 3 | -0.0455 | -0.0152 | False |
| C14 | 5 | 99 | 3 | 3 | -0.0455 | -0.0152 | False |
| D08 | 4 | 92 | 3 | 3 | -0.0455 | -0.0152 | False |
| D09 | 5 | 93 | 3 | 3 | -0.0455 | -0.0152 | False |
| D10 | 4 | 91 | 3 | 3 | -0.0455 | -0.0152 | False |
| C04 | 4 | 73 | 3 | 4 | -0.0455 | -0.0114 | False |
| C17 | 5 | 4 | 3 | 4 | -0.0455 | -0.0114 | False |
| C30 | 5 | 100 | 2 | 3 | -0.0303 | -0.0101 | False |
| C31 | 5 | 100 | 2 | 3 | -0.0303 | -0.0101 | False |
| C32 | 4 | 98 | 2 | 3 | -0.0303 | -0.0101 | False |

### Cheapest path

| n_moves | effort | tied | best_raw | example |
|---|---|---|---|---|
| 2 | 5 | 90 | 3.7473 | C01, C12 |
| 2 | 6 | 72 | 3.7473 | C12, C14 |
| 2 | 7 | 63 | 3.7473 | C04, C12 |

Tied at the top: 90 combinations drawing on 23 measures (18 Process Measure, 5 Intermediate Outcome Measure). Examples: C01, C12; C01, C14; C01, D08.

Proof: re-running C01, C12 through overall() moves the rating 4.0 to 3.5 (run chosen: with; with raw 3.7134, without raw 3.7473).

### Stability

| scenario | winners | example | baseline_winners_kept |
|---|---|---|---|
| all effort equal | 246 | C01, C04 | 90 of 90 |
| winner measures' effort doubled | 6 | C30, C31 | 0 of 90 |

### Held fixed and not modeled

- Held fixed: reward-factor thresholds, the contract's CAI category, every other measure's star, and the improvement stars (C29, D04). Improvement stars would probably move in the same direction as the other measures, so the size of any change is likely understated.
- Levers excluded: C29 and D04 (a star but no published rate), D02 and D03 (dropped by the engine; C27 and C28 count instead), unrated measures, and any move outside 1 to 5 stars.
- Effort units (1 to 5, by measure category) are an assumption, not data and not dollars. See data/reference/effort_assumptions.csv.
- How large a rate change a star step requires is not modeled. Rates are as published; for some measures, such as readmissions, lower is better.
- Timing: the 2027 ratings use 2025 HEDIS data and spring 2026 CAHPS, so this is a retrospective sensitivity analysis. Actions taken now affect 2028 and later ratings.
- Year: 2027 only. No member-level targeting.
- These two contracts were chosen by the frozen rule in docs/case_study_spec.md: the closest to 3.75 on each side. They are the most boundary-sensitive contracts, not typical ones.

