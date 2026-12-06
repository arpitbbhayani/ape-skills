# Components and look

The ready-made component kit and design tokens shipped in `reference/` (`base.css`, `runtime.js`) and injected by `build.py`. **Treat these as building blocks, not a closed whitelist:** prefer the shared classes and CSS tokens (`--paper`, `--surface`, `--sunk`, `--ink`, `--ink-2`, `--muted`, `--line`, `--flow`, `--ok`, `--warn`, `--fault`, `--hl`) so light and dark themes stay harmonious, and add a small page-scoped `<style>` block whenever a topic benefits from a custom visual layout, highlight box, or interactive widget. The larger components have tested snippets in `patterns/`; for the rest, grep the class name in `examples/*.src.html`.

## Components

### Everywhere
- **Fact strip** `.facts > .fact > b + span`. `b.f` fault, `b.w` warn. Numbers from the source or labelled "proposed" / "derived".
- **Cue** `<p class="cue" data-l="Watch"><span>what to watch</span></p>` before every stepper, live figure and timeline. Renders "Watch: ..." as a plain lead-in, not a pill. `data-l="Try"` for live ones. One `<span>` for the text.
- **Side-by-side visual + prose** `<div class="split wide">` (add `.flip` to put prose on the left and visual on the right; add `.sticky` on the visual child so the diagram stays pinned while scrolling through the explanation beside it; wrap multi-paragraph text in `<div class="prose">`). Stacks cleanly on narrow screens.
- **Callout / highlight box** `<div class="callout">` (variants: `.callout.flow`, `.callout.ok`, `.callout.warn`, `.callout.fault`) with an optional bold lead `<b>Key intuition</b>` or `<h4>...</h4>`, short text, equation, or embedded mini-SVG. Use freely for mental models, invariants, gotchas, or visual takeaways — or style a bespoke callout using the design tokens when a topic needs one.
- **Scannable badge** `<span class="badge">` (variants: `.flow`, `.ok`, `.warn`, `.fault`) for quiet comprehension cues like "Key insight", "Mental model", "Invariant", or "Gotcha". Do not use badges to paper over unknowns (never "TBD") — state assumptions and unknowns plainly.
- **Unknowns are blank.** A slot with no answer (a status-block value, an owner, a date, a table cell) is left empty. In a sentence, say it in plain words ("not decided", "not measured"). Never write a plausible value, and never a placeholder word such as TBD. If blanks need explaining, say once near the top that a blank means not decided yet.
- **Missing information** `<p class="missing">Why X: not stated in the source.</p>`.
- **Term with a hover definition** `<a class="term" href="#t-backoff">exponential backoff</a>`, pointing at a glossary entry `<dt id="t-backoff">` in a `dl.terms`. Hovering or focusing the word shows a small card with the term and its definition; clicking goes to the entry; print and a phone get the glossary. Link a term at its first use in each section, not every time, and only terms this reader may not know. Every entry is one or two plain sentences and says nothing the page does not also say in the glossary: the card is a copy, never the only place. On a page that uses these, the glossary can sit near the end under "Terms", because the definition is at the point of use.
- **Links that preview** Any link to an id on the page (`<a href="#limits">limits</a>`, a section, a figure, a sub-heading) shows a card on hover with the target's heading and first sentence, or a figure's caption. So link freely where a reader would otherwise scroll back: a rule to its figure, a risk to the choice that mitigates it, an open value to the one table that holds it, a claim to its section. Give sub-headings and figures you link to an `id`. Write the first paragraph under every `h2` and `h3` so it works as that preview. Link external sources at the point of the claim as well as in Sources. `verify.sh` fails on a link to an id that is not on the page.
- **Linked terms** `<span class="ref" data-ref="timeout">timeout</span>` lights every `[data-ref="timeout"]` in the drawing on hover.
- **Aside** `<p class="aside">` and `<p class="aside note">`.
- **Margin note** `<aside class="mnote"><b>From the notes</b>One short remark.</aside>` placed right after the paragraph it belongs to. On a wide screen it sits in the empty gutter beside that paragraph; on a narrow one it follows it as a small note. Use it for where a claim comes from, what was assumed, or a key number: at most two lines, at most one per paragraph, and never after a paragraph shorter than the note or right before a `.wide` block it could overlap.
- **Pull quote** `<blockquote class="pull">The sentence.<cite>Author, where</cite></blockquote>` for one sentence worth lifting: the author's, short and attributed, or your own key claim with no `cite`.
- **Legend** `.legend` with `<i class="ok|warn|fault|flow|down|gone">` for each state used, inside the figure.
- **Takeaways** `ol.take` (unordered marks, no numbers). Only when they say something the body has not.
- **Short list** `ul.rules > li` (optionally `<strong>lead:</strong>` then text) for a few parallel points.
- **Contents** `<nav class="contents"></nav>` at the end of the header. `build.py` fills it with a link to every section heading when the page has four or more sections, so the takeaway headings double as a summary. It hides itself where the side nav shows. On a `design` or `sysdesign` page it is one closed line ("On this page") that opens, so the summary and decision start on the first screen. Delete the element to opt out.
- **Chart** generated by `chart.py`: bars, dot plot or line. See `patterns/charts.md`.
- **Annotated code** `div.codewalk > pre.code (with <mark> on the lines that matter) + ol.notes > li`, and **diff** `pre.code.diff` with `span.del` and `span.add` lines. See `patterns/code.md`.
- **Small multiples** `.multiples > .mini > svg + b + span`, and **wrong next to right** `.vs > .side.wrong + .side.right`, each `h4 + svg + p`. See `patterns/small-multiples.md`.
- **Running example.** Not markup, a habit: pick one concrete input (one request, one key, one sentence) and carry it through every figure, code block and worked number on the page, with the same names and values.
- **File map (PRs)** `ul.files > li > code + .chip[data-s=added|modified|deleted] + .delta + .why`.

