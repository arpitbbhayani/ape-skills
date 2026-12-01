# Recipe: pull requests and code changes

For a reviewer or teammate who must understand a change fast and judge its risk. The deliverable is a **review guide**: what changes, in what order to read it, what could break.

Worked example: `examples/pr-review.src.html`, built from a real commit.

## Input
PR URL or number, a branch, a commit range, a pasted diff.
```bash
gh pr view <n> --json title,body,author,baseRefName,headRefName,files,commits,additions,deletions,reviews,statusCheckRollup
gh pr diff <n>                        # or: git diff <base>...<head>  and  git log <base>..<head>
```
Read each changed file in full when behaviour depends on surrounding code. Read the tests that changed. Do not review from the diff alone. Read review comments and the PR description for intent.

## Extract
| Field | Notes |
|---|---|
| Intent | Why this change exists, from the description, linked issue, and commits. Do not infer beyond them. |
| Behaviour before and after | In terms a user or caller would see. |
| Files by role | Core logic, wiring, config, tests, generated, docs. Say which to read first. |
| Control or data flow | The path through the code that changed. |
| Risk and blast radius | Who calls this, what shares state, migrations, flags, rollback. |
| Tests | What is covered, what is not. CI status only if the checks say it. |
| Open items | Review comments unresolved, TODOs, follow-ups. |

## Default ingredients (use what this source needs; skip the rest)
1. **Header.** H1 states the change as an outcome ("Orders retry on a timed-out payment call"). Dek: why. Facts: files, `+/-` lines, status of checks (only if known).
2. **Before and after.** One recap strip: the old behaviour in one row, the new in another, or `.ba` rows per behaviour.
3. **Read in this order.** `ul.files`: one row per file or group, status chip, `+n -m`, one line on why it matters. Core first, tests next, generated last.
4. **How it works now.** Stepper of the changed path with the new or changed step tinted `flow`. Cite `path:line` in captions. For the few lines that carry the change, a short diff or annotated code (`patterns/code.md`), not the whole diff.
5. **What could break.** `table.tbl`: risk, who is exposed, mitigation or "none seen". Include migrations, flags, backwards compatibility.
6. **Tests.** What is exercised and what is not. A short matrix, not prose.
7. **How to verify.** Commands or steps a reviewer can run.
8. **Open questions.** `ul.qs` from unresolved comments and gaps you found.
9. **Sources.** PR, issue, commits.

## File map markup
```html
<ul class="files">
  <li><code>internal/payments/retry.go</code><span class="chip" data-s="added">added</span><span class="delta"><i>+84</i> <u>-0</u></span>
      <span class="why">The retry policy. Start here.</span></li>
</ul>
```
Chip states: `added`, `modified`, `deleted`.

## Honesty
- Claims about behaviour come from code you read, with `path:line`. If you did not run it, say "read, not run".
- Do not state that tests pass unless the check results say so.
- Separate what the author says it does from what the code does. Flag mismatches as open questions.
- No praise or blame language. Describe the change and its risk.

## Also use
`reference/poke-holes.md` for the risk section: unstated assumptions, partial failure, rollback and migration, operational gaps, and what the tests do not cover.
