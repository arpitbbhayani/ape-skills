# Pattern: Pipeline / request flow

**Use** for a left-to-right path where each hop does one thing. **Not** when order or alternatives matter step by step (use a stepper) or when there are over about 6 hops (group into a boundary or split the figure).

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 250" role="img" aria-label="A request goes from the client to the gateway, which enqueues it for a worker. Requests over the limit are rejected at the gateway with a 429.">
    <rect class="n" x="30" y="50" width="170" height="64" rx="10"/>
    <text class="t c" x="115" y="80">Client</text><text class="ts c" x="115" y="100">browser or SDK</text>
    <rect class="n flow" x="270" y="50" width="170" height="64" rx="10"/>
    <text class="t c" x="355" y="80">Gateway</text><text class="ts c" x="355" y="100">checks the limit</text>
    <rect class="n" x="510" y="50" width="170" height="64" rx="10"/>
    <text class="t c" x="595" y="80">Queue</text><text class="ts c" x="595" y="100">holds the job</text>
    <rect class="n ok" x="750" y="50" width="170" height="64" rx="10"/>
    <text class="t c" x="835" y="80">Worker</text><text class="ts c" x="835" y="100">runs the job</text>
    <path class="e" d="M204 82H266"/><text class="ts c" x="235" y="70">call</text>
    <path class="e flow" d="M444 82H506"/><text class="ts c" x="475" y="70">enqueue</text>
    <path class="e flow" d="M684 82H746"/><text class="ts c" x="715" y="70">pull</text>
    <path class="e fault" d="M355 118V166"/><text class="ts" x="367" y="148">over limit</text>
    <rect class="n fault" x="270" y="170" width="170" height="52" rx="10"/>
    <text class="t c" x="355" y="202">429 reply</text>
    <text class="tm c" x="595" y="140">wait p50 12 ms</text>
  </svg></div>
  <figcaption><b>Request path.</b> The gateway is the only hop that can turn a request away.</figcaption>
</figure>
```

Tips:
- One tint for the thing explained (`.n.flow`), one for the outcome. Everything else plain.
- Branches leave from the bottom edge of the deciding box, in the failure colour.
- Labels over 8 characters need a 70px gap or a second row. `enqueue` is about the limit at a 62px gap.
- Numbers (latency, size) go in `.tm` under the box, not inside the title.
