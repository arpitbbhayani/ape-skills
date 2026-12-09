# Recipe: design docs (proposal, RFC, ADR, technical spec)

The reader is a reviewer who must decide. Optimise for: what is being asked, what was decided, what was rejected and why, what is still unknown. Two samples: `examples/design-api-key-expiry.src.html` shows a design in use before its mechanism (a screen, a worked example and its cases, who is affected, one choice with an event strip); `examples/rate-limiter-design.src.html` is the classic shape with goals, background, a live figure and risks.

## Inputs
Rough notes, a PRD, a ticket, code, an existing doc, or a spoken description. Extract; do not invent. Ask at most one consolidated question, and only if the central decision is missing; otherwise draft and mark gaps.

## Four kinds of statement. Never blur them.
| Kind | How it appears |
|---|---|
| **Fact** (measured, sourced, in the code) | Plain text, with its source |
| **Assumption** | A plain sentence that says it is assumed, and by whom |
| **Proposal / target** | The word "proposed" in the sentence, or a `.chip data-s="proposed"` |
| **Unknown** | Left blank in a slot (status block, owner, date, cell); "not decided" or "not measured" in a sentence |

Never fabricate a measurement, a date, an owner, a name, a benchmark, or a cost. If the user did not give it, leave it blank. A design doc with honest blanks is better than one full of plausible numbers. Do not mark anything with a tag or chip such as "TBD", "assumption" or "drafter": say it in a sentence or leave the slot empty (see `components.md`).

## Default ingredients (use what this source needs; skip the rest)
1. **Header.** The top bar carries `Design doc · area · team`. H1 states the change, dek states problem and approach in one sentence. `dl.docmeta`: status chip (`draft`, `proposed`, `accepted`, `rejected`, `deprecated`), authors, reviewers, last updated (a date only; a changelog here pushes the summary off the first screen), decision needed by. Optional fact strip of *proposed* numbers, labelled as proposals.
2. **Summary.** `.tldr` (Problem, Proposal, Ask) then `.decision` (the decision in one sentence, bullet reasons, "Revisit if"). A reviewer who stops here must know what to approve. Under the decision put a **Decisions needed** table (`h3` + `table.tbl`): one row per decision the reviewer must make, with its options, the lean in the notes (blank if none) and a link to the section that argues it. The Ask then says "approve X and make the N decisions below", not "review this". Match the author's certainty: when the notes say "idea", "leaning" or "not sure", label the block "Proposed decision" or "Lean", and if the notes state no ask, write the Ask you infer and say it is inferred. Carry the caveats that change what approval means into the Ask itself.
3. **Context.** Why now, what hurts, evidence. Figure of the problem. Mark every number measured vs illustrative.
4. **Scope.** `.goals`: goals and non-goals side by side. Non-goals matter as much.
5. **Background** (only if needed). Concept cards for ideas the reviewer may not share, and `dl.terms`.
6. **Proposed design.** Architecture diagram, then a stepper for the main request, data or control flow. Data model and interfaces as `pre.code` or entity boxes. State what is atomic, what is cached, what fails.
7. **Alternatives and the decision.** `table.matrix` with identical criteria for every option and the chosen column marked `.pick`. Fill a cell only from the notes or from a source you opened and cite; a cell the author has not assessed is left blank, and for cells you assessed the key says so. A matrix that is mostly blank is an honest picture of an undecided design. If a parameter drives the choice, a live figure with frozen snapshots.
8. **Rollout.** `ol.phases`: each phase has a goal, a date (blank if not set) and an exit gate. Include the rollback.
9. **Risks.** `table.tbl`: risk, why it could happen, mitigation, and where the row comes from (the notes, or this draft). Add likelihood and impact columns only when the author rated them; never rate them yourself. Failure modes of the new component itself come first.
10. **Open questions.** `ul.qs`: question, status chip, owner, needed by. An owner or date nobody has named is left out, not filled with a placeholder.
11. **Security, privacy, cost, operations** as short sections only when the change touches them. If it touches auth, tenancy, input handling, external calls or secrets, and a skill named `security-guidance` is available, load it before writing the section and name the topics you applied under Sources. If it is not available, say so in the report.
12. **References.**

Drop sections that do not apply; do not keep an empty heading.

## Keep the page honest about how much is known
- **A section that is mostly blank shrinks.** If the notes give only a sketch (a rollout with no dates or gates, a test plan with no suites), write it as two or three sentences that say what is known and what is not set. Draw `ol.phases`, a matrix or a table only when most of its slots have content.
- **Say each unknown once.** One table holds the values the design needs (limit, value, from), with blanks for the ones not set, under a heading with an id such as `limits`. Other sections link to it instead of repeating that the value is open. Open questions are then only the questions that have no single value as an answer.
- **End with what the draft added.** Before Sources, a short section lists everything on the page that is not from the author's notes: the inferred ask, screens, assumptions, illustrative schedules, risks, looked-up facts. With no tags on the page, this list and the margin notes are how a reviewer tells the two voices apart.

