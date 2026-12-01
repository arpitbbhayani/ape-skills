# Pattern: Annotated code and diffs

## Annotated code
**Use** when a reader must understand specific lines: the one check that matters, the order of two calls, the line that changed. Wrap each line or expression worth a note in `<mark>`; the notes list beside it is numbered in the same order. Numbers come from the order, so keep the two in step.

```html
<div class="codewalk wide">
<pre class="code">def lsm_read(key):
    if <mark>memtable.contains(key)</mark>:
        return memtable.get(key)
    for sstable in <mark>sstables.newest_first()</mark>:
        if <mark>sstable.bloom_filter.might_contain(key)</mark>:
            value = sstable.search(key)
            if value:
                return value
    return NOT_FOUND</pre>
<ol class="notes">
  <li>Memory first: the newest write for a key is always here if it has not been flushed.</li>
  <li>Newest file first, so a newer value hides an older one without merging.</li>
  <li>The filter answers "definitely not here" without touching disk. This line is why a miss is cheap.</li>
</ol>
</div>
```

Rules: three to five marks; more than that and nothing stands out. A note says what the line means or why it is there, never what it literally does. Pseudocode follows `pseudocode.md`; real code is kept verbatim and cited with `path:line` in the caption or the paragraph above. On a phone the notes drop below the code.

## Diff
**Use** in a PR guide or a migration for the few lines that carry the change. Not the whole diff: the reader has the PR for that.

```html
<pre class="code diff">  def charge(order):
<span class="del">-     gateway.charge(order.amount)</span>
<span class="add">+     with retry(times=3, backoff=exponential):</span>
<span class="add">+         gateway.charge(order.amount, idempotency_key=order.id)</span>
      order.mark_paid()</pre>
```

Rules: the leading `-`, `+` and space are typed, so the change reads without colour and survives copy and paste. Unchanged context lines start with two spaces. Keep it under about 12 lines; put the reason for the change in the paragraph before it, and cite `path:line`.
