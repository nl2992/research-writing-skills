"""Ablation: full method versus removing one component at a time (horizontal bars, sorted)."""
# ILLUSTRATIVE DATA ONLY. Replace arrays with the real results; never ship these numbers.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as fs
fs.apply()
COL = 252  # pt: replace with \columnwidth read from the .tex log
OUT = os.environ.get("FIG_OUT", ".")

labels = ["Full method", "w/o component A", "w/o component B", "w/o component C"]
vals = [70.3, 66.1, 67.8, 64.9]
fig, ax = plt.subplots(figsize=fs.fig_size(width_pt=COL, aspect=0.5))
cols = [fs.COLORS[0]] + ["#8d8d8d"] * 3
bars = ax.barh(labels[::-1], vals[::-1], color=cols[::-1], height=0.55)
for b, v in zip(bars, vals[::-1]):
    ax.text(v + 0.3, b.get_y() + b.get_height() / 2, f"{v:.1f}", va="center", fontsize=7)
ax.set_xlim(60, 73)
ax.set_xticks([60, 65, 70])
ax.set_xlabel("accuracy (%)")
ax.grid(axis="y", visible=False)
fs.save(fig, os.path.join(OUT, "ex_ablation"))
