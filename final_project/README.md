# Taipei housing prices and garbage collection access

**Start in [output](output/README.md).** The working dataset is already built. Open the repository's RStudio or Positron project and run

```r
sales <- read.csv(gzfile("final_project/output/garbage_sales.csv.gz"), encoding = "UTF-8")
stopifnot(nrow(sales) == 70168, sum(sales$common_sample) == 55975)
model_data <- subset(sales, common_sample)
```

## Question

Within Taipei districts, how much does price per ping differ for otherwise similar homes 100 metres closer to an evening garbage truck stop? Does the association vary by district or access to a fixed drop-off site?

Compare log price per ping with building type, area, age, relative floor, transaction quarter, district, management organization and MRT distance held constant. Compare a 100 m reduction in MRT distance on the same sample. Test district interactions jointly and check local distance ranges before interpreting contrasts. Use door groups for uncertainty and grouped validation. A shared door can cover multiple units. Cross-sectional prices alone cannot establish household preferences or causality.

Primary measure is evening distance. The 300 m indicator has little variation. Use all-day truck distance as a sensitivity check and fixed-site distance as an alternative service measure. Management organization and committee matches do not confirm private disposal. Retain fourth and top floors for secondary comparisons. Defer heat, orientation, feng shui, actual road frontage and private services until measured. See [first regression and service evidence](SERVICES.md).

## Rebuild only if needed

From the repository root, run 06 in R, then 08, 09, 10, 11 and 12 in Python in numerical order. Install pandas, scipy, numpy, pyproj and pyshp. Keep data/structural_transactions.csv for step 08. The 338-row snapshot stays separate. See [source definitions](DATA_HANDOFF.md) and [city joins](CITY.md). Updated city inputs may change counts. Generated raw and intermediate CSVs stay local.

Earlier pilot scripts, blank templates and superseded notes remain in [project history](https://github.com/tinsangbeeping/pba-project-team14/tree/b1792916ce76547538c0f938bb2711a78fa209a2/final_project). Milestone 4 stays unchanged.
