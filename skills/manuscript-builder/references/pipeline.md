# Pipeline detail

## 0. Intake
Collect, without interrogating: what is in `materials/` (read it), venue and template, page limit, paper type, language, citation style, deadline. If the user pointed at a folder, copy or link its relevant files into `materials/` and note the original paths. Record policy notes: the venue's LLM-use and disclosure rule, the advisor's rule. Decide the profile (`dial` default).
Ask only if the paper type or the core contribution cannot be inferred. If unknown, assume `technique`, record the assumption, continue.

## 1. Evidence map
For each result file: what it measures, which methods and datasets, which seeds, units, direction. Put every reported value in `results/numbers.json` with a stable key (`main_acc_ours_ds1`). Build `evidence.md`: claim, source file and location, level (L1 user result, L2 user note, L3 verified reference metadata, L0 common knowledge without numbers). Claims with no L0 to L3 source go to `GAPS.md`.
Never compute a new statistic the user did not ask for and then present it as theirs. A derived number (e.g. relative improvement) is allowed if the formula is in `numbers.json` as `derived` with its inputs.

## 2. Skeleton
Fill the logic chain in `plan.md`. Decide paper type and main axis (key idea for a technique, problem formulation for a new problem). Choose the running example from the user's own data or description, never invented. List sections with role and the evidence IDs each uses. Run `skeleton-checks.md`.

## 3. Literature
3 to 5 retrieval rounds by angle: core terms, method names, application domain, venue and author names. Retrieved metadata supports citation-level statements only ("X et al. studied Y"), not details of their method unless the user supplied the text. Build `refs.bib` with entries verified by title, authors, year and the right paper (not a namesake). Use conference abbreviations, drop volume and pages, prefer the published version over arXiv (Princeton C.6). If retrieval is unavailable, cite only user-supplied references and say so in `GAPS.md`.
Independent verification (fresh subagent given only prose and bib) is required for a full paper.

## 4. Figures and tables
For each planned figure: role, message, data file, script in `figs/`, output PDF, caption draft, the claim it supports. Use `figure-maker` examples as starting points and `figure-todos.md` as the checklist. Tables come from result files via script, not typed by hand.

## 5. Draft
Follow `section-recipes.md`. Write LaTeX in `sections/*.tex`, `\input` from `main.tex`. Use `~\cite{}` and `~\ref{}`, prefixed underscored labels, `\num...` macros for every number from results.

## 6. Assemble and compile
`sh build.sh`; fix undefined references and overfull boxes that matter. Run `ms_lint.py`. Trim to the page limit only in the last pass, cutting the weakest content, not shrinking figures.

## 7. Audit
Invoke `pre-submission-reviewer` on the PDF or tex. Add: numbers in text equal `numbers.json`; every figure and table is cited; each contribution has support in Experiments; the abstract matches the body; no claim exceeds its evidence level; related work is fair. Write findings to `AUDIT.md` with CRITICAL, MAJOR, MINOR.

## 8. Deliver
Report: what was built, what compiled, the lint result, `GAPS.md` items the author must supply, the disclosure and policy reminder from `STATE.md`. Do not claim completeness that the gap list contradicts.

## Never
- Invent results, datasets, baselines, hyperparameters, citations, affiliations, funding or acknowledgements.
- Leave bracketed placeholders or TODO tags in section text.
- Hide a failing metric; state the trade-off with numbers.
- Pad to hit length.
