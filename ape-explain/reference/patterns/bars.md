# Pattern: Bar chart from real numbers

For more than three bars, generate the chart with `chart.py` (see `charts.md`); it computes the scale for you. This file is the hand-drawn version.

**Use** to compare a handful of measured magnitudes. **Not** for two numbers (put them in a fact strip) or for a trend (draw a line). Rules: sorted largest first, bars start at a labelled zero, the one that carries the claim is highlighted, every bar has its value printed, units in the axis labels, and a source or "illustrative" in the caption.

Scale here: 6px per ms, zero at x=200, so 100 ms is x=800.

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 300" role="img" aria-label="Horizontal bars of p99 latency in milliseconds, sorted high to low: full scan 84, disk index 61, remote cache 47, local cache 22, in-process map 9. The in-process map is highlighted as the fastest.">
    <path class="rail" d="M200 14V254"/><path class="rail" d="M196 254H820"/>
    <path class="rail" d="M500 254V260M800 254V260"/>
    <text class="tm c" x="200" y="278">0</text><text class="tm c" x="500" y="278">50 ms</text><text class="tm c" x="800" y="278">100 ms</text>
    <text class="t r" x="188" y="44" text-anchor="end">Full scan</text>
    <rect class="n" x="200" y="26" width="504" height="30" rx="4"/><text class="tm" x="714" y="46">84</text>
    <text class="t r" x="188" y="90" text-anchor="end">Disk index</text>
    <rect class="n" x="200" y="72" width="366" height="30" rx="4"/><text class="tm" x="576" y="92">61</text>
    <text class="t r" x="188" y="136" text-anchor="end">Remote cache</text>
    <rect class="n" x="200" y="118" width="282" height="30" rx="4"/><text class="tm" x="492" y="138">47</text>
    <text class="t r" x="188" y="182" text-anchor="end">Local cache</text>
    <rect class="n" x="200" y="164" width="132" height="30" rx="4"/><text class="tm" x="342" y="184">22</text>
    <text class="t r" x="188" y="228" text-anchor="end">In-process map</text>
    <rect class="n flow" x="200" y="210" width="54" height="30" rx="4"/><text class="tm tb" x="264" y="230">9</text>
  </svg></div>
  <figcaption><b>Lookup p99 by strategy.</b> Illustrative numbers; replace with measured values and name the source.</figcaption>
</figure>
```

Tips:
- Bar width = value times scale; recompute from the real numbers, do not eyeball.
- Label column: right-aligned at x=188, so up to about 22 characters fit left of the axis. Longer, widen the left margin.
- Use short ticks, not full-height gridlines: a gridline would cut through value labels. Never truncate a bar axis. If the values sit close together far from zero and the gap is the point, use a dot plot (`charts.md`), where a broken axis is honest. If values span orders of magnitude, say so and label ticks, or show the ratio instead.
- Vertical bars are the same pattern turned 90 degrees; prefer horizontal, because labels read.
