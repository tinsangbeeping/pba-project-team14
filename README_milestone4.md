# Milestone 4 — reproduction

Run from repository root with R, Quarto, LaTeX, knitr and rmarkdown installed:

```sh
Rscript script/1_prepare_data.R
Rscript script/3_verify_milestone4.R
quarto render milestone4_submission.qmd --to pdf
```

The headline is an associational building-type comparison, not a causal or prediction claim. Expected raw/cleaned/headline counts: 1428/485/247; 158 high-rise, 89 walk-up. Expected gaps: 56.5%, 50.7%, 49.0%. Bootstrap intervals: 41.3–73.0%, 37.1–65.3%, 34.6–64.0%. The audit script also checks parking, registered use, duplicate keys and held-out errors. See data/codebook.md for definitions. Original v4 is preserved. Independent calculations were checked against repository data; run the R/Quarto commands locally to verify the native renderer. Submit only the concise PDF.
