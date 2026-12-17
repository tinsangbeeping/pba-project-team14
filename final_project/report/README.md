# Beyond Location · Team 14

[Final report, 18 pages](housing/Team14_Merged.pdf) · [Report source](housing/Team14_Merged.qmd) · [Analysis and printing](housing/README.md)

[A1 poster](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/Team14_Landscape_A1.pdf) · [Eight portrait A4 panels](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/Team14_8xA4.pdf)

The final analysis compares 55,975 Taipei transactions at 27,455 addresses. Waste access, management and extension disclosures together reduce held-out RMSE by 1.12% beyond conventional characteristics. The local waste-access association varies by building type.

## Reproduce the final analysis

Start with [RStudio setup](PBA.md) and the [code walkthrough](WALKTHROUGH.md). Use [the final report instructions](housing/README.md) to run the conventional and services comparisons, rebuild the 18-page report and print the poster.

## Digital showcase

[Five-screen PDF](showcase.pdf) · [Editable source](showcase.qmd) · [Evidence map](housing/TRACE.md) · [Q&A](housing/QA.md) · [AI disclosure](housing/AI_USE.md)

Run `python print.py` from this folder with Pandoc, WeasyPrint and Lato installed. This renders the five 16:9 pages using the stored figures. For HTML, run `quarto render showcase.qmd`. To refresh the statistical diagnostics, run `source("final_project/report/inspect.R", encoding="UTF-8")` from the repository root.
