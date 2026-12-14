# Taipei housing and public waste alternatives

Does the price association of truck-stop distance vary with access to fixed drop-off sites across districts? Compare on the same sales, accounting for building type, location, sale quarter, area, age and MRT access. These tables describe coverage and medians. They do not estimate preferences.

## New sources and measurements

Taipei City Government, downloaded 2026-12-14. See output/city/sources.csv for download URLs and SHA256. Data adapted from the city under Taiwan's [Open Government Data License](https://data.gov.tw/license).

- [30 limited-hours collection sites](https://data.taipei/dataset/detail?id=1acf38f3-1509-4cb1-898a-9b1d4f31a3af). dropoff_m measures straight-line metres to the nearest listed site from the matched door in EPSG:3826. site_id links to dropoff_sites.csv with original hours and restrictions in 備註. dropoff_sites_1000m counts listed sites within 1 km. These are separate from truck schedules. Time-specific availability is unverified.
- [9,713 committee registration records](https://data.taipei/dataset/detail?id=d665fc9b-0f60-4d53-bd43-971ae8755680). committee_address_hits counts registry rows matching a normalized district and door after removing empty lane placeholders. Zero means no matched address, blank means no parsed transaction door. Matching can miss other entrances or include unrelated units. committee_hits counts sales with at least one match. This does not establish private disposal, staffing, fees or historical registration.
- [22,676 road-width annotations](https://data.taipei/dataset/detail?id=068be2c7-eea1-4303-91f8-fbf50c9b2aec). width_marker_distance_m measures distance to the nearest annotation midpoint. nearby_plan_width_m retains its labelled width within an exploratory 30 m cutoff. It may describe a different street. Actual frontage width, road alignment, window orientation and afternoon heat remain unknown.

## Reproduce from repository root

Install pandas, scipy, numpy, pyproj and pyshp. Follow DATA_HANDOFF.md through step 08, then run

    python final_project/09_all.py
    python final_project/10_city.py

09 expands the 23 source archives into ALL_transactions.csv and separate build, land and park detail tables joined by row_id. Aggregate each detail table before joining. The archive named 2026Q4 contains 115S3. Late 2026 is incomplete. 10 downloads missing city inputs to output/raw and writes output/ALL_city.csv locally. Compare hashes before reproducing with updated sources.

Use screened == TRUE for the 70,168 residential observations. output/city/district.csv and district_type.csv use this filter. Distance medians use located rows, price medians use all screened sales. Registry matches use parsed doors. Current city data are proxies for past conditions. Keep address-level output private.
