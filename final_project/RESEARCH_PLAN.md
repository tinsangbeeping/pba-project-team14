> Historical planning notes. See [city data](CITY.md) and [archive handoff](DATA_HANDOFF.md) for completed acquisition and coverage.

# Research plan and investigation log — 2026-12-14

## 1. Team proposal (student and instructor discussion)
Move beyond explaining the high-rise premium to investigating which housing features command different relative implicit price premiums across regions. Candidate features: waste collection distance and timing, private property management, lobby/access friction, west-facing heat, shading, feng shui and road alignment. More functions may command positive premiums, but signs and magnitudes are empirical questions. Instructor feedback motivates regional priorities; transactions alone cannot establish individual preferences.

## 2. Proposed approach
Primary feasible extension: scheduled public waste accessibility versus MRT accessibility, with building-type and regional interactions where supported. Private managed disposal is a separate, independently verified feature; RULE is not a substitute. Compare meaningful increments (e.g. 100m shorter distance), confidence intervals, and formal interaction tests. Retain Milestone 4 baseline, refit on common matched samples, use building-grouped validation and cluster-aware inference where feasible. Do not select regions based on observed premiums. Environmental and feng shui features remain exploratory pending valid measurement.

## 3. Independently audited existing CSV
485 cleaned records: 2019=1, 2020=19, 2021=30, 2022=31, 2023=28, 2024=32, 2025=6, 2026=338.
Milestone 4 sample: 247 (158 high-rise, 89 walk-up), 246 distinct LOCATION strings (not verified building IDs).
RULE, FDATE, TBUILD, BUILD_NAME, MB_AREA, SB_AREA and PU_AREA: all 247 missing.
SBUILD, LOCATION, ELEVATOR, UPNOTE, PAREA, PPRICE: zero missing.
BUILD_R/L/B: 22 missing each; PBUILD: 5 missing.
ELEVATOR: all 158 high-rise yes, all 89 walk-up no. Cannot separately identify elevator effect in this sample.
Historical archive exists but not yet inspected; do not claim coverage or schema.

## 4. Verified official source catalog
- Address coordinates: https://data.taipei/dataset/detail?id=b7c8e724-1e98-45ee-a0bd-f3840623ed97
- Garbage route points and scheduled arrival/departure: https://data.taipei/dataset/detail?id=6bb3304b-4f46-4bb0-8cd1-60c66dcd1cae
- MRT entrance coordinates: https://data.taipei/dataset/detail?id=cfa4778c-62c1-497b-b704-756231de348b
- Public accessibility features (optional): https://data.taipei/dataset/detail?id=2b58f15a-dec6-4b9d-91be-4eaccfda5ae7

Metadata verified, records not yet downloaded or joined. Waste catalog lists arrival/departure and routes, but weekday validity must be verified separately. Never infer daily service from a listed time.

## 5. Next actions and blockers
Run 01_audit_inputs.R locally and inspect archive_inventory.csv. Archive exceeds ordinary connector file retrieval limits and container GitHub network is unavailable. Acquire geographic source files, verify coordinate CRS and time coverage, normalize addresses without dropping ambiguous multi-address cases, and audit geocoding by district/type. Pilot verified private services with unknown distinct from no. Do not commit raw unit-address joins or manual private-service evidence to public repo without privacy review.

## 6. Update format
Every project update: Your proposal; My proposed approach; Investigation; Findings; GitHub changes; Next actions and unresolved issues.
