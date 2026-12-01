# Pattern: Token row, array or bit row

**Use** for a sequence of small equal cells where position matters: tokens of a sentence, slots of an array, bits of a filter, entries of a log. The 40px gap rule in `figures.md` does not apply here: cells touch or sit 4px apart, because they are one thing.

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 150" role="img" aria-label="The first seven slots of a bit row. Adding one key sets bits 1 and 6.">
    <g data-nocheck="">
      <text class="tm c" x="72" y="30">0</text><text class="tm c" x="292" y="30">5</text>
    </g>
    <rect class="n" x="52" y="42" width="40" height="40" rx="4"/><rect class="n flow" x="96" y="42" width="40" height="40" rx="4"/><text class="tm c" x="116" y="67">1</text>
    <rect class="n" x="140" y="42" width="40" height="40" rx="4"/><rect class="n" x="184" y="42" width="40" height="40" rx="4"/>
    <rect class="n" x="228" y="42" width="40" height="40" rx="4"/><rect class="n" x="272" y="42" width="40" height="40" rx="4"/>
    <rect class="n flow" x="316" y="42" width="40" height="40" rx="4"/><text class="tm c" x="336" y="67">1</text>
    <path class="e flow" d="M116 126V88"/><path class="e flow" d="M336 126V88"/>
    <text class="ts c" x="226" y="142">hash 1 and hash 2 of "apple"</text>
  </svg></div>
  <figcaption><b>One key sets a few bits.</b> Illustrative; a real row continues to the right.</figcaption>
</figure>
```

Rules:
- Cell pitch is cell width plus 4. For words of different lengths, size each cell to its word (about 9px per character at `.t`, plus 20) and keep the same height.
- Index marks above the row are scale marks: put them in a `data-nocheck` group and label every fifth, not every cell.
- An empty cell is an empty box here, because "empty" is a value. Print `0` only if the reader must tell 0 from unset.
- Mark the cells the point is about with `flow`; draw pointers from below with a short label. More than about 20 cells: show the first few, a gap marked with three dots, and the last.
