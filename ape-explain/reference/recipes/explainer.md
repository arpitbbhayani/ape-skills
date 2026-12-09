# Recipe: explainers (concept, system, paper, PR, comparison)

Use for anything whose job is "make this understood": a computing or science concept, how a system works, a paper, a code change, a technology comparison. Worked examples: `examples/explainer-gravity-weaker.src.html` (a concept) and `examples/simpledb-outage.src.html` (a postmortem, same structure).

## Extract first
| Field | Notes |
|---|---|
| The claim | One sentence a reader can repeat. It becomes the dek. |
| Why it exists | The problem that forced this design. Readers cannot judge a mechanism without the problem. |
| Parts | The 3 to 7 things that interact. |
| Sequence | What happens, in what order, caused by what. |
| The hard part | The invariant, the trade-off, the edge case that surprises people. |
| Numbers | Exact figures from the source: sizes, limits, latencies, complexities. |
| Misconceptions | What people usually get wrong. One figure can fix one. |
| Unknowns | Anything the reader will ask that the source does not answer. |

From code or a repository: read the actual files, trace the real call path, cite `path:line`, and draw what the code does rather than what the README says. If you did not run it, say "read, not run".

Bare topic with no source: search the web for 2 to 3 authoritative sources first; cite them. When two sources disagree, say so.

## Default ingredients (use what this source needs; skip or remix the rest)
1. **Header.** H1 states the claim in plain words, dek, optional fact strip (2 to 4 exact numbers). The top bar carries type and subject.
2. **Lead figure** (optional). One iconic picture of the core mental model at a glance. Skip it only when the idea has no visual shape.
3. **The idea in one row.** Recap strip (`.recap`), 3 to 5 boxes, or a visual overview: the whole mechanism in order. The page unpacks each part.
4. **Before you read.** Concept cards (`.concepts`) when prerequisites need a picture, a `dl.terms` glossary when a line each is enough, or a `.callout` mental-model box. Cover: what the thing is for, each jargon term, any assumed mechanism.
5. **How it works.** One section per part or step. Heading states the takeaway. Lead with the visual (stepper, diagram, sequence, small multiples, annotated code, or a `.split.wide` pairing a sticky diagram with short prose beside it), and use tight paragraphs and `.callout` boxes for the reasoning and key invariants.
6. **The hard part.** Live figure / interactive sandbox when a parameter or trade-off changes the outcome (cache size vs hit rate, load factor vs probe length, timeout vs failure). Real computation, rules and key outcomes readable in text without clicking.
7. **Trade-offs.** `table.matrix`, small multiples, or a chart: what you gain, what you pay, when it breaks.
8. **Common mistakes** (optional). Wrong picture next to right picture (`.vs`, see `patterns/small-multiples.md`) or a `.callout.warn` / `.callout.fault` gotcha card.
9. **Takeaways** (optional). Up to three unordered lines (`ol.take`), only if they say something the recap strip and the body have not. Say they are this page's if the source states none.
10. **Sources.** Links, and a note on what is background or toy model rather than sourced.

Merge, drop or reorder to fit. Optimize for the shortest path to understanding, not filling out this list: a small concept may need only a header, one concrete worked example, a visual or stepper, and sources. Do not pad.

## Carry one concrete example through the page (never analogies)
Pick one tiny, concrete input before writing or drawing anything: one request, one key, one sentence, one row. Show what happens to it *first*, before stating any abstract rule, and keep the same names and values in every stepper, figure, pseudocode block and worked number. Never explain a mechanism with an analogy ("like a library / post office / cheque stub"); a real tiny example teaches the actual thing directly in fewer words. If the source has its own example, use that one. Say once that the values are illustrative when they are.

## Choosing the figure
| Idea | Figure |
|---|---|
| Sequence, protocol, algorithm steps | Stepper |
| Structure, architecture, layers | Diagram with verbs on arrows |
| A knob changes the result | Live figure |
| Growth, cost, complexity | Chart with the crossover marked |
| Two approaches | Side-by-side, same coordinates, difference highlighted |
| Data layout, wire format | Byte or field strip with sizes on dimension lines |
| State machine | Diagram; stepper replays one event per step |

## Honesty
- Every number from a source. Numbers you compute are "derived". Toy models say so, in the caption and in the sentence that states each rule.
- Do not smooth over a disagreement between sources.

## Also use
`reference/patterns/` for ready diagram patterns, `reference/pseudocode.md` for algorithm logic, and `reference/check-yourself.md` when the page should let the reader test their understanding.
