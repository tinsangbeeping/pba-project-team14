# Run the analysis in RStudio

## First setup or refresh

Open `pba-project-team14.Rproj`. Save open edits and run `git status -sb` in **Terminal**. If you are on `main`, run `git pull --ff-only origin main`. On `final-project-preparation`, use `git pull --ff-only origin final-project-preparation` instead. If Git reports a conflict or divergent history, keep your changes and inspect `git status`. Do not reset the project.

Restart R with Ctrl+Shift+F10. Run this in the **R Console** from the repository root.

```r
source("final_project/setup.R", encoding = "UTF-8")
```

The [setup script](../setup.R) compares HEAD to the locally cached origin/main after your pull, checks required files, refits M1–M5 and verifies clustered standard errors and saved bootstrap endpoints. It installs missing knitr and rmarkdown packages from CRAN, using Windows binaries on Windows. Quarto itself is a separate program. The script looks for it on PATH and in RStudio's bundled location. It tests both renders in a temporary directory. In an interactive session a plot and a viewer tab may open.

- **ANALYSIS PASS** means the statistical walkthrough works. Use the saved PDFs if the renderer is unavailable.
- **RENDER PASS** means both Quarto files produced HTML locally. PDF regeneration uses an additional tool described in the [render guide](README.md).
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

Use [report.qmd](report.qmd) for the typeset paper. It reads the saved five-model comparison and recomputes the scenarios. Running [inspect.R](inspect.R) refreshes the paper figures and 42 scenarios. It uses some of the same object names, so use a fresh R session for each entry point.

## Trace the input

[Source definitions](../DATA_HANDOFF.md) → [historical processing](../08_build_data.py) → [joins](../09_all.py) → [city features](../10_city.py) → [working file](../11_garbage.py) → [fold generation](../17_unified.py). The official downloader is optional. Run the entire file from the repository root if refreshing raw sources. A single line referring to tmp cannot run before the loop creates that temporary file. The downloader checks raw delimiter bytes so Big5 and partial UTF-8 characters are safe. A passed header check still requires schema review. The historical release and current downloads can differ.

Python preprocessing uses a separate interpreter. A pandas assertion is Python syntax and will fail at the R prompt. Running the R analysis above bypasses the WindowsApps interpreter issue.
