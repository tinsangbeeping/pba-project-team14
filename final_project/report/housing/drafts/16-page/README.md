# Beyond Location | Team 14

Open Taipei_Housing_Report.pdf in final_project/report/housing. This is a separate report version based on revision 68176a8. It leaves the other report in place. The main results are on pages 8–11. Table 13 maps the findings to source files.

## Reproduce from the extracted project root

Use the directory containing pba-project-team14.Rproj. The new analysis needs Python with numpy, pandas and scipy. Use the course project environment or install final_project/requirements.txt.

    python final_project/report/housing/sample.py
    python final_project/report/housing/compare.py

The second command writes five CSVs in housing. models.csv contains the four specifications, gains.csv contains paired address bootstrap comparisons, tests.csv contains the clustered joint tests, contrasts.csv contains M6 interaction and group estimates and coverage.csv describes management overlap. The script checks the original M5 prediction benchmark. The validation bootstrap holds fitted predictions fixed. This differs from the 999 refits for the distance comparison.

For a separate check in the R console, open the project and run

    source("final_project/report/housing/compare.R", encoding="UTF-8")

The R script sources pba.R and compares its model errors and two joint F statistics with Python. It reads the bootstrap gains from Python. The new Python calculations were run during preparation. The new R comparison remains to be executed.

## Edit and render

The report uses a Quarto Markdown file with raw HTML sections and local images. The source contains fixed text and table values. After changing any analyses, reconcile the values against the CSVs before rendering. The page breaks and contents entries are manually placed. The tested PDF build uses Pandoc and WeasyPrint 70, with Latin Modern Roman and CJK fonts installed.

    python final_project/report/housing/render.py

The archived grid estimates are included in unified_effects.csv. Exact coordinates are intentionally excluded. Regenerating the grid from scratch requires the original local geographic files. The archived estimates should be retained when using the shared dataset. The original repository is https://github.com/tinsangbeeping/pba-project-team14/tree/68176a8f614d517e9f53636e0b7b3c3a4678f63a
