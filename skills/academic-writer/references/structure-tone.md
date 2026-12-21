# Structure, tone and tenor

Distilled from the HKUST(GZ) DIAL Supervisor-Skills handbook (Yuyu Luo et al., CC BY-NC-SA 4.0), chapters 3.1 to 3.5, tuned for data, systems, ML and applied-AI papers. Paraphrased, reorganised and extended. Conflicts with the Princeton guide are settled in `profiles.md`.

## 1. Tone and tenor in one paragraph

Confident, specific and plain. The author explains a problem to a smart reader who has not read the other papers, so the paper is **self-contained**. Novelty is shown by stating the difference, never by praising it. Other people's work is described accurately and generously, with the limitation of directly related work stated once and without scorn. Sentences are short, one thing each. Logic comes first: every sentence has a purpose, every two sentences connect, every claim has evidence, every criticism has grounds. "Introduce things clearly; it is not a show-off of English."

## 2. Whole-paper structure

- **General-specific at every level.** Overview first, then details. The Framework section opens with the architecture and workflow, and each later section opens with its own overview.
- **Each paragraph:** a leading sentence, one topic, connected to the next.
- **Running example** through the Introduction, Problem Formulation, Method and a Case Study in Experiments. Real, concrete, simple, complete enough to show the difficulty. Best form: a real scenario plus a failure case.
- **Draw before you write.** The Motivated Example figure checks the Introduction, the Solution Overview figure checks the Method. If you cannot draw it, you have not thought it through.
- **Focus.** One problem per paper. Cut unrelated content. Do not write about well-known material at length; it adds side effects.
- **Consistency.** One meaning per symbol, defined once, a notation table when more than 6 are common. Module names in figures match section headings.
- Fill the pages with substance; no sparse pages.

Typical section order: Introduction, Preliminaries or Problem Formulation, Framework, one section per technical point (strongest novelty first, weakest last), Experiments, Related Work (second-to-last unless the paper depends on it, then chapter 2), Conclusion.

## 3. Logic chain (check before drafting)

Background, then at most 3 limitations of existing work, then the goal or key idea, then at most 3 challenges, then a method overview that maps one to one onto the challenges, then contributions that map onto the challenges and results.

- Challenges are challenges **of the problem**, not of the method; related but not overlapping.
- Technique paper: main axis is the key idea, the goal takes one sentence. New problem or setting: main axis is the problem formulation, the key idea supports why this definition is reasonable.
- If the idea could be brainstormed in ten minutes, say why implementing it is not trivial. AI venues often skip the challenges paragraph and justify non-triviality inside the method.

## 4. Section templates

### Abstract (5 beats, usually 5 to 8 sentences)
1. What problem, with background and significance.
2. Why it is not solved: new problem, or the flaw of existing methods.
3. The challenges, condensed, no minor detail.
4. How: the method, its parts matching the challenges.
5. Results: real datasets, specific numbers, a code link.

### Introduction (6 paragraphs, a compressed paper)
1. Problem plus a concrete application example.
2. Why it must be solved; limitations of existing methods, few and sharp. Value for a new problem, fundamental flaws for an old one.
3. The challenges, understandable, clearly related.
4. The solution summary; each claimed advantage is delivered later; state the difference from prior work. Write novelty, not others' work.
5. Headline results with numbers.
6. Contributions: usually 3 or 4 points (problem or setting, framework, 1 to 2 technical highlights, evaluation), each matching a challenge.

No method-level detail or hyperparameters here (Princeton S.4 agrees).

### Problem formulation
Words first so a reader gets it, then the formal definition, then an example that makes it concrete.

### Framework / method
Overall architecture and its figure, then the workflow, then each component. Simple components stay in this section, complex ones get a one-line purpose and a pointer. State novelty and contribution explicitly. Explain why you did not just propose the best of several possible methods. Talk about your own work, put others' in Related Work.

