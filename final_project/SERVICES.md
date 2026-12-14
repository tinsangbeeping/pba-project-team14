# Does easier garbage disposal command a price premium?

## First evidence

Among 55,975 sales, the estimated walk-up price difference per 100 m closer to an evening truck stop changes from −5.56% with district controls to −0.60% within 500 m grid cells and +0.20% within 250 m cells. Both local intervals include zero. High-rise estimates stay negative but shrink substantially. No clear walk-up premium emerges. The estimates cannot isolate truck noise, service use, street quality or selection of stop locations.

[Model table](output/evening_model.csv) uses log price per ping. Grid 0 means district indicators. Grids 500 and 250 absorb district by projected square cell using TWD97 metres, retaining singleton rows that contribute no within-cell variation. Controls include sale quarter, building type, management organization, log area, age, relative floor, MRT distance and fixed-site distance. Evening distance slopes differ by building type. Negative distances in 100 m units make positive estimates mean higher prices closer to the amenity. The last contrast in each block compares walk-up and high-rise price ratios. CR1 intervals cluster by 27,455 parsed doors and do not cover spatial dependence between doors. These are exploratory individual intervals. A 100 m contrast assumes linearity and may exceed local support. Current schedules may differ from those at sale.

## What the service records establish

[Profile evidence](data/service_profiles.csv) is a targeted sample of public 樂屋網 community directory search results for Taipei districts checked 2026-12-14. Searches explicitly targeted both 社區統一處理 and 自行處理. Each row includes its source URL. The labels reflect indexed descriptions, without on-site or historical confirmation. Mixed, pending and unclear records are marked review. Refrigeration is coded only when mentioned. A shared area does not establish staff pickup, fees, a private hauler or 24-hour access.

Of 198 unique profiles, 64 shared and 39 self-disposal addresses matched 676 screened sales by district and exact normalized street number. Another 11 matched profiles require review. Street numbers can cover several buildings and one community may have multiple entrances. Count these as candidate matches only. The [cross-tab](output/service_check.csv) counts distinct doors within each group, which may overlap. No classified walk-up sales matched. Profiles reporting self-disposal include high-rise sales with a management organization. Do not infer service from management or building class, estimate population prevalence, or assign the profile to other entrances. No service variable enters the price models.

## Reproduce

Run python final_project/12_services.py from the repository root after steps 06 and 08–11. The local full city export and the working CSV must come from the same run. For further validation, sample doors independently of service labels across all building classes, check actual service dates and compare similarly located properties. Measure afternoon heat separately using unit-facing windows and surrounding obstructions.
