# Poke holes (adversarial pass)

Run it on your own page before delivering a design doc, a system design, a PR guide or an explainer. You are looking for what a sharp, sceptical reviewer would find. This is not praise and not a rewrite; each hole becomes either a fix on the page, a risk, an open question, or a line in the gaps report.

## How
1. Re-read the page cold (`readthrough.py`), then go through the lists below. Name at most 8 to 12 holes, ranked by how much each would hurt a reader or a decision. Be specific: quote the sentence, say what is missing.
2. For each, choose: **fix** (you can answer it from the source), **surface** (add to risks or open questions with the owner left blank), or **flag** (put it in your gaps report). Never fill a hole with an invented answer.
3. For a design doc, do not decide for the author. Offer a proposed answer, marked `proposed`.

## Holes in the design (design docs, system designs, migrations)
- **Unstated assumptions:** traffic shape, ordering, clock behaviour, dependency uptime, team skills.
- **Scale cliffs:** what breaks first at 10x and 100x. Every queue, table, cache, fan-out and synchronous path.
- **Single points of failure,** including people and credentials.
- **Failure modes and partial failure:** slow rather than down, a write that succeeds with a lost ack, a retry that lands twice.
- **Consistency:** races, lost updates, dual writes with no source of truth, idempotency gaps, backfill correctness.
- **Rollback and migration:** can it be undone after a day live? What state exists then that did not before?
- **Operations:** how on-call knows it is broken at 3 AM and what they can do. Metrics, alerts, runbook, owner.
- **Security and abuse:** who can call it, how often, with what; input size and injection; what a malicious caller does.
- **Cost:** where the bill grows faster than the value.
- **Edge cases:** empty, maximum, first request, millionth concurrent, time zones.
- **Human factors:** steps that rely on someone remembering; cross-team coordination with no forcing function.
- **Contradictions:** a budget in one section that another section's architecture cannot meet.
- **Missing alternatives:** a decision with no sign anything else was weighed.

## Holes in the understanding (every page)
- **The skipped step:** A to C, "obviously". Name the missing B.
- **Asserted, not shown:** "this is faster", "this scales", never traced.
- **The undefined term** used before it is explained.
- **The missing why:** what was done but not why this and not the obvious alternative.
- **Numbers without provenance:** no hardware, workload, baseline or method.
- **The obvious next question** a curious reader asks right after the point lands.
- **The example never given:** an abstract mechanism with no worked trace.
- **Abstract before concrete:** explaining a general rule or architecture for a paragraph before showing one tiny worked input and output.
- **Analogy instead of example:** explaining something as "like a library / restaurant / post office / cheque stub" instead of showing one small, real input and what happens to it. Replace every analogy with a concrete example.
- **Bloat and repetition:** prose that restates a heading, table, or figure caption, or uses five sentences where two sentences and a tiny example would click faster.
- **Unearned confidence:** a trade-off shown as free, a result generalised past its setup.
- **The missing counter-case:** when this approach is wrong, or who should not use it.
- **Wrong altitude:** three paragraphs on a trivial detail, one line on the hard part.

## Output
Fix what the source answers. For the rest, add rows to the risks table or open questions, and list the remainder in your final message under "Holes I found and did not fill".
