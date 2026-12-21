"""Matplotlib helper for paper figures (Princeton figure-guide style).

    import figstyle as fs
    fs.apply()
    fig, ax = plt.subplots(figsize=fs.fig_size(width_pt=252, aspect=0.62))
    ...
    ax.set_yticks(fs.nice_ticks(ymin, ymax))
    fs.save(fig, "fig_results")

Width: read \\columnwidth / \\textwidth from the paper's log (see references/layout-export.md).
"""
import math
import warnings
import matplotlib as mpl
import matplotlib.pyplot as plt

COLORS = ["#483e8c", "#1b76d2", "#dc8969", "#2a9d8f", "#8d8d8d", "#b2182b"]
PT_PER_IN = 72.27  # TeX points


def apply(font_size=9, grid=True):
    """Set rcParams. Falls back to Helvetica/Liberation Sans/DejaVu Sans with a warning."""
    from matplotlib import font_manager as fm
    have = {f.name for f in fm.fontManager.ttflist}
    if "Arial" not in have:
        warnings.warn("Arial not found; using " + next((n for n in ("Helvetica", "Liberation Sans") if n in have), "DejaVu Sans"))
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
        "font.size": font_size,
        "axes.titlesize": font_size,
        "axes.labelsize": font_size,
        "xtick.labelsize": font_size - 1,
        "ytick.labelsize": font_size - 1,
        "legend.fontsize": font_size - 1,
        "legend.frameon": False,
        "text.color": "black",
        "axes.labelcolor": "black",
        "axes.edgecolor": "black",
        "xtick.color": "black",
        "ytick.color": "black",
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.prop_cycle": mpl.cycler(color=COLORS),
        "axes.grid": grid,
        "grid.linestyle": "--",
        "grid.linewidth": 0.5,
        "grid.color": "#d9d9d9",
        "axes.axisbelow": True,
        "lines.linewidth": 1.6,
        "lines.markersize": 5,
        "patch.linewidth": 0.0,   # sharp bars; set edgecolor per call if wanted
        "pdf.fonttype": 42,       # embed TrueType, no Type 3
        "ps.fonttype": 42,
        "svg.fonttype": "none",
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.02,
    })


def fig_size(width_pt=None, aspect=0.62, width_in=None):
    """(w, h) in inches. aspect = height/width; keep < 0.75 for line/scatter plots (landscape)."""
    if width_in is None:
        if width_pt is None:
            warnings.warn("No venue width given; assuming 6.5 in. Read \\textwidth from the .tex log.")
            width_in = 6.5
        else:
            width_in = width_pt / PT_PER_IN
    if aspect >= 0.9:
        warnings.warn("aspect >= 0.9 is square or portrait; line/scatter plots should be landscape.")
    return (width_in, width_in * aspect)


def nice_ticks(lo, hi, n=5):
    """Round tick values covering [lo, hi] (steps of 1, 2, 2.5, 5 x 10^k)."""
    span = hi - lo
    if span <= 0:
        return [lo]
    raw = span / max(n - 1, 1)
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    start = math.floor(lo / step) * step
    ticks, v = [], start
    while v < hi + step * 0.999:
        ticks.append(round(v, 10))
        v += step
        if ticks[-1] >= hi:
            break
    return ticks


def save(fig, stem, png=True, dpi=300):
    """Vector PDF (tight, Type 42) plus optional PNG preview. Returns the PDF path."""
    fig.savefig(f"{stem}.pdf", bbox_inches="tight")
    if png:
        fig.savefig(f"{stem}.png", bbox_inches="tight", dpi=dpi)
    return f"{stem}.pdf"


if __name__ == "__main__":
    import numpy as np
    apply()
    x = np.linspace(0, 10, 40)
    fig, ax = plt.subplots(figsize=fig_size(width_pt=252, aspect=0.62))
    for i, lab in enumerate(["ours", "baseline A", "baseline B"]):
        y = 50 + 10 * np.tanh(x / (3 + i)) + 2 * i
        ax.plot(x, y, label=lab)
    ax.set_xlabel("training steps (k)")
    ax.set_ylabel("top-1 accuracy (%)")
    ax.set_yticks(nice_ticks(45, 65))
    ax.legend()
    print(save(fig, "figstyle_demo"))
