# How to defend the analysis in RStudio

Open [pba.R](pba.R) beside the [A1 poster](../poster/Team14_A1.pdf). Run the numbered sections in order, or run the whole file once and use the checks below in the Console. Work from the repository root.

```r
source("final_project/report/pba.R", encoding = "UTF-8")
```

## Match the R output to the paper and poster

| Check in RStudio | Report pages | A1 panels | What to explain |
|---|---|---|---|
| `nrow(d)`, `G`, `counts`, `medians` | 3 | 05 | Why 55,975 sales enter M5 and 4,555 enter the descriptive comparison |
| `formula(M5)`, `models` | 4 | 06 | Why M3 predicts almost as well and M5 answers the size question |
| `inference["size:roof", ]`, [check_se.R](check_se.R) | 5 | 07 | Why the standard error changes when transactions share an address |
| `headline`, [analysis.R](analysis.R) | 1, 4–5 | 01–04 | How 4.94% translates to 345 m and why the alternative gives 292 m |
| `quantile(draws$metres, c(.025,.975))`, [bootstrap.R](bootstrap.R) | 6 | 08 | How the 257–434 m bootstrap interval compares with the 255–439 m Fieller interval |
| [Diagnostics](checks.R) and [district estimates](figures/estimates_R.csv) | 7–9 | 08 and Q&A | What the models cannot establish about individual buyers |

After checking each result, use the [four-person rehearsal guide](../poster/README.md) to practise explaining the evidence and its limits.

## Lines 3–10 • What is an observation?

The script locates the output directory, defines a CSV reader, reads the compressed data and keeps the common sample. The helper on line 5 runs later, on line 59. Each row is one transaction. The model uses all three building types. The 4,555 top-floor walk-ups form a descriptive subset.

```r
c(screened=nrow(sales), complete=nrow(d), addresses=G)
sum(table(group)>1)
```

The counts are 70,168, 55,975 and 27,455. There are 9,111 address groups with multiple sales. The match call numbers addresses in order of first appearance. The stopifnot checks catch changes in data coverage. They cannot establish that the sample represents every home in Taipei.

## Lines 12–25 • What can we see before adjustment?

The filter selects top-floor walk-ups. The cut function puts exactly 30 ping into [30,35). The factor gives a label to the recorded mention. The table function counts sales. The tapply call computes a median for each cell. Interactive R draws both series with matching size bands.

```r
counts[4, ]
medians[4, ]
100*(medians[4,2]/medians[4,1]-1)
```

There are 548 sales without mention and 591 with mention. Their medians are 51.29 and 55.169 in NT$10,000 per ping. The 7.56% raw difference compares two medians over a range. The 4.94% regression result compares fitted geometric prices at exactly 30 ping, conditional on controls. Subtracting the two does not measure confounding.

## Lines 27–38 • Why center area at 30?

The walk-up category is the reference. One unit of mrt means 100 m closer because the script divides distance by −100. From 800 m to 700 m, the regressor changes from −8 to −7. The roof flag means the exact phrase was reported. A zero can include undisclosed extensions.

The lm function minimizes squared log-price residuals. Each update keeps the earlier terms and adds a block. Model 2 includes district and quarter indicators. Model 3 introduces service measures. Model 4 distinguishes top-floor status from recorded extensions. The colon in size:roof adds the product of the two variables. M5 shares the size interaction across classes and uses one MRT slope. Top-floor and roof are separate terms. M5 does not estimate an extra top-by-roof interaction.

```r
formula(M5)
sapply(fits,nobs)
coef(M5)[c("roof","size:roof","mrt")]
```

For walk-ups the fitted log gap is 0.048235 − 0.154170 × log(area/30). At 30 ping the second term vanishes. A 10% increase in size changes the log gap by −0.154170 × log(1.1), about −0.0147. The interaction is not a 15.4 percentage-point drop per ping.

## Lines 40–60 • Can we predict prices for held-out addresses?

The file supplies five fold assignments per address. Each of the five repetitions has five test folds. Every sale is held out once per repetition. All models share the partitions. This evaluates new addresses in the observed period. It does not test future years.

The model matrix contains the intercept, numeric columns, category indicators and products. Line 50 solves the ordinary least squares normal equations on training rows. Line 52 averages exponentiated training residuals. This smearing factor helps convert predicted log prices to the original scale because exponentiating an average log price generally differs from averaging prices.

```r
models
100*(1-models["M5","RMSE"]/models["M1","RMSE"])
models["M3","RMSE"]-models["M5","RMSE"]
```

Adjusted R² summarizes in-sample log-price fit. MAE averages absolute errors. RMSE gives large misses more weight. Held-out RMSE falls by 32.5% from M1 to M5, but only about 0.061 NT$10,000 per ping from M3 to M5. We use M5 to study size differences. Lines 59–60 compare the new scores with a benchmark after the fits.

