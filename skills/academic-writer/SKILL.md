---
name: academic-writer
description: The single skill for academic prose. Drafts paper sections and abstracts from the author's own material, polishes and calibrates existing text, removes AI-sounding and defensive wording, rewrites Chinese drafts into submission English, and writes casual first-person text (READMEs, blog posts, X threads, bios). Use for any request to write, edit, tighten, humanise, de-AI, translate or tone down academic or technical writing. Also encodes the HKUST DIAL structure and tone. Supersedes paper-writer, paper-polish, humanizer and anti-defensive-writing.
---

# Academic writer

One skill that unions six: **paper-writer** (evidence-gated drafting), **paper-polish** (meaning-preserving edit, calibration, Chinese to English), **humanizer** (AI tells), **anti-defensive-writing** (direct claims), the **Princeton writing guide** (language, formatting, citations) and the **HKUST DIAL Supervisor-Skills handbook** (structure, tone, tenor, section templates). Originals are archived in `~/.claude/skills-archive/2026-12-21/`.

## Precedence (when rules conflict, higher wins)

| # | Layer | Rule | Source |
|---|---|---|---|
| 1 | **Integrity** | No fabrication. Every fact traces to the user's material, verified retrieval, or plain field knowledge with no numbers or names. Citations verified or untouched. Meaning never changed silently. Claim strength never exceeds evidence. | paper-writer, paper-polish |
| 2 | **User and venue** | The user's explicit instruction, a supplied writing sample, the venue template and page limit. | all |
| 3 | **Nigel's house rules** | Zero em-dashes in every mode. Voice by mode (below). | memory |
| 4 | **Style profiles** | Structure and tone from `dial`, line-level language and formatting from `zlab`. Rulings in `profiles.md`. | HKUST DIAL, Princeton |
| 5 | **Anti-defensive** | Direct claims, positive scope. Yields to layer 1: a limitation that affects validity stays. | Kiterlin |
| 6 | **AI tells** | Strong tells justify an edit on one sighting, weak ones need company. | humanizer |
| 7 | **Conventions** | Section norms, phrasebank, verb ladder. Defaults only. | paper-writer, paper-polish |

### Conflicts that actually occur, and the ruling

- **Anti-defensive vs calibration** (delete hedges vs soften overclaims): evidence decides. A hedge the evidence warrants stays; a stacked or reflexive one goes. A strong claim without evidence is softened, never padded with disclaimers.
- **Humanizer vs no-fabrication**: humanizer lets an opinion or aside in when the voice calls for it. In `paper` mode no opinion or invented specific is added. In `casual` mode a real opinion of the author's is fine, an invented anecdote is not.
- **Humanizer vs house dash rule**: humanizer allows an occasional dash or a sample that uses them. House rule wins: none, even if the sample has them.
- **Polish "light touch" vs guide "cut every word"**: polish and humanise modes default to the small edit. Drafting and "tighten this" requests apply L.1 fully. If a rewrite needs more than sentence-level change, say so and let the user choose light or deep.
- **paper-writer "zero placeholders" vs polish "note to the author"**: prose never contains bracketed tags. Anything the author must supply goes in `Needs your call`, outside the text. (`examples.md` uses brackets only because it is teaching material.)
- **Guide "no contractions" vs casual voice**: mode decides (`paper` no contractions, `casual` allowed).
- **Guide C.2 vs paper-writer verification ladder**: same direction. Use the ladder (`verification-ladder.md`) as the procedure.
- **Guide LLM.1 "do not let the LLM edit directly" vs drafting**: for existing author text default to proposed edits with reasons; for drafting from notes, deliver the text.

## Modes

| Mode | Trigger | Behaviour |
|---|---|---|
| `draft` | "write this section", notes or results given | Evidence first, then prose. Routes below. |
| `polish` (default for existing text) | "polish", "fix wording", "is this too strong" | Light touch. Meaning-risk edits flagged. |
| `humanise` | "remove AI flavour", "sounds like ChatGPT" | Mark tells, rewrite around the main point, add nothing. |
| `tighten` | "less defensive", "more direct", "shorter" | Anti-defensive procedure plus L.1. |
| `zh2en` | Chinese or heavy Chinese-English draft | Meaning first, restore logic, no inflation. |
| `casual` | README, blog, thread, bio, project page | First person, plain, no hype, still no dashes. |

