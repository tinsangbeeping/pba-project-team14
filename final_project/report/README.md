# Beyond Location · Team 14

[Final report, 18 pages](housing/Team14_Merged.pdf) · [Report source](housing/Team14_Merged.qmd) · [Analysis and printing](housing/README.md)

[A1 poster](housing/Team14_Poster_A1.pdf) · [Eight A4 sheets with trim marks](housing/Team14_A4_8_Trim.pdf) · [Eight borderless A4 sheets](housing/Team14_A4_8_Borderless.pdf)

The final analysis compares 55,975 Taipei transactions at 27,455 addresses. Waste access, management and extension disclosures together reduce held-out RMSE by 1.12% beyond conventional characteristics. The local waste-access association varies by building type.

---

## Earlier project material

The original links below refer to earlier work on rooftop extensions and MRT access.

# Team 14 report and showcase

[Public article](../../README.md) · [Report PDF](report.pdf) · [Showcase PDF](showcase.pdf) · [A1 poster and printing](../poster/README.md)

[Run M1–M5](PBA.md) · [Trace results to the poster](WALKTHROUGH.md) · [Report source](report.qmd) · [Showcase source](showcase.qmd) · [R estimates](figures/estimates_R.csv)

Use the landscape showcase on a laptop or large display. Open the paper for follow-up questions. The showcase is designed for 16:9 displays. The suggested timing below is flexible.

## Four unassigned roles

| Slot | Prepare before the showcase | Verify during the rehearsal |
|---|---|---|
| A | Research question, literature, final narrative | Explain why reported area changes the interpretation |
| B | Sale filters, matching, variable definitions | Reconcile 55,975 sales, 4,555 target sales and 2,344 mentions |
| C | M1–M5 estimates and main figure | Recalculate 345 metres from the log coefficients |
| D | Validation, bootstrap and presentation checks | Explain the interval and the 292-metre sensitivity result |

Run the two-minute pitch once. Then rotate each person to the next slot and have someone else pick a question below at random. Give each speaker 30 seconds to answer with one number, one caveat and the relevant report page. Repeat until everyone can explain the middle row without notes.

## A two-minute conversation

**A • Ask the question (20 seconds)**

“Imagine two 30-ping top-floor walk-ups. One sale mentions a rooftop extension. The other home is closer to the MRT. How much closer would give a similar price per ping? This comparison helps us put a price premium into a unit we can picture.”

**B • Show the evidence (30 seconds)**

“In 55,975 Taipei transactions, we identified 4,555 top-floor walk-up sales. A little over half mentioned a rooftop extension. Figure 2 in the paper shows higher median prices for those homes across all five size bands. But the properties also differ in age and location. So we estimated adjusted differences using the same sales throughout.”

**C • Read the middle row (35 seconds)**

“Start at 30 ping. The highlighted premium is 4.94%. Each 100 metres closer to the MRT corresponds to about 1.41%. On the model’s log scale that works out to 345 metres. The green interval runs from 255 to 439 metres. When we let the relationship differ more by building type, the orange point lands at 292 metres. That’s why we say about 300.”

**D • Explain the contrast and stop (35 seconds)**

“The models disagree more at 20 and 40 ping. Location changes the answer too. Beitou has a similar rooftop premium to Zhongshan, but a weaker MRT price association. Dividing by that smaller number gives a much longer distance. We can describe comparable prices, but we cannot say a buyer would trade a rooftop for a specific walk.”

## Questions any member should be ready for

- **Why 30 ping?** It is close to the median area of the target group, and 1,324 top-floor walk-ups fall within 2.5 ping of it. We report all three sizes.
- **How can 28 metres be negative at the lower bound?** The 40-ping M5 estimate is imprecise. Its interval includes zero and the opposite price direction. A negative endpoint is not a physical walking distance.
- **Why M5 over M3?** M3 nearly matches M5 in prediction. M5 allows a different extension premium by size and building type, which directly addresses the research question.
- **Does an extension cause higher prices?** Renovation quality, reporting practices and micro-location could explain part of the association. Unmentioned extensions may be present.
- **Why omit age from the headline?** Letting age slopes vary by building type reverses the walk-up association. A conversion into years is unstable.
- **Why not rank districts?** Local comparisons become unstable near a zero MRT slope. The 937-sale matched-address check also gives weaker evidence for district differences.
- **Where is garbage collection?** Evening and fixed-site distances are controls. The earlier walk-up association weakens within small neighbourhoods. See [the broader analysis](../UNIFIED.md).

## Refresh the figures in RStudio

For a fresh five-model fit, start with [pba.R](PBA.md). To inspect the 42 scenarios and regenerate the report figures, run the following from the project root in a separate R session.

```r
source("final_project/report/inspect.R", encoding = "UTF-8")
View(coef_table)
View(models)
```

The script opens the 42 estimates and refreshes the figures. Open [report.qmd](report.qmd) and click Render to read the HTML. For a full bootstrap refresh, run `Rscript bootstrap.R` in the Terminal from this report folder before rendering. It resamples addresses with seed 1407. Otherwise [checks.R](checks.R) reads the [saved draws](figures/door_draws.csv).

## Rebuild the PDFs

From this folder in a complete checkout, with R, knitr, rmarkdown and Quarto installed, run

```sh
quarto render report.qmd
quarto render showcase.qmd
python print.py
```

Run both Quarto commands first. They refresh the plots and result tables and create two local HTML files. Git ignores these intermediate files. The last command reads them and writes the tracked PDFs using WeasyPrint 70 and fonts covering Traditional Chinese. The render was tested with R 4.5.0 and Quarto 1.8.27. No downloads or raw addresses are required to render.

[analysis.R](analysis.R) reads the tracked working CSV, reproduces the 42 scenarios from step 18, checks the estimates and Fieller endpoints against equivalents.csv and checks the pooled RMSEs against saved folds. [visuals.R](visuals.R) creates the plots and tables. The all-model prediction table uses the saved step 17 results. The matched sample and validation folds come from earlier Python steps. See [the project guide](../README.md) for regeneration. The report text describes this data release. Review the text if updating data or model definitions.
