# How much closer to the MRT corresponds to a rooftop disclosure?

For a 30坪 top-floor walk-up, M5 estimates a 4.94% price-per-ping difference associated with recorded 頂樓加蓋. This corresponds to about 345 m closer to an MRT entrance (95% interval 255–439 m). The model with building-type-specific gradients gives 292 m (221–365 m). Around 300 m is a useful classroom example. These are comparisons between estimated price associations. The data do not show a household exchanging extra space for a longer commute.

| Area | M5 premium | MRT metres closer (95% interval) | Years newer (95% interval) | Type-specific MRT metres |
|---|---:|---:|---:|---:|
| 20坪 | 11.71% | 793 (658–935) | 13.8 (11.5–16.0) | 460 |
| 30坪 | 4.94% | 345 (255–439) | 6.0 (4.4–7.6) | 292 |
| 40坪 | 0.39% | 28 (−98–154) | 0.5 (−1.7–2.7) | 173 |

**Age is a fragile benchmark.** M5 pools age across building classes and estimates +0.81% per year newer. Allowing age, MRT, size and top-floor size relationships to vary by building type gives −0.37% per year newer for walk-ups. A stable positive number of years cannot be established. This cross-sectional contrast does not measure depreciation over time. The difference between 20坪 and 40坪 also depends on the model. The smaller matched-door study in step 16 was inconclusive.

## District comparison

[All 36 district-size combinations and two city models](output/equivalents.csv) · [Joint tests](output/equivalent_tests.csv) · [Reproduce](18_equivalents.py)

Run python final_project/18_equivalents.py from the repository root. The tracked CSV supplies the same 55,975 sales and 27,455 doors as step 17. The target is the flagged versus unflagged contrast for a top-floor walk-up of a specified recorded transfer area. Actual rooftop area is unknown. The 4,555 top-floor walk-ups provide context for the contrast. The full sample informs common slopes.

The district model adds district interactions with MRT and age across classes and with top status and disclosure for walk-ups. It pools the disclosure-by-log-size gradient. District differences in the gradient itself are therefore not tested. The joint F tests address equality of each set of slopes (11 and 27,454 degrees of freedom), not pairwise rankings or equality of ratios. The district disclosure test gives p = 0.004 here. The earlier within-door test used 937 transactions and a different comparison, with p = 0.429. Treat local findings as exploratory.

A 30坪 example illustrates the denominator. Beitou and Zhongshan show similar disclosure premiums (10.14% and 9.32%). The estimated MRT association per 100 m is 0.86% in Beitou and 3.08% in Zhongshan. As a result, the equivalent distances are 1,131 m and 293 m. A larger distance can reflect a weaker transit gradient. It does not prove stronger preferences for space.

## How to read the CSV

Divide the disclosure log-price coefficient at the target size by the log-price coefficient for 1 m closer or one year newer. Solve for each comparison separately. The script checks that converting back recovers the same premium. It uses door-clustered CR1 covariance and pointwise Fieller 95% intervals incorporating coefficient covariance. No adjustment for multiple comparisons. Blank ratios mean an unstable or nonpositive denominator. If an interval includes zero there is no clear positive equivalent. Negative values indicate the reverse direction.

Distances are straight-line to an entrance. A given home cannot move closer than its current distance. nearby_n and nearby_flagged describe top-floor walk-ups within 2.5坪 of each size. The span90 columns are the 95th minus 5th percentiles across top-floor walk-ups in the area. Avoid interpreting conversions beyond this range literally. Songshan has no stable positive MRT denominator. Da’an has extremely wide intervals. Beitou at 20坪 exceeds the central distance and age ranges. These models are descriptive and do not establish causal effects or identify buyer preferences.
