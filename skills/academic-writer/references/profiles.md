# Source profiles and conflict rulings

Four sources are amalgamated. Use the profile that fits the venue; the rulings below say what wins when they disagree.

| Profile | Source | Fits | Signature |
|---|---|---|---|
| `dial` | HKUST DIAL Supervisor-Skills | data, DB, NLP, agents, applied AI, finance-AI venues (VLDB, SIGMOD, ICAIF, ACL-style) | structured logic chain, 5-beat abstract, 6-paragraph intro, contributions list, general-specific, past-tense experiments |
| `zlab` | Princeton Writing Guide | ML, vision, theory-leaning venues | story with a conflict, minimal terms, plain claims, tight paragraphs, no hype |
| `ad` | anti-defensive-writing | any | direct claims, one calm limitation |
| `tells` | humanizer | any | remove staged and inflated prose |

**Default:** `dial` for structure and section content, `zlab` for line-level language and formatting, `ad` and `tells` as filters. Venue template and user instruction override all.

## Rulings

| Issue | DIAL | Princeton | Ruling |
|---|---|---|---|
| Contribution list | 3 or 4 bullets, mapped to challenges | optional, say it in 2 to 3 sentences | include the list unless the venue is page-tight or the user says no; always state the contribution in prose too |
| "novel" | banned adjectives list, yet uses "a novel method" in a grammar example | do not praise your own work | avoid the word; show novelty by naming the difference |
| Tense in experiments | past | simple present in each section | past for what was run, present for what a table shows; one choice per paper, kept consistent |
| Contractions | no | no | none in `paper` mode |
| Related work position | second-to-last unless needed earlier | before conclusion | same |
| Other people's work in intro | write little, only novelty | cite precisely, 60+ refs typical | keep the intro about problem, challenge, solution; cite precisely but briefly |
| Challenges paragraph | write it, max 3 | not stated | write it for DB/systems venues; for ML venues fold non-triviality into the method |
| Subsections | not restricted | no subsubsections, no lone subsection | follow Princeton |
| Dashes | no em-dashes | at most a couple | none |
| Number precision | not stated | 81.2 not 81.23 | follow Princeton |
| Quote punctuation | logical (outside) | not stated | logical |
| Canvas size for plots | small canvas so fonts scale | n/a | draw at final column width, fonts near caption size (same intent) |

## LLM-use policy flag (read this each time)

The HKUSTDial Supervisor-Skills handbook (`handbook-en/03_Paper_Writing/3.5_writing-details-and-checklist.md`, line 141) says: "It is strictly forbidden to use LLMs or AI to generate content." Line 84 says not to write a Chinese first draft and machine-translate it. This is the handbook author's rule for their own students, not a stated HKUST policy or a venue rule. The same section also lists LLM-favoured words to avoid, so part of the concern is prose quality. Princeton advises proposing edits instead of letting an LLM overwrite text, and to check each venue's policy. This skill therefore:
- defaults to proposed edits with reasons for any text the author wrote;
- drafts only from the author's own material and says so;
- treats `zh2en` as optional, and recommends writing English directly then using `polish`;
- reminds the user at delivery to check the advisor's and the venue's LLM policy and any disclosure rule. This is the user's decision, not the skill's.

## Case-study method

To learn structure from a real paper, tabulate its Introduction against the logic chain (background, limitations, key idea, challenges, method overview, contributions) as the handbook's case studies do (Alpha-SQL, AFlow, LEAD). Note which stages it skips and why (AI venues often skip a challenges paragraph).
