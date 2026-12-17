# Team 14 milestone archive

For the current research, see the [final report](../../final_project/report/housing/Team14_Merged.pdf) and [analysis guide](../../final_project/report/README.md).

| Stage | Materials |
|---|---|
| Milestone 2 | [PDF](PBA_Gp14_Milestone2.pdf) |
| Milestone 3 | [PDF](milestone3.pdf) · [Source](milestone3.qmd) · [Figures](figures/) |
| Milestone 4 analysis | [PDF](milestone4_analysis.pdf) · [Source](milestone4_analysis.qmd) · [Version 4 PDF](milestone4_analysis_v4.pdf) · [Version 4 source](milestone4_analysis_v4.qmd) |
| Milestone 4 submissions | [PDF](milestone4_submission.pdf) · [Source](milestone4_submission.qmd) · [Two-page PDF](milestone4_submission_2page.pdf) · [Two-page source](milestone4_submission_2page.qmd) |
| Earlier exploratory regressions | [Results and scripts](PBA_regression_results.zip) |

## Reproduce the milestones

Run these commands from the repository root. The first step rewrites the shared [processed snapshot](../../data/processed/taipei_residential_sales.csv). Use a separate copy to preserve existing files. Milestone 3 also uses ggplot2. PDF rendering requires Quarto, knitr, rmarkdown and LaTeX.

```sh
Rscript script/1_prepare_data.R
Rscript script/2_create_figures.R
Rscript script/3_verify_milestone4.R
quarto render script/archive/milestone3.qmd --to pdf
quarto render script/archive/milestone4_submission.qmd --to pdf
quarto render script/archive/milestone4_submission_2page.qmd --to pdf
```

Milestone 4 used 1,428 raw rows, 485 cleaned sales and 247 sales in the headline comparison (158 high-rises and 89 walk-ups). The three estimated gaps were 56.5%, 50.7% and 49.0%, with bootstrap intervals of 41.3–73.0%, 37.1–65.3% and 34.6–64.0%. These are associations. The audit checks parking, registered use, duplicate keys and held-out errors. See the [codebook](../../data/codebook.md).

The final report uses a separate sample of 55,975 sales. Its historical ZIP and the shared data folder remain at the repository root.