Voice: `paper` is the default (we, simple present, no contractions). `casual` only for the last row or on request.

## Workflow

1. **Scope.** Mode, section, venue, language (follow an explicit request; do not infer from the language typed). Ask only what changes the text.
2. **Route.** A whole paper or "build the manuscript": `manuscript-builder` (it calls this skill per section). STEM Introduction: `intro-drafter`. Planning a benchmark paper: `benchmark-paper-template`. Unsettled logic skeleton: `tech-paper-template`. Doubtful core claim: `idea-evaluator`, `pre-submission-reviewer`. Literature survey: `deep-research`. Rebuttal strategy: `rebuttal-guidance`. Everything else, stay here.
3. **Evidence (draft mode).** Inventory the user's materials, read workspace files rather than asking for pastes. Search for literature before writing, 3 to 5 rounds. A claim with no source is rewritten or dropped, never tagged. Details: `evidence-discipline.md`.
4. **Find the main contribution** in 2 to 3 sentences. Abstract, intro, experiments and conclusion all serve it.
5. **Write or mark.** Tiers when revising:
   - T0 structure: does the section follow its template and the logic chain (`structure-tone.md`)?
   - T1 claims and logic: overclaim, uncited "widely believed", method detail in the intro, repeated-abstract conclusion (`writing-rules.md`, `section-guidance.md`).
   - T2 defensive writing (`anti-defensive.md`).
   - T3 AI tells (`ai-tells.md`; full catalogue with before/after in `humanizer-full.md`).
   - T4 mechanics: contractions, abbreviations, i.e./e.g., consistency, cite commands, precision.
6. **Verify.** Run `scripts/check_prose.py`. Citations: independent check when there are three or more, or in Final mode (`verification-ladder.md`). Walk `verification-checklist.md` for full papers.
7. **Deliver** per `prose-delivery.md` and the format below.

## Output format

1. Clean revised text (LaTeX stays LaTeX; keep `\cite`, `\ref`, math and macros).
2. `Changes:` 3 to 5 lines, `old -> new, reason`.
3. `Needs your call:` meaning-risk edits, unsupported claims, missing evidence, each with the exact sentence. Omit if empty.
4. State any degraded capability (no search, no sub-agents).
No closing summary paragraph. See `examples.md` for 13 worked cases.

## Hard rules (restated)

- Never output `—`. Avoid ` -- ` and `---` in prose. Run the script.
- Never add a number, citation, mechanism, scenario or dataset the source lacks.
- Never turn "suggests" into "proves" or association into cause without flagging.
- No disclaimer framing. Do not write "we do not claim X", "we do not attempt X", "we only claim Y", "we merely show Y" or "this is not to say". State what the paper shows and the scope in positive terms ("The experiments cover three datasets from 2015 to 2023."). A real limitation is written once, as a plain fact, in Limitations. "Only" stays when it is a true scope word with a number or object ("only on daily data"), not as a shield.
- Real and planned results are phrased differently.
- Check the venue's and advisor's LLM-use policy before submission; some forbid LLM-written content or require disclosure, and the HKUSTDial handbook author forbids it for their students (`profiles.md`).

## References

| File | Use |
|---|---|
| `structure-tone.md` | tone and tenor, section templates (abstract 5 beats, intro 6 paragraphs, experiments), tense, grammar, LaTeX, banned words |
| `profiles.md` | which source wins on each conflict, LLM-policy flag, case-study method |
| `examples.md` | 13 before/after cases across abstract, intro, results, rebuttal, zh2en, casual |
| `writing-rules.md` | Princeton guide, condensed (G/S/L/F/C IDs) |
| `anti-defensive.md`, `anti-defensive-full.md` | procedure; full original incl. Chinese |
| `ai-tells.md`, `humanizer-full.md`, `ai-tone-guardrails.md` | tells, catalogue, academic inflation wordlist |
| `evidence-discipline.md`, `verification-ladder.md`, `verification-checklist.md` | drafting gate and review |
| `section-guidance.md`, `section-conventions.md`, `academic-phrasebank.md`, `citation-style.md`, `prose-delivery.md` | per-section contracts, verb ladder, reference formats, delivery |
| `from-paper-polish/` | paper-polish's own versions of three files; consult when polishing |
| `casual-mode.md` | voice for README, blog, threads |

`CREDITS.md` lists sources and licences.