## Lines 62–73 • What exactly do we test?

Transactions at a shared address may share omitted building characteristics. Lines 62–65 sum residual-weighted predictor rows within each address before forming the covariance matrix. CR1 uses a finite-sample correction. This changes uncertainty estimates and leaves the fitted coefficients unchanged. Different addresses may still be correlated within a neighbourhood.

```r
i <- inference["size:roof", ]
i
i$estimate/i$cluster_SE
2*pt(-abs(i$z),df=G-1)
i$estimate + c(-1,1)*qnorm(.975)*i$cluster_SE
100*expm1(inference["roof",c("lower","upper")])
```

The two-sided null is zero interaction. The estimate is −0.15417, clustered SE 0.01874, statistic −8.23 and p < 0.001. Under the null and model assumptions, a statistic at least this extreme would be unusual. The p-value is not the probability that the null is true.

The z column holds the standardized statistic. The script compares it with both a standard normal and a t distribution with 27,454 degrees of freedom. The displayed bounds use the normal approximation. The interaction interval is −0.1909 to −0.1174. The transformed 30-ping premium interval is about 3.66% to 6.24%. Use inference for clustered uncertainty. Ordinary summary(M5) uses different standard errors.

## Lines 74–82 • What does 345 metres mean?

```r
headline
100*expm1(b["roof"])
100*b["roof"]/b["mrt"]
quantile(draws$metres,c(.025,.975))
```

For otherwise comparable 30-ping walk-ups, a disclosure is associated with a 4.94% higher fitted price per recorded ping. A 100 m improvement in straight-line proximity has a fitted log difference of 0.013972. Equate the two log differences to get 345 m. Ratios of rounded percentage effects give a different answer.

[analysis.R](analysis.R) computes the 255–439 m Fieller interval using uncertainty in both coefficients and their covariance. [bootstrap.R](bootstrap.R) resamples addresses with replacement and refits M5 999 times. Lines 79–81 read those draws and take their 2.5th and 97.5th percentiles, 257–434 m. See [the R guide](PBA.md) for a full refresh. The alternative model gives 292 m. Changing assumptions and resampling observations address different sources of uncertainty.

**Closing answer.** Both fitted models suggest a smaller disclosure premium for larger homes. At 40 ping the main interval includes zero, so its sign is uncertain. The records lack actual additional area, walking routes and individual choices. They cannot establish causal willingness to walk.

## Why do the standard errors change? A second calculation

In PBA 12, page 6 defines a standard error as the spread of an estimator across repeated samples. Pages 29–30 illustrate why independence matters when combining variances. Page 37 standardizes a difference from a null value by its estimated standard error. The regression calculation here extends these ideas to transactions grouped at addresses.

Run these commands in order from the project root.

```r
source("final_project/report/pba.R", encoding="UTF-8")
source("final_project/report/check_se.R", encoding="UTF-8")
```

| M5 term | Coefficient | Usual SE | Address-clustered SE |
|---|---:|---:|---:|
| roof | 0.048235 | 0.006130 | 0.006282 |
| mrt | 0.013972 | 0.000212 | 0.000494 |
| size:roof | −0.154170 | 0.011539 | 0.018737 |

The OLS coefficient stays fixed. The usual covariance calculation assumes constant error variance and zero conditional covariance across sales. Clustering allows unequal variance and correlation within addresses. Among 27,455 address groups, 9,111 have multiple sales. This gives a reason to allow dependence, without proving its magnitude. The SE difference alone cannot separate unequal variances from within-address correlation.

- **62–63**. X has 55,975 rows and 54 columns. The inverse of X′X maps predictor-weighted residuals to movements in the coefficients.
- **64**. Multiply each row by its residual and sum by address. The result has 27,455 rows and 54 columns. For two contributions a and b, squaring their sum includes the cross term 2ab. This term can increase or decrease the estimate.
- **65**. Multiply each group score by the inverse from line 63, then cross-multiply those rows to sum their outer products. Apply the CR1 correction G/(G−1) × (n−1)/(n−54), approximately 1.000984. This correction alone is tiny. The result V is 54 by 54.
- **66–68**. The square roots of the diagonal give SEs. For a zero null value, the test statistic is the coefficient divided by its SE.
- **69–73**. Use two tails for either sign. The normal and t approximations agree closely here. The lower and upper columns use normal critical values. The final comment states the null for the interaction.

[check_se.R](check_se.R) checks each selected SE another way. It removes the linear contribution of the remaining predictors from the selected column, derives that coefficient’s sensitivity to each sale, then aggregates its residual contributions by address. The check stops if any SE differs from the matrix calculation by more than 1e-9. No extra package is required.

For interpretation, observations at separate addresses may still share local shocks. Clustering by address leaves that dependence unresolved. See [the sandwich package documentation](https://sandwich.r-forge.r-project.org/reference/vcovCL.html) for clustered covariance estimators.
