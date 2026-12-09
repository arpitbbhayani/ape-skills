---
name: ape-explain
description: Writes or explains a substantial document as one polished, self-contained HTML page (not Markdown). Use when the user wants a page to read or share - a design doc, RFC, ADR or system design drafted from notes or a brief; an explainer of a paper, blog post, spec, codebase, architecture or postmortem; or a guide that helps reviewers read a PR. Puts each point in the medium that carries it (figures for structure and sequence, prose for reasoning, tables and code for exactness), keeps sourced facts apart from assumptions and unknowns, and publishes to Slashdocs or as an Artifact. Trigger on "ape explain", "/ape-explain", "write a design doc / RFC / ADR", "system design", "migration plan", "PR walkthrough", "explain this PR/paper/blog/spec/postmortem/codebase", "turn these notes into a doc", "write pseudocode". Not for Markdown or plain-text docs, slide decks, or finding bugs in a PR (it guides reviewers, it does not review). Requires the `reference/` directory next to this file.
---

# Explain

Produce **one HTML file** that a smart reader understands on a cold read. It works for documents that teach (explainers) and documents that ask for a decision (design docs).

**Pseudocode only.** If the ask is just pseudocode ("write pseudocode", "sketch this algorithm"), follow `reference/pseudocode.md`, answer in chat with a fenced code block, and skip the rest of this file.

Open with one line that starts "Ape is" and says what you are about to do for this source, for example "Ape is turning the retry PR into a review guide."

## Principles

1. **Optimize for understanding, not verbosity.** Shortest path to "aha!" wins. Every sentence, figure and table must make the reader understand faster; cut anything that merely pads, repeats, or sounds thorough. If a mechanism, structure, sequence, contrast, quantity or spatial relationship can be *seen*, show it — a diagram, stepper, interactive sandbox, annotated visual, small multiples or side-by-side `.split` (visual beside prose). Use short prose for reasoning and argument; tables for comparison; code for exactness. Cut visuals that repeat prose; cut prose that narrates what a diagram already shows.
2. **Shape and visuals follow the topic, not a fixed template.** There is no fixed section list, no mandatory diagram style, and no closed list of highlight boxes. Pick the visual metaphor, layout and components that make *this* topic click — flowcharts, spatial drawings, rings, curves, heatmaps, sequence diagrams, annotated code, live simulations, side-by-side splits, or bespoke callout cards. Never copy another page's headings or order. A short source gets a short page; do not pad to fill a recipe's ingredient list.
3. **Dead-simple concrete examples, never analogies.** Draw and explain the actual mechanism using one small, concrete input (one request, one key, one sentence, one row) carried through every figure and code block. Show the concrete example *before* the general rule. Never explain X as "like a library / post office / cheque stub" — analogies add a second mental model the reader has to translate and unlearn. Show what moves, in what order, and what it triggers; arrows carry verbs; one clear idea per figure.
4. **State in shape, not colour alone.** Solid, dashed, crossed, hollow. Colour backs it up.
5. **Honest.** Facts trace to a source. Assumptions, proposals, toy models and estimates are said to be so, in plain words, where they are stated. Unknowns are left blank or called not decided. Never use placeholder text like "TBD" or invent numbers, owners, dates or benchmarks to make a page look complete; list open gaps in the gaps report in chat.
6. **Never claim more than the source.** Each heading, dek and caption is backed by a source sentence. Counts, scope ("every", "all"), completion and causes are the usual overreach. Derived numbers are said to be derived. Your own grouping, naming, counting and inference is not the source: say once that it is this page's.
7. **Prerequisites are first-class.** What a newcomer needs and the source assumes is defined at the point of use: a term links to its glossary entry and shows the definition on hover, and a concept that needs a picture gets a concept card or visual callout early.
8. **Readable without clicking.** Printed or skimmed, the full story is there. Interaction adds depth and intuition; it never hides the only copy of a conclusion. A hover card only repeats text that is on the page.
9. **One line of thought.** The page reads in the order a person comes to understand the thing: why it matters, what it is in one concrete case, how it works, what follows from it, what is still open. Each section opens by picking up what the last one left, and anything defined or argued elsewhere on the page is one link away.
10. **Decision first, for documents that ask for one.** A reviewer who reads only the top knows what is being asked. When you explain someone else's piece to a reader who has a decision to make, the author's argument still leads; what it means for the reader's decision comes last and is said to be your reading.
11. **Clean, scannable hierarchy.** Keep chrome quiet so the ideas and visuals lead. The top bar carries type, subject and context; headings state takeaways; callouts (`.callout`) and quiet badges (`.badge`, e.g. "Key insight", "Invariant", "Gotcha") are fine when they help a reader scan and retain an idea — avoid decorative clutter, fake urgency, or redundant kickers. Number only where order is real: steps, phases, a ranked list.

