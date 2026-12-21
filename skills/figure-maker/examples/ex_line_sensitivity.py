"""Line plot: parameter sensitivity or training curve. Dual encoding (color + marker + line style)."""
# ILLUSTRATIVE DATA ONLY. Replace arrays with the real results; never ship these numbers.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as fs
fs.apply()
COL = 252  # pt: replace with \columnwidth read from the .tex log
OUT = os.environ.get("FIG_OUT", ".")

x = np.array([0, 5, 10, 15, 20])
series = {"Ours": ([11, 12, 13, 14, 15], "-", "o", fs.COLORS[0]),
          "Baseline A": ([14, 16, 18, 20, 22], "--", "s", fs.COLORS[1]),
          "Baseline B": ([13, 17, 21, 24, 27], "-.", "^", fs.COLORS[2])}
fig, ax = plt.subplots(figsize=fs.fig_size(width_pt=COL, aspect=0.62))
for name, (y, ls, mk, c) in series.items():
    ax.plot(x, y, ls=ls, marker=mk, color=c, label=name, lw=2.0 if name == "Ours" else 1.4)
ax.set_xlabel("transaction cost (bps)")
ax.set_ylabel("max drawdown (%)")
ax.set_xticks(x)
ax.set_yticks(fs.nice_ticks(10, 27))
ax.legend(loc="upper left")
fs.save(fig, os.path.join(OUT, "ex_line_sensitivity"))
