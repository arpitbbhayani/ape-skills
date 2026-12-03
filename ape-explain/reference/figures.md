# Figure grammar

How to draw a figure so every page reads as one system.

## Principles
1. The diagram carries the explanation. Cut the paragraph that repeats it.
2. Draw the real mechanism. Every box, label and number matches the source. If a fact cannot be verified, leave it out or caption it "illustrative".
3. One idea per diagram.
4. Design, do not trace. Read left to right or top to bottom, no crossing connectors.
5. Minimal chrome. No frame around the whole diagram, no shadows, no gradients. Borders belong to the things being explained.

## Canvas
- `viewBox="0 0 960 H"`. Wide figures scroll sideways on phones (`.fig-scroll`); never shrink text to fit.
- Plan in ASCII first, then turn columns and rows into coordinates. Gap between boxes at least 40 (cells of one row or array are the exception: see `patterns/token-row.md`). Orthogonal connectors (`M x y H x V y`).
- SVG text does not wrap. Keep lines under about 18 characters, or use a second `<text>` 18px lower.
- Over about 12 nodes, draw a 5 to 8 node overview and put detail in cards or a second figure.
- Every `<svg>`: `role="img"` and an `aria-label` that states the whole idea in plain words. Every figure: a `<figcaption>` with a bold label then one sentence.

## Vocabulary (classes defined in `base.css`)

| Part | Markup | Meaning |
|---|---|---|
| Box | `rect.n rx=10` | A thing. Ink outline. |
| `.n.flow` | blue tint | The thing being explained, normal traffic, a service |
| `.n.ok` | green tint | Healthy, fixed, serving |
| `.n.warn` | amber tint | Degraded, strained, missing something |
| `.n.fault` | red tint | Broke, blocked, result of failure |
| `.n.down` | dashed red, empty | No power, crashed, unavailable |
| `.n.gone` | dashed grey, empty | Left, removed, not present |
| Boundary | `rect.bnd` + `.tk` group label top-left | Cluster, data center, trust zone |
| Edge | `path.e` | Sync call. Arrowhead via marker. |
| `.e.dash` | dashed | Async, optional, waiting |
| `.e.fault / .flow / .ok` | coloured | Failure path / normal path / success path |
| Dimension | `path.dim` with end ticks, value below in `.tm` | A number that measures a span. `.dim.k` for the one that carries the claim |
| Rail | `path.rail` | Axes and baselines |
| Failed | `path.x` over a box | Crossed out |
| Packet | `circle.pkt` + `animateMotion` | Moving data. Use negative `begin` so nothing sits at the origin before it starts |

Text: `.t` 15.5px label, `.ts` 13.5px note, `.tm` 13px mono (values, ids, codes), `.tk` 12.5px group label (sans, muted). Add `.c` to centre. Colour a label with `.tf .tg .tb .tw`.

## Rules
- **Shape says what a thing is and what state it is in.** Never colour alone.
- **One meaning per colour inside a figure, and say it in the legend.** Leave out legend entries the figure does not use.
- **Arrows get verbs** (`needs OK to rejoin`, `slow replies`), set on or above the line, never touching a box edge.
- **Every number gets a picture:** a span gets a dimension line; a count gets that many boxes; a trend gets a line. For anything with a scale, generate it with `chart.py` (`patterns/charts.md`).
- **One running example.** Use the same request, key, sentence and values in every figure on the page, so each figure continues the last one.
- **Cases become small multiples:** the same mini diagram per case, only the changing part differs.
- **Empty means nothing:** draw a 3px dot or omit the box; do not draw an empty box. The exception is a slot whose emptiness is a value (a zero bit, a free cell): draw the cell.
- **Stepper figures:** build the final state first, then peel back. Per-step banner line in the SVG states the claim. Keep layout fixed across steps so the eye sees only the change. Snippet in `patterns/stepper.md`.
- **Live figures:** one simulation drives every number. A counter never moves on its own. Seeded randomness only.
- **Lead figure:** 2 or 3 elements and one gentle moving packet. Never the whole architecture.

## Mini diagrams for concept cards
`viewBox="0 0 280 118"`, at most 4 shapes and 1 verb. The card text says what it is; the mini diagram shows how it behaves (who talks to whom, what waits for what).

## Squint test
Blur your eyes. You should see: the focal element, the secondary element, the groups. If it is grey soup, remove things until it is not.

## Always-visible rule
A figure that changes (stepper, live) must have its end states and its result readable without interaction: a visible step list, frozen snapshots of the outcomes, and the rules of any model in text. Interaction adds depth; it never holds the only copy.

## Diagram types for design docs

**Architecture.** `system-diagrams.md` owns this: components, lanes, boundaries and the generator. Existing parts plain, the new or changed part tinted `flow`, one level per figure (see Architecture levels below).

**Request flow (sequence).** Prefer a stepper over a classic sequence diagram: same layout every step, `data-s` for what persists, `data-at` for alternatives (allowed path at step 3, rejected path at step 4). Put the outcome of each step in a banner line.

**Data model.** One box per record with the key in mono, key fields listed, types only if they matter. Show cardinality on edges (`1`, `n`). Pseudocode for logic goes in `pre.code`, with `<b>` on operations and `.c` on comments.

**Alternatives.** Not a paragraph per option. `table.matrix` with identical criteria; if one parameter decides the winner, a live figure where all options run on the same input.

**Rollout.** `ol.phases` (goal, date or blank, exit gate). If traffic share matters, a small bar per phase.

**Problem picture.** Before the proposal, show the pain: shares of a resource, a latency tail, a failure chain. Mark it illustrative unless measured.

## Architecture levels
Draw one level per figure. **Context:** the system as one box with its users and neighbours. **Containers:** deployable parts and data stores. **Components:** the inside of one container. Mixing levels in one diagram is the most common reason an architecture figure is unreadable. For a change, draw current and target at the same scale and highlight only what differs.

## Small gaps in the vocabulary, and the workaround
- **Edge labels in a crowded row:** if boxes sit about 46px apart, use one short word per label, or wrap the layout into two rows instead of shrinking text.
- **A lean, not a decision:** in an options matrix, put `.pick` on the leaning option and write "(lean)" in its header, so the column does not claim a decision that has not been made.
- **Phases:** `ol.phases` fits four across; with five, merge two or let the grid wrap deliberately.
