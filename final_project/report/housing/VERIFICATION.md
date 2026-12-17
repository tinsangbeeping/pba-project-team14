# Replication record · 17 December 2026

The base-R and Python checks were run on Debian 13 with R 4.5.0, using the shared 55,975 transactions, 27,455 addresses and the same five repeated address partitions. These are computational checks. They do not establish causal effects or independent student review.

## R checks

From the project root, run these commands in one R session.

```r
source("final_project/report/housing/compare.R", encoding="UTF-8")
source("final_project/report/check_se.R", encoding="UTF-8")
```

The first call refits the original M1–M5 through pba.R, then verifies the regrouped specifications below. Adjusted R², RMSE and MAE matched the saved Python columns within 0.00001. All four paired RMSE point differences passed the same tolerance.

| Model | Adjusted R² | RMSE | MAE |
|---|---:|---:|---:|
| Conventional | 0.635538 | 17.73014 | 12.29125 |
| Services | 0.645550 | 17.55779 | 12.17307 |
| M5 | 0.648405 | 17.53185 | 12.13929 |
| M6 | 0.648491 | 17.52868 | 12.13732 |

| Address-clustered joint test | Numerator df | F | p |
|---|---:|---:|---:|
| All additional M5 terms | 11 | 60.5127 | <0.001 |
| Services conditional on extensions | 5 | 84.5500 | <0.001 |
| Extensions conditional on services | 6 | 43.7424 | <0.001 |
| Management interactions in M6 | 2 | 1.7400 | 0.17554 |

Denominator df = 27,454. Tests use the same terms, sample and finite-sample correction as [compare.py](compare.py). [check_se.R](../check_se.R) independently reproduced three clustered standard errors via residualized predictors within 1e-9. [inspect.R](../inspect.R) reproduced the saved coefficient, median, leverage and 42 distance estimate rows in an isolated copy.

## Python checks

Run `python final_project/report/housing/verify_results.py` from the project root with the analysis dependencies. It uses a temporary directory so that a fresh step 17 cannot overwrite the archived geographic rows. All five comparison output tables and seven non-grid step 17 tables matched the stored data. The bootstrap in [compare.py](compare.py) recomputed the 2,000 paired draws. R checked the point differences and reads those percentile intervals.

## Scope

The 999-refit distance bootstrap was checked using its saved draws (middle 95% from 256.87 to 433.85 m). It was not rerun. The exact-coordinate grid is excluded from the shared file. The geographic figures and the grid joint test use the stored results. No new raw records were collected. See the [evidence map](TRACE.md) for the distinction between archived and refitted estimates.