## Pick the type from what you were given

| You were given | Type (`ape-type`) | Recipe in `reference/recipes/` | How to read it |
|---|---|---|---|
| a topic, a system, a codebase, a function | `explainer` | `explainer.md` | search the web, or read the code and cite `path:line` |
| a PR URL or number, a branch, a diff | `pr` | `pr.md` | `gh pr view` and `gh pr diff`, then read changed files in full |
| a paper: arXiv link, PDF, pasted text | `paper` | `paper.md` | Read tool on the PDF in page chunks, or `pdftotext -layout` |
| a blog post, article, docs page, README, spec, RFC, thread | `article` | `article.md` | fetch the page, strip navigation, note author, date, version |
| an incident writeup or postmortem | `postmortem` | `postmortem.md` | fetch it, build the facts ledger |
| rough notes, a ticket, a PRD, "write a design doc / RFC / ADR" | `design` | `design-doc.md` | use what is given; unknowns stay blank |
| a system-design brief, an architecture change, a migration, "explain how this architecture works" | `sysdesign` | `system-design.md` (+ `design-doc.md` when proposing) | requirements and notes as given; existing systems from code or the source's own write-up |
| an existing design doc to explain or review | `article`, with the design-doc page shape | `article.md` + `design-doc.md` | read it all; gaps become open questions |

Infer the type from the input and the verbs ("explain" versus "propose, decide, approve"). A mixed ask ("explain this PR and the design behind it") uses the primary type and borrows a section from the other. Several unrelated inputs get one page each; say which you chose. Ask one consolidated question only when the central decision or subject is missing and the answer would change the page.

**Decide who the reader is** before anything else, from what the user said or from where the page is going: a reviewer who must decide, a teammate new to the system, a newcomer to the field. The reader sets which terms need defining, how deep the mechanism goes and how long the page is. If nothing tells you, assume an engineer outside the team, and say so in the report.

## Reference files

Read the recipe for your type and `components.md` every time. Read the others when the page needs them.

| File in `reference/` | Read it when |
|---|---|
| `recipes/<type>.md` | always: what to extract and the usual ingredients for this type |
| `components.md` | always: markup for every component, plus fonts, colour, spacing and motion |
| `figures.md` | drawing any figure: principles, visual clarity, SVG/Canvas tips, optional vocabulary |
| `patterns/README.md`, then one file in `patterns/` | optional copy-paste starting points for common visuals: `stepper`, `live` figure, `charts` (`chart.py`), annotated `code` and diffs, `small-multiples`, `token-row`, `pipeline`, `sequence`, `tree`, `memory-layout`, `flowchart`, `state-machine`, `timeline`, `schema`, `motion`, `wireframe`, `event-strip` |
| `system-diagrams.md` | optional icon kit and `diagram.py` generator for software architecture diagrams (use when it fits; custom diagrams are fine too) |
| `claim-ledger.md` | the page has numbers, results, timestamps or comparisons |
| `pseudocode.md` | showing algorithm or request-path logic that is not real code, or the user asks only for pseudocode |
| `poke-holes.md` | before delivering, every page |
| `cold-reader.md` | before delivering, every page: the brief for an independent reader |
| `writing.md` | before writing, every page: the prose rules with examples |
| `tighten.md` | after writing, on all prose |
| `check-yourself.md` | a teaching page should let the reader test their understanding |

