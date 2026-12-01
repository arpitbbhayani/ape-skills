# Pattern: Tree and hash / linked structures

### Tree

**Use** for hierarchies and search paths (B-tree, trie, dependency tree). **Not** for a flat list.

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 310" role="img" aria-label="A binary search tree with root 50, children 30 and 70, and leaves 20, 40, 60 and 80. A search for 60 goes from 50 to the right child 70 and then to 60, highlighted.">
    <path class="e plain" d="M480 70V100H270V130"/><path class="e flow" d="M480 70V100H690V126"/>
    <path class="e plain" d="M270 170V200H150V230"/><path class="e plain" d="M270 170V200H390V230"/>
    <path class="e flow" d="M690 170V200H570V226"/><path class="e plain" d="M690 170V200H810V230"/>
    <rect class="n flow" x="448" y="30" width="64" height="40" rx="10"/><text class="t c" x="480" y="56">50</text>
    <rect class="n" x="238" y="130" width="64" height="40" rx="10"/><text class="t c" x="270" y="156">30</text>
    <rect class="n flow" x="658" y="130" width="64" height="40" rx="10"/><text class="t c" x="690" y="156">70</text>
    <rect class="n" x="118" y="230" width="64" height="40" rx="10"/><text class="t c" x="150" y="256">20</text>
    <rect class="n" x="358" y="230" width="64" height="40" rx="10"/><text class="t c" x="390" y="256">40</text>
    <rect class="n ok" x="538" y="230" width="64" height="40" rx="10"/><text class="t c" x="570" y="256">60</text>
    <rect class="n" x="778" y="230" width="64" height="40" rx="10"/><text class="t c" x="810" y="256">80</text>
    <text class="ts" x="520" y="52">60 &gt; 50: go right</text>
    <text class="ts" x="730" y="152">60 &lt; 70: go left</text>
    <text class="ts" x="30" y="300">Each step discards half the remaining nodes.</text>
    <text class="ts" x="920" y="300" text-anchor="end">found in 3 reads</text>
  </svg></div>
  <figcaption><b>Search for 60.</b> Blue is the path taken; green is the node found.</figcaption>
</figure>
```

Tips:
- Child x positions: halve the horizontal offset at every level so siblings never touch. Rows 100px apart.
- The path is `.e.flow` with an arrowhead; the other branches are `.e.plain` (no head) so the path reads at a glance.
- A wide tree (over 15 nodes) becomes grey soup: draw the top 3 levels and say "and so on".
- A trie or file tree uses the same boxes, with the key fragment as the edge label.

### Hash table with chaining (linked structure)

**Use** for buckets, chains, linked lists, free lists. **Not** for a plain array (that is the memory layout pattern).

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 270" role="img" aria-label="A hash table with four buckets. Bucket 0 holds two entries, bucket 1 is empty, bucket 2 holds a chain of three entries which is highlighted as the slow case, and bucket 3 holds one entry.">
    <rect class="n" x="40" y="24" width="100" height="44" rx="10"/><text class="tm c" x="90" y="52">[0]</text>
    <rect class="n" x="40" y="84" width="100" height="44" rx="10"/><text class="tm c" x="90" y="112">[1]</text>
    <rect class="n warn" x="40" y="144" width="100" height="44" rx="10"/><text class="tm c" x="90" y="172">[2]</text>
    <rect class="n" x="40" y="204" width="100" height="44" rx="10"/><text class="tm c" x="90" y="232">[3]</text>
    <path class="e" d="M144 46H176"/>
    <rect class="n" x="180" y="24" width="130" height="44" rx="10"/><text class="tm c" x="245" y="52">17 : v1</text>
    <path class="e" d="M314 46H366"/>
    <rect class="n" x="370" y="24" width="130" height="44" rx="10"/><text class="tm c" x="435" y="52">33 : v2</text>
    <path class="e" d="M144 166H176"/>
    <rect class="n warn" x="180" y="144" width="130" height="44" rx="10"/><text class="tm c" x="245" y="172">06 : v3</text>
    <path class="e" d="M314 166H366"/>
    <rect class="n warn" x="370" y="144" width="130" height="44" rx="10"/><text class="tm c" x="435" y="172">22 : v4</text>
    <path class="e" d="M504 166H556"/>
    <rect class="n warn" x="560" y="144" width="130" height="44" rx="10"/><text class="tm c" x="625" y="172">38 : v5</text>
    <path class="e" d="M144 226H176"/>
    <rect class="n" x="180" y="204" width="130" height="44" rx="10"/><text class="tm c" x="245" y="232">11 : v6</text>
    <text class="ts" x="920" y="172" text-anchor="end">chain of 3: a lookup walks it</text>
    <text class="ts" x="920" y="112" text-anchor="end">empty bucket</text>
  </svg></div>
  <figcaption><b>Chaining.</b> A bucket points to its first entry; each entry points to the next.</figcaption>
</figure>
```

Tips:
- An empty slot is just the bucket box with no arrow. Do not draw an empty node or a "null" box.
- Gap between chain nodes at least 50 so the arrowhead is visible. Right-aligned notes sit past the longest chain.
