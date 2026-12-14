# Start here

Use **[garbage_sales.csv.gz](garbage_sales.csv.gz)** for analysis. It contains one compressed CSV. R reads it directly using the [project example](../README.md). For Excel, decompress once and import as UTF-8. Earlier Team14_Data, Team14_ALL and Team14_City exports overlap. Never stack them with this file.

- 70,168 screened sales. One row per sale. No addresses, coordinates, original IDs or notes.
- 69,148 located sales. Missing location means unknown access. The other 1,020 remain in the file.
- 55,975 common_sample rows for the proposed adjusted comparisons. Check missingness before interpreting results.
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
