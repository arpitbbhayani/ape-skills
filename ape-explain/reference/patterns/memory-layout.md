# Pattern: Memory or buffer layout with dimension lines

**Use** when sizes and offsets are the claim (record layout, page, buffer, ring, log segment). **Not** when there are no real sizes: then it is a box diagram.

Scale here: 0.88px per byte, 1000 bytes across x=40 to x=920.

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 260" role="img" aria-label="A 1000-byte log page laid out left to right: 100-byte header, 150-byte key, 550-byte value, and 200 bytes free. The used part, 800 bytes, is marked.">
    <text class="tm" x="40" y="52">0</text><text class="tm" x="920" y="52" text-anchor="end">1000</text>
    <rect class="n" x="40" y="66" width="88" height="60" rx="0"/><text class="t c" x="84" y="102">Header</text>
    <rect class="n" x="128" y="66" width="132" height="60" rx="0"/><text class="t c" x="194" y="102">Key</text>
    <rect class="n flow" x="260" y="66" width="484" height="60" rx="0"/><text class="t c" x="502" y="102">Value</text>
    <rect class="n gone" x="744" y="66" width="176" height="60" rx="0"/><text class="ts c" x="832" y="102">free</text>
    <path class="dim" d="M40 150H128M40 144V156M128 144V156"/><text class="tm c" x="84" y="176">100 B</text>
    <path class="dim" d="M128 150H260M128 144V156M260 144V156"/><text class="tm c" x="194" y="176">150 B</text>
    <path class="dim" d="M260 150H744M260 144V156M744 144V156"/><text class="tm c" x="502" y="176">550 B</text>
    <path class="dim" d="M744 150H920M744 144V156M920 144V156"/><text class="tm c" x="832" y="176">200 B</text>
    <path class="dim k" d="M40 208H744M40 202V214M744 202V214"/><text class="tm c tf" x="392" y="238">used: 800 B</text>
  </svg></div>
  <figcaption><b>Page layout.</b> Widths are to scale. The red span is the number the argument depends on.</figcaption>
</figure>
```

Tips:
- Segments touch (shared edges) because memory is contiguous; use `rx="0"`. A gap would mean unused space, so draw that as `.n.gone`.
- Dimension line = horizontal rule with a 12px tick at each end, value in `.tm` 26px below. Keep the value centred on the span.
- A segment narrower than its label (under about 60px for `.t`) gets its label above or below with a leader, or drop to `.ts`. Compute widths first.
- Only one `.dim.k` per figure.
