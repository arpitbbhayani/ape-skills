# Pseudocode

How to write pseudocode, on a page or in chat. Use it whenever a page shows the logic of an algorithm, a request path or a background job and the real code is not the point, and whenever the user asks only for pseudocode ("write pseudocode", "sketch this algorithm"). In that case answer in chat with a fenced code block and skip the page workflow.

## Shape
Every function has three parts: a signature, an input and output comment, and a body. Python-like, no types.
```
def lsm_read(key):
    # input:  key to look up
    # output: value for key, or NOT_FOUND

    if memtable.contains(key):
        return memtable.get(key)
    for sstable in sstables.newest_first():
        if sstable.bloom_filter.might_contain(key):
            value = sstable.search(key)
            if value:
                return value
    return NOT_FOUND
```

A write path and a merge, in the same style:
```
def lsm_write(key, value):
    # input:  key and value to store
    # output: acknowledgement that write is recorded

    memtable.append(key, value)
    if memtable.exceeds_threshold():
        sstable = memtable.flush_to_disk()
        memtable.clear()

def lsm_compact(sstables):
    # input:  list of SSTables to merge
    # output: single merged SSTable with duplicates resolved

    cursors = sstables.open_cursors()
    while cursors.any_remaining():
        entry = cursors.pick_min_key()
        if cursors.has_duplicates(entry.key):
            entry = cursors.keep_newest(entry.key)
        output.write(entry)
    return output.finalise()
```

## Rules
- **Every body line is a call that names the operation and its operands**: `object.verb(args)` or `verb(args)`. Never an English sentence, never real implementation.
- One idea per line, one call per logical step. Intermediate names are fine when they connect two steps.
- Conditions are also calls or simple expressions: `if memtable.exceeds_threshold():`, `while not done():`. Use `if`, `elif`, `else`, `for` and `while` sparingly, only when the branching or iteration is the point.
- Each line looks like a call you would recognise but cannot run. Invent names a reader would guess correctly: `nodes.filter_reachable_from(source)`, `entries.sort_by(timestamp, order=ASC)`, `graph.shortest_path(source)`, `candidates.pick_highest_score()`, `merge_sorted(left, right)`.
- No type annotations, no data-structure internals, no language-specific APIs, no locks, no error plumbing.

## Bad, and why
- `append key-value pair to memtable` is an English sentence. So is the condition `if memtable exceeds size threshold:`.
- `initialize a min-heap priority queue with (0, source)` is prose plus implementation detail.
- `dist[v] = dist[u] + weight(u, v)` is implementation, not the idea.
- `list.stream().filter(x -> x > 0).collect(...)` is a real language API.
- `def f(key: str, value: bytes): self.lock.acquire() ...` is typed, real code.

## Check before you finish
- Is every body line a call (`object.verb(args)` or `verb(args)`), not an English sentence?
- Would a reader guess what each invented name does?
- Are conditions calls or simple expressions, not prose?
- Is every line a single idea?

## In the page
- Put it in `<pre class="code">`; use `<b>` for the operations that matter and `<span class="c">` for comments.
- Keep each function under about 15 lines. If it is longer, the idea is two ideas.
- Show real code instead only when the user supplied it or the exact syntax is the point. Keep real code verbatim.
- Do not narrate the block line by line afterwards. Say what the block shows that its names do not: the invariant, the cost, the edge case.
- A pseudocode function that drives a figure (a stepper over the same path) should use the same names as the figure's labels.