### Examples

Sources live in `reference/examples/*.src.html`. Read the one nearest your task for markup and density, then write your own headings. Read the `.src.html`, never a built page: a built page carries about 200 KB of embedded fonts. To see one rendered, build it to a temp path with `build.py`. The four with a `.ledger.md` beside them show what a claim ledger looks like.

| Example | Type | Shows |
|---|---|---|
| `explainer-gravity-weaker` | explainer | a concept, with prose and figures balanced |
| `simpledb-outage` | postmortem | a causal-chain incident with a live figure; figure-heavy because the source is, not a default density |
| `postmortem-gitlab-database` | postmortem | a decisions incident: tables and prose, two figures, lessons said to be this page's reading |
| `paper-attention` | paper | a paper for a reader outside the field; numbers carried from its tables |
| `explainer-bloom-filter` | explainer | a live figure built on a sourced formula, with snapshots and a checked model |
| `pr-review` | pr | a review guide built from a real commit, short |
| `blog-distributed-locking` | article | a technical argument: the failure drawn once, the fix drawn once |
| `blog-online-migrations` | article | a process post: one stepper carries it |
| `blog-do-things-that-dont-scale` | article | an opinion essay: mostly prose, one figure |
| `rate-limiter-design` | design | a full design doc with status, decision, options, rollout, honest blanks |
| `design-api-key-expiry` | design | a design the reviewer has not seen: a wireframe, a worked example with its cases, who is affected, one choice with an event strip, then the mechanism |
| `sysdesign-notification-service` | sysdesign | designed from a brief; much left open |
| `sysdesign-discord-storage` | sysdesign | a published architecture explained |
| `system-components` | reference sheet | the six system-diagram components |

## Workflow

### 1. Get the material
- **URL:** fetch the exact text, not a summary. WebFetch returns a model-written summary that loses wording and numbers, so use it only to find the right page. Then `curl -sL <url>` and strip tags, for example `python3 -c "import sys,re,html;print(html.unescape(re.sub(r'<(script|style).*?</\\1>|<[^>]+>',' ',sys.stdin.read(),flags=re.S)))"`. The strip keeps site navigation and footers and drops link targets and list numbering, so trim the result to the article body and re-check any list or link you rely on against the raw HTML. For Wikipedia, `?action=raw` gives clean text. If you can only get a summary, say so on the page and in the report.
- **File, pasted text, notes, code:** read all of it.
- **Bare topic:** search the web for 2 to 3 authoritative sources first and cite them.
- Never fill a gap from imagination. Collect the gaps; they are reported at the end.

### 2. Build the ledger (scratch, not on the page)
Before writing, list six things from the source in `<name>.ledger.md`, the file that will sit beside `<name>.src.html`. They decide the sections and they are what the honesty rules are checked against.

- **Claims:** each with its exact number and where it comes from, as the table in `claim-ledger.md`. `verify.sh` checks every number on the page against the table's value column. A page with no numbers needs no table.
- **Terms** a newcomer will not know.
- **Sequence:** what causes what, in order.
- **Decisions** and the reasons given for them.
- **Assumptions** you are making that the source does not state.
- **Unknowns** the reader will ask about and the source does not answer.

### 3. Print the spine
Write it in your reply before you write any HTML, so the plan is visible and can be corrected. Repeat the final version in the report.
```
Reader:   <who this is for and what they already know>
Type:     explainer | postmortem | pr | paper | article | design | sysdesign
Answer:   <one sentence a reader can repeat, or the decision being asked for>
Shape:    <why this source wants this structure; which common ingredients you are skipping and why>
Example:  <the one concrete input carried through the figures and code, or "none: no mechanism to trace">
Sections: <takeaway heading> -> <what carries it: prose | table | code | quote | figure type>
Gaps:     <blanks and assumptions so far>
```
Headings state the takeaway ("Recovery needed the thing that was down"), not the topic ("Deadlock"). Section N+1 answers what N leaves open. Order them as one line of thought: why, the thing in one concrete case, how it works, what follows, what is open. Write the first sentence of each section as the hand-off from the one before ("That is the rule. This is where it runs."), and plan the links: which terms get a glossary entry, and where a later section should point back to an earlier one.

