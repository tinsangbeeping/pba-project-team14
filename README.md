# The Value of Space and Accessibility in Taipei’s Housing Market

*Do everyday services and additional space help explain prices?*

**Team 14 · NTHU ISS4066 · Programming for Business Analytics**

[**Open the current report on main**](https://github.com/tinsangbeeping/pba-project-team14/blob/main/final_project/report/housing/Team14_Merged.pdf) · [Editable QMD](final_project/report/housing/Team14_Merged.qmd)

Pages 1–16 retain the imported paper with its updated title, “The Value of Space and Accessibility in Taipei’s Housing Market.” The supplemental analyses follow on pages 17–18. Use [main](https://github.com/tinsangbeeping/pba-project-team14/tree/main) for the report and current research poster. The team14-merged-report branch preserves the earlier poster; the older final-project-preparation branch preserves the earlier analysis.

[**Poster speaking guide (four speakers)**](final_project/poster/) · [Landscape A1 poster](final_project/report/housing/Team14_Poster_A1.pdf) · [Eight A4 sheets (trim margins)](final_project/report/housing/Team14_A4_8_Trim.pdf) · [Eight A4 sheets (borderless)](final_project/report/housing/Team14_A4_8_Borderless.pdf) · [Editable poster HTML](final_project/report/housing/Team14_Poster_A1.html) · [Screen presentation](final_project/report/showcase.pdf) · [Code and evidence](final_project/report/housing/TRACE.md)

Two apartments can be the same distance from the MRT, yet their residents may have very different evenings. One household can leave rubbish in a shared room. Another must meet a truck after work. Do public collection locations, building management and records of additional space tell us anything about prices once we know the usual housing characteristics?

**They improve predictions modestly.** Across 55,975 Taipei sales at 27,455 addresses, adding these records reduced prediction error by **1.12%**. The most revealing result was how much the association with the nearest evening stop changed when we compared homes on nearby streets.

## Why start with building type?

In a simple comparison, high-rises sold for 44.65% more per ping than walk-ups. After accounting for area, age, relative floor, district and sale quarter, that gap fell to 9.65%. The homes we were comparing differed in several ways at once.

![High-rise and mid-rise gaps narrow after adjustment. Lines show 95% address-clustered intervals.](final_project/report/housing/figures/building_gaps.png)

## How much does the extra information help?

We included MRT proximity and top-floor position in our baseline before adding waste access, management registration and extension disclosures. We fit linear models of log price per ping and evaluated predictions in the original price units. We held entire addresses out together, repeating five-fold validation five times.

| Model | Adjusted R² on log price | RMSE in NT$ per ping |
|---|---:|---:|
| Conventional baseline | 0.6355 | 177,301 |
| Add waste access and management | 0.6455 | 175,578 |
| Add extension records and interactions (M5) | 0.6484 | 175,318 |

The reduction in root mean squared error was **NT$1,983 per ping**. A paired bootstrap of saved prediction errors gave a 95% interval of NT$1,195–2,781. This measures how much prediction improved. Buyers did not necessarily pay that amount for a service.

Removing waste access from M5 raised error by NT$1,729 per ping. Removing management alone changed it by just −NT$5, with an interval spanning zero. The groups share information, so these changes cannot be added.

## Does a nearby stop imply a lower price?

![Evening-stop associations approach zero for walk-ups and mid-rises within 250 m cells. High-rises retain a negative association.](final_project/report/housing/figures/local_services.png)

For walk-ups, being 100 metres closer to an evening stop was associated with a 5.66% lower fitted price within districts. Within 250 m grid cells, the estimate moved to +0.18% (95% interval −0.67% to +1.04%). The local high-rise estimate remained negative at −2.49%. A distance can help predict where a property sits in the city even when nearby properties show little price difference.

We found insufficient evidence that management registration changes the waste-access relationships (joint p = 0.176). Registration tells us little about who actually takes out the rubbish. A follow-up study could verify disposal rooms, operating hours and routes.

## What the records leave out

We combined Ministry of the Interior sales with Taipei City address and service data across 12 districts from 2021 Q1 to 2026 Q3. Coverage in 2026 is incomplete. Straight-line distances may miss road barriers or historical changes in service locations. Sales reveal associations, while a buyer survey could establish which features people considered.

A secondary illustration on page 14 puts a 30-ping walk-up’s rooftop disclosure gap in familiar units. The fitted 4.94% difference corresponds to about 345 metres of MRT proximity in M5. It does not measure how far anyone would walk.

[Reproduce the analysis](final_project/README.md) · [Report source](final_project/report/housing/Team14_Merged.qmd) · [Verification](final_project/report/housing/TRACE.md#verification) · [AI disclosure](final_project/report/housing/AI_USE.md) · [Team Q&A](final_project/presentation/QA.md)

## Earlier work and shared data

- [Milestones 2–4](milestone/archive/README.md) contains the earlier reports, editable sources, figures and an exploratory regression archive. The three [milestone scripts](milestone/) run from the repository root.
- [Weekly snapshot and codebook](data/) stay at the root because [step 08](final_project/08_build_data.py) checks the processed snapshot. The [22 historical archives](PBA_2021-2026_data.zip) supply the final analysis.
- [Final project](final_project/) contains its own analysis, outputs, report figures and presentation materials.
