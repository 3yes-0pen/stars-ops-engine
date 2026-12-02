# Stars Quality Gap Ops Engine

The project has two halves. First, an engine that reproduces CMS's published 2027 Overall rating from published measure stars, validated against pass bars I froze before the first full run. That is the proof the numbers can be trusted ([results](outputs/backtest_2027.md)). Second, a what-if built on that engine: how close a contract is to a rating boundary, and what the smallest star moves are to cross it ([case study](outputs/case_study_2027.md)).

## The claim

A few terms first. CMS rates *contracts*, which is roughly a health plan. A contract's Overall rating starts as a score (for example 3.7368) that CMS rounds to the nearest half star, so **3.75 is the line between 3.5 and 4.0 stars**. The score is built from *measures*, which are individual quality checks such as a cancer screening rate. Each measure has a star from 1 to 5 and a *weight* that sets how much it counts. A *move* below means one measure changing by one star.

Given each contract's published measure stars, the engine reproduces CMS's published 2027 Overall rating exactly for **410 of 411 headline contracts (99.8%)**. It agrees on which side of the 4.0 line a contract falls for **411 of 411**. The pass bars were frozen in a preregistration (git tag `prereg-frozen`) before any full-population match rate was computed: exact match of at least 97% and 4.0 agreement of at least 98%.

What this shows: for 2027, the aggregation step reproduces CMS's published result. That means the weights, the reward factor, the CAI adjustment, the with/without-improvement-measures runs, the 4+ rule and the rounding. What it does not show: how CMS turns a measure's rate into a star. Published stars, including CAHPS-type and improvement-measure stars, are taken as given.

Data: the CMS 2027 Star Ratings data tables and the 2027 Technical Notes (09/30/2026 copy), pinned by SHA-256 hash in `docs/provenance.md`. The tested population is the 508 contracts with a numeric published Overall rating.

## Results

| Population | n | Exact | 4.0 agreement |
|---|---|---|---|
| **Headline** (no disaster flag, not Puerto Rico-only) | 411 | **410 (99.8%)** | 411 (100%) |
| Disaster-flagged (25% or more of members affected) | 92 | 92 (100%) | 92 (100%) |
| Puerto Rico-only, with the documented rule (D1) | 5 | 5 (100%) | 5 (100%) |
| All-in | 508 | 507 (99.8%) | 508 (100%) |

The one headline miss is H5141: my rating is 4.5, the published rating is 5.0, and I could not explain it from the public documents. It is logged as E15 in `docs/evidence_log.md`.

## What each rule adds

![Share of headline contracts reproduced exactly as each rule is added](outputs/ladder_2027.png)

The weighted mean of measure stars alone reproduces 275 of 411 (66.9%). The reward factor adds 61 contracts, the CAI adds 40, and running the rating with and without the two improvement measures and applying the 4+ rule adds the last 34.

## What the engine showed

**1. Two scores decide the 4-star line, not one.** CMS calculates a contract's rating twice, once counting two "improvement" measures and once leaving them out. If the version without them reaches 4 stars or more and the other is lower, CMS uses the version without them. Near the 3.75 line, that means the *higher* of the two scores is the one that counts.

- H5106 is published at 3.5. Its first score is 0.032 short of 3.75, but its other score is only 0.0132 short. A one-star gain on any of 15 process measures (measures of whether recommended care was delivered, such as screenings) closes that gap.
- H5496 is published at 4.0. Its first score is only 0.0161 above the line, which looks fragile. But it keeps 4.0 until both scores fall below 3.75, so its real room is 0.0579.

**2. Contracts hit by disasters needed no special handling.** When a disaster hits a contract's area, CMS lets it keep the better of its last two years' measure stars. Those adjusted stars are already in the published data, so my engine matched all 92 of these contracts without any extra rule.

**3. Puerto Rico-only contracts needed one extra rule, which I report as a change.** For contracts that operate only in Puerto Rico, CMS gives three medication-adherence measures a weight of zero (Technical Notes, p. 137). My first run didn't know this and matched 1 of 5 such contracts. With the rule applied it matched 5 of 5. I had committed to my pass bars in a preregistration before running anything, and the rule wasn't in it, so I show both results side by side in the backtest report and list the change as deviation D1 instead of folding it quietly into the headline.

**4. Which measure to move depends on a guess. How many moves it takes does not.** To ask "what is the cheapest way to cross the line," I needed an estimate of how hard each kind of measure is to improve. I used a 1-to-5 effort scale by measure type. It is my judgement, not data and not dollars. The answer to "which measure" depends on it: when I double the effort of the top choices, none of them stays cheapest (0 of 15 for H5106, 0 of 90 for H5496). What does not depend on it is the arithmetic:

- H5106 needs one move on one measure, because even the smallest one-star move is bigger than its 0.0132 gap.
- H5496 needs two moves worth at least 4 weight points together. In the version of its score that matters, each weight point is worth about 0.015 (1 out of 66 total points), so 4 points is 0.0606, which is more than its 0.0579 of room. No single measure that can be moved is worth more than 3 points, so one move can never do it.

## Case study

| Contract | Published | Question | Result |
|---|---|---|---|
| H5106 | 3.5 | What moves it to 4.0? | **One star on any of 15 process measures (effort 2) is enough.** |
| H5496 | 4.0 | What would drop it below 4.0? | **At least two moves carrying 4 or more weight together; no single move is enough. The cheapest tied set (90 combinations, effort 5) pairs a weight-1 process measure with a weight-3 intermediate-outcome measure.** |

