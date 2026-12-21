---
name: figure-maker
description: Make and review figures and tables for papers: result plots (matplotlib, vector PDF), method and overview diagrams (HTML/CSS to vector PDF, or Draw.io/TikZ), tables (booktabs-style, no vertical rules) and captions. Use when asked to plot results, draw Figure 1 or a pipeline diagram, fix a figure that looks unprofessional, size a figure for a venue, or audit figure fonts, colors and export. Ships a matplotlib style helper, an HTML diagram template and a PDF font checker.
---

# Figure maker

Union of the **HKUST DIAL handbook** figure chapters, **figure-designer** (which figures a paper needs and their narrative role), the **Princeton figure guide** (style, fonts, layout, export) and **academic-figure-skill** (question-first, data integrity, QA). It both designs and builds. Originals of figure-designer are archived in `~/.claude/skills-archive/2026-12-21/`.

## Precedence (higher wins)

1. **Integrity:** real data only, nothing dropped or smoothed silently, honest axis ranges, error bars and n defined.
2. **User and venue:** the user's instruction, the venue template and real column width from the `.tex`.
3. **Princeton guide:** Arial/Helvetica, black text and arrows, faint dashed grid, round ticks, landscape plots, no bold in diagrams, vector PDF, no vertical table lines.
4. **figure-designer:** role of the figure (Motivated Example, Solution Overview, Results), paradigm choice, audit severity. Its tool matrix and palette defaults (ColorBrewer/Viridis, Figma) yield to layer 3 where they differ (see table below).
5. **academic-figure-skill / Nature mode:** only when a Nature, Cell or Science family journal is named.

| Topic | figure-designer says | Ruling |
|---|---|---|
| Min font | at least 8 pt after scaling | keep, and also near caption size (guide) |
| Palette | ColorBrewer qualitative / Viridis | start from `figstyle.COLORS`; Viridis or blue-orange for sequential/diverging heatmaps; colorblind-safe either way |
| Diagram tool | PowerPoint then Figma | HTML/CSS to vector PDF first, PowerPoint/Keynote for heavy manual work, never Google Slides |
| Plot tool | Matplotlib/Seaborn in `plot_utils.py` | `figstyle.py` (matplotlib), seaborn only if restyled to match |
| Caption | first sentence states the core finding | keep, plus detail for core figures, smaller than body |
| Grid | none specified | faint dashed on line plots; off in Nature mode |

Core test (from the Princeton figure guide): **a reader should get your core claim from the key figures and tables alone, at most glancing at captions.**

## Workflow

0. **Role.** Decide whether this is the Motivated Example (Figure 1), the Solution Overview, or a Results figure, and read the matching file in `references/roles/`. Pick one of its canonical paradigms and say why the others fit less well. A supporting figure uses the Results guidance as a base. The Motivated Example must use the same running example as the Introduction (ask the user to confirm).
1. **Question first.** What does this figure let the reader conclude? One figure, one message. If the user gives data with no question, ask what they want to show before plotting.
2. **Pick the form.**
   - Numbers over a variable or across methods: matplotlib plot (`references/plots.md`).
   - Method, pipeline, idea comparison: diagram (`references/diagrams.md`).
   - Exact numbers: table (`references/tables-captions.md`).
   - Existing screenshot to make editable: use the `drawio-reconstruction` skill.
3. **Get the real width.** Do not guess the venue. Ask for the `.tex`, or have the user run the macro in `references/layout-export.md`, and read `\columnwidth` and `\textwidth`. Pass it to the helper as `width_pt`.
4. **Build with the helper.** Start from the closest file in `examples/` (plots) or `templates/` (diagrams). Plots use `scripts/figstyle.py`. Keep the source script next to the PDF.
5. **Never alter the data.** Use every row the user gave. No downsampling or "representative" subsets. If a plot is heavy, rasterize the data layer only (`rasterized=True`). If you drop anything, say exactly how much and why.
6. **Export vector.** PDF for plots and diagrams, with fonts embedded (Type 42). PNG/JPG only for photos and generated samples.
7. **Check.** Run `scripts/check_pdf.sh FILE.pdf` (fonts embedded, no Type 3) and look at the figure at 100% zoom in the compiled paper. Then go through `references/qa-checklist.md`.
8. **Track.** Keep `references/figure-todos.md` as the running checklist for a paper.
9. **Deliver** the PDF, the source, and a one-line note on size and fonts.

## Defaults that matter most

- **Font:** Arial (or Helvetica) for all figure text, never a serif. Text close to caption size, a bit larger is fine, never much smaller. Too-small text is the most common mistake.
- **Black:** text, borders and arrows pure black. Gray only for secondary things, and never the darkest color.
- **No bold** in diagrams (a few emphasised words at most). No ALL-CAPS labels, no shadows, no gray curved arrows, no gray dividers. That is the "AI-generated HTML" look.
- **Plots:** landscape rectangle, hand-set round tick values, faint dashed grid on line plots, sharp-cornered bars, thin lines, direct labels where possible, no red-green only encoding.
- **Diagrams:** one simple core idea; full pipeline goes in a later figure or the appendix. Thin black box borders, short thin sharp arrows, text filling its box, colored background blocks instead of divider lines.
- **Tables:** no vertical lines, numeric columns equal width, bold only the best per column.
- **Captions** one or two sizes smaller than body, below the figure, detailed for core results.
- Do not lean on text-to-image models for diagrams. Direct editing beats prompting.

## Conflicts and precedence

Where the Princeton guide and the Nature-style rules disagree, follow Princeton (the user publishes at ML and finance venues, not Nature/Cell/Science). Examples: faint dashed grid on line plots is on; sizes come from the venue's real column width, not 89/183 mm. Nature-style mode (journal widths, 5 pt floor, no grid, `references/nature-notes.md`) only when the user names a Nature, Cell or Science family journal.

## Files

- `scripts/figstyle.py`: `apply()`, `fig_size()`, `nice_ticks()`, `save()` (PDF + PNG, tight bbox, Type 42). Run it directly for a demo.
- `scripts/check_pdf.sh`: lists fonts via `pdffonts`, fails on Type 3 or non-embedded fonts.
- `scripts/html2pdf.sh`: Chrome headless to vector PDF, then `pdfcrop`.
- `templates/diagram.html`: clean academic diagram skeleton. `templates/layouts.html`: three layout options side by side to choose from.
- `templates/table-macros.tex`: the MAE table commands and a good-table example.
- `references/roles/`: the three figure roles, tool matrix and universal design rules from figure-designer (precedence applies).
- `references/figure-guide.md`: the amalgamated guide (iron rules, three roles, plot and diagram style, tool choice). Read first.
- `references/figure-todos.md`: staged TODO checklist from plan to submission.
- `references/examples.md`: caption, plot-brief and diagram-brief examples.
- `examples/`: runnable code. `ex_line_sensitivity.py`, `ex_grouped_bar_main.py`, `ex_ablation.py`, `ex_tradeoff_scatter.py`, `ex_heatmap.py`, `ex_box_stability.py`, `ex_multipanel.py`, and `run_all.sh` (builds everything and checks fonts). Data in them is illustrative; replace before use.
- `templates/diagram_*.html`: Motivated Example (failure case), 3-column pipeline, offline/online overview.
- `references/`: plots, diagrams, tables and captions, layout and export, QA checklist, Nature notes.
- `CREDITS.md`: sources and licences.
