# System diagrams

How every architecture or system diagram is drawn. It applies to software systems (services, stores, brokers, callers). The inside of an algorithm or a model, such as the layers of a neural network, is not a system diagram: draw it with plain boxes per `figures.md`. Two parts: a fixed set of components, and a layout language (lanes, column headers, dotted connectors, hairline dividers, one idea per diagram). A reader should be able to tell a database from a broker from a service before reading a single label.

Source of the reference sheet: `examples/system-components.src.html` (build it with `build.py` to see it rendered). Generate diagrams with `diagram.py`.

## The six components

| Kind | Shape | Use it for | `diagram.py` |
|---|---|---|---|
| **User** | stick figure, hand-drawn feel | a person: customer, operator, on-call | `d.user(cx, cy, label, sub)` |
| **Database** | one cylinder icon | every database or datastore: Postgres, Redis, Cassandra, a table, a cache | `d.db(...)` |
| **Cloud** | sketchy cloud | anything hosted outside your boundary: S3 or any object store, a CDN, a third-party provider | `d.cloud(...)` |
| **Broker** | a horizontal pipe; stack pipes for lanes | queues, topics, streams, brokers: Kafka, SQS, RabbitMQ | `d.pipe(cx, cy, w, label, sub, lanes=3)` |
| **Service** | rounded rectangle | services, APIs, gateways, anything that runs code on request | `d.service(cx, cy, w, h, label, sub)` |
| **Async processor** | rounded rectangle with a clock mark and two offset outlines | consumers, workers, cron jobs, anything that runs later | `d.worker(cx, cy, w, h, label, sub)` |

Rules:
- **Use them.** If a diagram has a database, a broker, a person, object storage or a CDN, it is drawn with the component. A database as a plain box is a bug.
- **One icon for every database.** Do not invent a second symbol for a cache or a search index. Say what it is in the label (`Redis`, `Postgres`) and the subtitle (`token buckets`).
- **A pipe is a broker, never a service.** Lanes are partitions or priorities; label them if they matter.
- **Rounded rectangles hold code.** The clock mark is what makes a processor asynchronous.
- **Exception:** abstract members of a cluster in a state or consensus figure (nodes that fail, rejoin, leave) stay plain boxes, because the figure is about their state, not their kind.
- State uses the same classes as everywhere: tinted `flow` for the part the page is about, `ok`, `warn`, `fault`, `down` (dashed red), `gone` (dashed grey). Pass it as the `state` argument.
- Cloud means outside your boundary. Your own object storage is still a cloud (S3 is hosted); your own Postgres is a database.

## Layout

- **Lanes read left to right.** Callers on the left, stores on the right. A second lane goes below, separated by a hairline, never crossed.
- **Column headers say what a column holds.** A 13px semibold name over a muted subtitle that states the rule: `caller / who`, `broker / what waits`, `store / what remains`. `d.header(x, name, sub)`.
- **No outer frame, no shadows, no gradients.** The figure card already frames it. Borders belong to the things being explained.
- **Hairline dividers** (`d.divider(y)`) separate lanes and the legend.
- **Connectors:** a solid line is the main path; a **dotted** line (`dotted=True`) is a path a request may take or a secondary flow; arrowheads are small and open. `kind` colours a path: `flow` the path this page is about, `ok` success, `fault` failure. `both=True` for two-way. Put a **verb** on an edge only when it names the flow (`publish`, `pull`, `claim`).
- **No crossings.** Leave a box from the side that faces its target. Use `via='vh'` or `'hv'` to leave a top or bottom edge and enter a side; `u.bb` is a point under a label so a line can leave without cutting text. If lines would cross, reorder the columns.
- **Box language:** solid is set or always present; **dashed** is optional or downstream; **bold** (2.4px, `style='bold'`) is the part this document is about; **tinted** is the thing being proposed or a final destination. Empty means nothing: leave the space, or draw a 3px dot, not an empty box.
- **Cards for wire formats.** A request or response lane can use a titled box with 12px title and mono lines for headers or fields. Mono is for anything a reader could type or copy.
- **One level per diagram.** Context (the system and its neighbours), then containers (deployable parts and stores), then components (inside one container). Mixing levels is the commonest reason an architecture figure is unreadable.
- **One idea per diagram.** If you need two ideas, draw two diagrams.
- **Design, do not trace.** A whiteboard sketch from the author explains content, not layout. Redesign it to read left to right with no crossings.
- **Canvas:** `viewBox` 960 wide, 40px left padding, equal column spacing, 56 to 70px between a component and its neighbour for a verb. Text 13px or larger; never shrink text to fit, let the figure scroll on a phone.
- **Legend:** one line at the bottom, only the styles the diagram uses (`d.legend(y, [("flow", "the part this page is about"), ("", "existing")])`).

