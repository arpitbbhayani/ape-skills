# Pattern: Live figure

**Use** only when one or two parameters decide the outcome and you can compute the result honestly: timeout versus failure, bits per key versus false positives, load factor versus probe length. **Not** for a number you cannot model, or to make a page feel interactive.

A live figure is five parts. `verify.sh` fails without the rules and the snapshots.

1. a **cue** telling the reader what to try;
2. the **panel**: sliders, read-outs, a status line;
3. the **drawing** the model redraws;
4. the **rules** (`.toyrules`): every rule of the model, in words;
5. **frozen snapshots** (`.snaps`): the outcomes a reader gets without touching anything.

```html
<p class="cue" data-l="Try"><span>hold the limit at 10 and raise the burst. Watch where requests start being rejected.</span></p>
<figure class="fig wide">
  <div class="live" id="bucket">
    <div class="panel">
      <label>Bucket size <span class="read"><output for="cap">10</output><small>tokens</small></span>
        <input id="cap" name="cap" type="range" min="1" max="30" step="1" value="10" aria-label="Bucket size in tokens"></label>
      <label>Burst <span class="read"><output for="burst">14</output><small>requests</small></span>
        <input id="burst" name="burst" type="range" min="1" max="40" step="1" value="14" aria-label="Burst size in requests"></label>
      <div class="meters"><span>Let through<b data-out="ok">10</b></span><span>Rejected<b data-out="rejected">4</b></span></div>
      <div class="status" role="status">A burst of 14 into a bucket of 10: 4 rejected.</div>
    </div>
    <div class="fig-scroll"><svg viewBox="0 0 960 120" role="img" aria-label="One square per request in the burst: let through or rejected."><g id="bucket-cells"></g></svg></div>
  </div>
  <p class="toyrules"><b>How the model works.</b> The bucket starts full. Each request takes one token. A request that finds the bucket empty is rejected. No tokens refill during the burst.</p>
  <figcaption><b>A model, not a measurement.</b> It shows the rule; real traffic also refills the bucket between requests.</figcaption>
</figure>
<p><b>If you never touch the sliders:</b> a burst of 14 into a bucket of 10 lets 10 through and rejects 4. <span class="model">model rule</span></p>
<div class="snaps wide">
  <div class="snap good"><h4>Burst of 8, bucket of 10</h4><span class="v">Nothing rejected.</span>
    <svg viewBox="0 0 420 60" role="img" aria-label="8 requests, all let through."><rect class="n ok" x="10" y="14" width="300" height="30" rx="4"/><text class="tm" x="320" y="34">8 of 8</text></svg></div>
  <div class="snap bad"><h4>Burst of 14, bucket of 10</h4><span class="v">4 rejected.</span>
    <svg viewBox="0 0 420 60" role="img" aria-label="14 requests: 10 let through, 4 rejected."><rect class="n ok" x="10" y="14" width="214" height="30" rx="4"/><rect class="n down" x="228" y="14" width="82" height="30" rx="4"/><text class="tm" x="320" y="34">10 of 14</text></svg></div>
</div>
```

The page's own script goes in a second `<script>` **after** the `{{RUNTIME_JS}}` one. `apeLive` (from the runtime) does the wiring:

```html
<script>
/*MODEL-START*/
function bucketModel(v){                       // pure: numbers in, numbers out, no DOM
  var ok=Math.min(v.burst,v.cap), rejected=v.burst-ok;
  return {ok:ok, rejected:rejected};
}
/*MODEL-END*/
var bucket=apeLive('#bucket', function(v){
  var r=bucketModel(v);
  r.status='A burst of '+v.burst+' into a bucket of '+v.cap+': '+(r.rejected?r.rejected+' rejected.':'nothing rejected.');
  r.tone=r.rejected?'bad':'good';
  return r;
}, function(v,r,root){                          // redraw
  var g=root.querySelector('#bucket-cells'),s='';
  for(var i=0;i<v.burst;i++) s+='<rect class="n '+(i<r.ok?'ok':'down')+'" x="'+(20+i*23)+'" y="40" width="18" height="30" rx="3"/>';
  g.innerHTML=s;
});
</script>
```

What `apeLive(root, compute, draw)` does for you:
- reads every `input` and `select` inside `root` into `values[name]` as numbers;
- writes each input's value into `<output for="its-id">`;
- calls `compute(values)` and writes each returned key into the element with `data-out="key"`;
- puts `status` in `.status` and adds `tone` (`good`, `mid` or `bad`) as its class;
- calls `draw(values, result, root)`; runs once at load and on every change.
It returns `{run, values, set(name, value)}`; `set` is what a test script calls.

Rules:
- **The model is a pure function**, between `/*MODEL-START*/` and `/*MODEL-END*/`, with no DOM access. One function drives every number: a meter never moves on its own. Seeded randomness only.
- **Check the model against an independent port.** Write the same function in Python, run both over the slider range (extract the marked block and run it with `node`), and diff. Round with one rule in both: JavaScript's `toPrecision` and `toFixed` round half up, Python's `%` formatting rounds half to even, and a snapshot that says 50% beside a meter that says 51% is this bug.
- **Snapshots come from the same model**, generated by a script from the port, not typed by hand. Two to four of them, chosen to show each distinct outcome. The numbers in them are checked by `numcheck.py`; numbers the script draws at run time are not, so the initial values in the HTML must be the model's output for the default sliders.
- **State every rule** in `.toyrules`, and tag each rule you state in prose with `<span class="model">model rule</span>`. If the model is a sourced formula and not a toy, say so and tag only the approximation.
- The caption says it is a model. The sentence after the figure gives the default result in words.
- Status text built by the script is the one sanctioned exception to "authored words in the HTML". Keep it to one short sentence made of the numbers.
- **Test the interaction.** Keep the handle (`var bucket=apeLive(...)`), put one line in a file, for example `bucket.set('burst',30);`, and run `SCRIPT=move.js ONLY=figures VIEWS=dark bash look.sh page.html out`. Read the slice and compare the numbers with the port.
