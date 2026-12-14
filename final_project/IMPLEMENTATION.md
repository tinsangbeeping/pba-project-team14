# Implementation status

## Your proposal
Regional relative valuation of residential features, including daily convenience and environmental/cultural factors.

## Implemented now
04_prepare_structural.R uses existing 338 eligible 2026 records, adds mid-rise, parses single above-ground floor conservatively, preserves parking/use indicators and constructs candidate building group keys. 05_structural_models.R restricts to explicit residential use and non-parking-inclusive prices, uses a common complete sample, fits baseline, floor and layout models, and conditionally tests geographic heterogeneity in floor valuation. Geographic groups are a proposed exploratory grouping, not a buyer preference classification. Candidate address CV is approximate, not verified building-level CV.

## Run
Rscript final_project/04_prepare_structural.R
Rscript final_project/05_structural_models.R

Outputs under final_project/output (gitignored). Current official spatial inputs remain header-only; no waste, MRT, management or thermal effects estimated. Historical archive still needs local inventory. R scripts not executed in assistant environment. No invented observations.
