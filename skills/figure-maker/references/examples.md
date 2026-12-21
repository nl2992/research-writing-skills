# Figure examples

Numbers and names are illustrative placeholders.

## Captions

Weak:
> Figure 3: Results.

Good (core result, detailed, first sentence states the finding):
> **Figure 3.** The CVaR allocator has lower maximum drawdown than both baselines on all three datasets. Bars show the mean over 5 seeds and error bars show one standard deviation. Drawdown is measured on the held-out test period (2020 to 2024). Sharpe ratios are in Table 2.

Weak (AI tells):
> Figure 1: A comprehensive overview of our novel and powerful framework.

Good:
> **Figure 1.** Fixed-rule allocators (top) map returns to weights directly. Ours (bottom) learns the mapping with a tail-risk reward, which is the only change to the pipeline.

Rules shown: first sentence is the claim, define error bars and n, say the evaluation period, no praise words, no dashes.

## Plot brief (what to ask before plotting)

> Message: "ours has lower drawdown at every cost level."
> Form: line plot, x = transaction cost (bps), y = max drawdown (%), 3 lines, landscape, width = `\columnwidth`.
> Ticks: x 0, 5, 10, 15, 20; y 10, 15, 20, 25 (round).
> Colors: ours #483e8c, baselines #1b76d2 and #dc8969, same mapping in every figure.
> Encoding: line style also differs, so color is not the only cue.
> Export: `fs.save(fig, "fig3_drawdown")`, then `check_pdf.sh`.

## Diagram brief: Figure 1 as old versus new

> Two rows. Top: data -> fixed rule -> weights. Bottom: data -> learned policy -> weights. The learned policy box is the only dark box. Light blue background blocks group each row, no divider line. Labels in sentence case, Arial, no bold. Arrows thin black, the length of the gap. One concrete example under each row ("variance rule: weights [0.4, 0.6]" versus "policy output: [0.55, 0.45]"). Build from `templates/layouts.html` option B.

## Before and after review comments

- "Text is much smaller than the caption" -> raise tick and legend size to about caption size, re-check at 100% zoom in the compiled PDF.
- "Y ticks 30.3, 71.1, 96.9" -> `ax.set_yticks(fs.nice_ticks(lo, hi))`.
- "Rounded gray boxes, bold ALL-CAPS labels, gray curved arrows" -> thin black borders, sentence case, thin straight black arrows, shaded block instead of a gray divider.
- "Red versus green heatmap" -> blue-orange diverging map centred on zero.
- "Square line plot" -> aspect about 0.62, landscape.
