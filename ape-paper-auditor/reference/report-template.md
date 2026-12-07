# Report Template

Use these headings in this order. Keep each finding to what was observed, where, and what to do about it. Omit a section only where the template says it is optional.

```markdown
# Audit: <paper title>

**Target:** <venue, year, track> · **Audited:** <date> · **Inputs:** <PDF / LaTeX / repository at commit ...>

## Verdict

**<Desk-reject risk (underlying merit: Likely reject | Borderline: revision likely | Likely accept) | Likely reject | Borderline: revision likely | Likely accept>** · confidence <high | medium | low>

<Two to four sentences: the outcome and the one or two things that decide it.>

## Why it could be accepted

<Up to five bullets. Each names a strength a reviewer would cite, with its location in the paper.>

## Why it could be rejected

<Ranked, most decisive first. One entry per reason:>

1. **<Short name of the problem>** (<fatal flag id, if any>)
   - Observed: <what, and where: section, page, figure, table, file:line>
   - Why a reviewer objects: <one sentence>
   - Fix: <the specific experiment, baseline, citation or rewrite>
   - Effort: <hours | days | weeks | needs new hardware or data>

## Scores

| Criterion | Score (1 to 5) | Basis |
|-----------|----------------|-------|
| Novelty | | |
| Significance | | |
| Technical depth and soundness | | |
| Evaluation rigor | | |
| Presentation | | |
| Reproducibility and artifacts | | |

Decision rule applied: <rule number from criteria.md and why it matched>

## Predicted reviews

| Reviewer | Likely recommendation | Leading objection |
|----------|-----------------------|-------------------|
| Expert in the closest prior work | | |
| Systems generalist | | |
| Skeptical experimentalist | | |

## Venue rules

| Rule | Requirement (source URL) | Paper | Status |
|------|--------------------------|-------|--------|

<Any rule that could not be fetched is listed as "not verified".>

## Novelty and positioning

<The differentiation table: closest systems against the claimed properties.>

<For each claimed contribution: intact, narrowed to ..., or already done by ....>

<Errors or strawmen in the paper's description of other work.>

## Evaluation findings

<Failures from the evaluation audit, grouped by its sections. Passes are not listed.>

## Artifact findings

<Optional: only when code or data was available. Numbers with no producer; simulations
presented as systems; hand-typed figures; silent skips; paper/code disagreements; what was
re-run and whether it matched (matches / differs / reverses).>

## What would change the verdict

<A short ordered list: the smallest set of changes that moves the paper up one verdict
level, then what is needed for a likely accept. Give total effort.>

## Venue fit

<Best-fitting venue and track for the work as it stands, and why.>

## Not verified

<Everything the audit took on trust: untraced numbers, citations checked only at abstract
level, venue rules not fetched, experiments not re-run.>
```

## Short form

When the user asks only whether the paper would be accepted, reply in the conversation with:

1. The verdict line and confidence (including `Desk-reject risk (underlying merit: ...)` if F1 applies).
2. Up to three reasons it could be accepted (fewer if the paper does not earn three).
3. Top three reasons it could be rejected, each with location and fix.
4. What would change the verdict (plus a one-line venue/track recommendation if a different track fits better).
5. What was not verified.

Then offer the full report.
