# Beyond Location · Team 14

[Final report, 18 pages](housing/Team14_Merged.pdf) · [Report source](housing/Team14_Merged.qmd) · [Analysis and printing](housing/README.md)

[A1 poster](housing/Team14_Poster_A1.pdf) · [Eight A4 sheets with trim marks](housing/Team14_A4_8_Trim.pdf) · [Eight borderless A4 sheets](housing/Team14_A4_8_Borderless.pdf)

The final analysis compares 55,975 Taipei transactions at 27,455 addresses. Waste access, management and extension disclosures together reduce held-out RMSE by 1.12% beyond conventional characteristics. The local waste-access association varies by building type.

## Reproduce the final analysis

Start with [RStudio setup](PBA.md) and the [code walkthrough](WALKTHROUGH.md). Use [the final report instructions](housing/README.md) to run the conventional and services comparisons, rebuild the 18-page report and print the poster.

## Supplementary material

The [digital showcase](showcase.pdf) illustrates the comparison between rooftop disclosures and MRT proximity. Its [Quarto source](showcase.qmd) uses the [R estimates](figures/estimates_R.csv). To refresh the diagnostics, run `source("final_project/report/inspect.R", encoding="UTF-8")` from the project root.

To rebuild the supplementary PDF, run these commands from this folder with Quarto, R, knitr, rmarkdown and WeasyPrint installed.

```sh
quarto render showcase.qmd
python print.py
```
