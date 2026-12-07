# Venue Rules and Desk-Reject Checks

Venue rules change every cycle. This file tells you **what to look up** and gives one dated snapshot as an example of the level of detail to record. Always fetch the current pages; if a page cannot be fetched, mark the item "not verified".

## What to look up for any venue

Fetch the current call for papers, the submission guidelines and the formatting guidelines for the target year and track. Record the URL beside each answer.

| Item | Why it matters |
|------|----------------|
| Page limit, and what counts toward it (references, appendix, acknowledgements) | Over-length papers are rejected without review |
| Required template and class options | Wrong template or altered margins and fonts is a desk-reject reason at several venues |
| Required boilerplate blocks (copyright, reference format, artifact statement) | Omitting them can count as deviating from the template |
| Anonymity policy: single- or double-anonymous, and the rules on preprints, repository links and self-citation | A de-anonymised submission to a double-anonymous venue is rejected without review |
| Submission model: rolling monthly deadlines or fixed rounds, abstract deadline, final deadline for the conference year | Decides the schedule and whether a revision cycle is possible |
| Possible outcomes (accept, revise, reject) and any resubmission embargo after rejection | A premature submission can lock the paper out for a period |
| Track definitions (research, experiment and analysis, industry or applied, vision, demo, tutorial) and each track's stated review criteria | A paper judged against the wrong track's criteria fails for avoidable reasons |
| Artifact and reproducibility requirements (availability statement, public archival repository, badges) | Some venues require artifacts at submission or an explanation of their absence |
| Conflict-of-interest, dual-submission and generative-AI disclosure policies | Violations are handled administratively, not on merit |

## Checks against the paper

After reading the rules, check the paper:

1. Page count by the venue's counting rule.
2. Template and class match; no altered spacing, fonts or margins.
3. Boilerplate blocks present.
4. Anonymity: author names, affiliations, acknowledgements, repository URLs, system names tied to an organisation, "our prior work" phrasing, file metadata.
5. Artifact statement present, and—for public papers or non-identifying links only—the linked repository is reachable by a reviewer (for confidential manuscripts, do not fetch identifying URLs; log reachability under `Not verified`).
6. Track fit: compare the paper to the track definitions and name the best-fitting track.
7. Figures and tables inside the column and page bounds; fonts embedded; readable at print size.

## Snapshot: PVLDB Volume 20 (VLDB 2027), research track

Read on 2026-12-07 from `https://vldb.org/pvldb/volumes/20/submission`, `https://vldb.org/pvldb/volumes/20/formatting` and the template repository `https://github.com/vldbproceedings/VLDB-Template`. Treat as an example and re-check before relying on it.

- Regular research papers: 12 pages. Appendices and acknowledgements count. References do not count and have no page limit.
- Single-anonymous: author names and affiliations appear on the first page.
- Rolling submission: a deadline on the 1st of each month, with the abstract due by the 25th of the previous month; the final deadline for VLDB 2027 is March 1, 2027.
- The official LaTeX template is mandatory. Deviation, including omitting the copyright, reference-format or artifact-availability blocks, is liable to desk rejection.
- Supplemental material must be in a publicly accessible archival repository, or its absence explained.

Not recorded in this snapshot and to be looked up: the list of possible decisions, any resubmission embargo, the track list and per-track criteria, and the reproducibility-badge process.

## Other venues

No verified snapshot is kept here for SIGMOD, ICDE, CIDR, EDBT, or workshops such as DaMoN and ADMS. Search for the venue's official site for the target year and answer the table above from it. Things that differ between database venues and that authors often get wrong:

- Whether the venue is double-anonymous.
- Whether there are fixed submission rounds or rolling deadlines.
- Whether a short or vision format exists (for example CIDR's shorter, idea-forward papers) that suits an early result better than a full research track.
- Whether workshop papers are archival, which affects later submission of an extended version.
