# research-writing-skills

Three Claude Code skills for building academic manuscripts.

| Skill | Job |
|---|---|
| `manuscript-builder` | Orchestrates a full paper from your own materials: intake, evidence map, skeleton, verified literature, figures, section drafting, LaTeX assembly, lint, audit. State lives in the project folder. |
| `academic-writer` | All prose: draft, polish, humanise, tighten, Chinese to English, casual mode. Explicit precedence between sources, 13 worked examples, a prose checker. |
| `figure-maker` | Figures and tables: matplotlib style helper, seven plot examples, HTML diagram templates, PDF font checker, figure guide and TODO checklist. |

Sources are merged with rulings where they disagree (see `skills/academic-writer/references/profiles.md` and the precedence table in `skills/figure-maker/SKILL.md`). Credits and licences are in each skill's `CREDITS.md` and in `NOTICE.md`.

## Install

```bash
sh install.sh        # symlinks the three skills into ~/.claude/skills
```

## Quick check

```bash
python3 skills/academic-writer/scripts/check_prose.py - <<< "Your paragraph here."
sh skills/figure-maker/examples/run_all.sh /tmp/figs        # builds every example and checks fonts
python3 skills/manuscript-builder/scripts/scaffold.py ~/paper --title "Title"
```

Requires Python 3 with matplotlib and numpy, Google Chrome (diagrams), poppler (`pdffonts`, `pdfcrop`) and a TeX install with `latexmk`.
