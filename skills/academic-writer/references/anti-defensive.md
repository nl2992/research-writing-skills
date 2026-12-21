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
