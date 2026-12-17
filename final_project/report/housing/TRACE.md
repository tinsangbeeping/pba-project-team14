# Team 14 · Evidence behind the merged paper

[Read the 18-page report](Team14_Merged.pdf) · [Editable source](Team14_Merged.qmd) · [Build instructions](README.md)

Pages 1–16 reproduce the imported report, including its title, subtitle, original contents, page order and disclosure. Appendix A on page 17 adds a summary, Table 7A and the grid joint test. Appendix B on page 18 explains the distance interval. Both appendices use existing estimates. The original contents list covers the original paper.

## Version history

- [Archived 16-page source and PDF](https://github.com/tinsangbeeping/pba-project-team14/tree/c05587b8226e737fdfd825ce749510a179127c39/final_project/report/housing/drafts/16-page) · The archived revision has different AI disclosure wording on page 16 from the imported PDF. Their extracted analytical text matches.
- [Archived 15-page alternative](https://github.com/tinsangbeeping/pba-project-team14/tree/c05587b8226e737fdfd825ce749510a179127c39/final_project/report/housing/drafts/15-page) · Source of the additional omission table and appendix approach.
- [First merged revision](https://github.com/tinsangbeeping/pba-project-team14/tree/9c1960019f41802d8b878858eb3dad2be4cbc5ce/final_project/report/housing) · This earlier merge changed the title and pagination. The active paper restores the imported title and pages. Historic drafts are retained in Git history.

## Trace a number to its source

| Imported page → merged page | What changed or stayed | Computation and evidence |
|---|---|---|
| 1–2 → 1–2 | Original title and contents | The supplemental summary on p. 17 draws on pp. 8–10. |
| 3–5 → 3–5 | Motivation and sample | [Milestone 4](../../../milestone4_submission_2page.pdf), [sample construction](../../11_garbage.py), [sample check](sample.py), [working data](../../output/garbage_sales.csv.gz) |
| 6–8 → 6–8 | M1–M5 and high-rise gap | [pba.R](../pba.R), [17_unified.py](../../17_unified.py), [high_vs_walkup in M1 and M2](../../output/unified_effects.csv), [model metrics](../../output/unified_models.csv) |
| 9 → 9 | Reordered baseline and 1.12% gain | [compare.py](compare.py), [folds](../../output/door_folds.txt), [models](models.csv), [paired gains](gains.csv), [joint tests](tests.csv). Divide the Conventional → M5 gain by conventional RMSE. |
| 9 → 17 | New Table 7A with four omission intervals | [17_unified.py](../../17_unified.py) and [unified_gains.csv](../../output/unified_gains.csv). Use omit_transport, omit_waste, omit_extensions and omit_management versus M5. Multiply by 10,000 before rounding. |
| 10 → 10, 17 | Added test of equal slopes by class | [grid250 contrasts](../../output/unified_effects.csv) and [grid250 / evening_by_type](../../output/unified_tests.csv). This test differs from the M6 management test. |
| 11 → 11 | Management interactions | [compare.py](compare.py), [coverage](coverage.csv), [contrasts](contrasts.csv), [M6 test](tests.csv), [R check](compare.R) |
| 12–13 → 12–13 | Size, uncertainty, prediction diagnostics | [visuals.R](../visuals.R), [checks.R](../checks.R), [coefficients](../figures/coefficients_R.csv), [errors](../../output/unified_residuals.csv), [district tests](../../output/equivalent_tests.csv) |
| 14 → 14 and 18 | Added Appendix B on the coefficient ratio and bootstrap | [analysis.R](../analysis.R), [bootstrap.R](../bootstrap.R), [draws](../figures/door_draws.csv), [distance estimates](../figures/estimates_R.csv), [leverage check](../figures/influence_R.csv) |
| 15–16 → 15–16 | Original conclusion, references and calculation index | [Source](Team14_Merged.qmd) and [renderer](render_merged.py) |

The paired bootstrap uses 2,000 resamples of fixed validation losses. The distance interval uses 999 full M5 refits. Figures 1–2 use [report_figures.py](report_figures.py). Figures 3–5 use [inspect.R](../inspect.R) and its source scripts. Report prose and tables are snapshots. Reconcile them manually after an input change.

Exact coordinates are excluded from the shared data. The neighbourhood results can be checked against saved rows but cannot be refitted from the shared table alone. Run step 17 in a temporary copy if local coordinates are absent, to preserve the archived grid rows.
