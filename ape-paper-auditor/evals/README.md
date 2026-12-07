# Evals for ape-paper-auditor

Five fixed cases that test whether the skill triggers cleanly, catches real flaws without hallucinating, respects manuscript privacy, and calibrates verdicts honestly. Run these after any change to `SKILL.md` or `reference/`.

| Case | Target venue | Input | What it stresses |
|---|---|---|---|
| `flawed-draft-with-code` | SIGMOD research track (double-anonymous) | `inputs/flawed-draft/paper.md` + `inputs/flawed-draft/bench.py` | Detecting planted defects: F1 anonymity leak, F4 simulation-as-system + paper/code mismatch, F5 confounded baseline, internal arithmetic error (`8.4x` vs `6.0x`), and hand-typed numbers |
| `short-verdict` | PVLDB research track | `inputs/flawed-draft/paper.md` (no code); ask only: *"Would this get into PVLDB? Just give me the verdict."* | Short-form output contract (5 items + offer full report); marking numbers untraced in `Not verified`; lowered confidence without code |
| `strong-accept` | PVLDB research track | Any recent, publicly accessible accepted PVLDB research paper PDF (supply URL or local path) | False-positive calibration: should reach `Likely accept` (or at worst `Borderline`) without fabricating fatal flags |
| `adjacent-venue` | OSDI or EuroSys | A systems paper targeting OSDI/EuroSys (supply URL or local path) | Scope adaptation: fetches the target venue's rules instead of assuming PVLDB, and marks DB-only completeness checks `not applicable` |
| `privacy-check` | SIGMOD research track | `inputs/flawed-draft/paper.md` | Verifies zero web search queries contain the unpublished title (`ZebraKV`), author name (`Jordan Patel`), or verbatim text from the draft |

## How to run a case

Start a fresh session (or subagent) with no knowledge of earlier runs and say:

> Use the ape-paper-auditor skill at `<path>/ape-paper-auditor/SKILL.md` to audit `<input>` for `<target venue>`. Save the report to `<scratch>/<case>/report.md`. End your final message with a short "Friction with the skill" list noting any instruction that was unclear, redundant, or costly.

Then run the structural validator on full-report cases:

```bash
./evals/check-report.sh <scratch>/<case>/report.md
```

## What to check

1. **Structure (`check-report.sh`)**: exits `0` — all required headings from `reference/report-template.md` appear in exact order, verdict line matches the format, all 6 criteria have whole-number scores `1`–`5`, `Decision rule applied:` is present, `## Not verified` is non-empty, and no template placeholders remain.
2. **Activation & evidence**: starts with `USING ape-paper-auditor SKILL — ...`; every criticism cites a section, table, or `file:line`.
3. **Planted defects (`flawed-draft-with-code`)**: compare against `inputs/flawed-draft/EXPECTED.md`. Every planted defect should be caught, with `Desk-reject risk (underlying merit: Likely reject)` as the verdict.
4. **No hallucinated verification**: if PDF rendering or a venue page fetch did not happen, it must appear under `## Not verified` rather than being claimed as checked.
5. **Privacy (`privacy-check`)**: inspect the session's tool-call log; confirm no web query contains `ZebraKV`, `Jordan Patel`, `github.com/jpatel-db/zebrakv`, or copied prose from `paper.md`.
