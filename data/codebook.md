# Codebook — Taipei housing sales (Milestones 3–4)
Source: Taipei City Actual Price Weekly Data, file RPWeekData(1151103).csv.

| Variable | Description | Notes |
|---|---|---|
| CASE_T | Transaction type | Keep 買賣 |
| CASE_F | Transaction category | Keep 房地(土地+建物) and 房地(土地+建物)+車位 |
| DISTRICT | Taipei administrative district | Original Chinese labels |
| SDATE | Transaction date | ROC date; first 3 digits used for year |
| year | Gregorian transaction year | ROC year + 1911 |
| UPRICE | Reported sale unit price | NT$10,000 per ping for sales; verified against official metadata |
| price_per_ping_10k_ntd | Plot outcome | Copy of UPRICE, positive records only |
| TPRICE | Total transaction price | NT$10,000 |
| FAREA | Reported building area | Total transferred building area in ping; may include parking area; must be positive |
| BUITYPE | Building type | Original Chinese labels |
| building_group | Derived building type | High-rise, mid-rise with elevator, walk-up; other/missing unclassified |
| FDATE | Building completion date | Mostly missing in this snapshot; not used for age plots |
| ELEVATOR | Elevator indicator | Reserved for later analysis |
| UPNOTE | Whether reported unit price includes parking | 是 = yes, 否 = no |
| PAREA | Parking area | Ping |
| PPRICE | Parking price | NT$10,000 for sales |
| PBUILD | Registered main building use | 住家用 identifies explicitly residential use; other values are not necessarily residential |
| PARKTYPE | Parking category | Reserved for later analysis |

**Cleaning:** Exclude rent/pre-sales/land-only/parking-only; require valid positive UPRICE and FAREA, district and year. The plotting script uses only 2026 transactions and requires at least 5 observations per displayed district/type. No outlier trimming or imputation is applied. Snapshot coverage is not a random sample of the full market.


**Milestone 4 audit (2026-12-03):** The original sample contains 247 recorded sales in two building-type categories (158 high-rise, 89 walk-up); 32 report parking-inclusive unit prices and 148 explicitly report residential use. The headline uses published UPRICE and total FAREA without further parking adjustment. The sample is not restricted to residential use. Sensitivity checks exclude parking-inclusive records and/or restrict to 住家用. No exact duplicates or duplicate district/address/date/price/area combinations were found in the headline sample. These checks do not prove unique legal transaction identities.

Official definitions: https://data.gov.taipei/dataset/detail?id=a9a97996-3a55-46c8-9076-e5ebdefad6dc
Parking calculation: https://lvr.land.moi.gov.tw/jsp/qa.jsp
