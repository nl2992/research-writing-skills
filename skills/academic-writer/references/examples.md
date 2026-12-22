# Worked examples

All numbers, datasets and results below are **illustrative placeholders** to show the edit, not facts. Never carry them into a real paper. Each example names the rules that drove the edit (IDs refer to `writing-rules.md`, `anti-defensive.md`, `ai-tells.md`).

## 1. Abstract (AI tells, inflation, staged opener)

Before:
> In today's rapidly evolving financial landscape, portfolio allocation remains a pivotal challenge. In this paper, we propose a novel, groundbreaking framework that leverages reinforcement learning to seamlessly optimise tail risk, showcasing significant improvements over a wide range of baselines.

After:
> Portfolio allocators that minimise variance ignore the tail losses investors care about most. We train a reinforcement learning allocator with a CVaR objective and compare it with mean-variance and risk-parity baselines on [datasets]. It reduces maximum drawdown from [X]% to [Y]% on [dataset] at similar turnover.

Why: opener replaced by the conflict (G.3); "novel/groundbreaking/leverages/seamlessly/showcasing" cut (L.2, L.6); "significant improvements over a wide range" became a named comparison with numbers the author must supply. Brackets here mark what the *author* must fill before delivery; a final deliverable has none (see `prose-delivery.md`).

## 2. Contribution statement (not-X-but-Y, self-undermining)

Before:
> Our goal is not to build the best possible allocator, but rather to explore whether CVaR training could potentially help. We do not claim our method is superior in all regimes.

After:
> We show that training an allocator on a CVaR objective lowers drawdown relative to a variance objective in the equity and rates settings we test.

Why: negative framing and stacked hedges removed (anti-defensive 3, 4). The scope ("in the settings we test") stays because it is real. The "not superior in all regimes" caveat moves to the Limitations paragraph, stated once.

## 2b. "We do not claim X" and "we only claim Y"

Before:
> We do not claim that our method is optimal or applies to all markets. We only claim that it performs well in the settings we tested.

After:
> The allocator lowers maximum drawdown on all three datasets, which cover equities, rates and credit from [period].

Why: both sentences are the same defensive move. The first denies a claim nobody made, the second shrinks the real one. The scope is stated as a fact (which datasets, which period). If untested regimes matter, one plain sentence goes in Limitations: "Results are for daily data; intraday execution is not tested."

## 3. Introduction paragraph (method detail too early, vague citation)

Before:
> It is widely believed that deep RL is unstable for portfolio problems. We use PPO with a learning rate of 3e-4, a 64-unit MLP and a 60-day lookback to address this.

After:
> Deep RL allocators are often reported to be unstable [cite verified source, or delete the claim]. Instability here means the learned weights change sharply under small input shifts, which raises turnover and cost. We stabilise training with a turnover-aware reward.

Why: "widely believed" without a citation (L.5); hyperparameters belong in Methods (S.4); problem stated before the fix (G.3).

## 4. Results paragraph with an unfavourable number

Before:
> Unfortunately, our method achieves slightly lower Sharpe than the baseline, which reveals a limitation of our approach, although this may not be significant.

After:
> Under the same test conditions, the allocator lowers maximum drawdown from [A]% to [B]% and has a Sharpe ratio of [C] against the baseline's [D].

Why: state the trade-off with both numbers; do not turn one weaker metric into a verdict (anti-defensive, metrics section). If the Sharpe gap affects the central claim, discuss it in Discussion with the evidence, not an invented cause.

## 5. Calibration, polish mode (flag, do not silently change)

Before: `Our results prove that CVaR training causes lower drawdown.`

Polished: `Our results show that CVaR training is associated with lower drawdown in these experiments.`

Flag in notes:
> Changed "prove ... causes" to "show ... is associated with". Meaning risk: weaker claim. Keep the original only if you have a controlled ablation that isolates the objective. Confirm?

Why: strength of verb must match evidence; a meaning-touching edit is flagged, never hidden (polish faithfulness rule).

## 6. Conclusion that repeats the abstract

Before:
> In this paper, we proposed a CVaR allocator and showed it works well. In conclusion, our method is effective.

After:
> The allocator's gains came from [mechanism the author's ablation supports]. This suggests tail-aware objectives matter most when [condition from the results]. Natural next steps are [follow-up the author names], and the main limitation is [one honest limit, stated once].

Why: conclusion must go beyond the abstract (S.10). Bracketed items are prompts for the author's real content; do not invent them.

## 7. Related work (fair to prior work)

Before: `Previous methods all fail to handle tail risk.`
After: `Mean-variance allocators [cite] optimise a symmetric risk measure, so their behaviour in the tail is not controlled.`

Why: precise difference instead of a straw man.

## 8. Participial tail and forced triad

Before:
> The model is fast, accurate, and scalable, highlighting its potential to transform the industry.

After:
> Training takes [N] minutes per run on [hardware], and accuracy matches the baseline.

Why: triad replaced by the two facts that exist (ai-tells 4); "highlighting its potential to transform" cut (L.4, inflation).

## 9. Chinese-to-English (meaning first, restore logic, no inflation)

Source (zh): `本文对基于强化学习的资产配置方法进行了研究，结果表明该方法有一定效果。`

Literal (avoid): `This paper carries out a research on the asset allocation method based on reinforcement learning, and the results show this method has some effect.`

Polished: `We study reinforcement learning for asset allocation. In our experiments, the method reduces drawdown relative to the baselines.`

Notes: dropped the redundant category phrase "carry out research on"; turned topic-prominent opening into subject-verb; "有一定效果" is cautious, so it becomes a concrete but unexaggerated statement. Add the real metric before submission.

## 10. Rebuttal sentence (direct, no apology)

Before: `We apologise for the confusion, and we would like to respectfully point out that perhaps the reviewer may have overlooked Table 3.`
After: `Table 3 reports this comparison: the allocator reduces drawdown on all [N] datasets. We will move it to the main text.`

Why: answer first, evidence second, no defensive framing. For strategy across reviewers use `rebuttal-guidance`.

## 11. Casual mode: README opener

Before:
> This repository presents a comprehensive, state-of-the-art framework designed to seamlessly empower users to monitor stock availability in real time.

After:
> I got tired of refreshing a product page, so this watches one and pings me when it is back in stock. It runs from a Mac launchd job and posts a GitHub issue when the stock changes.

Why: first person, says what it does and why it exists, one honest detail about how it runs. No dash, no hype.

## 12. Casual mode: X thread opener (no hype)

Before: `Excited to announce our groundbreaking new paper!!! A thread`
After: `New paper: we train a portfolio allocator on CVaR instead of variance, and drawdown drops on [datasets]. Main figure below.`

Why: lead with the finding and the key figure (D.2); numbers must be real before posting.

## 13. Defensive sentence inventory (classification practice)

| Sentence | Class | Action |
|---|---|---|
| "We do not claim representativeness." | unnecessary disclaimer | delete; state the sample's scope positively |
| "Results are for daily data only." | necessary scope | keep once, in Methods or Limitations |
| "Of course, more work is needed." | redundant | delete |
| "The design does not identify population effects." | real limitation | keep once in Limitations, calmly |

## Format of the delivery (what the user sees)

> **Revised text** (clean prose, no placeholders)
>
> **Changes:** `old -> new, reason` (3 to 5 lines; group trivial fixes)
>
> **Needs your call:** meaning-risk edits and unsupported claims, each with the exact sentence
