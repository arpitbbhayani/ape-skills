# Pattern: Making a diagram move

Motion is for flow and rate, never for decoration. The lead figure gets one gentle moving packet; steppers move by step, not by animation.

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 190" role="img" aria-label="A client sends packets through a gateway to a worker. Three packets travel along the path continuously. The gateway box pulses to show it is the busy part.">
    <rect class="n" x="30" y="70" width="150" height="60" rx="10"/><text class="t c" x="105" y="105">Client</text>
    <rect class="n warn pulse" x="400" y="70" width="160" height="60" rx="10"/><text class="t c" x="480" y="105">Gateway</text>
    <rect class="n ok" x="780" y="70" width="150" height="60" rx="10"/><text class="t c" x="855" y="105">Worker</text>
    <path class="e flow" d="M184 100H396"/><path class="e flow" d="M564 100H776"/>
    <text class="ts c" x="290" y="86">request</text><text class="ts c" x="670" y="86">job</text>
    <circle class="pkt" r="5"><animateMotion dur="3s" repeatCount="indefinite" begin="-0.4s" path="M184 100H396"/></circle>
    <circle class="pkt" r="5"><animateMotion dur="3s" repeatCount="indefinite" begin="-1.9s" path="M184 100H396"/></circle>
    <circle class="pkt" r="5"><animateMotion dur="3s" repeatCount="indefinite" begin="-1s" path="M564 100H776"/></circle>
    <circle class="pkt" r="5"><animateMotion dur="3s" repeatCount="indefinite" begin="-2.5s" path="M564 100H776"/></circle>
  </svg></div>
  <figcaption><b>Moving packets.</b> The pulsing gateway is where requests queue up.</figcaption>
</figure>
```

Rules:
- **Packets.** `circle.pkt` with `r="5"` and no `cx`/`cy`; the position comes only from `animateMotion`. The `path` is absolute and matches the edge. One `animateMotion` path per edge, so a packet never crosses a box. Use a **negative `begin`** on each packet, spread across one `dur`, so the line is already populated on load and no packet waits at (0,0). Colours: `.pkt` blue normal, `.pkt.ok`, `.pkt.fault`.
- **Rate means speed or spacing.** Fewer packets or a longer `dur` for a slow link. Keep `dur` at 3s or more.
- **Pulse.** `.pulse` on a shape that is the focus (a bottleneck, a waiting state). One pulsing shape per figure.
- **When not to animate.** Anything the reader must compare or read carefully; steppers (the step is the motion); more than one moving idea; any figure whose result is only visible in motion. The static frame must tell the whole story, since print, screenshots and Slashdocs show it frozen.
- **A packet crossing a branch** needs its own path per branch; do not reuse one path through a corner or a box.
- The base CSS does not switch `.pulse` off for `prefers-reduced-motion`; keep pulses subtle and few.