## Motion
Animate only when time is the point (a request moving through lanes, a queue filling). Use a stepper: `d.group('data-s="2"')` for what appears and stays, `d.group('data-at="3 4"')` for alternatives. Every number comes from one source. Never add a looping packet for decoration.

## Accessibility and review
`d.svg(aria)` sets `role="img"` and an `aria-label` that states the whole idea in plain words; the figure needs a `figcaption`; `build.py` gives every figure a stable id so reviewers can pin a comment to it.

## Using the generator
```python
import sys; sys.path.insert(0, "<skill>/reference")
from diagram import Diagram
d = Diagram(960, 400)
for x, name, sub in ((90, "caller", "who"), (300, "service", "what runs"), (520, "broker", "what waits"), (720, "worker", "what runs later"), (880, "store", "what remains")):
    d.header(x, name, sub)
u   = d.user(90, 190, "Customer")
api = d.service(300, 190, 130, 66, "API", "stateless", state="flow", style="bold")
q   = d.pipe(520, 190, 120, "Events", "3 priority lanes", lanes=3)
w   = d.worker(720, 190, 110, 56, "Sender", "async")
db  = d.db(880, 190, "Postgres", "ledger")
d.link(u.r, api.l, "POST"); d.link(api.r, q.l, "publish", kind="flow")
d.link(q.r, w.l, "pull", kind="flow"); d.link(w.r_out, db.l, "write", kind="ok")
html = d.svg("A customer calls an API, which publishes to a broker; a sender pulls and writes to Postgres.")
```
Paste `html` into a `<div class="fig-scroll">` inside a `<figure class="fig wide">` with a `figcaption`. `build.py` injects the icon symbols (`#i-user`, `#i-db`, `#i-cloud`, `#i-async`) into the page, so the SVG can use `<use href="#i-db" class="ic" x y width height/>` directly if you hand-write.

## Tips from using it
- **Several flows into one box** (reads and writes into a database, two callers into a service): leave and enter at offsets with `box.l_at(dy)`, `r_at(dy)`, `t_at(dx)`, `b_at(dx)` instead of making the box tall. Put the two verbs on opposite sides of the line with `dy=-9` and `dy=18`.
- **Anchors hug the glyph.** `db`, `cloud` and `user` return a box the size of the drawn figure, not the cell around it, so lines touch the icon.
- **Leaving a worker:** its two offset outlines sit behind it. Leave from `w.r_out` (or `w.t_out`) so the line does not cut across them; enter from `w.l`.
- **Lane names:** `d.pipe(..., inner_labels=["critical","standard","bulk"])` writes them inside each lane; use `label_pos="above"` when a connector enters from below. `d.header(..., y=...)` places a second row of column headers.
- **Routing around boxes:** `via="vhv"` with `ymid=` goes up or down, across, then up or down; `via="hvh"` with `xmid=` chooses where an across-step-across line steps.
- **Two edges in one row** collide on their verbs. Move one with `dy`, or drop a verb that the column headers already say.
- **A plain association line** (no arrow): `d.link(a, b, arrow=False)`.
- **Not a component:** partitions, keys and records inside a store are small cards. Draw them as titled boxes with mono lines; do not invent another icon.
- **In a stepper:** draw the persistent parts once outside any group (headers, the components that never change), then `with d.group('data-s="2"')` for what appears at step 2 and stays, and `with d.group('data-at="3 4"')` for alternatives that replace each other (the allowed path at step 3, the rejected path at step 4). Put a one-line banner per step at the bottom with `data-at`.
- **Arrowheads** come from the shared markers (`#a-ink`, `#a-flow`, `#a-ok`, `#a-fault`) in the page's hidden defs; a page built from `skeleton.html` already has them.

## By hand, and running the generator
- To place an icon without the generator: `<use href="#i-db" class="ic" x="..." y="..." width="60" height="60"/>` (also `#i-cloud`, `#i-user`, `#i-async`), with the label as `.t c` text under it. State goes on the same element: `class="ic ok"`, `ic warn`, `ic fault`, `ic gone`.
- A primary and its replicas are databases: draw each as a cylinder. Plain boxes are for abstract members of a cluster whose kind does not matter to the point.
- Run generator scripts with `python3 -B` so no `__pycache__` is written into the skill directory.
- Keep the generator script next to the page (`gen.py`) and mark where its output goes in the source with a comment, so a later edit regenerates the figure instead of hand-editing generated SVG.
