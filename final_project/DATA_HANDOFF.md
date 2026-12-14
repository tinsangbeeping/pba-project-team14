# Taipei data handoff · 14 December 2026

For current analysis see output/README.md. This note documents intermediate files. Keep the snapshot separate because sales can overlap. No regression was run. Identifying rows and the full registry stay out of Git. See data/audit for aggregate checks.

## Rebuild from the repository root

Run Rscript final_project/06_acquire_official_data.R or save the three resource downloads listed there in final_project/output/raw with the specified names. The MRT file uses CP950 and the other two use UTF-8. Compare SHA256 with data/audit/sources.csv because the endpoints change. Then run

    python -m pip install pandas scipy pyproj
    python final_project/08_build_data.py

Use Python 3.11 or newer. This standalone path reads the archive directly and supersedes step 07 for this export. Do not run 07 afterwards as it writes overlapping names. No need to fill pilot templates or run 02. Read CSVs as UTF-8, with IDs and ROC dates as character strings.

## Row definitions

- historical_raw_normalized preserves 33 source columns with English names and adds dates, conversions, age, flags and archive identifiers. English metadata rows are skipped. ROC year + 1911. Age is elapsed days / 365.25 with negative ages missing. Price is reported NT$/m² × 3.305785 / 10000. Area in ping includes parking if included in transferred area. Parking treatment can vary. Relative floor requires one parseable above-ground floor within the building height.
- historical_transactions selects 2021–26 by sale date, three building classes, land with building ± parking, positive area and unit price, unique nonblank ID. Includes nonresidential use. historical_spatial adds all address results and review flags. review_sales contains composite repeats (district, address, date, floor, price, area) or dates after the internal marker quarter. A flag is not proof of error.
- residential_screened further requires 住家用 and excludes review flags and notes containing 親友, 親屬, 關係人 or 二親等. Other notes remain, including potentially special sales. Check notes before inferring market values. Missing spatial and age values remain missing. Archive periods are releases, not a census. Inspect periods.csv before time comparisons.
- snapshot_spatial adds the same features to the existing 338 rows, retaining snapshot IDs.

## Spatial fields and limits

The 2026-12-14 downloads contained 1,159,286 address rows, 390 MRT entrances and 4,012 collection entries at 3,888 distinct coordinate pairs. These are contemporary proxies. No historical validity dates or weekdays are assumed. Taipei waste data can miss nearby points across city boundaries.

Normalize text width, remove city/district prefix and recognized floor suffix, retain house subnumbers and district, and accept only a single distinct coordinate per parsed door. A door is neither a legal building ID nor a verified lobby. Unparsed, ambiguous and absent matches stay blank. Registry coordinates are treated as TWD97 TM2 zone 121 (EPSG 3826), checked empirically against 594 distinct matched stop addresses. Median offset 11 m, maximum 1080 m. Inspect stop_offset_review.csv for offsets above 100 m. These checks do not establish individual accuracy.

Distances in metres use straight lines from door to nearest published entrance or stop, not walking paths. Counts use a 500 m MRT radius and 300 m garbage radius. evening_stop_times_300m counts distinct stop and arrival-minute pairs starting at 18:00 or later, including 24xx service times. It is not a weekly frequency. Schedule minutes count from service-day midnight. The stop ID is local to this download. Link nearest_stop_id to stop_id. Traffic, private services, fees and actual household use are unknown.

## Manual verification

Start with manual_check_24.csv (two matched doors per district). Check district, number and map pin. Record sources and dates in separate notes. For actual rubbish service, staff, 24-hour access and unit orientation, use the repository building_services and unit_features templates with verified IDs. Do not infer these from management_org or the street direction. Note flags are keyword hits, not evidence of absence. Review presale/split filings before using age or interpreting a sale date. Do not publish exact addresses or notes.
