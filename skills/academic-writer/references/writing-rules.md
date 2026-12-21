# Writing rules (Tier 1 and Tier 4)

Adapted from the Princeton Zhuang Liu Lab Writing Guide (CC BY 4.0). IDs match the original.

## Principles
- **G.1** Write for the reader. Do not introduce a new term unless absolutely necessary; good papers usually coin one (Transformer, ResNet).
- **G.2** State the main contribution explicitly in 2-3 sentences in the abstract and intro, and repeat or paraphrase it later. A bullet list of contributions is optional.
- **G.3** Tell a story with a conflict: an approach that falls short, two goals that seem incompatible, or a belief the evidence contradicts. Then present the work as the resolution.
- **G.4** Most experiments should support the core claim, not side phenomena. Use varied datasets and the essential baselines.
- **G.5** Do not overclaim. Smaller true claims beat exaggerated ones. Add the condition to a conclusion when unsure.

## Structure
- **S.1** One point per paragraph; the reader can summarise it in one short sentence. Otherwise split.
- **S.2** Paragraphs of 5-8 lines (single column) or at most about 14 (double column). Merge paragraphs under 3 lines.
- **S.3** Abstract under 18 lines, shorter is often better.
- **S.4** No method-level detail in the intro (data version, tool, hyperparameters). Move it to Methods.
- **S.5** The core-contribution section needs enough length and detail.
- **S.6** Show failure cases (appendix is fine). **S.7** Discuss limitations explicitly, once, in the right section.
- **S.8** Related work before the conclusion by default, unless the reader needs it first. **S.9** Keep it to 2-3 paragraphs, 4 at most, using `\paragraph{}`, not subsections.
- **S.10** The conclusion must go beyond the abstract: implications, interpretation, what comes next. Consider "Conclusion and Discussion".
- **S.11** Method and analysis section titles can be short and specific, even a question. **S.12** No subsubsections; no section with a single subsection.

## Language
- **L.1** Cut words without losing meaning: "X is a method that does" -> "X does"; "in order to" -> "to".
- **L.2** Do not praise your own work with words like novel, critical, great. "New" and "comprehensive" are fine when true.
- **L.3** No typos or grammar errors, captions included. Recheck captions after late edits.
- **L.4** Mix long and short sentences. Do not chain "which", "that", "and", or "-ing" participles (highlighting, demonstrating); start a new sentence.
- **L.5** No claims about what is "commonly assumed" or "widely believed" without a citation.
- **L.6** Avoid clichés such as delve and underscore.
- **L.7** Consistent simple present within a section (related work may use past).
- **L.8** No contractions in `paper` mode.
- **L.9** Spell out an abbreviation at first use unless it carries a citation to prior work.
- **L.10** "i.e." and "e.g." used correctly, with periods and a following comma.

## Formatting
- **F.1** Consistency: pretraining vs pre-training, GPT-6 vs GPT 6, italic e.g. or not, pick one.
- **F.2** At most a couple of dashes in the whole paper; remove any the model wrote. Here the rule is stricter: zero em-dashes.
- **F.3** Bold sparingly. **F.4** Capitalise only sentence starts, titles and proper nouns, including table headers and figure labels.
- **F.6** 81.2%, not 81.23%, almost always. **F.7** Math-mode numbers (`$82.8$`) or plain, but consistently.

## Citations
- **C.1** Each citation relevant and the most relevant. **C.2** Verify every reference: real paper, correct title, authors, year, and the one you mean. Do not trust LLM bib entries.
- **C.4** Healthy density, not clumped. **C.5** `\citep` when removing the citation leaves a complete sentence, `\citet` when it is part of the sentence. **C.8** A space before each citation. **C.9** Several citations in time order. **C.7** No duplicate entries.

## Layout and appendix (last pass)
- No widow lines or widow paragraphs; `\usepackage{microtype}` helps. Do not squeeze to the page limit until the last 24 hours.
- Appendix follows the same standards as the body. Every appendix section has text. Check that every "see Appendix X" target exists.

## LLM use (from the guide)
- **LLM.1** Propose edits, do not overwrite the author's text. **LLM.2** Check the venue LLM policy. **LLM.3** A coding agent can check the whole project (tex plus PDF) item by item. **LLM.4** Run the check more than once, in fresh sessions.
