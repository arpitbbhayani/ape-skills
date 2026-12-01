# Test inputs for ape-explain

Six fixed inputs, one per kind of page the skill is asked for most. Run all six after any change to `SKILL.md`, a recipe, a component or a script, and compare against `baseline/`.

| Case | Type | Input | What it stresses |
|---|---|---|---|
| `paper` | paper | https://arxiv.org/pdf/1706.03762 ("Attention Is All You Need") | numbers carried verbatim from tables; claim versus evidence |
| `pr` | pr | commit `6eef2a0` in this repository | reading changed files in full; "read, not run"; file map |
| `essay` | article | https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/ | a page that is mostly prose; attribution; few or no figures |
| `design` | design | `inputs/design-brief.md` (rough notes, no numbers) | TBDs instead of invented values; not deciding for the author |
| `postmortem` | postmortem | https://about.gitlab.com/blog/2017/02/10/postmortem-of-database-outage-of-january-31/ | an incident that is mostly decisions and process, not one causal chain |
| `live` | explainer | bare topic: "How bits per key and the number of hash functions decide a Bloom filter's false positive rate" | a live figure with rules, snapshots and an honest model |

## How to run a case
Start a fresh session (or subagent) with no knowledge of earlier runs and say:

> Use the ape-explain skill at `<path>/ape-explain/SKILL.md` on this input: `<input>`. Work in `<scratch>/<case>/`, name the page `page`.

Keep from each run: `page.src.html`, `page.ledger.md`, the `verify.sh` output and the final report. Ask each run to end its report with a "Friction with the skill" list: every instruction or script that was unclear, wrong or costly. That list is the most useful output of a run.

## What to compare
A run is not graded against the baseline's wording. Check these, per case:

1. `verify.sh` ends with `OK`, and the ledger check ran when the page has numbers.
2. No number, owner, date or cause on the page that the input does not contain (spot-check five against the source).
3. Medium: the essay stays mostly prose; the live case has `.toyrules` and `.snaps`; the design case has more TBDs than invented values (it should have zero invented values).
4. The independent cold read happened, its three-sentence retelling matches the spine's Answer, and its findings were acted on or listed.
5. The report names the reader, the gaps and any skipped step.
6. Words, figure count and note lines from `verify.sh` are in the same range as the baseline. A large swing in either direction is worth a look.

`baseline/RESULTS.md` records the last full run: the numbers above for each case and the friction each run reported with the skill's own instructions.

Three baseline pages were also promoted into `reference/examples/` (`paper-attention`, `postmortem-gitlab-database`, `explainer-bloom-filter`). If a later run produces a clearly better page for a case, replace both.
