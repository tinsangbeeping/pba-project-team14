# Team 14 · Poster speaking guide

**The Value of Space and Accessibility in Taipei’s Housing Market**

NTHU ISS4066 · Programming for Business Analytics

Everyone: open the full poster, choose one of the four speaking parts below, and read the other three parts as well. The parts follow the reading order of the actual three-column poster (left → centre → right), not the eight physical A4 sheets. Agree on who takes A, B, C and D in the group chat.

## Open the poster

- [Full A1 poster (PDF)](../report/housing/Team14_Poster_A1.pdf) — use this to rehearse.
- [Eight A4 print sheets — trim](../report/housing/Team14_A4_8_Trim.pdf) · [borderless version](../report/housing/Team14_A4_8_Borderless.pdf)
- [Final 18-page report](../report/housing/Team14_Merged.pdf) · [Evidence and calculation index](../report/housing/TRACE.md) · [Extra rehearsal questions](../presentation/QA.md)

## Four speaking parts

| Speaker | Where to point on the poster | Main responsibility | Report |
|---|---|---|---|
| [A](#part-a--research-question-data-and-motivation) | Left, upper two boxes and the sample strip | Why we study these features; hypotheses, data and variables | pp. 3–5 |
| [B](#part-b--descriptive-evidence-and-model-design) | Left, lower two boxes; centre, first box | Model-free evidence, building-type comparison and methodology | pp. 6–8, 12 |
| [C](#part-c--headline-result-validation-and-robustness) | Centre, remaining three boxes | Predictive gain, omission tests, uncertainty and diagnostics | pp. 9, 13, 17 |
| [D](#part-d--local-geography-additional-space-and-conclusion) | Right, all three boxes | Geography, management substitution, rooftop size effects and conclusion | pp. 10–11, 14–15, 17–18 |

Suggested rehearsal: 1–2 minutes each, subject to the actual showcase time limit. The scripts are a guide, not something to memorize word for word. In a short explanation, prioritize the bold conclusion of your part.

## Part A — Research question, data and motivation

**Main message:** Two homes with similar conventional characteristics may still offer different everyday convenience. We ask whether these less visible features explain price differences or improve predictions.

### What the poster means

- **Research question & motivation:** Hedonic pricing treats housing as a bundle of attributes. Previous research studies location and accessibility; we extend that idea to daily waste-disposal routines, building management and rooftop-extension disclosures.
- Hypotheses: nearby waste collection may provide convenience, but proximity may also reflect unpleasant street conditions. Private management may substitute for public collection. Additional space may be more valuable in smaller homes.
- **Data & construction:** 22 historical transaction archives from the Ministry of the Interior, combined with Taipei City address points, MRT entrances, evening waste stops and fixed collection sites. The coverage is 2021 Q1–2026 Q3 (2026 incomplete), across all 12 Taipei districts.
- The sample narrows from 70,168 screened sales to 69,148 unique location matches and then 55,975 complete-case sales at 27,455 unique address groups. One row is one sale, not one building or household.
- Price is measured per ping (1 ping ≈ 3.306 m²); the regression uses its natural logarithm. Distances are straight-line distances to the nearest relevant location. Evening stops have arrivals at or after 18:00.
- Management registration is a proxy, not proof of a shared waste room; a rooftop mention is a disclosure, not measured additional floor area.

### Suggested speaking script

> Imagine two Taipei apartments equally close to an MRT station. One resident can leave rubbish in a shared room at any time, while the other may need to meet a garbage truck after work. We want to know whether these everyday differences provide useful information beyond standard housing features. Our data combine actual residential transactions with city address, transport and waste-service records. After matching and filtering, we have 55,975 sales at 27,455 addresses across 12 districts. We study price per ping, rather than total price, and use log prices in the regression. Our measurements are proxies, so we cannot directly observe how residents use these services.

**Handoff:** “To avoid confusing these features with differences between homes, Speaker B will explain the comparisons and models.”

**Likely question:** Why price per ping? It makes prices more comparable across sizes, but unit prices can still vary with size; the model therefore controls for area. Why not claim causality? These are observational sales, not randomly assigned services.

## Part B — Descriptive evidence and model design

**Main message:** Raw price gaps are useful starting points, but much of the building-type gap reflects differences in other characteristics.

### What the poster means

- **Model-free evidence:** Among 4,555 top-floor walk-up sales, the median price per ping is higher for homes with a rooftop-extension mention in every displayed size group. Read the two bars in each size band; these are medians, not regression coefficients. The raw difference may reflect age, location or other characteristics.
- **Building-type gap:** relative to walk-ups, the high-rise gap drops from 44.65% (M1) to 9.65% (M2); the mid-rise gap drops from 26.95% to 3.94%. M2 adds area, age, relative floor, district and sale quarter together. Do not say district alone caused the reduction. The horizontal lines are 95% address-clustered confidence intervals.
- **Model design:** M1 starts with building class; M2 adjusts conventional characteristics; M3 adds accessibility and management; M4 adds top-floor and extension indicators; M5 adds interactions. The same sample is used across models.
- For the headline prediction question, regroup predictors into a conventional baseline (including MRT access and top-floor position), then services, then extensions and interactions. This is another route to M5, not the original M1–M5 numbering.
- OLS means ordinary least squares. We use log price per ping as the outcome and convert predictions back into price units for evaluation. Address-clustered standard errors account for dependence among sales sharing a door; repeated five-fold cross-validation (five repeats) holds all sales at a given address together.

### Suggested speaking script

> Before regression, we compared top-floor walk-ups by size. In every size band, the median price was higher when the transaction mentioned a rooftop extension, but that alone does not prove an extension raises prices. The other chart shows why controls matter: the unadjusted high-rise gap was 44.65%, falling to 9.65% after accounting for area, age, floor, district and quarter. We fit nested OLS models on the same sample. For our main comparison, we start with conventional features including MRT access, then add services and extensions. We cluster uncertainty by address and hold whole addresses out during validation to avoid testing on the same door used for training.

**Handoff:** “Speaker C will show how much those extra records actually improve predictions.”

**Likely question:** Why not just compare R²? Adding predictors can improve in-sample fit without improving new predictions. Holding out addresses tests generalization; adjusted R² is reported on the log-price scale.

## Part C — Headline result, validation and robustness

**Main message:** The additional records give a statistically supported but modest improvement in predicted prices.

### What the poster means

- **Headline result:** the conventional model has adjusted R² of 0.6355 and held-out RMSE of NT$177,301 per ping; adding services gives 0.6455 and NT$175,578; adding extension records and interactions (M5) gives 0.6484 and NT$175,318. The poster uses 0.6455 as printed; the saved services value is approximately 0.64555.
- RMSE is root mean squared error (smaller is better). The decrease is NT$1,983 per ping, or 1.12% of the conventional RMSE. It is NOT a 1.12% rise in home prices.
- The paired 95% bootstrap interval for the RMSE decrease is NT$1,195–2,781 per ping (2,000 address resamples of fixed out-of-fold prediction losses). The joint clustered test for the extra M5 terms is F(11, 27,454) = 60.51, p < 0.001. Statistical significance is not the same as a large practical improvement.
- **Robustness / omission chart:** removing one feature group from M5 increases RMSE by NT$5,402/ping for MRT, NT$1,729 for waste access, NT$259 for extensions, and −NT$5 for management. Management's interval spans zero, so its unique prediction gain is inconclusive. The contributions overlap and cannot be added together.
- **Diagnostics:** RMSE rises from about NT$107,000 to NT$309,000 per ping between the lowest and highest predicted-price groups. VIFs: MRT 1.42, disclosure 2.45, evening-stop proximity 5.68 (more collinearity). A single average error does not describe every market segment.

### Suggested speaking script

> Our main result is a modest improvement, not a dramatic one. The conventional model's RMSE is NT$177,301 per ping. With service and extension records it falls to NT$175,318, a reduction of NT$1,983 per ping, or 1.12%. The paired bootstrap interval excludes zero and the added terms are jointly significant. However, this is prediction performance, not the value a buyer pays for an amenity. When we remove one group at a time, MRT has the largest effect on prediction error and waste access also contributes, while management alone is inconclusive. Errors are larger in the highest-price group, so the model still has considerable uncertainty.

**Handoff:** “Speaker D will explain why waste access and additional space do not have the same meaning everywhere.”

**Likely question:** Is 1.12% too small? It is a modest incremental improvement over a strong baseline, supported by the paired interval. It should not be oversold. Why are the omission values not additive? Features share information, and the model is refitted for each omission.

## Part D — Local geography, additional space and conclusion

**Main message:** Neighbourhood context and apartment size change how the fitted associations should be interpreted.

### What the poster means

- **Local geography chart:** for homes 100 m closer to an evening waste stop, the district-controlled association changes when we instead compare within 250 m grid cells.

  | Building type | District M5 | 250 m grid |
  |---|---:|---:|
  | Walk-up | −5.66% | +0.18% |
  | Mid-rise | −4.20% | −0.38% |
  | High-rise | −5.20% | −2.49% |

  The walk-up and mid-rise intervals include zero in the grid comparison, while the high-rise association remains negative. This suggests neighbourhood differences affect the estimates; it does not prove that a garbage stop causes a discount. MRT proximity remains positively associated with price (+1.41% in district M5 and +2.17% in the grid model).
- The grid joint test (p = 0.000143) asks whether the local evening-stop slopes differ across building types. The separate M6 management-interaction test (p = 0.176) does not provide sufficient evidence that registered management changes the waste-access slopes. These are different hypotheses.
- **Additional space chart:** M5 estimates fitted rooftop-disclosure premiums for 20-, 30- and 40-ping walk-ups of 11.71%, 4.94% and 0.39%, corresponding to about 793, 345 and 28 m closer to MRT, respectively. The 40-ping equivalent-distance interval includes zero.
- For a 30-ping walk-up, the fitted 4.94% gap (95% CI 3.66%–6.24%) is equivalent to 345 m of modeled MRT proximity (95% Fieller interval 255–439 m; 999 address-refit bootstrap interval 257–434 m; alternative specification 292 m). This is a ratio of fitted log-price changes, not actual willingness to walk. The 999 full refits differ from the 2,000 predictive-loss resamples in Part C.
- **Conclusion & limitations:** standard features explain most of the building-type gap; added records are modestly useful, and effects vary by neighbourhood and size. We cannot infer causation or preferences. Historical changes in waste routes, incomplete transaction coverage, omitted renovations, imperfect proxies and straight-line distances limit interpretation. Next steps: verify real disposal rooms, usable space, walking routes and historical schedules.

### Suggested speaking script

> The most interesting finding is that the waste-access association depends on how locally we compare homes. In walk-ups, the estimate changes from minus 5.66% within districts to plus 0.18% within 250-metre cells. The high-rise estimate remains negative, but the management test does not support a strong substitution conclusion. We also found that rooftop-disclosure gaps are larger in smaller walk-ups. At 30 ping, the fitted premium of 4.94% corresponds to roughly 345 metres closer to MRT. This is a model-based comparison, not an actual walking preference. Overall, less visible records provide some useful information, but we need more direct measurements before making causal claims.

**Likely question:** How is 345 m calculated? In M5 at 30 ping, divide the disclosure log-price coefficient (0.048235) by the MRT log-price coefficient per 100 m closer (0.013972) and multiply by 100. Why did the garbage result change? Comparisons within smaller geographical cells control more local differences, but remaining confounding is possible.

## Before the showcase — everyone should know

- The main result is **1.12% lower held-out RMSE**, not a price premium.
- The original M1–M5 progression and the regrouped conventional → services → M5 comparison answer related but different questions.
- Price differences are conditional associations, not causal estimates. Management substitution is a hypothesis with insufficient evidence, not a confirmed finding.
- Use the full poster's three-column layout; the eight A4 sheets are just a printing arrangement (pages 1–4 above 5–8).
- Be ready to answer one question from another speaker’s part. Use a number, its unit, its interpretation and a limitation.
- [Report and printing instructions](../report/README.md#print-the-research-poster) · [Analysis/evidence and verification](../report/housing/TRACE.md) · [AI disclosure](../report/housing/AI_USE.md).
