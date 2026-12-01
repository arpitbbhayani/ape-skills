# Pattern: Decision flowchart

**Use** for a procedure with yes/no branches that a reader will follow to an outcome. **Not** for sequential code (use `pre.code`) or for more than about 3 decisions (split by outcome).

Decision nodes are a diamond: `<polygon class="n">` takes the same classes. Keep the question under 10 characters.

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 360" role="img" aria-label="Decision flow for a read. A request first checks the cache: on a hit it returns the cached value. On a miss it loads from the database, then checks whether the row exists: if yes it fills the cache and returns, if no it replies 404.">
    <rect class="n" x="30" y="162" width="140" height="56" rx="10"/><text class="t c" x="100" y="196">Read request</text>
    <path class="e" d="M174 190H246"/>
    <polygon class="n flow" points="330,140 410,190 330,240 250,190"/><text class="t c" x="330" y="195">In cache?</text>
    <path class="e ok" d="M330 136V90"/><text class="ts" x="342" y="118">yes</text>
    <rect class="n ok" x="250" y="30" width="160" height="56" rx="10"/><text class="t c" x="330" y="64">Return cached</text>
    <path class="e" d="M414 190H506"/><text class="ts c" x="460" y="180">no</text>
    <rect class="n" x="510" y="162" width="164" height="56" rx="10"/><text class="t c" x="592" y="196">Load from DB</text>
    <path class="e" d="M678 190H716"/>
    <polygon class="n flow" points="800,140 880,190 800,240 720,190"/><text class="t c" x="800" y="195">Row found?</text>
    <path class="e ok" d="M800 136V90"/><text class="ts" x="812" y="118">yes</text>
    <rect class="n ok" x="720" y="30" width="160" height="56" rx="10"/><text class="t c" x="800" y="64">Fill and return</text>
    <path class="e fault" d="M800 244V286"/><text class="ts" x="812" y="272">no</text>
    <rect class="n fault" x="740" y="290" width="120" height="50" rx="10"/><text class="t c" x="800" y="321">404</text>
  </svg></div>
  <figcaption><b>Read path.</b> Two questions, three outcomes; green returns data, red returns nothing.</figcaption>
</figure>
```

Tips:
- Flow reads left to right; the happy outcome exits upward, the failure exits downward. No crossing lines.
- Label every exit from a diamond (`yes` / `no`) on the line, 12px off it.
- A diamond fits about 10 characters at `.t`. Longer question: make it a box with the question in the title and the branches as labelled edges.
