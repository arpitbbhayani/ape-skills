# Pattern: Small multiples, and wrong picture next to right

## Small multiples
**Use** when the same thing happens in several cases and only one part differs: three failure modes, four configurations, one mechanism at three sizes. Draw one mini diagram, repeat it, and change only the part that differs. The eye finds the difference without reading.

```html
<figure class="fig wide">
  <div class="multiples">
    <div class="mini"><svg viewBox="0 0 280 110" role="img" aria-label="Replica in sync: primary and replica both hold version 7.">
        <rect class="n" x="20" y="34" width="100" height="44" rx="8"/><text class="t c" x="70" y="61">v7</text>
        <rect class="n ok" x="160" y="34" width="100" height="44" rx="8"/><text class="t c" x="210" y="61">v7</text>
        <path class="e" d="M124 56H156"/></svg>
      <b>In sync</b><span>The replica holds what the primary holds.</span></div>
    <div class="mini"><svg viewBox="0 0 280 110" role="img" aria-label="Replica lagging: primary at version 7, replica at version 5.">
        <rect class="n" x="20" y="34" width="100" height="44" rx="8"/><text class="t c" x="70" y="61">v7</text>
        <rect class="n warn" x="160" y="34" width="100" height="44" rx="8"/><text class="t c" x="210" y="61">v5</text>
        <path class="e dash" d="M124 56H156"/></svg>
      <b>Lagging</b><span>Reads from the replica are stale.</span></div>
    <div class="mini"><svg viewBox="0 0 280 110" role="img" aria-label="Replica gone: primary at version 7, no replica.">
        <rect class="n" x="20" y="34" width="100" height="44" rx="8"/><text class="t c" x="70" y="61">v7</text>
        <rect class="n gone" x="160" y="34" width="100" height="44" rx="8"/>
        <path class="x" d="M134 46l12 20m0 -20l-12 20"/></svg>
      <b>Gone</b><span>One copy left. The next failure loses data.</span></div>
  </div>
  <figcaption><b>Three states of one replica.</b> Illustrative.</figcaption>
</figure>
```

Rules: same `viewBox`, same coordinates and same order of parts in every panel. Two to six panels. Each panel gets its own `aria-label`, a bold name and one line. If more than one thing differs between panels, it is not a small multiple; draw separate figures.

## Wrong picture next to right picture
**Use** for a misconception worth correcting: what people usually assume, beside what happens. The wrong side is dashed and its title is struck through, so the verdict does not depend on colour.

```html
<div class="vs wide">
  <div class="side wrong"><h4>The cache stores the page</h4>
    <svg viewBox="0 0 280 90" role="img" aria-label="A cache holding one whole page."><rect class="n" x="60" y="20" width="160" height="50" rx="8"/><text class="t c" x="140" y="50">whole page</text></svg>
    <p>If it did, one changed comment would evict the whole page.</p></div>
  <div class="side right"><h4>The cache stores fragments, keyed separately</h4>
    <svg viewBox="0 0 280 90" role="img" aria-label="A cache holding three fragments."><rect class="n" x="20" y="20" width="70" height="50" rx="8"/><rect class="n" x="105" y="20" width="70" height="50" rx="8"/><rect class="n flow" x="190" y="20" width="70" height="50" rx="8"/></svg>
    <p>A changed comment evicts one fragment. The rest stay warm.</p></div>
</div>
```

Rules: each `h4` is a full claim, not a label ("Wrong", "Right"). Say in the wrong side's paragraph what would follow if it were true; that consequence is what makes the correction stick. Only correct a misconception the source or the reader actually holds.
