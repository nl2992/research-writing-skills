# Figure TODOs

Copy the list into the working notes and tick as you go. Stages are in order.

## A. Plan (before any tool)
- [ ] Core claim of the paper in one sentence; which figure carries it.
- [ ] List the figures: Motivated Example, Solution Overview, Results (which questions), appendix figures. Each has one message.
- [ ] Running example chosen (real, concrete, failure case) and shared with the Introduction.
- [ ] Paper sketch on paper for Figure 1 and the overview; layout agreed with the advisor.
- [ ] Real column width and text width read from the `.tex` log (`layout-export.md`).
- [ ] Palette decided once: Ours color, baseline grays, 1 or 2 extra colors, same meaning in every figure.

## B. Data
- [ ] Results table complete (every dataset, every baseline, every seed).
- [ ] No dropped rows. If any were dropped, count and reason written down.
- [ ] Metrics and direction known (higher or lower is better) and stated on the axis.
- [ ] Error bars defined (std, s.e.m., CI) and n known.

## C. Build
- [ ] Plots: copy the closest `examples/ex_*.py`, replace the arrays, set `COL` to the real width.
- [ ] Ticks hand-set and round; aspect landscape; faint dashed grid on line plots.
- [ ] Ours highlighted; second encoding present (marker, hatch or direct label).
- [ ] Diagrams: copy the closest `templates/diagram_*.html`, ask for 3 or 4 layouts first, keep the source.
- [ ] Module names equal section headings; input and output explicit.
- [ ] Tables use `templates/table-macros.tex`; no vertical lines; bold best only.

## D. Export and check
- [ ] PDF exported (plots with `fs.save`, diagrams with `html2pdf.sh`).
- [ ] `check_pdf.sh` says OK (fonts embedded, no Type 3).
- [ ] Cropped; no white margin.
- [ ] Open in the compiled paper at 100% zoom: text readable, near caption size.
- [ ] Grayscale or color-blind simulation still readable.
- [ ] Axis ranges honest; truncated axis stated in the caption.

## E. Caption and text
- [ ] First sentence of the caption states the finding.
- [ ] Caption defines error bars, n, thresholds, evaluation set, abbreviations.
- [ ] Figure referenced in the text, near its position, with 1 or 2 sentences of analysis.
- [ ] Typos checked after the last edit (caption included).
- [ ] Caption smaller than body text, below the figure, spacing tuned.

## F. Paper-level pass
- [ ] Fonts and colors consistent across all figures.
- [ ] Mix of figure types; figures and tables interleaved; no two pages in a row without one.
- [ ] Key figure at full width; side-by-side figures aligned and centred.
- [ ] Appendix figures follow the same standards; "see Appendix" targets exist.
- [ ] Source scripts and HTML committed beside the PDFs.

## G. Final submission
- [ ] All figures vector; PDF fonts embedded in the final paper PDF (`pdffonts main.pdf`).
- [ ] Figure text legible in the page-limit-trimmed version.
- [ ] Anything generated with AI help is disclosed if the venue requires it.
