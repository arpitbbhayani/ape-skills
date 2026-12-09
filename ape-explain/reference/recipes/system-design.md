# Recipe: system design and architecture changes

Covers three jobs that look alike:
1. **Design a system** from a brief ("design a notification service for 50M users"), as a design doc or an interview-style walkthrough.
2. **Propose an architecture change**: a migration, a split, a new store, an ADR.
3. **Explain an existing architecture or a published architecture write-up** (a company's engineering post, a repo).

Read `design-doc.md` too when proposing; read `article.md` when explaining someone's write-up.

Worked examples: `examples/sysdesign-notification-service.src.html` (designed from a brief, with much left open) and `examples/sysdesign-discord-storage.src.html` (a published architecture explained).

## Input
- Brief, notes, tickets: use only what is given. Everything you add is an assumption, said as one, or left blank.
- An existing system: read the code, configs and infra definitions; cite `path:line`. Draw what the code does, not what the README says. Say "read, not run".
- A published write-up: fetch it, attribute every claim to the author, note the date (architectures change).

## Extract
When the input is a published write-up, most fields below will be empty (requirements, interfaces, alternatives). Fill only what the source states, leave the rest out or blank, and do not manufacture them. When a state is not described but follows from the text (for example a transitional architecture), draw it and say in the caption that it is this page's reading.

| Field | Notes |
|---|---|
| Goal and users | What the system is for, who calls it. |
| Requirements | Functional first, then non-functional (latency, availability, durability, consistency, cost). Say for each whether it is given or assumed; one nobody has set is left blank. |
| Constraints | Team, deadlines, existing stack, compliance. |
| Scale | Users, request rates, data sizes, growth. Given numbers only; derived numbers show the formula. |
| Interfaces | APIs and events, with the fields that matter. |
| Data | Entities, keys, access patterns, size per record, retention. |
| Components | What runs where, who owns what, what is stateful. |
| Key flows | The 2 or 3 paths that define behaviour (write, read, failure). |
| Bottlenecks and hot spots | Where the design strains first. |
| Failure modes | What breaks, what the user sees, how it recovers. |
| Evolution | For a change: current state, target state, the safe path between them, rollback. |
| Alternatives | What else was possible and why not. |

## Ingredients (choose; do not run through all of them)
- **Requirements and non-goals.** `.goals` for goals and non-goals; non-functional requirements as a short table with a status (given or assumed; blank if nobody has set it).
- **Back-of-envelope.** Show the arithmetic as small steps: `users x actions per day / 86,400 = requests per second`. Every input says in words whether it is given or assumed. The result is a range, not a point. Never present an invented scale as fact.
- **Architecture diagram.** Draw it with the system components (`reference/system-diagrams.md`, generator `reference/diagram.py`): cylinder for databases, pipe for brokers, rounded rectangles for services and async processors, stick figure for users, cloud for S3 and CDNs. One diagram at one level. Context level (the system and its neighbours), then containers (deployable parts and stores), only then components. Boxes for components, cylinders-by-shape for stores, boundaries for trust and deployment zones, verbs on every edge, the new or changed parts tinted `flow`. Over about 12 nodes, split it.
- **Key flows.** A stepper for the request or event path; `data-at` for alternatives (cache hit, cache miss). One per important path, not one per box.
- **Data model.** Entity boxes with keys and the fields that drive access patterns, or a short schema in `pre.code`. Say how data is partitioned and what the hot key is.
- **Interfaces.** Request and response in `pre.code`, only the fields that matter.
- **Trade-offs.** `table.matrix` with the same criteria for every option, or a short prose paragraph when there are two options and one sentence settles it.
- **Capacity and bottlenecks.** A bar or line only from stated numbers; otherwise a labelled sketch.
- **Failure modes.** `table.tbl`: failure, effect, detection, recovery.
- **Migration or rollout (architecture changes).** Current state and target state drawn side by side at the same scale, then the path: phases with exit gates (`ol.phases`, using `em.gate` for the exit condition and `em.rollback` for how to undo that phase; leave out the one the source does not give), dual-run or shadow periods, and what is irreversible.
- **Observability and operations.** Only what changes: new metrics, alerts, runbooks.
- **Open questions and decisions.** `ul.qs`.

## Choosing the figures
| The point is | Use |
|---|---|
| how parts connect | one architecture diagram |
| what happens on a request | a stepper |
| how it changes over time | current and target side by side, then phases |
| why this option | a matrix or a sentence, not a diagram |
| how big it gets | the arithmetic, then at most one chart |
| what breaks | a table |
Do not draw a diagram for every section. A system design page often has two or three figures plus tight, direct prose and tables — trace one concrete request (e.g. `POST /notify` for `user_42`) through the architecture rather than describing boxes in the abstract.

## Honesty
- Requirements, scale numbers, SLAs and costs the user did not give are stated as assumptions or left blank, never filled in silently.
- Capacity math always shows its inputs and formula, and says the result is an estimate.
- Do not name a technology as "the" answer without the reason and the alternative. If the brief fixes the stack, say it is given.
- For an existing system, separate what the code does, what the docs say, and what you infer.
- For a published write-up, attribute: "the authors describe", and do not import numbers from elsewhere.
- Architecture changes state what is irreversible and what the rollback is, or that none is stated.

## Balance
System design pages are as much argument as diagram: the trade-off reasoning, the failure analysis and the migration plan are text-led. Keep two or three figures where shape matters (the architecture, one key flow, current versus target), and let the reasoning around them be short, direct paragraphs with concrete examples and tables for options and failure modes.

## Also use
`reference/poke-holes.md` (scale cliffs and failure modes are the heart of a system design), `reference/pseudocode.md` for request-path logic, `reference/claim-ledger.md` for the back-of-envelope, and `reference/patterns/` for sequence and state-machine patterns.
