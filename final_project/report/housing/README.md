# Team 14 · Beyond Location

Read [What Explains Taipei Housing Prices?](Team14_Merged.pdf) or edit [the merged source](Team14_Merged.qmd). This folder contains the revised report. The earlier report in the parent directory covers the rooftop comparison.

## Reproduce the results

From the repository root, use Python with the packages in `final_project/requirements.txt`. For the first two figures also install Matplotlib.

    python final_project/report/housing/sample.py
    python final_project/report/housing/compare.py
    python final_project/report/housing/report_figures.py

The comparison script uses the de-identified transactions and address folds in `final_project/output`. It recreates models.csv, gains.csv, contrasts.csv, tests.csv and coverage.csv. Table 7A uses unified_gains.csv and the geographic comparison uses unified_effects.csv and unified_tests.csv. Rebuilding the geographic model requires the original local coordinates, which are omitted from the public data.

For an optional independent R check from the repository root, run `source("final_project/report/housing/compare.R", encoding="UTF-8")`. This check was prepared but has not been run in the report build environment.

## Build the PDF

Install Pandoc, Python with WeasyPrint, Latin Modern Roman and fonts with Traditional Chinese coverage. From the repository root run

    python final_project/report/housing/render_merged.py

The PDF uses the stored figures and fixed table values. Reconcile these with the CSVs after changing the analysis. The paired bootstrap for prediction errors uses 2,000 draws of saved losses. The separate MRT illustration uses 999 address-level refits.
