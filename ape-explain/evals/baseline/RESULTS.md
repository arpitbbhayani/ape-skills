# Baseline: full run of the six cases, 2026-12-01

Each case was run by a fresh agent following `SKILL.md` as written at the time. The pages here are those outputs; the numbers below are from `verify.sh` as it stands after the fixes this run led to. All six end with `OK`.

| Case | Type | Words | Figures | Numbers checked | TBD chips | Build rounds | Independent cold read |
|---|---|---|---|---|---|---|---|
| paper | paper | 4,172 | 4 | 60 | 0 | 4 | yes |
| pr | pr | 2,729 | 2 | 29 | 0 | not reported | not reported |
| essay | article | 1,874 | 0 | 7 | 0 | 3 | yes |
| design | design | 2,983 | 3 | 6 | 37 (15 open questions) | 4 | yes |
| postmortem | postmortem | 3,207 | 2 | 27 | 0 | 5 | yes |
| live | explainer | 3,221 | 2 (6 SVGs) | 67 | 0 | 7 | yes |

## What the run showed
- **`verify.sh` passed every page on its first build, and the independent cold read then found real problems in every one.** Paper: a misread of the parsing table and "BLEU is the only metric". Essay: "Microsoft made the same mistake" where the source says "almost". Design: an invented quotation and ideas presented as decisions. Postmortem: about 25 findings, six about numbers. The mechanical checks catch malformed pages; the cold read catches wrong ones. Do not skip it.
- **Medium followed the source.** The essay page has no figure. The decisions-heavy postmortem has two figures in eight sections. The design page has 37 TBDs and no invented value.
- **The live figure's model matched an independent Python port at all 304 slider positions**, after one rounding mismatch between the script and the snapshots was fixed.

## Friction reported, and what was changed
| Reported by | Problem | Change |
|---|---|---|
| all | number check skipped single digits, ignored units, read every ledger column, let a dropped number pass if the digits appeared elsewhere | `numcheck.py` rewritten: value column only, units compared, single digits with a unit or in the fact strip counted, references skipped, kept-and-dropped collisions warned |
| all | `readthrough.py` cut figure labels at 300 characters, glued table cells, dropped cue prefixes and rating glyphs | rewritten on an HTML parser; output format documented at the top of the file |
| essay, postmortem, paper | plain tables lost their right-hand columns on a phone; wide figures shrank to about 8px text | tables stack into cards; figures keep a readable minimum width, scroll, and say so |
| postmortem, paper, live | a stepper was only ever shot at step 1; too many slices to read | `look.sh FILM=1` shoots every step; `ONLY=figures`, `SCRIPT=`; last slice ends at the page end |
| live | live figure markup, wiring and testing were undocumented | `patterns/live.md`, and `apeLive()` in the runtime |
| postmortem, paper | stepper markup learnable only from a 45 KB example | `patterns/stepper.md` |
| paper | bars from zero hid the gap between close scores; no other chart | `chart.py` (bars, dot plot, line) and `patterns/charts.md` |
| postmortem | recipe contradicted `SKILL.md` (numbered headings, takeaways repeating the recap) and had no shape for a decisions incident | recipe rewritten around the two kinds of incident |
| design | risk table and options matrix pushed toward invented ratings; "Decision" overclaimed for a draft | risk columns changed, matrix cells may say "not stated", "Proposed decision" variant, a drafter-versus-notes rule |
| essay, design, postmortem, paper | no tag for the page author's own inference | `our reading`, `drafter`, `illustrative`, `analogy` added to the tag vocabulary; the cold reader now looks for unlabelled additions |
| live | `ul.rules`, `dl.terms` and `pre.code` sat flush under a paragraph | rhythm selectors raised above component margins |
| paper, live | recap strip was a fixed five columns | columns size to the number of boxes |
| several | step order made the look step wait on the cold reader | the two now run in parallel |

## Not changed
- The word limit, and the tension between tightening and cold-read fixes that add words. Left as is by decision.
- Numbers written as words, exponents, and one number standing for two claims remain invisible to the number check. `claim-ledger.md` says so, and the cold reader is asked to look for them.
- A phone slice shows only the left part of a figure that scrolls sideways.
