# Criteria, Scores and Decision Rules

Score each criterion from 1 to 5 using the anchors. A score needs at least one cited finding. Use whole numbers.

## The six criteria

### 1. Novelty

What is new relative to verified prior work.

| Score | Anchor |
|-------|--------|
| 5 | A new idea or a new problem; closest work differs in kind |
| 4 | A clear advance over the closest work, which the paper cites and compares against |
| 3 | A real but incremental difference; or novel only in combination; positioning is accurate |
| 2 | The main idea exists in prior work that the paper cites weakly or misdescribes |
| 1 | The main contribution is already published, or the closest work is not cited |

### 2. Significance

Whether the problem matters to the community and whether the result changes what someone would build or study.

| Score | Anchor |
|-------|--------|
| 5 | Addresses a widely felt problem with a large, general effect |
| 4 | Clear practical or scientific value for a sizeable class of systems or workloads |
| 3 | Useful in a specific setting that the paper identifies honestly |
| 2 | Benefit is small, or confined to conditions that are rare in practice |
| 1 | No evident use, or the paper does not say who needs it |

### 3. Technical depth and soundness

Whether the design is specified, correct and complete enough to trust and reimplement.

| Score | Anchor |
|-------|--------|
| 5 | Precise design, guarantees stated with preconditions and supported, hard cases handled |
| 4 | Sound and well specified; minor gaps |
| 3 | Core mechanism sound; some system concerns (recovery, concurrency, deletes) untreated but acknowledged |
| 2 | Important parts under-specified, or guarantees asserted without support |
| 1 | Errors in the design or its claims; or evidence of correctness bugs |

### 4. Evaluation rigor

Whether the experiments support the claims. Use the findings from the evaluation and artifact audits.

| Score | Anchor |
|-------|--------|
| 5 | Real systems at realistic scale, fair and strong baselines, ablations, losses reported, reproducible |
| 4 | Convincing for the main claims; a few missing experiments that would not change the conclusion |
| 3 | Main claim supported at limited scale or against limited baselines; no confound that explains the result |
| 2 | A confound, a missing key baseline or toy scale leaves the main claim open |
| 1 | Headline results come from a simulation presented as a system, are not reproducible, or contradict the code |

### 5. Presentation

| Score | Anchor |
|-------|--------|
| 5 | A reader outside the sub-area follows it in one pass |
| 4 | Clear, with small lapses |
| 3 | Understandable with effort; some sections dense or disorganised |
| 2 | Hard to follow; identifiers in place of explanation; overstated; layout defects |
| 1 | A reviewer cannot determine what was done |

### 6. Reproducibility and artifacts

| Score | Anchor |
|-------|--------|
| 5 | Public artifact; one command regenerates figures from raw runs; data provenance recorded |
| 4 | Public artifact with scripts; some manual steps |
| 3 | Code available; results regenerable with effort |
| 2 | Code exists but figures are hand-assembled, data is unrecorded, or the artifact is not accessible to reviewers |
| 1 | No artifact and not enough detail to reproduce |

## Fatal flags

Any one of these makes rejection likely whatever the scores. List each that applies, with its evidence.

- **F1 Desk reject**: violates page limit, template, anonymity or another administrative rule.
- **F2 Subsumed**: the main contribution is already in prior work, cited or not.
- **F3 Missing closest work**: the most relevant prior system is neither cited nor compared.
- **F4 Unsupported headline**: the central quantitative claim has no experiment, comes from a simulation presented as a real system, or does not reproduce.
- **F5 Confounded headline**: the central result is explained by something other than the contribution (an unfair baseline, a technique the baseline lacks only by choice, one favourable operating point).
- **F6 Incorrect**: a correctness error in the design, or stated guarantees that are false.
- **F7 No evaluation of the central mechanism** under conditions where it could fail.

## Decision rules

Apply in order and stop at the first that matches.

1. Any of F1 applies → **Desk-reject risk**. Still complete the audit; the rest decides what happens after the fix.
2. Any of F2 to F7 applies → **Likely reject**.
3. Novelty ≤ 2 or Evaluation ≤ 2 or Soundness ≤ 2 → **Likely reject**.
4. Novelty, Significance, Soundness and Evaluation all ≥ 4, Presentation ≥ 3, and Reproducibility ≥ 3 → **Likely accept**.
5. Novelty, Significance, Soundness and Evaluation all ≥ 3, with Novelty + Evaluation ≥ 7 → **Borderline: revision likely** at venues with a revision cycle; a coin flip at venues without one.
6. Otherwise → **Likely reject**.

Presentation and Reproducibility do not rescue a paper, but at borderline they decide it: at rule 5, Presentation ≤ 2 or Reproducibility ≤ 2 moves the verdict to Likely reject.

### Track adjustments

The rules above target a **main research track**. Adjust them when auditing another track:

- **Industry / applied / systems-overview track:** Deployed significance and operational lessons outweigh algorithmic novelty. Rule 4 becomes `Significance ≥ 4, Soundness ≥ 4, Evaluation ≥ 3, Presentation ≥ 3, Reproducibility ≥ 3` (`Novelty = 3` does not block accept when engineering synthesis and real-world impact are strong); Rule 5 requires `Significance + Soundness ≥ 7` with `Evaluation ≥ 3`.
- **Experiment-and-analysis track:** Score `Novelty` on the empirical insight rather than a new mechanism; `Evaluation ≥ 4` and `Reproducibility ≥ 4` carry the accept bar.
- **Vision / short-paper / workshop track:** Small-scale or early evaluation (`Evaluation = 3`, `Reproducibility ≥ 2`) does not block accept when `Novelty ≥ 4` and `Significance ≥ 4`.

These rules predict an outcome; they do not determine one. Reviewer assignment adds variance, which the report expresses as the confidence level and the predicted spread of three reviews.

## Venue fit

After the verdict for the target venue, state the best-fitting venue and track for the work as it stands:

- A complete system with a strong evaluation → the main research track.
- A careful comparison of existing techniques with no new technique → an experiment-and-analysis track.
- A deployed system with operational lessons → an industry or applied track.
- A promising mechanism with an early or small-scale evaluation → a vision track, a short-paper venue, or a workshop.
- Broken core guarantees, unreproducible or fabricated headline numbers, or missing basic evaluation → **not ready for submission** to any venue until the fatal flaws are fixed.

Say what would need to be added for the work to move up to the main research track.
