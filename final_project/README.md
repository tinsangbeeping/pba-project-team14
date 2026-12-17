# Beyond Location · Team 14

[Final report, 18 pages](report/housing/Team14_Merged.pdf) · [Report source](report/housing/Team14_Merged.qmd) · [Analysis and printing](report/README.md)

[A1 poster](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/Team14_Landscape_A1.pdf) · [Eight portrait A4 panels](https://github.com/tinsangbeeping/pba-project-team14/blob/team14-merged-report/final_project/report/housing/Team14_8xA4.pdf)

The final analysis compares 55,975 Taipei transactions at 27,455 addresses. Waste access, management and extension disclosures together reduce held-out RMSE by 1.12% beyond conventional characteristics. The local waste-access association varies by building type.

[Digital showcase](report/showcase.pdf) · [Evidence by page](report/housing/TRACE.md) · [R and Python checks](report/housing/TRACE.md#verification) · [Rehearsal](presentation/QA.md)

## Start in RStudio

Open `pba-project-team14.Rproj` and run the following from the repository root.

```r
source("final_project/report/housing/compare.R", encoding = "UTF-8")
```

This sources pba.R, checks the conventional, services and M6 comparisons and refits M1–M5 in base R using 55,975 sales at 27,455 addresses. The script reads the cleaned data and saved address partitions directly. See the [RStudio guide](report/README.md) for setup and the [walkthrough](report/WALKTHROUGH.md) to match the output to the paper and poster.

## Follow the evidence

- [Working data and field definitions](output/README.md) explain how the sample was selected.
- [Five-model comparison](UNIFIED.md) and [prediction errors](output/unified_models.csv) show what each block of variables adds.
- [MRT equivalents](EQUIVALENTS.md) explain the distance calculation. The separate 937-sale study compares floors at matched addresses.
- [Report sources and rendering](report/README.md) cover PDF generation and the optional showcase.

## Shared working data

```r
sales <- read.csv(gzfile("final_project/output/garbage_sales.csv.gz"), encoding = "UTF-8")
stopifnot(nrow(sales) == 70168, sum(sales$common_sample) == 55975)
model_data <- subset(sales, common_sample)
```

## Regenerate the original Python benchmarks

Run `source("final_project/setup_python.R", encoding = "UTF-8")` in the RStudio Console from the repository root to install dependencies in a local environment and test steps 17 and 18 on a temporary copy. See the [Windows setup and checks](report/README.md#optional-python-check-in-the-rstudio-console).

Running the numbered scripts directly writes to the project output folder. Use the project environment and run 17 before 18 when intentionally updating benchmarks. The optional grid check requires local step 10 data.

## Rebuild only if needed

From the repository root, run 06 in R, then 08, 09, 10, 11 and 12 for services or steps 13–16 after step 10 for floor analyses in Python in numerical order. Install pandas, scipy, numpy, pyproj and pyshp. Keep data/structural_transactions.csv for step 08. The 338-row snapshot stays separate. See [source definitions](DATA_HANDOFF.md) and [city joins](CITY.md). Updated city inputs may change counts. Generated raw and intermediate CSVs stay local.

Earlier pilot scripts, blank templates and superseded notes remain in [project history](https://github.com/tinsangbeeping/pba-project-team14/tree/b1792916ce76547538c0f938bb2711a78fa209a2/final_project). Milestone 4 stays unchanged.
