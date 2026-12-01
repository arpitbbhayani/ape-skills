# Pattern: Sequence diagram

**Use** when who-calls-whom over time is the claim and there are 2 to 4 actors. **Not** for one important path: a stepper (below) shows the same path with a banner per step and is easier to follow. Not for more than 4 actors (split it).

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 330" role="img" aria-label="The client sends a request to the API. The API reads the order from the database, and the database answers. The API then replies to the client. A second request that finds no order gets an error reply.">
    <path class="e plain" d="M40 90V300"/><text class="tk" x="52" y="300">time</text>
    <rect class="n" x="85" y="16" width="150" height="46" rx="10"/><text class="t c" x="160" y="45">Client</text>
    <rect class="n flow" x="405" y="16" width="150" height="46" rx="10"/><text class="t c" x="480" y="45">API</text>
    <rect class="n" x="725" y="16" width="150" height="46" rx="10"/><text class="t c" x="800" y="45">Database</text>
    <path class="rail" d="M160 66V316"/><path class="rail" d="M480 66V316"/><path class="rail" d="M800 66V316"/>
    <path class="e" d="M164 100H476"/><text class="ts c" x="320" y="92">GET /orders/7</text>
    <path class="e" d="M484 140H796"/><text class="ts c" x="640" y="132">read row 7</text>
    <path class="e dash" d="M796 180H484"/><text class="ts c" x="640" y="172">row</text>
    <path class="e dash" d="M476 220H164"/><text class="ts c" x="320" y="212">200 + body</text>
    <path class="e" d="M164 260H476"/><text class="ts c" x="320" y="252">GET /orders/99</text>
    <path class="e fault" d="M476 296H164"/><text class="ts c tf" x="320" y="288">404</text>
  </svg></div>
  <figcaption><b>Order lookup.</b> Solid arrows are requests, dashed arrows are replies, red is the failure.</figcaption>
</figure>
```

Tips:
- Lifelines are `.rail`, calls point right or left with `.e`, replies are `.e.dash`. Rows 40px apart.
- Put each label above its own line, centred between the two lifelines. Never reuse a row for two arrows.
- Mark the failure with `.e.fault` and a `.tf` label, not an extra box.

### The stepper alternative (wiring)

Same path as a stepper: the layout never changes, `data-s="n"` means visible from step n onward, `data-at="a b"` means visible only at those steps. `ol.cap` is mandatory and must have one `li` per step. Put one banner `<text>` per step at the top, each with `data-at`. Add a `.cue` line before it on a real page.

```html
<figure class="fig stepper wide" id="pat-step">
  <div class="stage fig-scroll"><svg viewBox="0 0 960 290" role="img" aria-label="Three steps. The client sends a request to the limiter. If the client is under its limit the limiter forwards the request to the service. If it is over, the limiter replies 429 and nothing reaches the service.">
    <text class="t" x="30" y="30" data-at="1">The client sends a request.</text>
    <text class="t" x="30" y="30" data-at="2">Under the limit: the request goes through.</text>
    <text class="t tf" x="30" y="30" data-at="3">Over the limit: it stops at the limiter.</text>
    <rect class="n" x="30" y="80" width="150" height="64" rx="10"/><text class="t c" x="105" y="117">Client</text>
    <rect class="n flow" x="400" y="80" width="160" height="64" rx="10"/><text class="t c" x="480" y="117">Limiter</text>
    <rect class="n ok" x="770" y="80" width="150" height="64" rx="10" data-at="2"/><text class="t c" x="845" y="117" data-at="2">Service</text>
    <rect class="n gone" x="770" y="80" width="150" height="64" rx="10" data-at="1 3"/><text class="ts c" x="845" y="117" data-at="1 3">not reached</text>
    <g data-s="1"><path class="e flow" d="M184 112H396"/><text class="ts c" x="290" y="102">request</text></g>
    <g data-at="2"><path class="e ok" d="M564 112H766"/><text class="ts c" x="665" y="102">forward</text></g>
    <g data-at="3"><path class="e fault" d="M480 148V206"/><text class="ts" x="492" y="182">limit reached</text>
      <rect class="n fault" x="400" y="210" width="160" height="52" rx="10"/><text class="t c" x="480" y="242">429 reply</text></g>
  </svg></div>
  <ol class="cap">
    <li><strong>Request arrives</strong><span>The client calls the limiter first.</span></li>
    <li><strong>Allowed</strong><span>Under its limit, the request reaches the service.</span></li>
    <li><strong>Rejected</strong><span>Over the limit, the limiter answers 429 and the service never sees it.</span></li>
  </ol>
  <figcaption><b>Limiter decision.</b> Step through the allowed path, then the rejected one.</figcaption>
</figure>
```

Tips:
- Build the last state first, then peel back. Elements that appear in every step carry no attribute.
- Use `data-at` for alternatives (one shape swapped for another in the same spot), `data-s` for things that stay once shown.
- The `ol.cap` text is the print version. Write it so the story survives without the SVG.