Full tables, tied sets, a stability check and the proof lines are in [`outputs/case_study_2027.md`](outputs/case_study_2027.md). The two contracts were chosen by a rule frozen in `docs/case_study_spec.md`: the contracts closest to the 3.75 boundary on each side. They are the two contracts closest to 3.75 on the run CMS used, not typical ones. For H5496 that run is not the binding one: its real room is wider, as finding 1 shows.

This is a retrospective sensitivity analysis. The 2027 ratings use 2025 HEDIS data and spring 2026 CAHPS, so actions taken now affect 2028 and later ratings.

## Limitations

- **The engine takes published stars as given.** A separate first-pass check (src/layer0.py, report in docs/diagnose_layer0_2027.txt) recomputed stars from published scores and cut points. For measures that are not CAHPS-type, 99.2% of rows match (16,601 of 16,736). 127 of the 135 mismatches are in disaster-flagged contracts, which is consistent with CMS keeping the better of two years, but I did not test that mechanism. CAHPS-type stars match 87.4% because they follow percentile and significance rules I do not model.
- **Effort is assumed.** It is a relative 1-to-5 scale by measure category, with sourced rationales in `data/reference/effort_assumptions.csv`. It is not a cost.
- **Everything else is held fixed in a what-if.** That means every other measure's star, the improvement stars (C29, D04), the reward-factor thresholds and the contract's CAI category. Improvement stars would probably move in the same direction as other measures, so the size of any change is likely understated.
- **One year and contract level only.** I tested 2027, and the rules were written from the 2027 Technical Notes; the one rule change after seeing backtest results is D1. There is no member-level targeting.
- **The disaster hold-harmless for new measures is not applied.** It affects only contracts with 25% or more of members affected, which are outside the headline.
- **One unexplained miss** (H5141), and CMS itself says exact replication is not possible (Technical Notes p. 24).
- **Two case studies** is an illustration, not a sample.

The full list of choices and what is left out on purpose is in `docs/assumptions.md`.

## Evidence chain

| File | What it holds |
|---|---|
| `docs/preregistration.md` | The question, population, pass bars and case-study rule, frozen before the first full run |
| `outputs/backtest_2027.md` | Backtest results, stage ladder and every miss |
| `docs/deviations.md` | Everything changed after the freeze (D1 to D3) |
| `docs/assumptions.md` | Choices that change a number, plus what is not modeled on purpose |
| `docs/evidence_log.md` | Each claim with its source page or data check and a status |
| `docs/case_study_spec.md` | The case-study design, written before any case-study code |
| `outputs/case_selection_2027.md` | How the two contracts were picked |
| docs/diagnose_layer0_2027.txt | Where stars recomputed from scores and cut points disagree with published stars, and why published stars are taken as given |

## Reproduce

Tested from a fresh clone with Python 3.11 on macOS. The CMS source files are not in the repository: `docs/provenance.md` lists each file's source URL and SHA-256 hash. You only need the 2027 data tables ZIP to rebuild everything below.

**1. Clone and install**

```
git clone https://github.com/3yes-0pen/stars-ops-engine.git
cd stars-ops-engine
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**2. Get the 2027 data tables.** Download the ZIP, check it is the same file I used, and unzip it in place:

```
mkdir -p raw/data_tables/2027
curl -L -o raw/data_tables/2027/2027-star-ratings-data-tables-oct-8-2026.zip "https://www.cms.gov/files/zip/2027-star-ratings-data-tables-oct-8-2026.zip"
shasum -a 256 raw/data_tables/2027/2027-star-ratings-data-tables-oct-8-2026.zip
unzip -q raw/data_tables/2027/2027-star-ratings-data-tables-oct-8-2026.zip -d raw/data_tables/2027
```

The hash should be `2704032d3f72e71a763aac075a8449e382ca07834417b1da53995b70d54e9967`. This download matched on 2 December 2026. If the link has moved, find the file on CMS's Star Ratings data page; if the hash differs, CMS has replaced the file.

**3. Build the data and run the tests**

```
python src/ingest.py 2027
pytest -q
```

Expect `72 passed`. Before step 2 the same command gives 69 passed and 3 skipped; the skipped tests need the data that `ingest.py` builds.

**4. Regenerate the results**

```
python src/backtest.py
python src/select_cases.py
python src/report.py
python src/make_figure.py
git status -sb
```

`git status` should show no changed files: every committed output is regenerated exactly. (Checked from a fresh clone.)

If CMS has moved or replaced a file, the hash still tells you whether a copy you find elsewhere is the same file. It cannot recover a file that is gone.

## What's where

| Path | What it is |
|---|---|
| `src/ingest.py` | Builds `data/interim/` from the raw CMS CSVs and runs integrity checks |
| `src/loader.py`, `src/engine.py` | The engine. `loader.py` reads the reference tables and contract data; `engine.py` computes the Overall rating |
| `src/backtest.py` | The evaluation: engine versus published rating, writes `outputs/backtest_2027.md` |
| `src/select_cases.py`, `src/what_if.py`, `src/report.py` | The case study: pick the contracts, search the star moves, write `outputs/case_study_2027.md` |
| `src/make_figure.py` | Draws the ladder figure from the backtest report |
| `src/layer0.py`, `src/diagnose_layer0.py` | First-pass check: recompute measure stars from scores and cut points and explain where they disagree with published stars (`docs/diagnose_layer0_2027.txt`). Not needed to reproduce the results |
| `src/population.py`, `src/profile_raw.py` | Early exploration: population counts and a profile of the raw files. Not needed to reproduce the results |
| `data/reference/` | Weights, thresholds, CAI values and effort assumptions, keyed by hand from the Technical Notes |
| `docs/` | The evidence trail (see Evidence chain above) |
| `outputs/` | Generated reports and the figure |
| `tests/` | The test suite |
| `raw/`, `data/interim/` | Not in the repository; rebuilt by the steps above |
