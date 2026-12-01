# Check yourself (optional ingredient)

A short block at the end of an explainer that lets a reader test whether they understood or merely read. Use it for teaching pages (a concept, a mechanism, a paper). Skip it for design docs, PR guides and anything a reviewer reads to decide.

## What to ask
Three to five questions, each a different kind. Do not test recall of wording.
- **Mechanism:** why it works, one causal step at a time. Not "what is X" but "what makes the read faster?"
- **Caveat:** the condition under which the central claim stops holding.
- **Number:** the figure that carries the claim; right order of magnitude and direction, not the exact value.
- **Transfer:** change one condition and ask what happens now. No sentence on the page answers it; only the mechanism does. This separates understood from recited.
- **Trap:** a plausible but wrong one-line summary; "what is wrong with this?"
- **Trade-off:** what was given up to get what was gained.

## Markup
Answers sit inside `<details>` so they are real text, hidden by default, and open in print and export. Every question has a hint that narrows without revealing, and an answer that says where on the page the reasoning lives.
```html
<div class="checks">
  <details class="check">
    <summary>What would change if the timeout were set to 1000 ms?</summary>
    <p class="hint"><b>Hint.</b> Think about what the lock service is doing at that moment.</p>
    <p class="ans"><b>Answer.</b> Slow replies stop counting as misses, so nodes stay. See the section on the timeout.</p>
  </details>
</div>
```

## Rules
- Judge understanding, not wording: the answer should be correct in any phrasing.
- Never put an answer in a hint. A hint points at the region of the page, not the conclusion.
- Do not add a score or a quiz widget. Reveal is the whole mechanism.
- Heading states the point: "Test whether you can predict it", not "Quiz".
