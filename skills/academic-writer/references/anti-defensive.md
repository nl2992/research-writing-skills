# Anti-defensive writing (Tier 2)

Adapted from Kiterlin/anti-defensive-writing (MIT).

**Core rule:** advance the claim directly. Say what is true, what the evidence shows, what the method does. Do not default to what the text does not claim, prove or cover.

## Keep necessary limits
A limit stays when it affects validity of the claim, interpretation of the evidence, scope, design, or correct use of the result. Write it once, calmly, in the right section (methods, discussion, limitations). Do not scatter it through the abstract, intro, contribution paragraphs, topic sentences or conclusion unless that exact sentence would mislead without it.

## Procedure
1. Classify the defensive sentence: unnecessary disclaimer / necessary scope / real limitation / useful contrast / evidence-based qualification / redundant clarification.
2. Delete unnecessary disclaimers (no evidence, scope, logic or guidance added).
3. Turn defensive limits into positive scope.
4. Replace stacked hedges with precision, or name the source of the uncertainty.
5. Rebuild the paragraph around its main point: topic sentence, one job, no repeated caveats.

## Patterns to remove unless needed for accuracy
"This paper does not claim...", "We do not attempt to...", "This is not to say...", "The goal is not X but Y", "Although this study has limitations...", "Of course, this does not fully capture...", "It is worth noting that...", "To be clear...", reflexive "rather than" and "instead of".

## The "we do not claim X" and "we only claim Y" pair
Both are the same move: the author negotiates with an imagined critic instead of stating the result. "We do not claim X" names something nobody asserted. "We only claim Y" shrinks the contribution in advance and invites the reader to look for what is missing. Treat both, and their variants (does not attempt, make no claim, merely show, simply argue, this should not be read as), as defects on one sighting.

Repair in three steps:
1. Delete the "not X" half. If X was never asserted, nothing is lost.
2. Rewrite Y as a plain positive statement of what the evidence shows, with its scope as a fact: "We show Y on A, B and C."
3. If X is a real overreach risk the reader could draw, handle it with evidence or in Limitations once: "The experiments use daily data, so intraday behaviour is untested." Never as a preface to the claim.

Before: `We do not claim our allocator is optimal; we only claim it lowers drawdown in our tests.`
After: `The allocator lowers maximum drawdown on all three datasets.` (limitation, if real, in Limitations: `Results are for daily data.`)

Before: `We make no claim of causality and only report associations.`
After: `X is associated with Y in this observational sample.`

## Examples
- We do not claim these cases represent all contexts. -> The cases show how the mechanism operates in three institutional settings. (only if three settings are in the draft)
- This does not mean design alone determines outcomes. -> Outcomes depend on how design interacts with administrative capacity. (only if supported)
- These results may potentially suggest X could possibly be associated with Y. -> X is associated with Y in this observational analysis.

## Metrics and unfavourable results
- State the tradeoff with numbers: "latency falls from 100 ms to 60 ms, with 89% accuracy against the baseline's 90%". Do not turn one weaker metric into a verdict, and do not change the criteria to dodge it.
- Unfavourable results that affect the central conclusion stay in. State condition, metric, finding. Do not invent a cause.
- A missing experiment: name the unsupported claim ("without an ablation of module A, the gain cannot be attributed to A"), not "experiments are insufficient".
- Do not turn every imagined reviewer objection into a limitation.

## Do not overcorrect
Do not mechanically delete "may", "suggests" or "under these conditions". Do not add "significant" or "state-of-the-art" to sound strong. Do not turn association into causation. Examples illustrate phrasing; they do not supply facts.
