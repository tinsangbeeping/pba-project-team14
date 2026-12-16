# Working data and results

**[Unified results](../UNIFIED.md)** · [M1–M5 table](unified_models.csv) · [Prediction gains](unified_gains.csv) · [District MRT estimates](unified_mrt_district.csv)

The current working CSV includes rooftop, balcony and other extension disclosure flags. Older downloads without those columns cannot reproduce step 17.

Use **[garbage_sales.csv.gz](garbage_sales.csv.gz)** for analysis. It contains one compressed CSV. R reads it directly using the [project example](../README.md). For Excel, decompress once and import as UTF-8. Earlier Team14_Data, Team14_ALL and Team14_City exports overlap. Never stack them with this file.

- 70,168 screened sales. One row per sale. No addresses, coordinates, original IDs or notes.
- 69,148 located sales. Missing location means unknown access. The other 1,020 remain in the file.
- 55,975 rows with `common_sample` set to TRUE for M1–M5. Check missingness before interpreting results.
- [garbage_by_district.csv](garbage_by_district.csv) is a 12-row coverage check. Use located as denominator for evening and fixed-site counts. [city](city) contains supporting summaries, fixed-site hours and source hashes. Do not append summaries to sales.

## Reading the fields

Price is in NT$10,000 per ping. Floor area includes parking where reported. Relative floor is the unit floor divided by building height. door_group is a within-export grouping code for parsed doors. Committee hits count registration records at the door, not actual garbage services.

Distances are straight-line metres rounded to the nearest metre. waste_distance_m uses any truck stop. evening_distance_m uses stops with a scheduled arrival at or after 18:00 including after-midnight service codes. evening_stops_300m counts distinct stop locations. evening_available indicates at least one. dropoff_m uses fixed limited-hours sites. mrt_distance_m uses station entrances. Counts and flags use unrounded distances, so boundary rows may differ after rounding. Other numeric measures are rounded to three decimals.

City features reflect current sources applied to historical sales. Weekdays, household use and walking routes are unknown. The 2026 releases are incomplete. Local rebuilds create additional intermediate files which are excluded from Git.

## First analysis

[Evening distance models](evening_model.csv) and [service profile check](service_check.csv) are results, not additional sales. Read [methods and limitations](../SERVICES.md) before using them.

[Near-stop sensitivity](near_stop.csv) compares two distance cutoffs. See [interpretation](../SERVICES.md).

## Floor numbers

[Floor comparisons](floor_numbers.csv) are a separate exploratory analysis. Run python final_project/13_floors.py after step 10. The script uses screened sales with a parsed door and valid single floor from local ALL_city.csv. It does not require a truck location.

For floors 4, 8 and 14, compare the target floor with its two neighbours. The primary no_top sample requires the upper neighbour below the roof. Each door, building class and height group must contain the target and at least one neighbour. all_three requires both neighbours. no_notes drops sales with any remarks. including_top permits the upper neighbour to be the top floor.

Log price per ping is adjusted for group fixed effects, sale quarter, log area and a linear floor trend. pct is the percentage deviation from that trend. For the top comparison, fit the upper three floors in buildings of at least five storeys and estimate the top floor deviation from the trend inferred from lower floors. The extension check excludes recorded rooftop and other extension flags only. Restricting the sample can change which groups qualify. Groups with fewer than 20 qualifying door groups per model are omitted.

Intervals use CR1 clustered by door, class and height group. They are nominal 95% intervals without multiple-testing adjustment. Recorded floors may differ from marketed labels. Differences cannot establish beliefs, motivations or causal effects.

## How much of the walk-up top-floor premium is associated with 頂樓加蓋?

[Paired models](rooftop.csv) · [Cluster bootstrap](rooftop_bootstrap.csv) · [Code](../14_rooftop.py)

The same 937 upper-floor sales in 409 address and height groups give a 6.62% premium before adding the disclosure and 4.07% for unflagged top floors afterwards. The change is 2.55 percentage points (paired bootstrap 95% interval 0.95 to 4.28), or 38.5% of the initial point estimate using unrounded numbers. The ratio is descriptive and sensitive to the baseline. The remaining premium's interval includes zero.

Of 438 top-floor sales, 196 explicitly mention 頂樓加蓋 and 242 do not. None of the 499 lower-floor records carries this flag. Unflagged extensions may exist. Disclosures cannot identify extra usable area, its value per ping, or causal effects. The adjusted comparison between flagged and unflagged top floors pools differences across groups with a shared floor trend. It does not require two different top-floor sales at each address.