Check every section for visual leverage: whenever a reader would otherwise have to build a mental picture from prose alone, give them the picture (or pair it side-by-side with short prose in `.split`). Use as many visuals as genuinely clarify the topic — there is no figure cap. Only skip visuals where pure prose, a table or a quote is clearer.

| The content is | Carry it with (starting points, not a closed list) |
|---|---|
| a visual that needs prose right beside it | **Side-by-side split** (`.split.wide`, add `.sticky` on the visual so it stays in view while reading) |
| a key intuition, invariant, gotcha or mini-summary | **Callout / highlight box** (`.callout`, with `.flow`, `.ok`, `.warn`, `.fault`, plus optional diagram or `.badge`) |
| a sequence of causes or a request flow | **Stepper**, classic **sequence diagram**, or animated flow |
| a parameter or trade-off that decides the outcome | **Live figure** / interactive sandbox (with key takeaways readable without clicking) |
| durations | **Timeline** with dimension lines |
| structure, parts, architecture, spatial/geometric relationships | **Diagram** (custom SVG, Canvas, or `diagram.py` system components — whatever fits the mental model) |
| options compared | **Options matrix** (same criteria for every option) |
| a screen a person will use, not built yet | **Wireframe** (layout and content; the caption names the calls behind it) |
| a risk or rule understood only by following events, with and without the fix | **Event strip** (the same three or four events told twice) |
| where a claim comes from, or what was assumed, beside the paragraph | **Margin note** (one or two lines in the gutter) |
| how one rule plays out for different inputs | **Cases table** (who, when, inputs, result, why) on the running example |
| before versus after | **Before/after rows** |
| phases of a plan | **Phases** with exit gates |
| risks | **Risk table** with mitigations |
| a number that matters | **Fact strip** plus a picture of what it measures |
| several measured values or a distribution | **Chart** (`chart.py` or custom SVG/Canvas: bars, dot plot, line, heatmap, curve, histogram) |
| the same thing in several cases | **Small multiples** |
| a common wrong belief | **Wrong picture next to right** |
| the few lines of code that matter | **Annotated code**, or a short **diff** for a change |
| an unfamiliar term | **Term link** with a hover definition and a glossary entry; a **concept card** if it needs a picture |
| something already explained elsewhere on the page | **Link** to its section or figure (the hover card previews it) |
| an argument, opinion or story | prose, a callout, a claims table or a short quote |
| a procedure with exact commands | **Code block**, kept verbatim |

### 4. Write
1. Copy `reference/skeleton.html` to `<name>.src.html`. Set `ape-type`. Leave `{{BASE_CSS}}` and `{{RUNTIME_JS}}` untouched. The fact strip and lead figure are commented out: enable them only if the page needs them. Delete every other comment in the skeleton when you are done; they are instructions to you. Keep `<title>` short (it names the tab) and let the H1 state the claim. `<nav class="contents">` becomes a list of your section headings on pages with four or more sections.
2. Fill it with the components in `components.md` — and feel free to add a small page-scoped `<style>` block (built on the `--paper`, `--surface`, `--ink`, `--line`, `--flow`, `--ok`, `--warn`, `--fault` tokens so light and dark themes both work) whenever a topic benefits from a custom visual layout or highlight box. Draw SVG or Canvas per `figures.md`; `diagram.py` and `chart.py` are optional helpers when they save time. Keep any generator script next to the page so a later edit regenerates the figure.
3. A throwaway script is fine for repetitive SVG. The final file is plain static HTML with authored words in the HTML, not in strings that scripts build. The status line of a live figure is the one exception.