## Depth: show the mechanism, even when the notes are thin
- **A worked schedule or trace.** When the design turns on a rule over time (backoff, expiry, rate), draw one made-up instance on a timeline and say it is made up: the values go in the ledger as assumptions, and the real ones stay blank in the limits table.
- **The states.** If a thing in the design has a lifecycle, draw it as a state machine (`patterns/state-machine.md`) beside the stepper. Name in the caption the moves the notes leave open; a missing arrow is a finding.
- **Public facts for the options.** Do not leave an options matrix empty when a vendor's documentation settles a cell (a maximum delay, a size limit). Open the page, quote the sentence in the ledger, link it in Sources, and say in the matrix key which cells came from documentation.
- **The sizing arithmetic.** With no volume numbers, still write the formulas (`pre.code`, inputs named in words) so the author knows which numbers to fetch. Never fill in an input.
- **Failure of the new parts first.** The first rows of the risk table are the new component itself: it is unavailable, a worker dies mid-step, it grows without bound. Then the risks to users.

## Concrete before mechanism
A reviewer agrees to a design faster when they have seen it used. After the summary and a short statement of the problem, show what a person will see and do, and only then explain how it works. Use these when the source supports them:

- **A worked example, then its cases.** One realistic rule, request or record, written as the real calls in `pre.code`, followed by a cases table: who or what, when, the inputs, the result, and why in one sentence. Include the boring denials and the edge that surprises (a missing value, the exception). The same names then run through every later figure and code block.
- **Screens.** If a person will use it, draw one to three wireframes (`patterns/wireframe.md`) even when this version ships only an API, and say so. Each caption names the calls the screen makes. End with what the screens need that the design does not have yet.
- **Who is affected.** `table.tbl`: who, what changes for them, what it costs them. One row per team, caller or system, including existing data and on-call. Follow it with what has not been measured.
- **Choices the reviewer must make.** Where the design as written breaks a rule or could cause harm, do not bury it in risks. Give each its own sub-heading that states the requirement ("A remembered allow must not keep working after access is taken away"), a plain paragraph a newcomer can follow, an event strip of today against the fix (`patterns/event-strip.md`), and the options in a matrix with costs and the recommended one marked `.pick`. Say none is decided, and suggest who decides each, saying it is a suggestion.

## Order for a design a reviewer has not seen
The ingredient list above is not a reading order. Order the page as one line of thought, so each block answers the question the one before it raises:

1. **What is asked.** Header, summary, decision, and the decisions needed.
2. **Why.** The problem, short and concrete: what breaks today and for whom. A reader cannot judge a fix for a problem they have not felt, so it comes before the fix, in a few paragraphs and not a history.
3. **The thing in one case.** The worked example, today against proposed, and its cases table.
4. **How it behaves.** The rule in words, one worked schedule or trace, its edges, the limits table.
5. **The thing in use, and where it runs.** Screens go where the story reaches the person who uses them (often right after the rule hands something over to them), then the main path as a stepper and the states.
6. **What follows from it.** Who is affected, and the sizing.
7. **What is undecided.** The choices the reviewer must make, with their options.
8. **What must hold.** Security, privacy, who can change what.
9. **Getting there, and what could go wrong.** Rollout, risks, open questions.
10. **Reference.** Exact shapes (schema, API, code), what the draft added, terms, sources.

Move a block when the source calls for it, and drop the ones it does not support. Keep three things fixed: the reader meets the problem before the fix, sees the design in one concrete case before the mechanism, and finds the exact reference material in the back half.

**Hand-offs.** Open each section with one sentence that picks up what the last one left ("The rule says when an event is tried. This section shows where that happens."). At the turn from the design to its consequences, say so ("That is the whole design. The rest of the page is what it costs and what is open."). Do not close a section by announcing the next one as well; one hand-off per boundary.

**One example, one fate.** The running example has one outcome, and every figure agrees with it. If a screen or table needs an item with a different outcome (a failed event, when the example is delivered late), give it a different name.

**Say a thing once, then link.** A caveat repeated in a paragraph, its margin note and its caption is noise. State it where it first matters and link back to it.

**Links.** Link a term to its glossary entry at its first use in a section, and link back wherever a later section leans on an earlier one: a risk to the choice that mitigates it, an open value to the limits table, a mention of the screen to the screen. The reader hovers for a reminder and does not have to scroll (see `components.md`).

## Tables that carry a design
Prose argues; these tables hold what a reviewer checks line by line. Each replaces a paragraph that would otherwise list things.

| The reviewer asks | Table columns |
|---|---|
| What can it do now, and what not? | Two tables: what this version can express (rule, example, how it is written), and what it could hold later with what each needs first. The second is the non-goals, made useful. |
| What lives where? | Place, what it holds. Add the one-sentence test for where a future change goes. |
| Who can change what? | Who, credential, can edit, cannot. |
| How do I do X? | To do this, call this, note. |
| What was rejected? | Question, chosen, rejected, why. Every "why" ends with the cost of the choice. A choice already made says who decided and when. |
| What happens when it breaks? | Situation, result. |
| How will on-call know? | Signal, alert when, on-call does. |
| How is it tested? | Suite, what it covers. |
| What are the limits? | Limit, value, how it changes (config, release, migration). |

