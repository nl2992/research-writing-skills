"""Heatmap: blue-orange diverging map centred on zero, value in each cell. Avoid red-green."""
# ILLUSTRATIVE DATA ONLY. Replace arrays with the real results; never ship these numbers.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as fs
fs.apply()
COL = 252  # pt: replace with \columnwidth read from the .tex log
OUT = os.environ.get("FIG_OUT", ".")

from matplotlib.colors import TwoSlopeNorm
rows = ["Method A", "Method B", "Ours"]; cols = ["Equity", "Rates", "FX", "Credit"]
d = np.array([[-1.2, 0.4, -0.3, 0.8], [0.5, 1.1, 0.2, 0.9], [2.4, 2.9, 1.8, 2.2]])  # change vs baseline, %
fig, ax = plt.subplots(figsize=fs.fig_size(width_pt=COL, aspect=0.55))
im = ax.imshow(d, cmap="PuOr_r", norm=TwoSlopeNorm(vcenter=0, vmin=-3, vmax=3), aspect="auto")
ax.set_xticks(range(len(cols)), cols); ax.set_yticks(range(len(rows)), rows)
ax.grid(False)
for s in ax.spines.values(): s.set_visible(False)
for i in range(d.shape[0]):
    for j in range(d.shape[1]):
        ax.text(j, i, f"{d[i, j]:+.1f}", ha="center", va="center", fontsize=7.5, color="white" if abs(d[i, j]) > 2 else "black")
cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.03); cb.set_label("change vs baseline (%)"); cb.outline.set_visible(False)
fs.save(fig, os.path.join(OUT, "ex_heatmap"))
