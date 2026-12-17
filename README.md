# Beyond Location · Team 14

[Final report, 18 pages](final_project/report/housing/Team14_Merged.pdf) · [Report source](final_project/report/housing/Team14_Merged.qmd) · [Analysis and printing](final_project/report/housing/README.md)

[A1 poster](final_project/report/housing/Team14_Poster_A1.pdf) · [Eight A4 sheets with trim marks](final_project/report/housing/Team14_A4_8_Trim.pdf) · [Eight borderless A4 sheets](final_project/report/housing/Team14_A4_8_Borderless.pdf)

The final analysis compares 55,975 Taipei transactions at 27,455 addresses. Waste access, management and extension disclosures together reduce held-out RMSE by 1.12% beyond conventional characteristics. The local waste-access association varies by building type.

---

## Earlier project material

The original links below refer to earlier work on rooftop extensions and MRT access.

# How much closer to the MRT is a rooftop extension worth?

**Taipei housing • NTHU ISS4066 • Team 14 • Four contributors**

[Read the report](final_project/report/report.pdf) · [View the A1 poster](final_project/poster/Team14_A1.pdf) · [Print eight A4 sheets](final_project/poster/Team14_8xA4.pdf) · [Edit the poster](final_project/poster/Team14_A1.pptx)

Imagine two similar top-floor walk-ups in Taipei. Both have 30 坪 of recorded floor area, roughly 99 square metres. One sale mentions a rooftop extension (頂樓加蓋). How much closer to an MRT entrance would the other apartment need to be for the two to have similar predicted prices per recorded 坪?

**About 300 metres.** Our main model estimates 345 metres. Letting building types have their own price relationships brings that estimate down to 292 metres. The answer changes substantially with apartment size.

![At 20, 30 and 40 ping, the main estimates fall from 793 to 345 to 28 metres. Alternative model estimates are shown in orange.](final_project/report/figures/distance.png)

| Recorded area | Adjusted price difference | Equivalent MRT proximity | 95% interval |
|---|---:|---:|---:|
| 20 坪 | +11.71% | 793 m | 658 to 935 m |
| 30 坪 | +4.94% | 345 m | 255 to 439 m |
| 40 坪 | +0.39% | 28 m | −98 to 154 m |

Each row is a model comparison for top-floor walk-ups. At 40 坪 the interval includes zero, so even the direction is uncertain. Distances are straight lines to entrances. A 345-metre improvement is only physically possible when the starting distance is at least that large.

## Why size changes the story

Extra usable space could matter more in a small apartment. There is also a measurement issue. If buyers pay for space missing from the recorded area, the price per recorded 坪 rises mechanically. We observe neither the actual extension area nor individual buyer preferences. The sale remarks alone cannot distinguish these explanations.

We studied 55,975 Taipei sales at 27,455 addresses from 2021 Q1 through 2026 Q3, with incomplete coverage. Among 4,555 top-floor walk-up sales, 2,344 mentioned 頂樓加蓋. The comparison group may include undisclosed extensions. Differences in renovation, reporting and immediate surroundings may also affect prices.

## How we checked the answer

All [five models](final_project/UNIFIED.md) used the same sales. M3 already predicted prices nearly as well as M5. We use M5 because it lets the extension association vary with size and building type. At 30 坪, dividing the fitted log price difference by the log price change for moving 100 metres closer gives 100 × 0.048235 / 0.013972 ≈ 345 metres.

Resampling whole addresses 999 times yielded a 95% interval of 257 to 434 metres. That agrees closely with the table. Changing model assumptions matters more, especially for small homes. District comparisons become unreliable where MRT proximity has little relationship with price. The age comparison even changes sign under alternative assumptions. Distance to a garbage stop alone cannot tell us whether residents personally meet the truck.

**The clearest finding is the size pattern.** It survives the alternative model, though its magnitude changes. These comparisons describe sale prices and cannot tell a household how much to pay.

## Reproduce the analysis

To refit all five models and check the disclosure medians in base R, open `pba-project-team14.Rproj` in RStudio and run this in the Console from the project root.

```r
source("final_project/report/pba.R", encoding = "UTF-8")
```

[Run in RStudio](final_project/report/PBA.md) · [Match code to results](final_project/report/WALKTHROUGH.md) · [Rendering and four-person rehearsal](final_project/report/README.md) · [Quarto source](final_project/report/report.qmd) · [42 estimates](final_project/report/figures/estimates_R.csv) · [Data preparation and sources](final_project/README.md)

ChatGPT and Codex assisted with framing, source searches, data processing, modelling, interpretation, writing, graphics and presentation preparation. See the report for limitations and references.
