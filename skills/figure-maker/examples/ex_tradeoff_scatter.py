"""Efficiency versus effectiveness. Ours should sit upper-left here (fast and good); label points directly."""
# ILLUSTRATIVE DATA ONLY. Replace arrays with the real results; never ship these numbers.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as fs
fs.apply()
COL = 252  # pt: replace with \columnwidth read from the .tex log
OUT = os.environ.get("FIG_OUT", ".")

pts = {"Baseline A": (4.2, 61.2), "Baseline B": (9.5, 64.8), "Baseline C": (2.1, 55.0), "Ours": (3.0, 70.3)}
fig, ax = plt.subplots(figsize=fs.fig_size(width_pt=COL, aspect=0.62))
for name, (t, a) in pts.items():
    ours = name == "Ours"
    ax.scatter(t, a, s=70 if ours else 40, marker="*" if ours else "o", color=fs.COLORS[0] if ours else "#8d8d8d", zorder=3)
    ax.annotate(name, (t, a), xytext=(6, 4), textcoords="offset points", fontsize=7.5)
ax.set_xlabel("inference time (s, lower is better)")
ax.set_ylabel("accuracy (%)")
ax.set_xticks([0, 2, 4, 6, 8, 10])
ax.set_yticks([55, 60, 65, 70, 75])
ax.set_xlim(0, 11); ax.set_ylim(52, 75)
fs.save(fig, os.path.join(OUT, "ex_tradeoff_scatter"))