Every page has a top bar line (type · subject · context), an H1 that states the claim, a dek that says why it matters and to whom, and a Sources section that credits and links. Everything else is chosen for this source.

### 5. Build and verify
```bash
python3 <skill>/reference/build.py page.src.html     # writes page.html next to it
bash    <skill>/reference/verify.sh page.html        # must end with OK
```
`verify.sh` checks factual honesty and structural integrity. It exits non-zero only on real defects: a number on the page that is missing from the ledger's value column, marked dropped, or carrying a different unit (when `page.ledger.md` exists); leftover `{{` placeholders; missing alt text or captions; broken `#id` links or duplicate ids; literal "TBD" placeholders; unembedded fonts; and prose over the word limit (4,500 words, or 6,500 for `design` and `sysdesign`; figure labels are not counted). Style and shape checks (like extra `<style>`, literal hex colours in custom visuals, or `.live`/`.stepper` print fallbacks) are advisory `note:` messages for you to judge, never hard failures.

A passing `verify.sh` means the page is well formed. It does not mean the page is right: in test runs it passed pages whose cold read then found wrong statements. The review below is where those are caught.

### 6. Review the page (all four, in this order)
1. **Poke holes.** Run `poke-holes.md`: name 8 to 12 holes a sceptical reviewer would find. Fix what the source answers, surface the rest as risks or open questions, and list what you did not fill.
2. **Tighten.** Run `tighten.md` over all prose. Cut hedges, throat-clearing and restatement; never numbers, caveats or attributions.
3. **Cold read, by someone else.** `python3 -I <skill>/reference/readthrough.py page.html > read.txt` saves what a reader gets without clicking. Give that file, the source and the reader to a fresh subagent with the brief in `cold-reader.md`. It first retells the page in three sentences without the source, then checks it against the source. Compare the retelling with your spine's `Answer`: if they differ, the page did not land, and the first screen is the usual cause. Then fix what the check found. With no subagent available, do both parts yourself and say in the report that the cold read was not independent.
4. **Look.** `bash <skill>/reference/look.sh page.html <outdir>` writes numbered slices for three views: `light-NN.png`, `dark-NN.png` and `phone-NN.png` (a 390px page at the left of a 500px image). Start it while the cold reader is working; the two do not depend on each other.
   - First pass: read every dark and phone slice. Look for clipping, overlap, dead gaps, text under about 12px and anything cut off at the right edge.
   - A stepper shows step 1 only: add `FILM=1` to shoot every step side by side, and read that.
   - After a fix, do not re-read everything: `ONLY=figures` keeps the slices that hold a figure, table, code block or live panel, and `VIEWS=phone` or `VIEWS=dark` limits the view. Check light once at the end with `ONLY=figures VIEWS=light`.
   - A live figure or other interaction: `SCRIPT=move.js` runs your script in the page before shooting (see `patterns/live.md`).
   - On a phone, wide figures and the options matrix scroll sideways, so a phone slice shows their left part; judge the whole figure in the dark view.
   - A page going to Slashdocs: also run `SLASHDOCS=1 VIEWS="mid wide"` and read the slices that hold headings. `mid` is the reader with a comment pane open; `SLASHDOCS=1` adds the `#` link Slashdocs puts in every heading, which must sit in the left gutter beside the first line.
   - If no Chromium-based browser is available, say that the visual check was skipped.

Rebuild and re-verify after every fix. Expect two or more rounds.

### Revising an existing page
Edit the `.src.html`, never the built file, then run steps 5 and 6 again for the parts that changed.

- **Source is gone**, or the page came back from Slashdocs with reviewer edits: `python3 <skill>/reference/unbuild.py page.html` recovers `page.src.html` with the reviewers' words intact.
- **The underlying source changed** (new commits on the PR, a revised paper): re-read it, update the ledger first, then the page. Numbers that moved are the usual casualty; the ledger check catches them.
- **Keep ids stable.** Section and figure ids anchor review comments, so do not rename them when rewording.
- Say in the report what changed and what you left alone.

