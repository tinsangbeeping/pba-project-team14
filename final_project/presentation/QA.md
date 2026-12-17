# Team 14 · Four-person showcase rehearsal

Use the three-column research poster: left (question, data and descriptive evidence), centre (method, prediction and diagnostics), right (local geography, additional space and conclusion). These are proposed speaking roles; each person should understand the entire poster.

| Speaker | Poster sections | Opening explanation | Evidence |
|---|---|---|---|
| A · Motivation and conclusion | Left opening; right conclusion | Two homes can be equally close to the MRT yet have different routines for waste disposal. We asked what these less visible features add to predictions. The gain is modest, and the local context matters. | pp. 3, 15 |
| B · Data and building type | Left column | Of 70,168 screened sales, 69,148 matched a unique location and 55,975 also had age and floor data. The high-rise gap fell from 44.65% to 9.65% after adjusting five groups of characteristics together. | pp. 4–5, 8 |
| C · Services and neighbourhoods | Right column, local geography | The walk-up evening-stop estimate moved from −5.66% to +0.18% within 250 m cells. A registered organization does not guarantee shared disposal. We cannot conclude that private services replace public collection. | pp. 10–11, 17 |
| D · Validation and uncertainty | Centre column; right equivalent-distance interval | We held out whole addresses. RMSE fell from 17.7301 to 17.5318 in units of NT$10,000 per ping. That is a 1.12% improvement. The paired 95% interval for the reduction is NT$1,195–2,781 per ping. | pp. 7, 9, 17–18 |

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

Give each speaker about 25 seconds, then rotate the questions. A good answer includes one number, its unit, a limitation and the report page where it can be checked.
