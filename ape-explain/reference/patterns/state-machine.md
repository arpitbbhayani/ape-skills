# Pattern: State machine

**Use** for a thing with named states and events that move it between them (breaker, connection, order, lease). **Not** for a linear lifecycle (that is a pipeline) or states with no triggering event.

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 244" role="img" aria-label="Circuit breaker states. It starts closed, where traffic flows. After 5 failures it opens and rejects requests. After 30 seconds it becomes half-open and allows one probe. A successful probe closes it again; a failed probe opens it.">
    <circle cx="30" cy="130" r="5" style="fill:var(--ink)"/><path class="e" d="M38 130H66"/>
    <rect class="n ok" x="70" y="100" width="170" height="60" rx="10"/><text class="t c" x="155" y="127">Closed</text><text class="ts c" x="155" y="147">traffic flows</text>
    <rect class="n fault" x="400" y="100" width="170" height="60" rx="10"/><text class="t c" x="485" y="127">Open</text><text class="ts c" x="485" y="147">requests rejected</text>
    <rect class="n warn" x="730" y="100" width="170" height="60" rx="10"/><text class="t c" x="815" y="127">Half-open</text><text class="ts c" x="815" y="147">one probe allowed</text>
    <path class="e" d="M244 130H396"/><text class="ts c" x="320" y="120">5 failures</text>
    <path class="e" d="M574 130H726"/><text class="ts c" x="650" y="120">after 30 s</text>
    <path class="e ok" d="M815 164V224H155V164"/><text class="ts c" x="485" y="214">probe succeeds</text>
    <path class="e fault" d="M815 96V40H485V96"/><text class="ts c tf" x="650" y="30">probe fails</text>
  </svg></div>
  <figcaption><b>Breaker states.</b> Red is the state that sheds load; the arrows carry the trigger.</figcaption>
</figure>
```

Tips:
- Returns go around the outside (below for the happy return, above for the failure), orthogonal, so they never cross the forward edges.
- Every edge gets its trigger as a label; an unlabelled transition is a bug in the diagram.
- Over about 5 states, draw the main cycle and list the rest in a table.
