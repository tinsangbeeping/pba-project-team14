# Data preparation specification — Team 14

## Student proposal
Estimate how the market values residential features across regions, including daily convenience, garbage collection timing, management, western heat and feng shui. Prices reflect equilibrium associations, not direct individual preference rankings.

## Minimum viable dataset
Freeze a transaction cohort before estimating outcomes. Pilot the 247 Milestone 4 sales; expand to historical data only after archive schema audit. Main enriched cohort: explicit residential use, comparable price/area and verified spatial match; show attrition and compare with original cohort. Do not merge weekly snapshot into historical records without overlap checks.

| Priority | Input | Grain | Required fields | Acceptance |
|---|---|---|---|---|
| P0 | historical sales | sale | transaction ID, date, district, address, price, area, type, use, parking, age/floor when available | source units verified, duplicate audit |
| P0 | address matches | original district/address key | verified building ID, WGS84 longitude/latitude, source, date, quality | no ambiguous matches admitted |
| P1 | MRT entrances | entrance | ID, longitude, latitude, source, observed date | actual entrances, not station centroids |
| P1 | waste stops | physical collection location | stop ID, coordinates, source, observed date | deduplicate co-located route records with documented tolerance |
| P1 | waste schedule | stop/route/day/time | weekday, arrival, departure, validity dates | verify operating days; no invented days |
| P2 | building services | building/date | managed waste, 24h availability, fee, security, parcel reception, evidence | yes/no/unknown, never infer from type |
| P2 | unit comfort | unit/date | window orientation, shading, exposure, source | no building-to-unit assumption |
| P2 | access/cultural features | building or unit/date | lobby distance, road alignment, alley type, floor number | measured or verified, not subjective feng shui rating |

## Sources and acquisition
Historical archive: PBA_2021-2026_data.zip already in repository; run 01_audit_inputs.R. Inspect headers and units per file before creating mappings; MOI bulk files often report NTD and square metres, unlike Taipei weekly data (10k NTD/ping and ping). Convert only after verifying source metadata (1 ping = 3.305785 m2).
Address, MRT, waste: official portal links in RESEARCH_PLAN.md. Save immutable downloads locally, record exact resource URL, extraction date, encoding, CRS and validity in inputs/source_manifest.csv. Normalize into existing templates, never overwrite raw downloads. Current schedules used against past sales must be explicitly labeled contemporary proxy; primary time-aligned analysis requires verified historical validity.
Private services: sample buildings across type and district independently of price; record explicit evidence and observation date; unknown is NA. Do not publish private notes or unit-address joins.

## Derived feature definitions
| Field | Definition |
|---|---|
| log_price | log of comparable positive NT$10,000/ping price |
| log_area | log of comparable positive area in ping |
| age_years | sale date minus completion date, in years; invalid/missing stays NA |
| floor_number | single above-ground transaction floor parsed from verified field; mixed floors and basement separately flagged |
| mrt_distance_m | nearest entrance straight-line projected distance |
| waste_distance_m | nearest physical waste stop straight-line projected distance |
| waste_stops_300m | count of unique physical stops within 300m |
| evening_days_300m | distinct weekdays with any verified stop available 18:00–22:00 within 300m; NA if incomplete schedules |
| evening_options_300m | distinct stop/route/day scheduled visits overlapping 18:00–22:00; avoid duplicate visits |
| managed_garbage | confirmed actual service, 1/0/NA |
| garbage_24h | confirmed access hours, 1/0/NA |
| west_facing | verified unit main-window orientation, 1/0/NA |
| lobby_to_street_m | measured walking path, not straight-line address distance |

## Join and quality checks
Use sale -> original address key -> verified building ID -> spatial features. Preserve unmatched sales in a left join; record match status. For time-varying services join by building and validity dates, avoid future leakage. Report sample counts, missingness, match rates by district/type, duplicate keys, coordinate bounds, variation and common support. Never count unknown as no. Use same matched sample for nested model comparison; group CV and bootstrap by building where feasible. Set regional groups before inspecting price estimates. Do not fit regional interactions with sparse feature variation.

## Proposed handoff
A: archive inventory, harmonized transactions and source manifest.
B: address matching, MRT and waste locations/schedule, geocode quality report.
C: private management and optional comfort/access pilot (40–60 buildings), documented evidence.
D: integration, sample audit, model comparison and uncertainty.
These are proposed assignments, not confirmed team decisions.

## Run sequence
From repository root:
1. Rscript final_project/01_audit_inputs.R
2. Inspect output/archive_inventory.csv and output/address_candidates.csv.
3. Fill source manifest and normalized inputs from real sources.
4. Rscript final_project/02_spatial_pilot.R
5. Rscript final_project/03_check_readiness.R
No regression until coverage and quality checks pass. The readiness report is diagnostic, not a certificate of validity.
