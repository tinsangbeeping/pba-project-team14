# Team 14 · Evidence behind the merged paper

[Read the 18-page report](Team14_Merged.pdf) · [Editable source](Team14_Merged.qmd) · [Build instructions](../README.md#build-the-pdf)

Pages 1–16 retain the imported report's subtitle, original contents, page order and disclosure. The final title has been updated to “The Value of Space and Accessibility in Taipei’s Housing Market”; the analysis is unchanged. Appendix A on page 17 adds a summary, Table 7A and the grid joint test. Appendix B on page 18 explains the distance interval. Both appendices use existing estimates. The original contents list covers the original paper.

[Verification](#verification) · [Run the analysis](../README.md)

## Version history

- [Archived 16-page source and PDF](https://github.com/tinsangbeeping/pba-project-team14/tree/c05587b8226e737fdfd825ce749510a179127c39/final_project/report/housing/drafts/16-page) · The archived revision has different AI disclosure wording on page 16 from the imported PDF. Their extracted analytical text matches.
- [Archived 15-page alternative](https://github.com/tinsangbeeping/pba-project-team14/tree/c05587b8226e737fdfd825ce749510a179127c39/final_project/report/housing/drafts/15-page) · Source of the additional omission table and appendix approach.
- [First merged revision](https://github.com/tinsangbeeping/pba-project-team14/tree/9c1960019f41802d8b878858eb3dad2be4cbc5ce/final_project/report/housing) · This earlier merge changed the title and pagination. The active paper restores the imported pages; its title was subsequently updated at the team's request. Historic drafts are retained in Git history.

## Trace a number to its source

| Imported page → merged page | What changed or stayed | Computation and evidence |
|---|---|---|
| 1–2 → 1–2 | Updated title; original contents | The supplemental summary on p. 17 draws on pp. 8–10. |
| 3–5 → 3–5 | Motivation and sample | [Milestone 4](../../../milestone/archive/milestone4_submission_2page.pdf), [sample construction](../../11_garbage.py), [sample check](sample.py), [working data](../../output/garbage_sales.csv.gz) |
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

## Verification

Replication record for 17 December 2026, using [main at 3058afc](https://github.com/tinsangbeeping/pba-project-team14/tree/3058afc).

The base-R and Python checks were run on Debian 13 with R 4.5.0, using the shared 55,975 transactions, 27,455 addresses and the same five repeated address partitions. These are computational checks. They do not establish causal effects or independent student review.

### R checks

From the project root, run these commands in one R session.

```r
source("final_project/report/housing/compare.R", encoding="UTF-8")
source("final_project/report/check_se.R", encoding="UTF-8")
```

The first call refits the original M1–M5 through pba.R, then verifies the regrouped specifications below. Adjusted R², RMSE and MAE matched the saved Python columns within 0.00001. All four paired RMSE point differences passed the same tolerance.

| Model | Adjusted R² | RMSE | MAE |
|---|---:|---:|---:|
| Conventional | 0.635538 | 17.73014 | 12.29125 |
| Services | 0.645550 | 17.55779 | 12.17307 |
| M5 | 0.648405 | 17.53185 | 12.13929 |
| M6 | 0.648491 | 17.52868 | 12.13732 |

| Address-clustered joint test | Numerator df | F | p |
|---|---:|---:|---:|
| All additional M5 terms | 11 | 60.5127 | <0.001 |
| Services conditional on extensions | 5 | 84.5500 | <0.001 |
| Extensions conditional on services | 6 | 43.7424 | <0.001 |
| Management interactions in M6 | 2 | 1.7400 | 0.17554 |

Denominator df = 27,454. Tests use the same terms, sample and finite-sample correction as [compare.py](compare.py). [check_se.R](../check_se.R) independently reproduced three clustered standard errors via residualized predictors within 1e-9. [inspect.R](../inspect.R) reproduced the saved coefficient, median, leverage and 42 distance estimate rows in an isolated copy.

### Python checks

Run `python final_project/report/housing/verify_results.py` from the project root with the analysis dependencies. It uses a temporary directory so that a fresh step 17 cannot overwrite the archived geographic rows. All five comparison output tables and seven non-grid step 17 tables matched the stored data. The bootstrap in [compare.py](compare.py) recomputed the 2,000 paired draws. R checked the point differences and reads those percentile intervals.

### Full rebuild in a temporary copy

The separate R run of [bootstrap.R](../bootstrap.R) reproduced all 999 saved draws byte for byte. The 2.5th and 97.5th percentiles were 256.87 m and 433.85 m.

For the geographic check, five of the six city resources matched the recorded hashes. The current waste schedule contained one malformed latitude. Removing the surrounding space and trailing comma from that field in a temporary copy allowed steps 08–18 to run. Compared with the shared file, three nearest-stop distances and 42 counts of stops within 300 m changed. The evening distances, common sample and reported model results were unchanged. The shared data and the original scripts were left intact.

Step 17 with reconstructed coordinates and the shared sales reproduced the seven unified tables, including the 250 m grid rows. The joint test for evening distance by building type gave F(2, 27454) = 8.8542 and p = 0.000143. The standard quick check skips these rows because the public table omits precise coordinates.


### Windows / Positron replication (17 December 2026)

A team member reported successful local output from Python 3.12.6, the base-R comparison, the independent clustered-SE check, the R diagnostics, and the full bootstrap. The Python verification printed all 12 PASS lines; the comparison printed its PASS line for model metrics, four clustered tests and four RMSE differences. The 999 regenerated distance draws gave 256.8705–433.8527 m. This confirms the reported endpoints, not a byte-for-byte comparison of the Windows file. This local run used the shared sample; it did not rebuild the raw coordinates.

After that run, the plotting call in pba.R was qualified as graphics::axis to prevent the figure helper from masking it in a reused R session. Step 08 now normalizes the documented trailing comma in latitude strings, rejects missing values and retains the coordinate checks. The normalization was tested on representative strings, but the revised full raw pipeline has not yet been run end-to-end. Setup no longer requires optional poster files. No models, saved estimates or report pages were changed. The published paper retains its historical pinned links; use the [current main branch](https://github.com/tinsangbeeping/pba-project-team14/tree/main) for subsequent code fixes.

## Final submission readiness

The [course instructions](https://j1yoo.github.io/teaching/pba-milestones/) and [course page / AI policy](https://j1yoo.github.io/teaching/pba/) distinguish the paper, code, showcase, peer evaluation and AI-use requirements. The final rubric and upload details are on eeclass.

- Report and public article: [18-page PDF](Team14_Merged.pdf), [source](Team14_Merged.qmd), [public README](../../../README.md).
- Reproducibility: use the commands above and the [analysis guide](../README.md). The raw rebuild is separate from the quick check and should run in a separate copy.
- AI assistance: the [disclosure](AI_USE.md) is the public summary; the team must privately supply the original AI responses and its own critical evaluation and contributions as required. Do not publish private chat records, student identifiers or peer ratings in Git.
- Showcase: [four-person rehearsal and questions](../../presentation/QA.md); each member should be ready to explain the data, methods, results and limitations.
- Before submitting: the team must check the actual eeclass rubric, confirm each member's contribution and complete the upload and peer evaluation. This record does not certify that those steps have been completed.
