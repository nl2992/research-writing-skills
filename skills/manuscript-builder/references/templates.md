# File formats

## STATE.md
```
# State
Title: ...   Type: technique|new-problem|benchmark   Venue/template: ...   Pages: ...   Language: en
Profile: dial+zlab   Citation style: numeric
Policy notes: venue LLM rule: ...   advisor rule: ...   disclosure needed: yes|no|unknown
Phases: [x] 0 intake  [x] 1 evidence  [ ] 2 skeleton  [ ] 3 literature  [ ] 4 figures  [ ] 5 draft  [ ] 6 assemble  [ ] 7 audit  [ ] 8 deliver
Sections: problem[ ] method[ ] experiments[ ] related[ ] intro[ ] abstract[ ] conclusion[ ] appendix[ ]
Last run: lint result, compile result, date
```

## evidence.md
```
| ID | Claim | Source (file:location or bib key) | Level | Used in |
| E1 | CVaR training lowers drawdown on Dataset 1 | results/main.csv:row 3 | L1 | Exp, Intro, Abstract |
```
Levels: L0 common knowledge without numbers or names; L1 user's result; L2 user's note; L3 verified reference metadata; L4 unverified (use nowhere).

## plan.md
Logic chain table (background, limitations 1 to 3, key idea, challenges 1 to 3, modules, contributions), running example, section roles with evidence IDs, related-work clusters.

## GAPS.md
```
| Gap | Blocks | What the author must supply |
| No result for Baseline B on Dataset 3 | Exp main table | run it, or drop B from that column |
```

## results/numbers.json
```
{ "main_acc_ours_ds1": {"value": 70.3, "fmt": "{:.1f}", "src": "results/main.csv"},
  "gain_acc_ds1": {"derived": "main_acc_ours_ds1 - main_acc_base_ds1", "fmt": "{:.1f}"} }
```
`numbers_to_tex.py` writes `numbers.tex` with `\newcommand{\numMainAccOursDsOne}{70.3}` (keys camelised, digits spelled out so LaTeX accepts the names). Use `\num{key}` via the generated lookup: `\num{main_acc_ours_ds1}`.
