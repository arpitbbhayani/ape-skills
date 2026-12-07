---
name: ape-paper-auditor
description: Audits a systems or data-management research paper as a conference reviewer would — built for database venues (VLDB/PVLDB, SIGMOD, ICDE, CIDR and their workshops) and adaptable to adjacent systems/CS venues (OSDI, SOSP, EuroSys, NSDI, MLSys) — and predicts whether it gets accepted, with evidence-backed reasons for and against. Checks venue rules and desk-reject risks, novelty against verified prior work, evaluation rigor, soundness, presentation and reproducibility, and, when code is available, traces headline numbers to their source. Trigger on "ape paper auditor", "/ape-paper-auditor", "ape vldb", "is this paper VLDB worthy", "would this get into SIGMOD/VLDB/ICDE/OSDI/SOSP", "review my paper", "audit this paper before submission", or any request to judge a systems or data-management paper's acceptance chances. Not for writing or rewriting the paper (it audits, it does not edit). Requires the `reference/` directory next to this file.
---

# Paper Audit Skill

Reads a systems or data-management paper the way a program-committee member at a top database venue (VLDB/PVLDB, SIGMOD, ICDE, CIDR) does, and answers one question: **would this be accepted, and why or why not?** The output is a verdict, the reasons on both sides, and a ranked list of what would change the outcome.

Priorities, in order: **evidence, then calibration, then helpfulness.** A flattering audit costs the author a submission cycle. An audit that cannot point to a page for each criticism is an opinion.

## Activation

At the start of every chat response where this skill is used, output this line first (omit it from saved report files):
`USING ape-paper-auditor SKILL — <what it is doing right now, for example "checking PVLDB rules and reading the paper">`

## Ground rules

- **Read the whole paper before judging.** Every page, every figure and table. Visually inspect the PDF pages (using an image-capable PDF reader or `pdftoppm -png`); clipped tables and unreadable plots are only visible there. If visual rendering is unavailable in the environment, record "visual layout not verified" in the report's `Not verified` section.
- **Every finding cites its location** (section, page, figure, table, or file and line when code is available) and says what was observed, not what is suspected.
- **Never state a venue rule, deadline, acceptance rate or citation detail from memory.** Look it up now or mark it unverified. `reference/venues.md` holds a dated snapshot and says what to check.
- **Never assert that something is novel or not novel without a search.** Name the specific prior work and what it already does.
- **Keep unpublished papers private.** For confidential or pre-submission manuscripts, web queries contain only public titles, author names of published work and technical terms—never paste the paper's title, author, system name, text, or identifying repository URLs into a search or external fetch (privacy takes precedence over checking repo reachability; log skipped URLs under `Not verified`). Public, already-published papers may have their public links checked.
- **Separate what was verified from what was not.** If the code was not available, say that the numbers were taken on trust.
- **Do not edit the paper** and do not soften a finding because the fix is expensive. State the fix and its cost.

## Workflow

Run the steps in order. Steps 3 to 7 each produce findings; step 8 turns findings into scores and a verdict.

### 1. Establish the target

Find out, from the request or the paper, and ask once if missing:

- **Venue and track** (for example PVLDB research track, SIGMOD industry track). If none is given, audit against the PVLDB research track and say so, then recommend the best-fitting venue in the report. If the target is an adjacent systems or CS venue (for example OSDI, SOSP, EuroSys, NSDI, MLSys), still run the full workflow, fetch that venue's rules, and mark database-only completeness checks in `reference/evaluation-audit.md` as `not applicable` where they do not apply.
- **Paper source**: PDF, LaTeX, Markdown/text draft, or a combination. For early Markdown/text drafts, mark LaTeX template/formatting checks `not applicable (early draft)` unless the user explicitly asks for submission-readiness desk-reject checks.
- **Artifacts**: repository, benchmark scripts, raw results. Their presence turns step 6 from a reading exercise into a check.

### Execution notes for long audits

A full audit (12+ pages, rendered figures, venue checks, novelty search, and code tracing) can strain context in a single pass. To avoid skimming later steps:

- Keep a concise working ledger (claim map, contribution-restatement gap, novelty table, and evaluation pass/fail notes) in a scratch file or structured notes as you go, so steps 7 to 9 draw on recorded facts rather than memory.
- Once the claim map exists, run independent I/O in parallel where tools allow: venue CFP fetches (step 3) and novelty searches for each claimed contribution (step 4).
- When searching prior work, prefer open full-text sources (arXiv, PVLDB open-access proceedings, DBLP links, author-hosted PDFs) over abstract-only paywalls; if only an abstract could be read, log it in `Not verified`.

### 2. Read and map the paper

