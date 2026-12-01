# Pattern: Timeline with dimension lines, and a dashed event vertical

**Use** for durations that add up (request phases, deploy stages, an outage). Every span gets a `.dim`; the one that carries the claim gets `.dim.k`. **Not** for an ordered list without durations (use `ol.phases`).

A dashed event vertical (a deadline, an alarm, a deploy) is a `.e.dash.plain` line crossing the bars, with its label at the top.

Scale here: 4px per ms, zero at x=40, so 220 ms ends at x=920.

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 240" role="img" aria-label="A 220 millisecond request split into DNS 30 ms, connect 60 ms, TLS 80 ms and response 50 ms. The TLS span is highlighted as the longest. A dashed line at 100 ms marks when the certificate check starts.">
    <path class="rail" d="M40 56H920M40 50V62M920 50V62"/>
    <text class="tm" x="40" y="46">0 ms</text><text class="tm" x="920" y="46" text-anchor="end">220 ms</text>
    <rect class="n" x="40" y="72" width="120" height="44" rx="0"/><text class="t c" x="100" y="100">DNS</text>
    <rect class="n" x="160" y="72" width="240" height="44" rx="0"/><text class="t c" x="280" y="100">Connect</text>
    <rect class="n flow" x="400" y="72" width="320" height="44" rx="0"/><text class="t c" x="560" y="100">TLS</text>
    <rect class="n" x="720" y="72" width="200" height="44" rx="0"/><text class="t c" x="820" y="100">Response</text>
    <path class="e dash plain" d="M440 30V126"/><text class="ts" x="450" y="28">certificate check starts (100 ms)</text>
    <path class="dim" d="M40 146H160M40 140V152M160 140V152"/><text class="tm c" x="100" y="170">30 ms</text>
    <path class="dim" d="M160 146H400M160 140V152M400 140V152"/><text class="tm c" x="280" y="170">60 ms</text>
    <path class="dim k" d="M400 146H720M400 140V152M720 140V152"/><text class="tm c tf" x="560" y="170">80 ms</text>
    <path class="dim" d="M720 146H920M720 140V152M920 140V152"/><text class="tm c" x="820" y="170">50 ms</text>
    <path class="dim" d="M40 204H920M40 198V210M920 198V210"/><text class="tm c" x="480" y="230">220 ms total</text>
  </svg></div>
  <figcaption><b>Request phases.</b> Widths are to scale; TLS is the longest single span.</figcaption>
</figure>
```

Tips:
- Compute x from time; never space phases evenly unless the figure says it is not to scale.
- The event label sits right of its line at the top, clear of the axis labels. Keep it off any bar's centre label.
- Several events: stagger labels 20px apart vertically, or number them and key them in the caption.
- `.e.dash.plain` is a dashed line with no arrowhead.
- Approximate times: print them as the source does ("about 17:20", "23:30 ± a few minutes") and draw the event vertical dashed. A span derived from two approximate ends is labelled "about" and "derived".
- Events much closer together than the axis can show (30 minutes on a 26-hour axis): do not squeeze labels. Give the cluster one mark on the main axis and a second, zoomed axis underneath for just that window.
- Mono `.tm` labels run about 8.4px per character. Check each label's width against the distance to its neighbour before you place it.
