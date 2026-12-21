# Layout and export

## Read the real width (never recall it)
Put this in the paper's preamble temporarily, compile once, and read the log:
```latex
\typeout{COLUMNWIDTH=\the\columnwidth TEXTWIDTH=\the\textwidth}
```
Then `grep COLUMNWIDTH main.log`. Values are in pt. Pass them to the helper: `fs.fig_size(width_pt=..., aspect=...)`. Single-column figures use `\columnwidth`, wide ones `\textwidth`. Draw at final size; do not scale a big figure down in LaTeX or the text shrinks.

## Placement
- Important figures take full width. One row, one concept. If a key figure is alone, make a companion for the row instead of pairing it with an unrelated ablation.
- A figure sits within half a page of its first reference (Figure 1 and 2 may float ahead). Every figure and table is referenced at least once.
- Minor figures can go two per row. If a row will not fill, `wrapfigure`.
- Side-by-side figures: the gap between them is centred on the page; align the visual centre of gravity; subfigure titles all present or all absent; (a) and (b) caption first lines align.
- Rhythm: interleave figures and tables; avoid two consecutive pages with none.

## Export
- Plots and diagrams: PDF, vector. Photos and generated samples: PNG or JPG.
- Crop white space: matplotlib `bbox_inches="tight"`; other PDFs `pdfcrop in.pdf out.pdf`.
- Fonts embedded as TrueType (Type 42), not Type 3. `scripts/check_pdf.sh` verifies.
- Name files by role: `fig2a_returns.pdf`, `figS1_ablation.pdf`.
- Sync the Overleaf project with Dropbox so exported figures appear without manual upload.
