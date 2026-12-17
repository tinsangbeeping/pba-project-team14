# Team 14 · Beyond Location

Read [Beyond Location: Taipei Housing Prices](Team14_Merged.pdf) or edit [the merged source](Team14_Merged.qmd).

[Evidence by page](TRACE.md) · [Digital showcase](../showcase.pdf) · [Four speaking roles](QA.md) · [AI use](AI_USE.md)

The original 16 pages are unchanged. The two appendices on pages 17–18 follow the original references. The print panels predate the restored pagination. For panel 03 use page 9, for panel 04 use pages 10 and 17, for panel 06 use pages 6–9 and 17, and for panel 07 use pages 11 and 14.

## Print the eight independent panels

[Landscape A1](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/Team14_Landscape_A1.pdf) · [Eight portrait A4 pages](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/Team14_8xA4.pdf) · [Editable generator](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/build_panels.py) · [HTML preview](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/Panels.html)

Use one portrait A4 sheet per page, single-sided at 100%. Put 01–04 left to right above 05–08. All text fits within each panel. The sheets together span 840 × 594 mm. The A1 PDF adds 0.5 mm on each side. A non-borderless printer may leave white borders around the dark panels.

On the `team14-merged-report` branch run `python final_project/report/housing/build_panels.py` with WeasyPrint, PyMuPDF, ReportLab and the Lato font. The charts read unified_effects.csv. The model table uses models.csv. The paired headline comes from gains.csv. Check fixed text against the [evidence map](TRACE.md) before rebuilding after data changes. Both QR codes point to the presentation branch.

## Reproduce the results

From the repository root, use Python with the packages in `final_project/requirements.txt`. For the first two figures also install Matplotlib.

    python final_project/report/housing/sample.py
    python final_project/report/housing/compare.py
    python final_project/report/housing/report_figures.py

The comparison script uses the de-identified transactions and address folds in `final_project/output`. It recreates models.csv, gains.csv, contrasts.csv, tests.csv and coverage.csv. Table 7A uses unified_gains.csv and the geographic comparison uses unified_effects.csv and unified_tests.csv. Rebuilding the geographic model requires the original local coordinates, which are omitted from the public data.

For an optional independent R check from the repository root, run `source("final_project/report/housing/compare.R", encoding="UTF-8")`. The R 4.5.0 cross-check passed. See the [verification record](VERIFICATION.md) and the optional [isolated Python check](verify_results.py).

## Build the PDF

Install Pandoc, Python with WeasyPrint, Latin Modern Roman and fonts with Traditional Chinese coverage. From the repository root run

    python final_project/report/housing/render_merged.py

The PDF uses the stored figures and fixed table values. Reconcile these with the CSVs after changing the analysis. The paired bootstrap for prediction errors uses 2,000 draws of saved losses. The separate MRT illustration uses 999 address-level refits.

## Earlier portrait layout

[Full A1 PDF](Team14_Poster_A1.pdf) · [Editable HTML](Team14_Poster_A1.html)

Use A4 landscape, single-sided, actual size (100%) and one PDF page per sheet. Assemble two columns and four rows, numbered left to right from the top.

- [Trim version](Team14_A4_8_Trim.pdf) suits ordinary printers. Trim to the corner marks. The assembled version is 91% of A1 in each dimension.
- [Borderless version](Team14_A4_8_Borderless.pdf) requires edge-to-edge printing. Disable automatic enlargement. The assembled sheets span 594 × 840 mm, cropping half a millimetre from each outer horizontal edge of A1.

Run `python final_project/report/housing/build_poster.py` with WeasyPrint to regenerate the HTML and A1 PDF, then `python final_project/report/housing/tile_poster.py` with PyMuPDF to regenerate both print sets. The charts read the archived contrasts. Check text and table values manually if the analysis changes.
