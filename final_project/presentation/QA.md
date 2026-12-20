# Team 14 · Four-person showcase rehearsal

Use the [current poster speaking guide](../poster/README.md) to choose one of four speaking parts. The actual poster has three columns; the roles follow its reading order. Everyone should understand the entire poster.

| Speaker | Poster sections | Main responsibility | Evidence |
|---|---|---|---|
| A | Left upper boxes and sample strip | Research question, motivation and data construction | pp. 3–5 |
| B | Left lower boxes and centre method box | Descriptive evidence, building-type gap and model design | pp. 6–8, 12 |
| C | Centre remaining boxes | Headline predictive gain, robustness and diagnostics | pp. 9, 13, 17 |
| D | Right column | Local geography, management, additional space and conclusion | pp. 10–11, 14–15, 17–18 |

## Questions to rotate among all four speakers

**Why is 1.12% worth discussing?** The gain is small relative to remaining error. Its paired interval excludes zero under fixed predictions. Waste access contributes most of the gain from services. A better predictor need not identify the benefit of moving a stop.

**Does 1.12% mean prices increase by 1.12%?** No. Divide the decrease in prediction error by the baseline error. A house price change would be a different outcome.

**Why keep the original M1–M5?** They show how the building comparison evolved. M3 mixes transit with waste access, so we also use a baseline that already contains MRT and top-floor terms. Both routes reach M5.

**Why cluster and split by address?** Clustering accounts for common residual conditions within a door when calculating uncertainty. Holding out a whole address avoids putting its sales in both training and testing. Nearby addresses may still share conditions.

**Why do the two interaction tests give different answers?** The grid test compares evening slopes across building classes (p < 0.001). M6 asks whether management changes the slopes of two waste measures (p = 0.176). Different predictors and controls answer different questions.

**What would make the management test stronger?** Verify disposal rooms, hours, fees and who handles waste. Only 430 high-rise sales lack a management organization. The sample offers limited overlap.

**What does 345 m mean?** At 30 ping, divide the M5 disclosure coefficient 0.048235 by the MRT coefficient 0.013972 and multiply by 100. A second model gives 292 m. Both compare fitted prices. Neither measures a buyer’s walking tolerance.

**What did you actually reproduce?** See [verification](../report/housing/TRACE.md#verification). R and Python agree on model metrics and joint tests. The survey of buyer decisions was never conducted, and refitting the grid requires local coordinates.

**Why are there 999 and 2,000 draws?** The first refits M5 by address for a ratio interval. The second reweights fixed held-out losses for the paired change in RMSE.

**What is the main limitation?** Current service locations may differ from historical access. Unmeasured renovations and street conditions can affect prices. We estimate associations in the observed sample, with incomplete 2026 coverage.

## Rehearsal

Use the speaking guide for a full rehearsal, then practice a 25-second condensed explanation per speaker and rotate the questions. A good answer includes one number, its unit, a limitation and the report page where it can be checked.