### Explainer kit
- **Recap strip** `ol.recap.wide > li[data-k=fault|warn|ok] > b + text` (`b` is a sentence-case role name with a coloured square). Three to six boxes; the columns size themselves. Leave `data-k` off for a neutral step, as in a method or a process. End-of-page variant pins actions with `.fix` and `.fix.none`.
- **Concept cards** `.concepts.wide > .concept > svg + h4 + p [+ span.note]` (mini diagram showing how the concept behaves). Add `<span class="note">General background, not from the source.</span>` to anything not from the source.
- **Terms** `dl.terms.wide > div > dt + dd`.
- **Stepper** `figure.fig.stepper.wide#id` with `.stage > svg`, `ol.cap > li > strong + span`, `figcaption`. `data-s="n"` visible from step n; `data-at="a b"` only at those steps. Controls, and a filmstrip of every step for print, are generated. Full snippet and rules in `patterns/stepper.md`.
- **Live figure** `.live > .panel (label > span.read > output + small, input[type=range]; .meters > span > b[data-out]; .status) + .fig-scroll > svg` (or `<canvas>`), wired with `apeLive()` or custom JS. State the model's rules and key takeaways in visible text (`.toyrules` and `.snaps` are recommended when frozen outcome comparisons help a reader who does not drag sliders). Full snippet and wiring in `patterns/live.md`.
- **Timeline** one axis, bars per thing, dashed event verticals, `.dim` dimension lines.
- **Before/after** `.ba > .row > h4 + .cell.before + .cell.after`.

### Teaching extras
- **Check yourself** `div.checks > details.check > summary + p.hint + p.ans`. Optional, for teaching pages; see `reference/check-yourself.md` for question types and rules.

### Design-doc kit
- **Status block** `dl.docmeta > div > dt + dd`. Each `dd` is a few words: "Last updated" is a date, and what changed goes in the version summary when you publish, not here. Status uses `<span class="chip" data-s="draft|proposed|accepted|rejected|deprecated|open|done">` (sentence case). Dashed = not final, solid = final, struck = rejected.
- **Summary** `div.tldr.wide > div > b + p` (Problem, Proposal, Ask).
- **Decision** `div.decision.wide > b + p.s + ul + p.revisit`. One sentence, reasons, "Revisit if". The `b` label says how settled it is: "Decision" only when the author has decided; "Proposed decision" or "Lean" when the notes say idea, leaning or not sure.
- **Goals** `div.goals.wide > div.g (h3 + ul) + div.ng (h3 + ul)`.
- **Options matrix** `div.tblwrap.wide > table.tbl.matrix`. Cells `td[data-v=good|ok|bad]` (filled, half, hollow glyph plus text). Chosen column `.pick` on `th` and `td`. Add `.matrixkey` and say who assessed it.
- **Tables** `div.tblwrap > table.tbl` with a `thead`, for risks and requirements. A cell or status-block value left empty shows a faint hatch, so a blank reads as an open slot and not as a fault; leave it truly empty (no space, no dash). Add `.compact` to a reference table (limits, risks, test suites) so the tables that argue stand out. First column bold: it becomes the title of each card when the table stacks on a phone (`build.py` copies the column headers into the cells for that). An options matrix does not stack; it scrolls sideways with a hint.
- **Phases** `ol.phases.wide > li > b + .when + text + em.gate [+ em.rollback]`. Phase numbers are generated because order matters.
- **Open questions** `ul.qs > li > text + chip + small(Owner · Needed by)`.
- **Wireframe** `figure.fig.wide > div.wf > .wf-bar + .wf-body > .wf-card > .wf-row > .wf-lbl + .wf-in | .wf-btn` for a screen that is not built. See `patterns/wireframe.md`.
- **Event strip** `figure.fig.wide > div.dq > .dq-row > .dq-tag + (.dq-b + .dq-a)... + .dq-b.bad|.good`: the same chain of events as it is today and with the fix. See `patterns/event-strip.md`.
- **Code** `<pre class="code">` with `<b>` for operations and `<span class="c">` for comments. Pseudocode for logic, real code only if the user supplied it.

## Look

