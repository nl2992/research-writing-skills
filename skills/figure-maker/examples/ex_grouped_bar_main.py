"""Grouped bars: main results across datasets. Ours highlighted, baselines muted, values on bars, honest axis."""
# ILLUSTRATIVE DATA ONLY. Replace arrays with the real results; never ship these numbers.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as fs
fs.apply()
COL = 252  # pt: replace with \columnwidth read from the .tex log
OUT = os.environ.get("FIG_OUT", ".")

datasets = ["Dataset 1", "Dataset 2", "Dataset 3"]
methods = {"Baseline A": [61.2, 58.4, 63.0], "Baseline B": [64.8, 60.1, 65.5], "Ours": [70.3, 66.7, 71.9]}
colors = {"Baseline A": "#c9c9c9", "Baseline B": "#8d8d8d", "Ours": fs.COLORS[0]}
hatch = {"Baseline A": "", "Baseline B": "//", "Ours": ""}   # second cue besides color
w = 0.26
x = np.arange(len(datasets))
fig, ax = plt.subplots(figsize=fs.fig_size(width_pt=COL, aspect=0.62))
for i, (m, v) in enumerate(methods.items()):
    bars = ax.bar(x + (i - 1) * w, v, w, label=m, color=colors[m], hatch=hatch[m], edgecolor="black" if hatch[m] else "none", linewidth=0.4)
    for b, val in zip(bars, v):
        ax.text(b.get_x() + b.get_width() / 2, val + 0.6, f"{val:.1f}", ha="center", va="bottom", fontsize=6.5)
ax.set_xticks(x, datasets)
ax.set_ylim(50, 76)   # truncated axis: say so in the caption
ax.set_yticks([50, 60, 70])
ax.set_ylabel("accuracy (%)")
ax.grid(axis="x", visible=False)
ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.18), columnspacing=1.0, handlelength=1.2)
fs.save(fig, os.path.join(OUT, "ex_grouped_bar_main"))
print("caption note: y-axis starts at 50")
