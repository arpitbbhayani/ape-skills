# Claim ledger: review guide for commit 6eef2a0

Source: `git show 6eef2a0` in ape-skills, files read with `git show 6eef2a0:<path>` and `git show 6eef2a0~1:<path>`. Read, not run (the audit greps and install commands inside the skills were not executed). The `git`/`grep`/`diff`/`wc` commands named below were run.

## Claims

| claim | value | where it comes from | status |
|---|---|---|---|
| commit date | 17 Oct 2026 | `git show 6eef2a0` Date header (Sat Oct 17 12:55:07 2026 +0000) | verified |
| files changed | 5 | `git show --stat` | verified |
| lines added / removed, whole commit | 896 / 265 | `git show --stat`: "896 insertions(+), 265 deletions(-)" | verified |
| ape-design-review/SKILL.md | +83 -0 | `--numstat` | verified |
| ape-design/SKILL.md | +295 -265 | `--numstat` | verified |
| references/components.md | +82 -0 | `--numstat` | verified |
| references/recipes.md | +273 -0 | `--numstat` | verified |
| references/tokens.css | +163 -0 | `--numstat` | verified |
| ape-design/SKILL.md length before | 323 lines | `git show 6eef2a0~1:ape-design/SKILL.md \| wc -l` | verified |
| ape-design/SKILL.md length after | 353 lines | `git show 6eef2a0:ape-design/SKILL.md \| wc -l` | verified |
| SKILL.md growth | 30 lines | derived: 353 - 323 (also 295 - 265) | derived |
| Section 4 "Production Layout Recipes" in new SKILL.md | lines 131 to 341, 211 lines | headings at 131 and closing fence at 341; derived 341 - 131 + 1 | derived |
| mentions of `references/`, `components.md`, `recipes.md`, `tokens.css` in new SKILL.md | 0 | grep on the file at the commit, no hits | verified |
| landing recipe copy | 113 lines, 1 differs | `diff` of SKILL.md 229-341 against recipes.md 161-273: one comment line | verified |
| page shell recipe diff sides | 40 on the SKILL.md side, 49 on the recipes.md side | `diff` of SKILL.md 134-226 against recipes.md 54-155, `grep -c '^<'` and `'^>'` | verified |
| page shell recipe copies differ | 89 diff lines | `diff` of SKILL.md 134-226 against recipes.md 54-155, count of `<`/`>` lines | verified |
| catalog entries before | 42 | count of `- **\`Name\`` bullets in old SKILL.md lines 136-188 | derived |
| catalog entries after | 40 | same count in references/components.md | derived |
| catalog entries removed | 5 (Progress, StepNav, ThemeToggle and ThemeScript, Typography, VersionSelector) | `comm` of the two name lists | derived |
| catalog entries added | 3 (PageShell, ClusterState, LatencyDistribution) | `comm` of the two name lists | derived |
| audit commands in review skill | 8 | ape-design-review/SKILL.md lines 18-41 | verified |
| checklist items in review skill | 5 | ape-design-review/SKILL.md lines 48-63 | verified |
| invariants in new SKILL.md | 6 | heading line 19 and Invariant 1..6 headings | verified |
| old sections | 7 | old SKILL.md `## 1.` to `## 7.` | verified |
| nudges in old SKILL.md | 5, 2 of them in no file | old lines 218-247; grep for "Copy command", "Inspect the live" in new files: no hits | verified |
| archetypes in old SKILL.md | 3, 2 in no file | old lines 251, 274, 295; grep "Archetype" in new files: no hits | verified |
| LLM endpoint URLs before | 4, 3 carried over | old lines 34-37; components.md lines 3-5; `registry.json` no hits | verified |
| components imported by SKILL.md recipes but absent from its install command | 4 (theme-toggle, social-pill, maxim, stat-card) | new SKILL.md lines 117, 141, 142, 236, 238 | verified |
| old section line ranges | 19 to 26, 30 to 39, 43 to 107, 111 to 132, 136 to 188, 192 to 308, 312 to 323 | old SKILL.md headings and last content lines | verified |
| recipes.md section sizes | fonts lines 7 to 49, page shell 50 to 158, landing 159 to 273 | headings in recipes.md | verified |
| README row count for these skills | 1 row (ape-design, line 48), 0 for ape-design-review | `git show 6eef2a0:README.md \| grep -n -i design` | verified |
| dark crimson | #e60012 before, #ff3344 after | old line 116, new line 79, tokens.css line 142 | verified |
| light canvas | #f9f8f5 before, #faf9f5 after | old line 114, new line 77, tokens.css line 57 | verified |
| light border | SKILL.md #dfded9, tokens.css #e5e0d3 | new line 77, tokens.css line 64 | verified |
| light text | SKILL.md #2b2a30, tokens.css #2d2c33 | new line 77, tokens.css line 61 | verified |
| rose | SKILL.md #f43f5e, absent from tokens.css | new line 82, grep no hits | verified |
| radius tokens | 6px md, 9999px pill | tokens.css lines 40, 43 | verified |
| figure scale | 2 units per line; axis ticks 0, 100, 200, 300 | my drawing scale (ticks carry data-nocheck) | derived |
| tests changed | 0 | `--stat` lists no test file | verified |
| CI status | not stated | no PR, no checks | dropped |

## Terms a maintainer may not have at hand
Array UI (the component library the skill enforces), invariant (the skill's word for a must-follow rule), registry (`@aui/<name>` shadcn registry), front matter `name` field.

## Sequence
Old single-file skill (7 sections) -> new SKILL.md (5 sections) + 3 reference files + a separate review skill that greps for violations.

## Decisions and reasons given
Only the commit message: add review skill; refactor SKILL.md "to focus on core invariants and workflows"; "extract" catalogs, layouts; "add" tokens. No reasons given for deletions.

## Assumptions (mine)
- The reader knows what a SKILL.md and its front matter are.
- Nothing about how the skill loader resolves a skill (by directory or by `name`) is in the source: not stated.

## Unknowns
- Whether dropping the blog and docs archetypes, two nudges and the registry index URL was intended.
- Which hex values are authoritative, SKILL.md or tokens.css.
- Whether `--font-sans` is mapped to `--aui-font-sans` by the `@aui/aui` package.
- Whether README was meant to list the new skill.