**Fonts** are embedded by `build.py` (Newsreader for headlines, dek, lede and big numbers; Instrument Sans for body and figure labels; JetBrains Mono for values, code and chips), so the page looks the same on every platform. Headlines are large, light (weight 500) and tightly tracked; body is 18px at weight 450 and 1.68 line height, a little heavier than regular so it holds up on the warm paper and in dark. Prose runs to `--measure` (46rem, about 90 characters a line); figures, tables and anything `.wide` run to `--wide` (78rem). Do not narrow either on a page: a narrow column in a wide reader leaves half the frame empty.

**Colour.** Paper with a slight warm tinge, deep ink and one ultramarine accent (links, cues, the current step, the chosen option). Light is a warm off-white and dark is graphite; neither has blue in the paper, surfaces, lines or text, so the accent is the only blue on the page. The paper colour is set on `html` and `body`, so it fills the frame edge to edge; never give `.doc`, a section or a wrapper its own page background. Semantic colours are separate from the accent and each has one meaning: `--fault` broke, blocked or rejected, `--ok` healthy, chosen or allowed, `--flow` normal traffic and the new or explained thing, `--warn` degraded, draft, assumption. Selected text and marked code lines use one marker yellow, `--hl`, which no state uses. Red is never decoration. Everything else is ink. State by shape. The top bar carries a theme selector (Auto, Light, Dark) that `runtime.js` builds from the skeleton's `[data-theme-toggle]` button; keep that button. Auto follows the Slashdocs reader's `data-slashdocs-theme` if there is one, else the OS; Light and Dark are the reader's own choice and win over both.

**Atmosphere.** `base.css` gives every page the same few touches of depth, and they are the only gradients and shadows a page has:
- a field of heavy grey geometric shapes (slanted slabs, nested hexagons, rings, a dot grid, thin connectors) in the gutter right of the header, and a fainter one, flipped, at the right of the foot of the page. They sit under the content, stay clear of the text column, are hidden below 72rem where there is no gutter, scroll with the page and are never fixed;
- a soft two-colour wash behind the header (cool at the left, warm at the right) that fades into the paper by the first section, and a 3px accent hairline across the very top;
- a fading hairline between sections;
- figure cards, concept cards and snapshots lifted off the paper with one soft shadow and a surface that darkens slightly toward its foot;
- a faint green tint in the corner of the decision block, and a gradient on the summary's top rule;
- the big numbers in the fact strip run from ink into the accent (fault and warn numbers keep their flat colour).

They come from the tokens `--wash-a`, `--wash-b`, `--lift`, `--shadow`, `--geo-a`, `--geo-b` and `--geo-o`, set per theme, and print without them. Keep custom styling grounded in the `base.css` tokens so light and dark themes both look intentional, and avoid decorative clutter (neon glow, glassmorphism, heavy drop shadows inside diagrams).

**System diagrams.** `reference/system-diagrams.md` and `reference/diagram.py` provide a ready-made kit (cylinder DB, pipe broker, cloud, stick figure, rounded-rect service, clock worker in left-to-right lanes). Use it when it fits; custom diagrams are equally welcome when another visual metaphor explains the system better.

**Phone.** Plain tables stack into one card per row. Wide figures and the options matrix scroll sideways and say so; figure text never shrinks below about 13px. Put what the reader most needs in the first column of a table and the left of a figure.

**Sidebar.** The optional section nav appears only at 106rem (1696px) and wider, in the gutter left of the content, and never overlaps it. The hover card from `runtime.js` is the one floating element: it shows only while a link is hovered or focused and takes no clicks. Never add another fixed or floating element that can sit over content; Slashdocs resizes the document as comment panes open.

**Heading links.** Slashdocs adds a `#` copy-link button to every heading. `base.css` pins it in the left gutter beside the first line, at one size, at every width (checked in the Slashdocs reader at 1400, 900 and 480px, including the `h4` inside cards; `look.sh SLASHDOCS=1` reproduces it). That needs the page gutter (`.doc` padding, never under 1.25rem) and headings that are plain block elements: do not make a heading `display:flex` or `inline`, do not put it in a container with `overflow:hidden`, and do not override `.slashdocs-heading-link`.

**Spacing is a scale, not a guess.** Tokens `--s1 .5rem`, `--s2 .875rem`, `--s3 1.375rem`, `--s4 2.25rem`, `--s5 3.75rem`, `--s6` (section gap, 4.5 to 7.5rem). Rules, already in `base.css`:
- default gap between blocks in a section is `--s3`
- a `.cue` sits `--s2` above its figure, because it belongs to it
- the block after a figure gets `--s4`, because it is a new thought
- `h3` starts a block (`--s5` above) and its content stays close (`--s2`)
- cards, figures and panels pad 1.25 to 1.75rem; table cells 1rem
Never put an inline `margin` or `padding` on a block. Never add `margin:0` to a new component class: the section rhythm sets it. If a gap looks wrong, change the structure or add one scale-based exception rule, not an inline style.

**Motion** only where time is the point; outgoing elements vanish instantly, incoming fade in; reduced motion respected. Text in figures: 15.5px labels, 13.5px notes, 12.5px group labels.
