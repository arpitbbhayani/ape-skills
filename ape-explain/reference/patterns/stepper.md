# Pattern: Stepper

**Use** for a sequence where each step changes the picture: a request path, a failure chain, a protocol. **Not** for a list of unrelated facts (use prose) or for two states (use before/after).

The runtime adds the Back / Play / Next controls, makes each caption clickable, and builds a filmstrip of every step for print. You write one SVG and one list.

```html
<p class="cue" data-l="Watch"><span>the arrow out of the cache. It appears at step 2 and turns red at step 3.</span></p>
<figure class="fig stepper wide" id="read-path">
  <div class="stage fig-scroll"><svg viewBox="0 0 960 250" role="img" aria-label="Three steps of a read: the client asks the cache, the cache misses and asks the database, the database times out.">
    <!-- always visible: no attribute -->
    <rect class="n" x="60" y="70" width="180" height="64" rx="10"/><text class="t c" x="150" y="108">Client</text>
    <rect class="n flow" x="390" y="70" width="180" height="64" rx="10"/><text class="t c" x="480" y="108">Cache</text>
    <path class="e" d="M244 102H386"/><text class="ts c" x="315" y="92">get user:42</text>
    <rect class="n" x="720" y="70" width="180" height="64" rx="10"/><text class="t c" x="810" y="108">Database</text>
    <!-- data-s="2": appears at step 2 and stays -->
    <text class="ts c" data-s="2" x="480" y="156">no entry for user:42</text>
    <!-- data-at="2": only at step 2.  data-at="3": only at step 3. -->
    <g data-at="2"><path class="e flow" d="M574 102H716"/><text class="ts c" x="645" y="92">miss, read row</text></g>
    <g data-at="3"><path class="e fault" d="M574 102H716"/><text class="ts c tf" x="645" y="92">no reply in 2 s</text><path class="x" d="M790 82l40 40m0 -40l-40 40"/></g>
    <!-- one banner line per step, same position, states the claim of the step -->
    <text class="ts" data-at="1" x="60" y="200">The client asks the cache first.</text>
    <text class="ts" data-at="2" x="60" y="200">On a miss the cache reads the row from the database.</text>
    <text class="ts tf" data-at="3" x="60" y="200">The database does not answer, so the read fails.</text>
  </svg></div>
  <ol class="cap">
    <li><strong>The client asks the cache.</strong><span>Every read starts here.</span></li>
    <li><strong>A miss goes to the database.</strong><span>The cache holds no entry for this key.</span></li>
    <li><strong>The database times out.</strong><span>The read fails after the 2 s limit.</span></li>
  </ol>
  <div class="legend"><i class="flow"></i> normal path <i class="fault"></i> failed call</div>
  <figcaption><b>One read, three steps.</b> Illustrative; replace with the source's path and numbers.</figcaption>
</figure>
```

Rules:
- **Build the final state first, then peel back.** Draw everything, then add `data-s` and `data-at`. Keep the layout fixed across steps so the eye sees only the change.
- `data-s="n"` shows from step n onward. `data-at="2 4"` shows only at those steps. No attribute means always visible. Use `data-at` pairs to swap one state for another (the blue arrow at step 2, the red one at step 3).
- **One `li` in `ol.cap` per step, in order.** The number of `li` is the number of steps. `strong` is the step's claim, `span` its one-line detail. This list is the copy a reader gets without clicking, so it must make sense alone.
- **A banner line per step** in the SVG, same coordinates, with `data-at`. It states the step's claim inside the picture.
- The cue line comes first and tells the reader what to watch. The legend goes inside the figure, after `ol.cap`.
- Leave no hole: draw the actors from step 1 (the database above is there before anything reaches it) and reveal the calls, states and notes. A box that appears late leaves an empty band in the early steps.
- **Check every step, not just the first.** `FILM=1 bash look.sh page.html out` shoots the filmstrip: all steps side by side. Read it.