Run python final_project/14_rooftop.py from the repository root after step 10. The script uses local ALL_city.csv, the same upper-three-floor trend as step 13, and identical sales within each pair of models. In rooftop.csv, estimates are percentages except the change in percentage points. Intervals use clustered delta-method standard errors with paired scores, so baseline endpoints differ slightly from the log-scale intervals of step 13. The bootstrap separately resamples 409 whole groups 5,000 times with replacement, using the same draws for both models and a percentile interval for the change.

Other checks add balcony and other extension flags to both models, expand wording to 頂樓增建, 頂樓另有增建 and 頂樓鐵皮加蓋, or restrict buildings to five storeys. Reductions range from 2.37 to 2.91 percentage points. The earlier no-extension check in step 13 dropped records and changed the eligible groups. It cannot isolate the change on a fixed sample.

## Is the rooftop-extension premium higher in expensive districts?

[District estimates](roof_district.csv) · [Price-level trend](roof_trend.csv) · [Percentage-point contrasts](roof_gap.csv) · [Reproduction script](../15_districts.py)

The answer is inconclusive. The six higher-priced districts have an estimated 2.84% premium versus 5.81% in the lower six. The gap is −2.97 percentage points (95% interval −12.01 to +6.07). A continuous interaction predicts a −1.72 point change going from 50 to 60 萬/坪. Leaving out Beitou changes that estimate to +0.23 points. The district jackknife two-sided trend p-value is 0.459. Twelve districts provide limited precision.

The premium compares recorded 頂樓加蓋 with no such disclosure among top floors. It differs from the 6.62% overall top-floor premium. The model uses the same 937 sales in 409 door and height groups as step 14, with group intercepts, quarter controls, log floor area, a common linear floor slope and district-specific ordinary top-floor effects. Regional extension effects are fitted separately in one model, as a linear interaction with local price in another and as two pooled price tiers in a third. Tier estimates therefore differ from simple averages. Run python final_project/15_districts.py after step 10 from the repository root.

District price is the median of other screened walk-up sales on interior floors with parsed addresses, excluding all study doors (8,885 sales). It is a pooled nominal benchmark in 萬元/坪, held fixed in inference. Timing and housing composition may differ. The trend file reports percentage changes in the flagged/unflagged price ratio per 10 萬/坪. The gap file reports changes in the premium in percentage points. It uses delete-one-district jackknife intervals with 11 degrees of freedom.

District intervals use delete-one-door-group jackknife standard errors and local group counts minus one for t critical values. The approximate joint Wald F(11,408) for equal premiums is 1.019 (p = 0.429). Holm-adjusted p-values instead test each premium against zero. Beitou barely passes that individual check (0.0489). This does not establish that Beitou differs from another district. Datong has only two flagged top sales. Treat all estimates as exploratory associations, not a ranking or evidence of a causal return.

## Does a smaller home command a larger 頂樓加蓋 premium?

[Size bands](roof_size.csv) · [Contrasts and uncertainty](roof_size_tests.csv) · [Code](../16_size.py)

The continuous model predicts +6.42% at 20坪 and +3.63% at 40坪. The difference is +2.80 percentage points (95% interval −5.92 to +11.51). Allowing separate estimates by size band gives no clear evidence of different premiums across bands (joint F(4,408) = 0.765, p = 0.549). The <20坪 estimate of +9.93% is based on 27 flagged and 37 unflagged top sales. Comparing it directly with 35坪 or more gives a 6.60 point gap (−4.31 to +17.51). A positive premium within a band alone does not establish a difference between bands.

Run python final_project/16_size.py from the repository root after step 10. Same 937 sales and 409 door-height groups as step 14. Counts in the band table cover 438 top floors. The other 499 sales anchor the floor trend. Area is recorded transfer area, potentially including parking, and cannot measure actual rooftop space. Unflagged means no explicit 頂樓加蓋 note.

The outcome is log price per ping. Within-group centering absorbs district levels and other features constant for each door and building height. The model adjusts for quarter, log area, linear floor, district-specific top-floor and disclosure effects, and separate size interactions for top floor and disclosure. District log contrasts use fixed weights from all 438 top sales, giving the same district mix at every size. The continuous model uses a common size slope for the disclosure premium across districts. The band model instead uses category indicators and their interactions. Estimates borrow information across districts where local size ranges are sparse.

The log slope tests change per 10坪. Size estimates are percentages, gaps are percentage points, and joint_F tests equal band effects. Uncertainty uses delete-one-door-height-group jackknife standard errors with t intervals and an approximate Wald F test. Individual intervals are exploratory without adjustment for multiple comparisons. Checks add other extension flags, impose a common district disclosure premium, or restrict to 10–45坪 and restore comparable groups. The 20 versus 40 gap ranges from 1.66 to 3.54 points across checks, with every interval spanning zero.

[Step 18 — MRT and age equivalents for rooftop disclosures](../EQUIVALENTS.md) includes the city comparison, district results and uncertainty checks.
