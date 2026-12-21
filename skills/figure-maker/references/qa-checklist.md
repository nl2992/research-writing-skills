# QA checklist

Run before delivering a figure. Adapted in part from academic-figure-skill (Apache-2.0), reduced to what applies to ML and finance papers.

**Message**
- [ ] One message; a reader gets it from the figure alone.
- [ ] Every panel answers a stated question; no filler panels.
- [ ] All user data used; any dropped rows or columns reported with counts.

**Text**
- [ ] Arial/Helvetica everywhere; nothing serif.
- [ ] Smallest text readable at 100% zoom in the compiled PDF and near caption size.
- [ ] Sentence case; no ALL-CAPS; no bold except a few words.
- [ ] Units and axis labels present. Symbols match the paper's notation.

**Plots**
- [ ] Landscape; round hand-set ticks; faint dashed grid on line plots.
- [ ] Colors consistent across panels, not default, color-blind safe, no red-green-only cue.
- [ ] Error bars and n defined in the caption; p-value format defined.
- [ ] Bars are sharp rectangles; legends do not cover data; direct labels where possible.

**Diagrams**
- [ ] Core idea only; thin black borders; thin sharp black arrows; text fills boxes.
- [ ] No gray text, shadows, divider lines or AI-style decoration.

**Export and layout**
- [ ] Vector PDF; `check_pdf.sh` passes (fonts embedded, no Type 3).
- [ ] Cropped; drawn at final width, not scaled in LaTeX.
- [ ] Referenced in the text near its position; caption detailed and typo-free.
- [ ] Source script or HTML kept beside the PDF.
