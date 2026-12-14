# Final project: implicit valuation of residential convenience
## Current data release
See [city data and rebuild instructions](CITY.md), [district results](data/city/district.csv), [district by building type](data/city/district_type.csv) and [drop-off locations and hours](data/city/dropoff_sites.csv). Steps 08–10 supersede the pilot workflow below for the complete export.


## Research plan
Preserve Milestone 4 as baseline. Primary question: does the price association of scheduled municipal waste accessibility differ by building services and location? Management organization (RULE) is a proxy, not evidence of managed waste. Actual managed disposal needs independent verification. No causal or individual preference claims.

## Order of work
1. Inspect the existing PBA_2021-2026_data.zip before importing. Do not concatenate with weekly snapshot without checking overlapping transaction IDs and schema/units. Run `Rscript final_project/01_audit_inputs.R`.
2. Pilot the 247 existing high-rise/walk-up sales. Generate unique candidate addresses; manually verify ambiguous matches. No invented coordinates. Keep source and match quality.
3. Obtain official Taipei address coordinates, MRT entrances and garbage collection stops/schedules. Normalize into the CSV templates in this folder. Record extraction dates, CRS, actual schedule days and historical availability. Current schedules are not automatically valid for earlier sales.
4. Run `Rscript final_project/02_spatial_pilot.R` after filling input templates. Outputs are local, not automatically committed. Distances are straight-line in metres (EPSG:3826).
5. Audit coverage by district/type, management variation and repeat-building counts. Pilot manually verified services on 40–60 buildings. Unknown is NA, not zero.
6. Fit same-sample structural baseline then MRT, waste distance and management interaction. Only add regional interactions with sufficient overlap; bootstrap by building, use grouped CV. Compare meaningful contrasts with uncertainty. Report cross-sectional market associations, not buyer priorities as established facts.

## Sources
- Taipei weekly prices: https://data.gov.taipei/dataset/detail?id=a9a97996-3a55-46c8-9076-e5ebdefad6dc
- Historical data: https://data.gov.tw/en/datasets/18703
- Taipei open data portal: https://data.taipei/ (search 臺北市垃圾車點位路線資訊, 捷運車站出入口座標, 門牌位置數值資料; confirm current download and schema).
- Building services: independently verified public listing or field observation, with observation date and evidence.

No external data has been acquired or matched yet. Do not treat template rows as observations. The historical archive is only inventoried, not assumed compatible.
