---
name: manuscript-builder
description: Build a full academic manuscript end to end from the author's own materials (notes, results, code, drafts). Runs the pipeline intake, evidence map, logic skeleton, verified literature, figures, section drafting in dependency order, humanise pass, LaTeX assembly, lint and audit, and tracks state in a project folder. Use when asked to write a whole paper, construct or auto-generate a manuscript, turn a results folder into a paper, or resume a paper in progress. Orchestrates academic-writer and figure-maker.
---

# Manuscript builder

Orchestrator for **auto manuscript construction**. It does not invent a paper: it turns what the author has (ideas, results, code, notes, partial drafts) into a complete, compiling, checked manuscript, and it states plainly what is missing instead of filling gaps with plausible text.

Workers: `academic-writer` (all prose, voice, structure), `figure-maker` (figures, tables, captions). Routed helpers: `intro-drafter`, `tech-paper-template`, `benchmark-paper-template`, `deep-research`, `pre-submission-reviewer`, `rebuttal-guidance`, `idea-evaluator`.

## Operating rules

1. **Own material only.** Every claim traces to a file in `materials/`, to `results/`, or to a verified reference. No invented results, baselines, datasets, mechanisms, numbers or citations. A gap becomes a line in `GAPS.md`, never filler text.
2. **Autonomy.** Do all local work without asking: read files, run scripts, draft, compile, lint, fix. Ask only when a missing input blocks a section (no results, unknown venue, unclear contribution) and nothing sensible can be done meanwhile; keep building the other parts.
3. **Single source for numbers.** Every number in the text comes from `results/numbers.json` through `\num...` macros (`scripts/numbers_to_tex.py`). Text and tables cannot drift.
4. **Figures before prose** for the Introduction and Method, as the sources advise.
5. **State on disk.** Update `STATE.md` after each phase so a later session can resume. Never rely on conversation memory.
6. **Policy and disclosure.** Record the venue's LLM-use and disclosure rule and the advisor's rule in `STATE.md` at intake. Building with AI help is the purpose here; the author decides disclosure and sees what was generated. `academic-writer/references/profiles.md` explains where the HKUSTDial handbook author forbids it for their own students.
7. **Prose rules** come from `academic-writer` (precedence table, zero em-dashes, no placeholder tags in text). Figures come from `figure-maker`.

## Pipeline (gate after each phase)

| # | Phase | Output | Gate |
|---|---|---|---|
| 0 | **Intake** | `STATE.md`: paper type (technique, new problem, benchmark), venue, template, page limit, language, citation style, policy notes | venue and type known, or assumed and recorded |
| 1 | **Evidence map** | `evidence.md`: every intended claim, its source, evidence level; `results/numbers.json` filled from real result files | no claim without a source; unsupported claims moved to `GAPS.md` |
| 2 | **Skeleton** | `plan.md`: logic chain (background, at most 3 limitations, key idea, at most 3 challenges, method modules, contributions) and section roles | chain is consistent: challenges map to modules map to contributions (`references/skeleton-checks.md`) |
| 3 | **Literature** | `refs.bib` with verified entries only; related-work clusters in `plan.md` | each entry verified by retrieval (`academic-writer/references/verification-ladder.md`); unverifiable ones dropped |
| 4 | **Figures** | `figs/` PDFs and sources; tables in `exps/`; caption drafts | `figure-maker` QA passes; every figure maps to a claim in `evidence.md` |
| 5 | **Draft** in dependency order | `sections/*.tex` | per-section audit below |
| 6 | **Assemble** | `main.tex` compiles, no undefined refs | `scripts/ms_lint.py` clean |
| 7 | **Audit** | `AUDIT.md` from `pre-submission-reviewer` plus lint plus consistency checks | no CRITICAL left; MAJOR listed |
| 8 | **Deliver** | PDF, `GAPS.md`, change notes, disclosure reminder | gaps are explicit |

### Draft order (phase 5)
Problem formulation, Method, Experiments, Related Work, Introduction, Abstract, Conclusion, then appendix. The Introduction is a compressed version of the finished paper, so it is written after the body; the Abstract after the Introduction. Titles last. Detail per section: `references/section-recipes.md`.

### Per-section audit (every section, before moving on)
1. Draft with `academic-writer` in `draft` mode, profile `dial` structure plus `zlab` language.
2. Trace check: every factual sentence maps to `evidence.md`, `numbers.json` or a verified cite.
3. Tiers T0 to T4 from `academic-writer`, then the humanise pass (tells, defensive wording).
4. Run `academic-writer/scripts/check_prose.py` on the section text; zero em-dashes.
5. Update `STATE.md`.

## Commands

```bash
python3 ~/.claude/skills/manuscript-builder/scripts/scaffold.py PROJECT_DIR --title "Title" --type technique
python3 ~/.claude/skills/manuscript-builder/scripts/numbers_to_tex.py PROJECT_DIR     # numbers.json -> numbers.tex
python3 ~/.claude/skills/manuscript-builder/scripts/ms_lint.py PROJECT_DIR           # refs, cites, labels, placeholders, dashes
cd PROJECT_DIR && sh build.sh                                                        # latexmk
```

Swap the generic `article` class for the venue template in `main.tex` as soon as it is known (keep `commands.tex` and `numbers.tex`).

## Resuming
Read `STATE.md`, `GAPS.md` and `plan.md` first, run `ms_lint.py`, continue at the first unfinished phase.

## Files
- `references/pipeline.md`: phase detail, inputs and outputs, what to ask, what never to do.
- `references/section-recipes.md`: what each section contains, how to build it from materials, with the evidence it needs.
- `references/skeleton-checks.md`: logic-chain consistency tests.
- `references/templates.md`: formats of `evidence.md`, `plan.md`, `GAPS.md`, `STATE.md`, `numbers.json`.
- `CREDITS.md`: sources.
