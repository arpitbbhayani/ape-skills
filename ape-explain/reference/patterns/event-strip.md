# Pattern: Event strip, the same chain told twice

**Use** for a risk, a decision or a rule that a reader understands only by following three or four events in order, and again with the fix or the other case: today against "with option A", sent against not sent, at start against on each request. Plain sentences in boxes, so it reads without knowing the system. **Not** for a flow with branching or more than four events (use a stepper), and not for structure (use a diagram).

```html
<figure class="fig wide" id="rollback-strip">
  <div class="dq">
    <div class="dq-row"><span class="dq-tag">Today</span><span class="dq-b">A rule is saved: "allow, but only for support"</span><span class="dq-a">→</span><span class="dq-b">The service is rolled back to an older version</span><span class="dq-a">→</span><span class="dq-b bad">Old code reads "allow" and skips the "only for". Everyone is allowed.</span></div>
    <div class="dq-row"><span class="dq-tag">With option A</span><span class="dq-b">The rule is saved as "deny". The real rule sits in a new column.</span><span class="dq-a">→</span><span class="dq-b">The service is rolled back to an older version</span><span class="dq-a">→</span><span class="dq-b good">Old code reads "deny". Nobody is allowed, which is safe.</span></div>
  </div>
  <figcaption><b>Rollback.</b> The same rule, read by old code, with and without the fix.</figcaption>
</figure>
```

Tips:
- Rows are parallel: the same number of boxes, the same event in the same position, so the eye finds the one box that differs.
- Only the last box of a row carries a state: `.bad` (dashed, fault) or `.good`. The words in it say the outcome; colour backs them up.
- Each box is one full sentence in the reader's words, not a label. Write "Alice can still file issues", not "stale allow".
- The `.dq-tag` names the case in one to three words.
- Made-up times or names are fine to show order; the caption says they are made up.
- On a phone the boxes stack and the arrows go away, so each sentence must read alone, in order.
