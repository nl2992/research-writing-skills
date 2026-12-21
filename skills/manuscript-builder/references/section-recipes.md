# Section recipes

Each recipe: what it contains, where the material comes from, the evidence needed. Voice and structure details live in `academic-writer/references/structure-tone.md`.

| Section | Contents | Built from | Needs |
|---|---|---|---|
| Problem formulation | words, then formal definition, then an example; notation table if more than 6 symbols | `plan.md`, code or notes defining inputs and outputs | definitions the user supplied |
| Method | overview figure, workflow, components; strongest novelty first; why this and not an alternative | code, method notes, ablation results | each module tied to a challenge |
| Experiments | purpose, setup (datasets, metrics, baselines, hyperparameters), main comparison, scalability or sensitivity, ablation, case study on the running example; 1 or 2 sentences of analysis after each result | `results/`, `numbers.json`, figure scripts | real numbers; baselines actually run |
| Related work | by category; method, then difference; fair to direct competitors | verified `refs.bib` | verified citations |
| Introduction | 6 paragraphs: problem and example, limitations (at most 3), challenges (at most 3), solution summary, headline results, contributions | the finished body | everything above exists |
| Abstract | 5 beats: problem, why open, challenges, method, results with numbers | the Introduction | numbers from `numbers.json` |
| Conclusion | contributions and significance for a reader who finished the paper, one limitation, next steps | body | not a repeat of the abstract |
| Limitations | what the design does not identify, scope of data, once and calmly | evidence and results | honest, specific |
| Appendix | full pipeline figure, extra results, failure cases, implementation details, proofs | files | every "see Appendix" target exists |

## Result sentences
Pattern: what is compared, how much better with numbers, one reason supported by an ablation or analysis. Example (illustrative): "On Dataset 1 the allocator lowers maximum drawdown from \num{base_dd_ds1}% to \num{ours_dd_ds1}%, and the ablation in Table~\ref{tab:ablation} attributes most of the gain to the turnover penalty."
If a number is worse than a baseline, say so with both numbers and the condition.

## Titles
Short, specific, no colon chains of hype. Write last. A technique paper may use `Name: what it does`. State the main finding if the paper is empirical.
