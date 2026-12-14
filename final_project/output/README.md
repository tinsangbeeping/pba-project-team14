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
