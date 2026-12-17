# Beyond Location · Taipei Housing Prices

[18-page report](housing/Team14_Merged.pdf) · [Editable source](housing/Team14_Merged.qmd) · [Code walkthrough](WALKTHROUGH.md) · [Evidence by page](housing/TRACE.md) · [Verification](housing/TRACE.md#verification) · [AI disclosure](housing/AI_USE.md)

## Reproduce the final analysis

Open `pba-project-team14.Rproj` on `main`. Run these lines in the R Console at the repository root. They use the shared data and leave saved results unchanged.

```r
source("final_project/report/housing/compare.R", encoding = "UTF-8")
source("final_project/report/check_se.R", encoding = "UTF-8")
```

The first command runs [pba.R](pba.R) and checks the comparisons on pages 8–11. The second verifies clustered standard errors. The analysis covers 55,975 sales at 27,455 addresses. Adding services and extensions reduced prediction RMSE by 1.12% relative to the conventional model.

[First setup](#first-setup-or-refresh) · [Inspect R objects](#inspect-one-step-at-a-time) · [Python checks](#optional-python-check-in-the-rstudio-console) · [Trace the data](#trace-the-input) · [Build the PDF](#build-the-pdf) · [Print panels](#print-the-eight-independent-panels) · [Showcase](#digital-showcase)

## First setup or refresh

Open `pba-project-team14.Rproj`. Save open edits and run `git status -sb` in **Terminal**. For the final report, use `git fetch origin`, `git switch main` and `git pull --ff-only`. If Git reports a conflict or divergent history, keep your changes and inspect `git status`. Do not reset the project.

Restart R with Ctrl+Shift+F10. Run this in the **R Console** from the repository root.

```r
source("final_project/setup.R", encoding = "UTF-8")
```

The [setup script](../setup.R) compares HEAD to the locally cached origin/main after your pull, checks required files, refits M1–M5 and verifies clustered standard errors and saved bootstrap endpoints. It installs missing knitr and rmarkdown packages from CRAN, using Windows binaries on Windows. Quarto itself is a separate program. The script looks for it on PATH and in RStudio's bundled location. It tests the showcase render in a temporary directory. In an interactive session a plot and a viewer tab may open.

- **ANALYSIS PASS** means the statistical walkthrough works. Use the saved PDFs if the renderer is unavailable.
- **RENDER PASS** means the supplementary showcase produced HTML locally. PDF regeneration uses an additional tool described in the [render guide](#build-the-pdf).
- **RENDER PENDING** means the optional render step needs attention. Check the reported package names and whether `quarto --version` works in Terminal.

The setup check uses temporary R objects. To work through the results in your Environment pane, run the analysis below. Python, reticulate, Rtools and a fresh download of the city data are unnecessary for this walkthrough.

## Optional Python check in the RStudio Console

From the same project root run

```r
source("final_project/setup_python.R", encoding = "UTF-8")
```

Use 64-bit CPython 3.11–3.13. The script creates a local Git-ignored `.venv-pba`, installs the [five analysis packages](../requirements.txt) with pip and checks dependencies. Internet access is needed for the first install. It runs Python directly, so you can skip reticulate and shell activation.

**PYTHON PASS** means steps 17 and 18 ran in a temporary folder on the shared data. The check compares model scores and address folds to the saved benchmarks and all 42 premium, distance and interval rows to the R estimates. Missing optional raw CSVs only matter for rebuilding the data. The check leaves project results untouched. PDF export and poster tiling have separate dependencies.

If Windows only finds a broken WindowsApps alias, install 64-bit Python 3.12 from [Python.org](https://www.python.org/downloads/windows/) and restart RStudio. To select a specific interpreter before creating the environment, use its actual path, for example

```r
Sys.setenv(PBA_PYTHON = file.path(Sys.getenv("LOCALAPPDATA"), "Programs/Python/Python312/python.exe"))
source("final_project/setup_python.R", encoding = "UTF-8")
```

To repeat just the check offline in the Windows RStudio Terminal, run `.venv-pba\Scripts\python.exe -X utf8 final_project/check_python.py`.

## Start a working session

In the R Console run this line from the project root.

```r
source("final_project/report/pba.R", encoding = "UTF-8")
```

The [script](pba.R) uses base R. It reads the [cleaned transactions](../output/garbage_sales.csv.gz), generates the two-group comparison, fits five ordinary least squares regressions, and refits each model on 25 training sets. Wait for the 30-ping estimate and the bootstrap endpoints. No Python, network connection or package installation is needed for this path.

## Inspect one step at a time

```r
View(as.data.frame.matrix(counts))
View(as.data.frame.matrix(medians))
View(models)
formula(M5)
coef(M5)[c("roof", "mrt", "size:roof")]
View(inference)
View(headline)
hist(draws$metres, breaks = 30, xlab = "Equivalent metres", main = "30 ping")
quantile(draws$metres, c(.025, .975))
```

1. One row represents a sale. The residential screen retains 70,168. The complete sample is 55,975. For the descriptive comparison, filter to the 4,555 top-floor walk-ups. A remark containing 頂樓加蓋 counts as a mention. In the 30 to under 35 ping group there are 548 without a mention and 591 with one. Their median prices are 51.29 and 55.169 in NT$10,000 per ping.
2. M1 uses building class. M2 adds log area, age, relative floor, district and sale quarter. M3 adds accessibility and management. M4 adds top-floor and disclosure indicators. M5 adds interactions. All five objects are available as M1 through M5. The comparison uses the same sales throughout. Adjusted R² describes log prices. RMSE and MAE describe held-out errors on the original price scale.
3. Each line in [door_folds.txt](../output/door_folds.txt) holds five fold numbers for one address in first-appearance order. Step 17 generated the assignments with NumPy seed 14. R uses these same partitions to make the prediction comparison exact. R checks the recomputed scores against the saved table. Regenerate the folds if rebuilding or reordering the transactions.
4. In M5, roof is the fitted difference in log price for walk-ups at 30 ping. The size interaction is zero there because log(30/30) is zero. Convert to a percentage with 100 × (exp(0.048235) − 1). To express the difference in metres, divide the log difference by the log coefficient per 100 metres closer, then multiply by 100.

## Connect to PBA 12, Models of Uncertainty

The opening slides review sampling distributions, standard errors, bootstrap intervals and hypothesis tests, then introduce normal approximations and experimental comparisons. Regression inference extends those ideas. Our observational sales are not a randomised experiment. A simple test treating every sale as independent would ignore shared addresses.

- Test the null that the roof × log area coefficient equals zero against a two-sided alternative. The coefficient is −0.15417 with address-clustered SE 0.01874. The statistic is −8.23. Use the cluster t column for reporting. The normal approximation in the slides gives a similar answer.
- Inspect the normal calculation with the commands below. These bounds apply to the interaction coefficient. The 345-metre estimate is a ratio of two coefficients with correlated uncertainty. Its Fieller interval is 255–439 m. The bootstrap check is 257–434 m.
- A small p-value cannot resolve reporting errors, omitted variables or whether a buyer would trade space for distance. Cross-validation evaluates prediction, while the intervals address estimation uncertainty.

```r
i <- inference["size:roof", ]
i$estimate + c(-1, 1) * qnorm(.975) * i$cluster_SE
2 * pnorm(-abs(i$z))
```

## Optional full bootstrap and report

The quick run computes percentile endpoints from the 999 saved refits. To regenerate those draws in R, restart R at the repository root and run the following. The bootstrap takes longer. It samples address groups with replacement, preserving all their transactions.

```r
local({
  old <- setwd("final_project/report")
  on.exit(setwd(old))
  source("bootstrap.R", local = TRUE, encoding = "UTF-8")
})
```

The [final report source](housing/Team14_Merged.qmd) uses stored figures and fixed table values. See the [build instructions](#build-the-pdf). Running [inspect.R](inspect.R) refreshes the R estimates and charts.

## Trace the input

[Source definitions](../DATA_HANDOFF.md) → [historical processing](../08_build_data.py) → [joins](../09_all.py) → [city features](../10_city.py) → [working file](../11_garbage.py) → [fold generation](../17_unified.py). For a fresh build, [step 06](../06_acquire_official_data.R) downloads the address registry, MRT entrances and waste schedules. Step 08 reads the historical ZIP directly and supersedes step 07. Compare the [input hashes](../data/audit/sources.csv) before rebuilding in a separate copy. See the [city data check](housing/TRACE.md#full-rebuild-in-a-temporary-copy). Run the entire file from the repository root if refreshing raw sources. A single line referring to tmp cannot run before the loop creates that temporary file. The downloader checks raw delimiter bytes so Big5 and partial UTF-8 characters are safe. A passed header check still requires schema review. The historical release and current downloads can differ.

Python preprocessing uses a separate interpreter. A pandas assertion is Python syntax and will fail at the R prompt. Running the R analysis above bypasses the WindowsApps interpreter issue.

## Refresh comparison tables and figures

Run these commands in a separate copy because they overwrite tracked outputs.

From the repository root, use Python with the packages in `final_project/requirements.txt`. For the first two figures also install Matplotlib.

    python final_project/report/housing/sample.py
    python final_project/report/housing/compare.py
    python final_project/report/housing/report_figures.py

The comparison script uses the de-identified transactions and address folds in `final_project/output`. It recreates models.csv, gains.csv, contrasts.csv, tests.csv and coverage.csv. Table 7A uses unified_gains.csv and the geographic comparison uses unified_effects.csv and unified_tests.csv. Rebuilding the geographic model requires the original local coordinates, which are omitted from the public data.

For an optional independent R check from the repository root, run `source("final_project/report/housing/compare.R", encoding="UTF-8")`. The R 4.5.0 cross-check passed. See the [verification record](housing/TRACE.md#verification) and the optional [isolated Python check](housing/verify_results.py).

## Build the PDF

Install Pandoc, Python with WeasyPrint, Latin Modern Roman and fonts with Traditional Chinese coverage. From the repository root run

    python final_project/report/housing/render_merged.py

The PDF uses the stored figures and fixed table values. Reconcile these with the CSVs after changing the analysis. The paired bootstrap for prediction errors uses 2,000 draws of saved losses. The separate MRT illustration uses 999 address-level refits.

## Digital showcase

[Five-screen PDF](showcase.pdf) · [Editable source](showcase.qmd) · [Evidence map](housing/TRACE.md) · [Q&A](../presentation/QA.md) · [AI disclosure](housing/AI_USE.md)

Run `python print.py` from this folder with Pandoc, WeasyPrint and Lato installed. This renders the five 16:9 pages using the stored figures. For HTML, run `quarto render showcase.qmd`. To refresh the statistical diagnostics, run `source("final_project/report/inspect.R", encoding="UTF-8")` from the repository root.

## Print the eight independent panels

The original 16 pages are unchanged. The two appendices on pages 17–18 follow the original references. The print panels predate the restored pagination. For panel 03 use page 9, for panel 04 use pages 10 and 17, for panel 06 use pages 6–9 and 17, and for panel 07 use pages 11 and 14.

[Landscape A1](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/Team14_Landscape_A1.pdf) · [Eight portrait A4 pages](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/Team14_8xA4.pdf) · [Editable generator](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/build_panels.py) · [HTML preview](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/Panels.html)

Use one portrait A4 sheet per page, single-sided at 100%. Put 01–04 left to right above 05–08. All text fits within each panel. The sheets together span 840 × 594 mm. The A1 PDF adds 0.5 mm on each side. A non-borderless printer may leave white borders around the dark panels.

On the `team14-merged-report` branch run `python final_project/report/housing/build_panels.py` with WeasyPrint, PyMuPDF, ReportLab and the Lato font. The charts read unified_effects.csv. The model table uses models.csv. The paired headline comes from gains.csv. Check fixed text against the [evidence map](housing/TRACE.md) before rebuilding after data changes. Both QR codes point to the presentation branch.

## Earlier portrait layout

[Full A1 PDF](housing/Team14_Poster_A1.pdf) · [Editable HTML](housing/Team14_Poster_A1.html)

Use A4 landscape, single-sided, actual size (100%) and one PDF page per sheet. Assemble two columns and four rows, numbered left to right from the top.

- [Trim version](housing/Team14_A4_8_Trim.pdf) suits ordinary printers. Trim to the corner marks. The assembled version is 91% of A1 in each dimension.
- [Borderless version](housing/Team14_A4_8_Borderless.pdf) requires edge-to-edge printing. Disable automatic enlargement. The assembled sheets span 594 × 840 mm, cropping half a millimetre from each outer horizontal edge of A1.

Run `python final_project/report/housing/build_poster.py` with WeasyPrint to regenerate the HTML and A1 PDF, then `python final_project/report/housing/tile_poster.py` with PyMuPDF to regenerate both print sets. The charts read the archived contrasts. Check text and table values manually if the analysis changes.
