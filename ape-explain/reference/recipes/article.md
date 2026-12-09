# Recipe: blogs, articles, docs, specs, READMEs, existing design docs

For turning a piece of writing into something understood faster than reading it. Also for drafting a blog post from notes.

Worked examples: `examples/blog-distributed-locking.src.html` (a technical argument), `examples/blog-online-migrations.src.html` (a process post) and `examples/blog-do-things-that-dont-scale.src.html` (an opinion essay, one figure).

## Input
URL (fetch it, strip navigation and footers), file path, pasted text. For documentation sites, read the page and the pages it depends on for definitions. Note the author, the date and the version: documentation and posts go stale.

## Extract
| Field | Notes |
|---|---|
| Thesis or purpose | What the author wants you to believe or do. |
| Structure | The argument as steps, or the doc as tasks. |
| Evidence | What is measured, cited or demonstrated, versus asserted. |
| Terms | Jargon the author assumes. |
| Procedures | Steps, commands, config. Keep exact. |
| Caveats | Where the author says it does not apply. |
| Gaps | What the piece does not address that a reader would ask. |
| Date and version | For staleness. |

## Default ingredients (use what this source needs; skip the rest)
1. **Header.** H1 states the thesis or the thing documented, in plain words. Dek: why it matters. Topbar: author or site, date, version.
2. **The piece in one row.** `.recap` of the argument or the workflow (3 to 5 boxes).
3. **Before you read.** Concept cards and `dl.terms` for what the author assumes.
4. **Body.** One section per step of the argument or per core task. Keep prose short and direct — cut the original piece's fluff and analogies, and ground abstract claims in a concrete example (from the source, or a tiny illustrative one labelled as such). Draw only what has shape, sequence or contrast: stepper for procedures and flows, diagram for structure, matrix for compared options, code blocks kept verbatim where exact.
5. **What the author does not say.** Gaps, caveats, evidence that is asserted not shown. Neutral tone.
6. **Sources** (the piece, with date, plus anything you added and where it came from). Takeaways only if they say something the body has not.

## Variants
- **API or product docs:** organise by what the reader wants to do, not by the doc's table of contents. Show the 2 or 3 core flows end to end, then gotchas and limits.
- **Spec or RFC (explaining an existing one):** summary, the MUST/SHOULD rules as a table, one worked example as a stepper, and what is left unspecified.
- **Existing design doc (explaining or reviewing):** use the design-doc page shape in `design-doc.md`, built from what the doc says. Add the gaps you find as open questions, marked as yours.
- **Drafting a blog from notes:** thesis first, then three figures that earn the claim, then the honest limits. Keep the author's voice and claims; say plainly which claims are unsupported rather than inventing evidence.

## Your reading versus the author's
An explainer of someone's argument adds framing: you group their points, name their steps, count their reasons. Each of those is yours. Say so in a sentence ("the labels are mine") the first time, and never put your count or your summary word in a heading as if the author used it. If the reader has a decision to make and the piece does not ask for one, the author's argument still leads; what it means for the reader's decision goes last, tagged as your reading, and it may not soften or harden the author's position.

## Honesty
- Attribute: "the author argues", "the docs say". Do not turn an author's opinion into a fact.
- Mark anything you add from outside the piece as background, with a source.
- If the piece is old, say so near the top.
- Keep code, commands and config exactly as written; never "improve" them silently.

## Also use
`reference/claim-ledger.md` when the piece cites numbers, and `reference/poke-holes.md` for the understanding holes (the skipped step, the asserted-not-shown claim, the unearned confidence). They feed the "what the author does not say" section.