### Experiments
Purpose of each experiment first (what is compared), then setup: at least 3 datasets where the field expects it, metrics (accuracy, latency, cost), appropriate baselines with no obvious ones missing (if A beats B and C, comparing with A and saying so is acceptable). Then overall comparison: say what is compared, how much better, why, and the finding. Then scalability and sensitivity, then ablation (all, without A, without B, without C), then a case study that returns to the running example. Every result is followed by 1 or 2 sentences of analysis. Say what the experiment showed and why. Rule of thumb in DB-style venues: results should clearly beat the best baseline; report honestly when they do not.

### Related work
By category: the method, then how it differs and why it cannot solve this paper's problem. Direct competitors get their limitation stated plainly, indirect work gets credit. Never copy a sentence; summarise in your own words. Fair, factual, no excess criticism.

### Conclusion
Summarise contributions and significance for a reader who has now read the paper. Do not repeat the Introduction. Add implication or next steps (Princeton S.10 agrees).

## 5. Tense and person
Present tense by default, "we" for the authors' acts. Experiments use past tense for what was done and observed ("we ran", "the method reached"), present for what the table shows ("Table 2 shows"). Conclusion uses present perfect ("we have proposed"). Related work: present or past, consistent. Pick per paper and keep it.

## 6. Grammar that most often needs fixing
- Third-person singular: it predicts, it proposes.
- Articles with singular countable nouns: "a method".
- One sentence, one clause chain: "a method that has high efficiency", "a method with high efficiency", never "a method has high efficiency".
- Prefer simple sentences joined by a period or conjunction over long nested ones; "Specifically," splits a heavy sentence well.
- Write English directly. Do not draft in Chinese and machine-translate; it creates non-idiomatic terms.
- Logical punctuation for quotes: the period or comma sits outside the closing quote unless it belongs to the quoted text. `called "data-centric AI", which ...`, not `"data-centric AI," which ...`.
- No em-dashes (connective or emphatic). Hyphens inside compounds are fine.

## 7. LaTeX conventions
- `ResNet~\cite{a,b}`, `Figure~\ref{fig:system_overview}`: tilde before cite and ref.
- Labels with prefixes and underscores, no spaces or hyphens: `fig:system_overview`, `sec:intro`, `tab:main_results`.
- Quotes as ``text'' not "text".
- Macros for names that may change: `\newcommand{\sys}{\texttt{Name}\xspace}`.
- Lead-in text: `\newcommand{\hi}[1]{\vspace{.25em}\noindent\textbf{#1}}`.
- Vector figures (PDF, SVG); figures and tables at the top (`[t]`), bottom `[b!]` only if forced.
- Project layout: `sections/ figs/ exps/ algs/ main.tex commands.tex`; for revisions add `responses/` with a summary table of comment ID, change, section.

## 8. Good paper, bad paper
Good: new topic, technical depth, enough contribution, clear logic, concise expression, well illustrated, reproducible, carefully chosen references.
Bad: delta work (patching others), idea others get in minutes, stacking existing techniques, a known technique moved to a neighbouring problem, too complex to deploy, confused logic, small gain, excessive criticism of others, no code or data.

## 9. Words to avoid (stated by this source as reviewer irritants)
Novelty: innovative, pioneering, revolutionary, transformative. Comparison: superior, surpass, excel, remarkable, unprecedented, breakthrough, "achieves SOTA" with no numbers. Contribution: general-purpose, "is capable of". Connectors: notably, yet (as a sentence opener), yielding, at its essence. Verbs: encompass, underscore, pave the way for, exhibit superior capability, show great potential, impede. Collocations: "profound challenges", "stems from". Adjective: rigid. Use the number or the fact instead.

## 10. Verb choices by section
Intro: define, formalize, characterise, observe, note; limitations: suffer from, fail to, lack, overlook; goals: aim to, seek to, focus on.
Method: propose, introduce, design, develop, present; improvement: refine, enhance, adjust; modelling: capture, represent, encode, approximate.
Experiments: show, report, present, compare, analyse, observe; support: indicate, suggest, confirm; validate: verify.
Discussion: find, suggest, imply; limits: acknowledge, note; future: envision, anticipate.
Strength follows evidence (see `academic-phrasebank.md`): show or demonstrate only for solid evidence, suggest or indicate for open findings, may or appears for speculation.
