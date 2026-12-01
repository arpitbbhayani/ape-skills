# Recipe: design docs (proposal, RFC, ADR, technical spec)

The reader is a reviewer who must decide. Optimise for: what is being asked, what was decided, what was rejected and why, what is still unknown. The sample is `examples/rate-limiter-design.src.html`.

## Inputs
Rough notes, a PRD, a ticket, code, an existing doc, or a spoken description. Extract; do not invent. Ask at most one consolidated question, and only if the central decision is missing; otherwise draft and mark gaps.

## Four kinds of statement. Never blur them.
| Kind | How it appears |
|---|---|
| **Fact** (measured, sourced, in the code) | Plain text, with its source |
| **Assumption** | `<span class="model">assumption</span>` right after the sentence |
| **Proposal / target** | `<span class="model">proposed target</span>` or a `.chip data-s="proposed"` |
| **Unknown** | `<span class="tbd">TBD: what is needed</span>` |

Never fabricate a measurement, a date, an owner, a name, a benchmark, or a cost. If the user did not give it, it is TBD. A design doc full of honest TBDs is better than one full of plausible numbers.

## Default ingredients (use what this source needs; skip the rest)
1. **Header.** The top bar carries `Design doc · area · team`. H1 states the change, dek states problem and approach in one sentence. `dl.docmeta`: status chip (`draft`, `proposed`, `accepted`, `rejected`, `deprecated`), authors, reviewers, last updated, decision needed by. Optional fact strip of *proposed* numbers, labelled as proposals.
2. **Summary.** `.tldr` (Problem, Proposal, Ask) then `.decision` (the decision in one sentence, bullet reasons, "Revisit if"). A reviewer who stops here must know what to approve. Match the author's certainty: when the notes say "idea", "leaning" or "not sure", label the block "Proposed decision" or "Lean", and if the notes state no ask, write the Ask you infer and tag it `drafter`. Carry the caveats that change what approval means into the Ask itself.
3. **Context.** Why now, what hurts, evidence. Figure of the problem. Mark every number measured vs illustrative.
4. **Scope.** `.goals`: goals and non-goals side by side. Non-goals matter as much.
5. **Background** (only if needed). Concept cards for ideas the reviewer may not share, and `dl.terms`.
6. **Proposed design.** Architecture diagram, then a stepper for the main request, data or control flow. Data model and interfaces as `pre.code` or entity boxes. State what is atomic, what is cached, what fails.
7. **Alternatives and the decision.** `table.matrix` with identical criteria for every option and the chosen column marked `.pick`. Fill a cell only from the notes or from a source you opened and cite; a cell the author has not assessed says "not stated", and a cell you assessed is tagged `drafter`. A matrix that is mostly "not stated" is an honest picture of an undecided design. If a parameter drives the choice, a live figure with frozen snapshots.
8. **Rollout.** `ol.phases`: each phase has a goal, a date (or TBD) and an exit gate. Include the rollback.
9. **Risks.** `table.tbl`: risk, why it could happen, mitigation, and where the row comes from (the notes, or `drafter`). Add likelihood and impact columns only when the author rated them; never rate them yourself. Failure modes of the new component itself come first.
10. **Open questions.** `ul.qs`: question, status chip, owner, needed by. Never leave an owner blank silently; write TBD.
11. **Security, privacy, cost, operations** as short sections only when the change touches them. If it touches auth, tenancy, input handling, external calls or secrets, and a skill named `security-guidance` is available, load it before writing the section and name the topics you applied under Sources. If it is not available, say so in the report.
12. **References.**

Drop sections that do not apply; do not keep an empty heading.

## Diagrams a design doc needs
Architecture (boxes, boundaries, verbs on edges), request or sequence flow (stepper), data model (entity boxes with key fields in mono), state machine, rollout phases, and one "problem" picture. See `figures.md`.

## Review-ready rules
- Decision first. The reviewer should not hunt for it.
- Every option compared against the same criteria. State who assessed it ("assessed by the authors, not benchmarked").
- Every requirement traces to a goal; every goal to the problem.
- Non-goals and "revisit if" are present.
- Every risk has a mitigation or an explicit "accepted".
- Every open question has an owner and a needed-by, or TBD.
- Status chip is truthful. A draft says draft.
- End the build with a **gaps report** in chat: the TBD count, the assumptions to confirm, the decisions the author must make. That list is a deliverable, not an afterthought.

## When writing from rough notes
Keep the author's decisions and reasons verbatim in meaning. Surface implicit assumptions as `.model` tags and edge cases the notes ignore as risks or open questions. Do not resolve an open decision on the author's behalf; propose one and mark it `proposed`.

## Who said what
In a doc written from notes there are two voices: the author's notes and you, the drafter. A reviewer must be able to tell them apart on every line that matters. Say once near the top how to read the draft ("statements are from the author's notes unless tagged"), define "drafter" there, and tag every position, mitigation, criterion and non-goal the notes do not contain. Never put quotation marks around words the notes do not contain. Headings state what the notes state: a question in the notes is a question in the heading, not a plan.

A source that is a local file is credited by name in Sources ("the author's notes, design-brief.md"), not linked: a `file://` link is dead for every other reader and exposes a local path.

## When guidance conflicts with a requirement
If an organisational rule (for example the security guidance) conflicts with something the design needs, such as a message that must carry a one-time link while the rule says to keep secrets out of notification content, do not resolve it silently. State the conflict in the relevant section, give the draft position, and add an open question for the owner of the rule.

## Balance
A design doc is largely reasoning: why now, why this, why not that. Write that as clear paragraphs. Use figures for architecture, flows and phases, tables for options and risks, and prose for the argument that connects them. Do not turn a decision's rationale into bullets of fragments, and do not draw a diagram for every section.

## Also use
`reference/poke-holes.md` before delivering: run the design holes (assumptions, scale cliffs, failure modes, rollback, operations, security, cost) and turn them into risks and open questions. `reference/pseudocode.md` for any logic you show that is not real code. `reference/claim-ledger.md` for numeric targets.
