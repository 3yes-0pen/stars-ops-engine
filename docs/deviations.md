# Deviations from the frozen preregistration
The preregistration (tag `prereg-frozen`) stays unchanged. Anything added after the first full run is logged here, with results reported beside the preregistered numbers.

| ID | Date | What changed | Why | Effect |
|---|---|---|---|---|
| D1 | 2026-11-27 | Puerto Rico-only contracts: adherence measures D08-D10 weight set to zero (all-in only). | Documented rule (Tech Notes p. 137), verified in T11 on 2026-11-23, before the first backtest. The first run missed 4 of 5 PR-only contracts, all with published rating higher than mine. Literal reading chosen before running: weight 0, measures still counted in n. | PR-only exact match 1 to 5 of 5; all-in exact match 503 to 507 of 508; all-in 4.0 agreement 508 of 508. Headline unchanged (PR-only contracts are excluded from it). |
| D2 | 2026-11-28 | Case study spec: two limitations added to "What it cannot tell you" (timing; improvement stars held fixed). | Found while researching effort assumptions. | No change to selection rule, picks or code. |