Around them:
- **Edges of a rule** go in a short list right under the rule: what is included and excluded, what crosses a boundary, what is refused.
- **Code in the doc states its evidence.** Above each block say what it is: run (what ran, on what date, which cases it passed), compiled only, or a sketch that has not been compiled. Then list what is not written yet. Never let a draft read as shipped.
- **What an artifact does not settle.** After a schema, an API shape or a policy file, list what it leaves open and which decision would change it.
- **Still to revisit.** Alternatives raised and not decided get their own short table, separate from what was rejected.

## Diagrams a design doc needs
Architecture (boxes, boundaries, verbs on edges), request or sequence flow (stepper), data model (entity boxes with key fields in mono), state machine, rollout phases, and one "problem" picture. See `figures.md`.

## Review-ready rules
- Decision first. The reviewer should not hunt for it.
- Every option compared against the same criteria. State who assessed it ("assessed by the authors, not benchmarked").
- Every requirement traces to a goal; every goal to the problem.
- Non-goals and "revisit if" are present.
- Every risk has a mitigation or an explicit "accepted".
- Every choice states its cost, in the same cell as its reason.
- A choice the reviewer must make is near the top with its options, not at the bottom as an open question.
- Every open question has an owner and a needed-by, or leaves them blank.
- Status chip is truthful. A draft says draft.
- End the build with a **gaps report** in chat: what was left blank, the assumptions to confirm, the decisions the author must make. With no labels on the page, this list is where the author learns what to fill in; it is a deliverable, not an afterthought.

## When writing from rough notes
Keep the author's decisions and reasons verbatim in meaning. State implicit assumptions in a plain sentence, and turn edge cases the notes ignore into risks or open questions. Do not resolve an open decision on the author's behalf; propose one and say it is proposed.

## Who said what
In a doc written from notes there are two voices: the author's notes and you, the drafter. Do not tag lines. Say once near the top how to read the draft ("written from the author's notes; where this page goes beyond them it says so, and a blank means not decided yet"), and where you add a position, a screen, a mitigation or a risk that changes what approval means, say so in the sentence itself ("the notes do not say; this draft assumes…") or in a "From" column. List the rest of your additions in the gaps report. Never put quotation marks around words the notes do not contain. Headings state what the notes state: a question in the notes is a question in the heading, not a plan.

A source that is a local file is credited by name in Sources ("the author's notes, design-brief.md"), not linked: a `file://` link is dead for every other reader and exposes a local path.

## When guidance conflicts with a requirement
If an organisational rule (for example the security guidance) conflicts with something the design needs, such as a message that must carry a one-time link while the rule says to keep secrets out of notification content, do not resolve it silently. State the conflict in the relevant section, give the draft position, and add an open question for the owner of the rule.

## When it runs long: a decision doc and a reference doc
A design doc past the word limit is nearly always two documents in one: the part a reviewer reads to decide, and the part an implementer looks things up in. Do not trim caveats to fit. Split along that line.

| Decision doc (the page under review) | Reference doc (linked from it) |
|---|---|
| Summary, decision, the thing in use, who is affected | Full schema and migrations |
| The choices the reviewer must make | Every request and response shape |
| The semantics in words, with the two or three rules that surprise | The complete operator, limit and error tables |
| The main path, as one stepper | Full code or policy listings, with their evidence |
| What was rejected and why | Test suites, metrics and alert tables |
| Failure behaviour and rollout, in brief | Runbook steps and "how do I" call tables |

Rules for the split:
- The decision doc stands alone. A reviewer who never opens the reference doc can still approve or reject, so anything that changes the decision stays in it, including every blank that blocks approval.
- Each fact lives in one of the two. The decision doc gives one worked shape and links to the rest ("all nine shapes are in the reference"); it does not repeat them.
- Both carry the same running example, names and status chip, and link to each other in the top section and in Sources.
- Build and verify them as two pages (`page` and `page-reference`), each with its own ledger if it has numbers. The reference doc is `ape-type` `design` too, with no `.tldr` or `.decision`: its first screen says what it is the reference for and links back.
- Publish both to the same folder and say in the report that there are two.

Do the split when you write the spine, not after `verify.sh` fails: a spine with more than about twelve sections, or with three or more sections that are mostly tables and code, is already two documents.

## Balance
A design doc is largely reasoning: why now, why this, why not that. Write that as short, direct paragraphs with concrete examples and no filler. Use figures for architecture, flows and phases, tables for options and risks, and prose for the argument that connects them. Do not turn a decision's rationale into bullets of fragments, and do not draw a diagram for every section.

## Also use
`reference/poke-holes.md` before delivering: run the design holes (assumptions, scale cliffs, failure modes, rollback, operations, security, cost) and turn them into risks and open questions. `reference/pseudocode.md` for any logic you show that is not real code. `reference/claim-ledger.md` for numeric targets.
