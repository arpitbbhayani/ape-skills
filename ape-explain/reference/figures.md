# Figures and visual design

How to design visuals that make a concept click on sight. Treat the classes and patterns below as a **starting vocabulary**, not a straitjacket: whenever a topic is clearer with a spatial drawing, curved flow, ring, heatmap, plot, Canvas simulation, or bespoke diagram, draw what fits the mental model.

## Principles
1. **The visual carries the explanation.** Let the reader *see* the structure, sequence, contrast or trade-off first, then use short prose beside it (`.split`) or beneath it for the "why". Cut prose that merely narrates the drawing.
2. **Draw the real mechanism.** Every box, label and number matches the source. If a fact cannot be verified, leave it out or caption it "illustrative".
3. **One clear idea per figure.** If a figure tries to teach three unrelated things at once, split it or step through it.
4. **Design for the eye, do not trace.** Choose the natural layout for the subject (left-to-right flow, top-to-bottom hierarchy, radial/ring, 2D plane, matrix, timeline) and minimise crossing connectors.
5. **Clean, legible craft.** Keep visual hierarchy crisp: generous whitespace, readable text (>= 13px), high contrast in both light and dark modes. Prefer flat, token-backed fills so state colours stay unmistakable; use subtle depth or custom colours only when they carry real domain meaning.

## Canvas & layout
- `viewBox="0 0 960 H"` is a good default for wide figures (with `.fig-scroll` so phones scroll sideways rather than shrinking text). For side-by-side `.split` figures or compact visuals, use whatever aspect ratio fits cleanly (e.g. `viewBox="0 0 560 H"`).
- Plan the geometry before coding coordinates. Leave enough gap between nodes for edge labels; avoid overlapping text. Orthogonal connectors (`M x y H x V y`), smooth curves (`C` / `Q`), or radial arcs are all fine — pick whichever makes relationships easiest to trace.
- SVG text does not wrap. Keep lines concise or break them into a second `<text>` 18px lower.
- When a diagram grows dense (roughly 12+ nodes), consider an overview + detail breakdown, a stepper, or a `.split` walkthrough rather than shrinking text.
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
- **Lead figure:** Use it to establish the core mental model at a glance — anything from a simple 2–3 element sketch to a clean, iconic overview diagram.
- **Any visual form that clarifies:** Rings, hub-and-spoke topologies, heatmaps, probability curves, geometric intuitions, histograms, classic sequence diagrams, or Canvas interactives are all fair game when they fit the topic better than boxes and arrows.

## Mini diagrams for concept cards
Around `viewBox="0 0 280 118"` (or taller if the visual needs room). Keep it readable at card width: the card text says what it is; the mini diagram shows how it behaves.

## Squint test
Blur your eyes. You should see: the focal element, the secondary element, the groups. If it is grey soup, remove things until it is not.

## Always-visible rule
A figure that changes (stepper, live) must have its end states and its result readable without interaction: a visible step list, frozen snapshots of the outcomes, and the rules of any model in text. Interaction adds depth; it never holds the only copy.

## Diagram types for design docs

**Architecture.** `system-diagrams.md` offers a ready-made icon kit (`diagram.py`) for services, stores, brokers and lanes. Use it when it fits; custom diagrams are fine whenever another visual metaphor (layers, rings, dataflow, topology) explains the architecture better. Existing parts plain, the new or changed part tinted `flow`, one level per figure (see Architecture levels below).

**Request flow (sequence).** Use a stepper when seeing state evolve in place makes the flow clearer, or a classic sequence diagram (`patterns/sequence.md`) when timing, interleaving or multi-party message order is the point.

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
