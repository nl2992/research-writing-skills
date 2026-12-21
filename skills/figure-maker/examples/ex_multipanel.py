"""Two panels with shared style, (a) and (b) labels, aligned structure, full text width."""
# ILLUSTRATIVE DATA ONLY. Replace arrays with the real results; never ship these numbers.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as fs
fs.apply()
COL = 252  # pt: replace with \columnwidth read from the .tex log
OUT = os.environ.get("FIG_OUT", ".")

fig, (a, b) = plt.subplots(1, 2, figsize=fs.fig_size(width_pt=COL * 2, aspect=0.36), gridspec_kw=dict(wspace=0.28))
x = np.array([1, 2, 3, 4, 5])
a.plot(x, [60, 64, 67, 69, 70], "-o", color=fs.COLORS[0], label="Ours")
a.plot(x, [58, 60, 61, 62, 62], "--s", color=fs.COLORS[1], label="Baseline")
a.set_xlabel("training data (k)"); a.set_ylabel("accuracy (%)"); a.set_xticks(x); a.set_yticks([55, 60, 65, 70]); a.legend()
b.plot(x, [2, 3, 5, 8, 12], "-o", color=fs.COLORS[0], label="Ours")
b.plot(x, [3, 6, 11, 19, 31], "--s", color=fs.COLORS[1], label="Baseline")
b.set_xlabel("training data (k)"); b.set_ylabel("latency (s)"); b.set_xticks(x); b.set_yticks([0, 10, 20, 30]); b.legend()
for ax, t in ((a, "(a) effectiveness"), (b, "(b) efficiency")):
    ax.set_title(t, loc="left", fontsize=9)
fs.save(fig, os.path.join(OUT, "ex_multipanel"))
