# Claim ledger

Build it before writing any page that contains numbers, comparisons or results: papers, benchmarks, postmortems with measurements, design docs with capacity or latency targets, PR reviews that cite behaviour. It is how "never claim more than the source" becomes concrete. It never appears on the page, but it is saved as a file so the check can run.

## The table
Save it as `<name>.ledger.md` next to `<name>.src.html` (so `page.html` is checked against `page.ledger.md`):
```
| claim | value | where it comes from | status |
|---|---|---|---|
| p99 latency after the change | 240 ms | Table 3, row "ours" | verified |
| speedup over baseline | 3.1x | derived: 744 / 240 | derived |
| cost per request | $0.002 | author's blog comment | dropped |
```
Status is one of **verified** (traced to the text, file or run), **derived** (you computed it; show how), **stated, unverified** (the source says it, you cannot check), **assumption**, **dropped**.
Every number, count, percentage, speedup, latency, date, version and comparison that will appear gets a row.

## The check
`verify.sh` runs `numcheck.py` whenever the ledger file exists, and fails on:
- a number on the page that is not in the **value column** of any row (numbers in the other columns do not count, so provenance text cannot whitelist a number);
- a number that appears only in `dropped` rows but is still on the page;
- a number whose unit on the page differs from every unit the ledger gives it (`30 minutes` on the page, `30 s` in the ledger).

It warns when a number on the page is in both a kept and a dropped row, because it cannot tell which claim the page is making. Check those by eye.

What it reads: visible text and figure labels. A single digit counts only with a unit (`3 days`, `6x`), a decimal (`6.0`) or in the fact strip. It skips code blocks, the Sources section, names that contain digits (`p99`, `S3`, `2xx`) and references (`section 6.1`, `Table 3`, `step 2`). Write values the way the page shows them: `4,500` and `4500` match, `9:16` and `2026-12-01` are one value each, `4.5k` does not match `4500`. Put the unit next to the number in the value column.

What it cannot see, so you and the cold reader must: numbers written as words ("six hours", "four procedures"), exponents and superscripts, a lost qualifier ("at least 5,000" becoming "roughly 5,000"), and one number standing for two different claims. A passing check means no orphan numbers; it does not mean the numbers are right.

Scale marks that are not claims, such as axis ticks and array indexes, go in an element with `data-nocheck` and need no row. Do not use `data-nocheck` to silence a claim: if a number is on the page for a reader to believe, it gets a row.

The file may hold more than the table. Keep the other five lists from step 2 (terms, sequence, decisions, assumptions, unknowns) under headings below it; only table rows are read.

## Rules
- A number enters the page only if it traces to something you opened, or to a computation you ran from it. Recompute derived numbers yourself (speedups, gaps, durations from timestamps, sums).
- Check counts against the items, not against the prose. Per-category counts that do not sum to the total are common.
- A figure that appears only in prose, not in a result or data file, is either used with its provenance stated ("the authors report", "measured separately") or flagged as unreproducible.
- Delete what has no source: invented curves, estimated costs, baselines nobody ran, market claims, comparison tables from memory, hardware you cannot confirm. Do not soften them; remove them.
- Never add a result for a system that was not run. A baseline that cannot be run is described qualitatively.
- State N next to any percentage that matters. For measured quantities report variance or tail (median with p95/p99, or mean and spread across runs), and say which run, configuration and hardware. One run is one run.
- Say which baseline a speedup is against. Reconcile numbers from different runs or state both.
- Say when a result is in-distribution, tuned-on, or inspected after the fact.

## Honest framing, before drafting
- One-sentence thesis: what is new and why it matters.
- Where the subject wins and where it loses, from the ledger. If a baseline beats it on a headline metric, the page says so plainly.
- Evidence quality per result, in one phrase, next to the result.
- Title and dek audit: every word defensible. Numeric claims in a title need a stated statistic, configuration and a reproducible source; otherwise soften the title, not the ledger.

## Report the losses
At the end, tell the user what the ledger removed or downgraded: numbers dropped for lack of a source, claims reduced to "the authors say", counts that did not add up, and anything you could not verify. This list is a deliverable.

## Pitfalls seen in practice
Draft numbers copied from an earlier version; speedups computed against one backend while the table lists another; latency from different runs shown as one measurement; "held-out" claimed after tuning on it; claiming generalisation from in-distribution data; "eliminates X" when only one component is exact; invented citation keys, years or author lists; a stale second source of the same document left unmentioned.
