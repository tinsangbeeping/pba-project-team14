# What predicts Taipei prices across building types?

The biggest improvement comes from property characteristics, district and sale quarter. Among the added amenities, MRT proximity gives the largest improvement in prediction. A recorded rooftop extension is associated with a higher price for many comparable units, but its contribution to citywide prediction is small. Prices cannot identify an individual buyer's priorities.

## One sample, five nested models

[Results](output/unified_models.csv) · [Prediction gains](output/unified_gains.csv) · [Price contrasts](output/unified_effects.csv) · [Joint tests](output/unified_tests.csv)

All models use log price per ping from 55,975 complete sales grouped into 27,455 parsed doors. Walk-ups are the reference. Adjusted R² uses the log scale. Errors use 萬元/坪 on the original price scale.

| Model | Variables added | Adjusted R² | CV RMSE | CV MAE |
|---|---|---:|---:|---:|
| M1 | Building class | 0.1893 | 25.957 | 18.813 |
| M2 | Log ping, age, relative floor, district and transaction quarter | 0.6031 | 18.295 | 12.787 |
| M3 | MRT, evening truck and fixed-site distances, management organization | 0.6441 | 17.593 | 12.193 |
| M4 | Top floor, rooftop, other extension and balcony disclosure flags | 0.6451 | 17.591 | 12.192 |
| M5 | Building class interactions with evening distance, top floor and rooftop disclosure, plus rooftop disclosure × log(area/30) | 0.6484 | 17.532 | 12.139 |

M5 cuts RMSE by 32.5% from M1. M3 comes within 0.061 萬/坪 of M5. The M4 block is statistically detectable but the prediction gain over M3 is just 0.002 (paired interval −0.008 to 0.012). M5 helps interpret differences across building types. Use M3 for a concise predictive baseline.

## What the associations mean

- The high-rise versus walk-up contrast falls from 44.65% in M1 to 9.65% in M2. Large differences in the mix of properties and locations matter. M5 has no single constant building-class gap.
- Removing MRT distance from M5 raises held-out RMSE by 0.540. Removing both waste distances and related interactions raises it by 0.173. Removing all extension flags and related interactions raises it by 0.026. These changes overlap and cannot be added. Removing management alone changes RMSE by less than 0.001. Management does not establish private disposal.
- For 100 m closer to an entrance, M5 estimates +1.41% and the within-250 m model +2.17%. For evening truck stops, the corresponding walk-up estimates are −5.66% and +0.18%. The local interval spans zero. Distance may capture other street characteristics.
- At 30坪, recorded 頂樓加蓋 is associated with +4.94% for walk-ups, +12.45% for mid-rises and +5.41% for high-rises. The high-rise result is sensitive to specification. There are 2,344, 433 and 104 flagged top-floor sales respectively. Fifteen more flags occur off the recorded top floor and are retained. A missing mention is not verified absence.
- In M5 the predicted walk-up disclosure premium at 20坪 is 11.71% versus 0.39% at 40坪. A flexible check allowing class-specific size and age curves, size by top floor and class-specific disclosure slopes gives 7.74% versus 3.21%. The earlier matched-door analysis had 937 transactions and an inconclusive gap. The direction is suggestive, the size uncertain.
- The matched-door 6.62% top-floor estimate is a deviation from a local floor trend in taller walk-ups. The unified model instead uses a broad cross-section and relative floor. Its top-floor coefficient is a conditional intercept shift at equal relative floor, a comparison with limited overlap. Do not use it as a direct estimate of moving up one floor.

## Reproduction and uncertainty

From the repo root run python final_project/17_unified.py with pandas, numpy and scipy. The tracked [working CSV](output/garbage_sales.csv.gz) now includes all three extension flags. The optional 250 m check uses local ALL_city.csv from step 10 and absorbs district by square cell effects. It is a sensitivity model, excluded from the five-model prediction contest. Without local geometry, rerunning omits grid rows. To rebuild the working file run step 11 after step 10.

[Fold results](output/unified_folds.csv) use five repeats of five-fold validation with the same door assignments across specifications. Predictions use training-only mean exponentiated residuals for retransformation. RMSE pools squared errors across repeats and sales. This tests unseen doors, not future quarters or unseen neighbourhoods. Address groups may span multiple units. City features are contemporary proxies. The last year is incomplete.

[Residuals](output/unified_residuals.csv) use actual minus predicted price. In the highest predicted decile M5 underpredicts by 3.03 萬/坪 on average and RMSE reaches 30.90. High-rise RMSE is 20.83 versus 14.78 for walk-ups. Individual predictions remain imprecise.

Tests use CR1 door-clustered covariance, t intervals and Wald F tests. Tiny p-values stored as zero reflect numeric underflow. boot columns use 2,000 linearized door bootstrap draws. RMSE differences use paired resampling of doors with held-out losses fixed, without refitting all folds. They do not capture all model-selection uncertainty. Intervals are nominal and exploratory. Effects are percentage contrasts in conditional geometric prices. Distances use 100 m closer. The 20 versus 40 ratio contrast compares price ratios, not percentage-point differences.

## Do districts differ?

The [MRT district check](output/unified_mrt_district.csv) extends M5 and the grid check separately by allowing each district its own MRT slope. The joint test rejects a common slope even with neighbourhood controls (p = 0.0044). Within cells, 100 m closer corresponds to +3.63% in Zhongzheng, +2.15% in Da’an and −0.81% in Songshan. The Songshan interval spans zero. Individual districts have different distance ranges. This test does not establish pairwise rankings or preferences. The earlier [rooftop district study](output/roof_district.csv) had a different, smaller matched sample and did not find clear differences.
