# Plots (matplotlib)

Use `scripts/figstyle.py`. Source rules: Princeton figure guide (CC BY 4.0).

```python
import os, sys; sys.path.insert(0, os.path.expanduser("~/.claude/skills/figure-maker/scripts"))
import figstyle as fs
fs.apply()
fig, ax = plt.subplots(figsize=fs.fig_size(width_pt=COLUMNWIDTH_PT, aspect=0.62))  # read from the .tex log
...
ax.set_yticks(fs.nice_ticks(y.min(), y.max()))
fs.save(fig, "fig_results")      # fig_results.pdf + fig_results.png
```

## Rules
- Arial/Helvetica for all text. Check ticks, legend, axis labels, titles. Size near caption size.
- Y ticks are round values (30, 50, 70 or 7.5, 8.0, 8.5), set by hand. Never leave auto ticks like 30.3, 71.1.
- Line and scatter plots are landscape (width/height about 1.4 to 1.7). Never portrait, avoid square.
- Faint dashed grid behind line plots. Off for bars unless it helps.
- Bars: sharp rectangles, no rounded corners, no 3D, no pie charts.
- Color: iterate, do not take defaults. Start from `figstyle.COLORS` (#483e8c, #1b76d2, #dc8969 plus support colors). Same meaning, same color across all panels. Never rainbow/jet.
- Heatmaps: avoid red-green; use blue-orange or a single-hue sequential map. Diverging maps centre on the real zero.
- Redundant encoding when color carries a key comparison: marker shape, line style or direct label.
- Error bars: say in the caption what they are (std, s.e.m., CI) and n.
- Statistics: exact p-values where space allows; define asterisk thresholds in the caption.
- Big scatter: `rasterized=True` on the data layer only; axes and text stay vector.
- Include concrete examples when the work is data-centric or generative. For vision generation show samples, not only numbers.

## Variety
Mix plots, bars, heatmaps, diagrams and qualitative samples across the paper. Do not make every figure the same type, but do not force variety.

## Data integrity
Plot all the data given. No silent subsetting, no filling or smoothing that the user did not ask for. If the script needs a different data shape than the user has, ask which columns to use.
