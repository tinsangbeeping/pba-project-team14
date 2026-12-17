# Beyond Location · Team 14

[Final report, 18 pages](report/housing/Team14_Merged.pdf) · [Report source](report/housing/Team14_Merged.qmd) · [Analysis and printing](report/housing/README.md)

[A1 poster](report/housing/Team14_Poster_A1.pdf) · [Eight A4 sheets with trim marks](report/housing/Team14_A4_8_Trim.pdf) · [Eight borderless A4 sheets](report/housing/Team14_A4_8_Borderless.pdf)

The final analysis compares 55,975 Taipei transactions at 27,455 addresses. Waste access, management and extension disclosures together reduce held-out RMSE by 1.12% beyond conventional characteristics. The local waste-access association varies by building type.

---

## Earlier project material

The original links below refer to earlier work on rooftop extensions and MRT access.

# Taipei housing analysis

[Public article](../README.md) · [Report PDF](report/report.pdf) · [Poster and printing](poster/README.md) · [Digital showcase](report/showcase.pdf)

## Start in RStudio

Open `pba-project-team14.Rproj` and run the following from the repository root.

```r
source("final_project/report/pba.R", encoding = "UTF-8")
```

This refits M1–M5 in base R using 55,975 sales at 27,455 addresses. The script reads the cleaned data and saved address partitions directly. See the [RStudio guide](report/PBA.md) for setup and the [walkthrough](report/WALKTHROUGH.md) to match the output to the paper and poster.

## Follow the evidence

- [Working data and field definitions](output/README.md) explain how the sample was selected.
- [Five-model comparison](UNIFIED.md) and [prediction errors](output/unified_models.csv) show what each block of variables adds.
- [MRT equivalents](EQUIVALENTS.md) explain the distance calculation. The separate 937-sale study compares floors at matched addresses.
- [Report sources and rendering](report/README.md) cover Quarto, PDF generation and rehearsal.

## Shared working data

```r
sales <- read.csv(gzfile("final_project/output/garbage_sales.csv.gz"), encoding = "UTF-8")
stopifnot(nrow(sales) == 70168, sum(sales$common_sample) == 55975)
model_data <- subset(sales, common_sample)
```

## Regenerate the original Python benchmarks

Run `source("final_project/setup_python.R", encoding = "UTF-8")` in the RStudio Console from the repository root to install dependencies in a local environment and test steps 17 and 18 on a temporary copy. See the [Windows setup and checks](report/PBA.md#optional-python-check-in-the-rstudio-console).

Running the numbered scripts directly writes to the project output folder. Use the project environment and run 17 before 18 when intentionally updating benchmarks. The optional grid check requires local step 10 data.

## Rebuild only if needed

From the repository root, run 06 in R, then 08, 09, 10, 11 and 12 for services or steps 13–16 after step 10 for floor analyses in Python in numerical order. Install pandas, scipy, numpy, pyproj and pyshp. Keep data/structural_transactions.csv for step 08. The 338-row snapshot stays separate. See [source definitions](DATA_HANDOFF.md) and [city joins](CITY.md). Updated city inputs may change counts. Generated raw and intermediate CSVs stay local.

Earlier pilot scripts, blank templates and superseded notes remain in [project history](https://github.com/tinsangbeeping/pba-project-team14/tree/b1792916ce76547538c0f938bb2711a78fa209a2/final_project). Milestone 4 stays unchanged.
