# What do Taipei homebuyers pay for?

[Run M1–M5 in base R](report/PBA.md) · [Poster, printing and Q&A](poster/README.md)

[Research article](../README.md) · [RStudio inspection script](report/inspect.R) · **[Final paper and station showcase](report/README.md)** · [Report PDF](report/report.pdf) · [Showcase PDF](report/showcase.pdf) · [R and Quarto](report/)


**How do transaction prices reflect access to everyday services and potential extra living space, and do those associations vary across districts or home sizes?**

**[Start with the unified M1–M5 analysis](UNIFIED.md)** and [comparison table](output/unified_models.csv). All five models use 55,975 sales at 27,455 doors. Structural and location controls account for most of the predictive improvement. MRT proximity shows the clearest regional pattern. Rooftop disclosures are informative for selected homes, while truck distance is sensitive to neighbourhood controls.

The [output guide](output/README.md) includes earlier focused analyses. Their samples and questions differ. The 937-sale matched walk-up analysis examines the floor trend within addresses. Use the unified models for comparing predictive contributions across features.

## Shared working data

```r
sales <- read.csv(gzfile("final_project/output/garbage_sales.csv.gz"), encoding = "UTF-8")
stopifnot(nrow(sales) == 70168, sum(sales$common_sample) == 55975)
model_data <- subset(sales, common_sample)
```

## Run the analysis

Run python final_project/17_unified.py from the repository root with numpy, pandas and scipy. The optional grid check requires local step 10 data.

## Rebuild only if needed

From the repository root, run 06 in R, then 08, 09, 10, 11 and 12 for services or steps 13–16 after step 10 for floor analyses in Python in numerical order. Install pandas, scipy, numpy, pyproj and pyshp. Keep data/structural_transactions.csv for step 08. The 338-row snapshot stays separate. See [source definitions](DATA_HANDOFF.md) and [city joins](CITY.md). Updated city inputs may change counts. Generated raw and intermediate CSVs stay local.

Earlier pilot scripts, blank templates and superseded notes remain in [project history](https://github.com/tinsangbeeping/pba-project-team14/tree/b1792916ce76547538c0f938bb2711a78fa209a2/final_project). Milestone 4 stays unchanged.
