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

## Print the final poster

[Full A1 PDF](Team14_Poster_A1.pdf) · [Editable HTML](Team14_Poster_A1.html)

Use A4 landscape, single-sided, actual size (100%) and one PDF page per sheet. Assemble two columns and four rows, numbered left to right from the top.

- [Trim version](Team14_A4_8_Trim.pdf) suits ordinary printers. Trim to the corner marks. The assembled version is 91% of A1 in each dimension.
- [Borderless version](Team14_A4_8_Borderless.pdf) requires edge-to-edge printing. Disable automatic enlargement. The assembled sheets span 594 × 840 mm, cropping half a millimetre from each outer horizontal edge of A1.

Run `python final_project/report/housing/build_poster.py` with WeasyPrint to regenerate the HTML and A1 PDF, then `python final_project/report/housing/tile_poster.py` with PyMuPDF to regenerate both print sets. The charts read the archived contrasts. Check text and table values manually if the analysis changes.

The [15-page](drafts/15-page/report.pdf) and [16-page](drafts/16-page/Taipei_Housing_Report.pdf) reports are archived drafts. Use [Team14_Merged.pdf](Team14_Merged.pdf) for the final report.
