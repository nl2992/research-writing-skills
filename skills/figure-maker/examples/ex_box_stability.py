"""Box plot: distribution over seeds shows stability, more convincing than a mean alone."""
# ILLUSTRATIVE DATA ONLY. Replace arrays with the real results; never ship these numbers.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as fs
fs.apply()
COL = 252  # pt: replace with \columnwidth read from the .tex log
OUT = os.environ.get("FIG_OUT", ".")

rng = np.random.default_rng(0)
data = {"Baseline A": rng.normal(61, 2.2, 20), "Baseline B": rng.normal(64.5, 1.8, 20), "Ours": rng.normal(70, 0.9, 20)}
fig, ax = plt.subplots(figsize=fs.fig_size(width_pt=COL, aspect=0.62))
bp = ax.boxplot(list(data.values()), tick_labels=list(data.keys()), widths=0.5, patch_artist=True, medianprops=dict(color="black", lw=1.2),
                boxprops=dict(lw=0.8), whiskerprops=dict(lw=0.8), capprops=dict(lw=0.8), flierprops=dict(markersize=3))
for patch, c in zip(bp["boxes"], ["#c9c9c9", "#8d8d8d", fs.COLORS[0]]):
    patch.set_facecolor(c)
ax.set_ylabel("accuracy (%)"); ax.set_yticks([56, 60, 64, 68, 72])
ax.grid(axis="x", visible=False)
fs.save(fig, os.path.join(OUT, "ex_box_stability"))
