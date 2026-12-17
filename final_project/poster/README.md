# Beyond Location · Team 14

[Final report, 18 pages](../report/housing/Team14_Merged.pdf) · [Report source](../report/housing/Team14_Merged.qmd) · [Analysis and printing](../report/housing/README.md)

[A1 poster](../report/housing/Team14_Poster_A1.pdf) · [Eight A4 sheets with trim marks](../report/housing/Team14_A4_8_Trim.pdf) · [Eight borderless A4 sheets](../report/housing/Team14_A4_8_Borderless.pdf)

The final analysis compares 55,975 Taipei transactions at 27,455 addresses. Waste access, management and extension disclosures together reduce held-out RMSE by 1.12% beyond conventional characteristics. The local waste-access association varies by building type.

---

## Earlier project material

The original links below refer to earlier work on rooftop extensions and MRT access.

# The Value of Space and Accessibility in Taipei’s Housing Market

*Evidence from Rooftop Extensions and MRT Proximity*

How do Taipei housing prices reflect the value of extra space relative to MRT access? We compare sales of top-floor walk-ups with and without a recorded rooftop extension, then express the adjusted price difference in metres of MRT proximity. At 30 ping, the main model gives 345 metres and a more flexible model gives 292 metres.

## A1 landscape • eight sheets

[Full A1 PDF](Team14_A1.pdf) · [A1 PowerPoint](Team14_A1.pptx) · [Eight A4 sheets](Team14_8xA4.pdf) · [Explain the R code](../report/WALKTHROUGH.md)

For a print shop, use the 841 × 594 mm PDF. For an ordinary printer, use the eight-page PDF, portrait A4, actual size, single-sided, one page per sheet. Arrange 01–04 above 05–08. The assembled sheets measure 840 × 594 mm. Only white margins lose the extra 1 mm. For a revised A1 PDF, run `python tile_a1.py` in this folder with PyMuPDF.

## Editing and reproduction

[R analysis](../report/pba.R) · [Paper](../report/report.pdf)

The PowerPoint has editable titles, text and tables. The two plots are embedded R images. Refresh the main plot with [figure.R](figure.R) from this folder after running the report analysis. The bootstrap plot comes from [checks.R](../report/checks.R). Replace the images in PowerPoint after updating them. Export one full-size PDF, then run `python tile_a1.py` with PyMuPDF if you need fresh tiles. That utility is optional for the analysis and the ready-made PDFs.

## Four unassigned speaking parts

1. **A, question (01 and 04).** Consider two comparable 30-ping walk-ups in Taipei. One sale mentions a rooftop extension. How much closer to the MRT would the other home need to be for their predicted prices per ping to match? We also ask whether the answer changes with recorded area.
2. **B, data and models (05 and 06).** Each row is a transaction. Explain the filters from 70,168 to 55,975 and the two groups among 4,555 top-floor walk-ups. Compare the 30–35 ping medians before adjustment.
3. **C, findings (02 and 03).** At 30 ping M5 gives +4.94%. The same fitted log-price change corresponds to 345 m of straight-line MRT proximity. The alternative gives 292 m. The 40-ping M5 interval crosses zero.
4. **D, checks (07 and 08).** M3 predicts almost as well. M5 lets the disclosure premium vary by area. Resampling addresses gives 257–434 m for the middle scenario. Invite questions about the assumptions.

## Questions to practise

**Would someone walk 345 m further?** The model compares prices. It measures neither walking routes nor individual preferences. A route study would need pedestrian networks, crossings, entrances and travel times.

**Why might garbage access still matter?** Residents may spend time carrying waste, and management teams may incur labour costs. We observed neither the handler nor the cost. The walk-up estimate per 100 m closer to an evening stop changes from −5.66% to +0.18% within small neighbourhoods, with the local interval spanning zero. This leaves both explanations open.

**How would a buyer use this?** Compare homes with similar recorded area and check actual usable space, access and the walking route separately. Price per recorded ping can rise mechanically when unrecorded area is included in the sale.

Based on the [undergraduate showcase guidance](https://j1yoo.github.io/teaching/pba-milestones/). Review the course platform for any additional instructions. ChatGPT and Codex assisted with analysis, checking, writing and poster preparation.