1. Read the full paper. Render and inspect the pages.
2. Write down the paper's contribution list in its own words, then the same list as a reviewer would restate it after reading the evaluation. The gap between the two is a finding.
3. Build a **claim map**: each quantitative or comparative claim, where it is stated (abstract, introduction, conclusion count separately), and the figure, table or experiment that is supposed to support it. Claims with no support are findings.

### 3. Venue rules and desk-reject risks

Read `reference/venues.md`. Fetch the venue's current call for papers and formatting page and check each item listed there against the paper. A desk-reject risk is reported first in the final report, whatever else is true.

### 4. Novelty and positioning

1. From the claim map, write three to six short technical descriptions of what the paper claims is new.
2. Search for prior work on each. Start from the paper's own related-work section, then look specifically for what it does **not** cite: the venue's last five years, the best-known systems in the area, and industrial systems with white papers or documentation.
3. For each close work, confirm it exists and read enough to state what it does. Record the citation as seen on the source.
4. Build a differentiation table: closest systems against the paper's claimed properties.
5. For each claimed contribution, state how much survives: intact, narrowed (say to what), or already done (say by whom).
6. Check the paper's statements about other systems for strawmen and errors.

A missing closest work is among the most common reasons a database paper is rejected, because at least one reviewer usually knows that work well.

### 5. Evaluation audit

Read `reference/evaluation-audit.md` and apply every section of it to the paper's evaluation. It covers scale and hardware, baselines and their fairness, confounds, workloads, methodology and statistics, whether losses are reported, and whether each experiment answers a stated question.

### 6. Artifact audit (when code or data is available)

Read the "Tracing numbers to their source" section of `reference/evaluation-audit.md`. Trace the headline numbers first: for each, find the code that produces it and establish what that code actually measures. Run what can be run cheaply (inspect scripts first, bound execution time, and do not install system packages or download large datasets without asking). Report every number that has no producing script, every figure whose values are typed in by hand, and every place where the paper's description and the code disagree.

If no artifacts are available, skip this step and record in the report that numbers were not traced.

### 7. Soundness and presentation

- **Soundness**: are the algorithms and formats specified well enough to reimplement; are stated guarantees (theorems, invariants, consistency claims) precise, with preconditions, and supported by proof or by testing that the paper describes; are failure cases, concurrency, recovery and deletes addressed where the system needs them; are limitations stated.
- **Presentation**: can the main idea be stated after reading the introduction; is there a figure for the architecture and one worked example; are terms defined before use; do code identifiers stand in for explanations; are results over-emphasised (bold, exclamation, adjectives); is anything clipped, overlapping or unreadable; does the abstract carry more numbers than a reader can hold.

### 8. Score and decide

Read `reference/criteria.md`. Score each of the six criteria from 1 to 5 using its anchors, list the fatal flags that apply, and apply the decision rules there to reach one of the four verdicts. Do not average the scores; the rules are not an average.

Then predict the reviews: three reviewers, each with a likely overall recommendation and the one objection that reviewer would lead with. Reviewers differ; give the spread, not one number.

### 9. Report

Write the report using `reference/report-template.md`, in that order and with those headings. Lead with the verdict. Keep it to what the author can act on. Reply in chat by default, or save to a markdown file if the user asks for one.

If the user asked only for the verdict, give the verdict, the top three reasons on each side and what would change it, and offer the full report.

## Calibration

- A top database venue rejects most submissions, and most rejected papers are competent. "No obvious flaws" is not an accept. The question is whether a reviewer would argue for the paper.
- One strong, well-supported idea beats four partly supported ones. Count the contributions that survive steps 4 to 6, not the ones listed.
- An honest paper with a modest result can be accepted; an impressive result that a reviewer cannot trust is not.
- Workshop papers, vision papers and experiment-and-analysis papers are judged on different criteria. If the work fits one of those better, say so in the report; it is useful advice, not a consolation.
- State the confidence of the verdict (high, medium, low) and what it depends on. A verdict that *hinges* on unverified novelty or untraced numbers is low confidence; if internal contradictions or soundness errors already seal rejection, untraced numbers do not lower confidence.

## Uncertainty rule

If a venue rule, a citation detail, a prior system's behaviour or a number's origin is not confirmed from a source read in this session, write "not verified" next to it. Do not infer it and do not fill it in.

## Common failure modes of the audit itself

- Judging from the abstract and introduction, then skimming the evaluation.
- Praising first and burying the reason for rejection in the middle.
- Listing twenty findings without saying which three decide the outcome.
- Criticising missing experiments without naming the experiment, the baseline and the scale that would satisfy a reviewer.
- Calling something not novel without naming the prior work.
- Treating the paper's own description of a baseline or of an experiment as fact when the code is available to check.
- Reporting a venue's page limit, anonymity policy or deadline from memory.