### 7. Share (optional)
The default output, `page.html`, is a complete single file with fonts, CSS and JS inlined. Publish it only where the user asks.

- **Slashdocs.** Use the `slashdocs` skill and its `slashdocs guidelines`; it owns the commands. What this skill adds: never create at the root (ask for the folder if unknown), figures carry stable ids so reviewers can pin comments, and the reader sets the theme, so the page follows `data-slashdocs-theme` unless the person picks Light or Dark in the page's own theme selector. Slashdocs also adds a `#` link to every heading and slides the page when a comment pane opens; `base.css` already handles both, so do not restyle headings, the page width or the page background (see Look in `components.md`).
- **Artifact tool.** Build a body-only copy with `python3 <skill>/reference/build.py page.src.html out.html --artifact "Short Name"` (a 2 to 4 word title) and publish that. Artifacts start private; say who can open them.
- **Anywhere else** (a repo, a wiki, email): the same `page.html`; say that it is HTML.

### 8. Report
Close with: the output path, the final spine, who you wrote it for, the cold reader's three-sentence retelling, what is sourced versus assumed versus left blank, any review step you skipped, and the **gaps report**: holes you found and did not fill, what the claim ledger dropped or downgraded, and for design docs what was left blank, the assumptions to confirm and the decisions the author must make. The gaps report is a deliverable, not an afterthought.

## Writing

Read `reference/writing.md` before you write; it has the rules with examples. In short:

- Plain, everyday words, active voice, present tense. One term per concept. Numbers over adjectives.
- Optimize for understanding, not length: 1 to 3 short sentences per paragraph, paired with diagrams, callouts, or `.split` layouts instead of walls of text. Bullets are for parallel items.
- Concrete example before the rule: show one tiny real input and output first, then state the general rule in one line.
- **Concrete examples, never analogies.** Show `Alice sends $20` or `key="user:42"`, never "X is like a notebook / post office / cheque stub."
- Say it once: never repeat the same point across the dek, recap strip, body paragraph, and figure caption.
- The dek or first paragraph says why it matters, and to whom.
- Say it in plain words first, then name the term.
- Short sentences that each state one fact, especially around a risk or a rule.
- Headings are full claims with the consequence in them.
- Say what the thing is not, where the wrong guess is likely.
- Restate anything formal in words ("In words: ...") on the running example.
- Name people, things and times in examples, and keep the names for the whole page.
- State what is undecided and unmeasured as plainly as what is decided.

## Avoid

Visual noise that gets in the way of understanding: gratuitous glassmorphism, neon glow, decorative mascots, illegible low-contrast text, fixed or floating elements that cover content (Slashdocs resizes the page for comment panes), overriding `html`/`body` background or `.slashdocs-heading-link`, a TL;DR that merely repeats the dek, an empty section heading, or a heading copied from an example. Keep custom CSS grounded in the `base.css` tokens so both light and dark modes stay crisp.

## Before you deliver

`verify.sh` covers the mechanical and ledger rules. These it cannot check:

- [ ] The first screen says what this is and why it matters, at the depth the stated reader needs
- [ ] Headings are takeaways, specific to this source
- [ ] Every mechanism, structure, sequence or contrast that benefits from a visual actually has one — and visuals clarify rather than decorate
- [ ] Every number is sourced, derived or proposed; assumptions are said plainly; unknowns are blank or "not decided" (never "TBD")
- [ ] A design doc shows the thing in use (worked example, cases, screens) before it explains the mechanism, and every choice states its cost
- [ ] Dead simple: every non-obvious idea leads with a tiny concrete example (never an analogy), and prose is tightened with zero repetition across dek, recap, body, and captions
- [ ] One concrete example runs through the figures and code, where there is a mechanism to trace
- [ ] Everything that is your inference, grouping or count is said to be yours, not presented as the source's
- [ ] Holes poked, prose tightened, screenshot slices read (light, dark, phone), every stepper checked with `FILM=1`
- [ ] The cold reader's retelling matches the spine's Answer, and its findings are fixed or listed
- [ ] Gaps report delivered
