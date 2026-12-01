# Pattern: Entity or schema boxes

**Use** to show records, keys and cardinality (design-doc data model). **Not** for every column: list the ones the design touches, and put the full DDL in `pre.code`.

```html
<figure class="fig wide">
  <div class="fig-scroll"><svg viewBox="0 0 960 200" role="img" aria-label="Three tables. One user has many orders, and one order has many order items. The order_items table is new and highlighted.">
    <rect class="n" x="40" y="24" width="240" height="124" rx="10"/><path class="rail" d="M40 62H280"/>
    <text class="t" x="56" y="49">users</text>
    <text class="tm" x="56" y="90">id</text><text class="tk" x="264" y="90" text-anchor="end">primary key</text>
    <text class="tm" x="56" y="114">email</text><text class="tm" x="56" y="138">plan</text>
    <rect class="n" x="360" y="24" width="240" height="124" rx="10"/><path class="rail" d="M360 62H600"/>
    <text class="t" x="376" y="49">orders</text>
    <text class="tm" x="376" y="90">id</text><text class="tk" x="584" y="90" text-anchor="end">primary key</text>
    <text class="tm" x="376" y="114">user_id</text><text class="tk" x="584" y="114" text-anchor="end">foreign key</text>
    <text class="tm" x="376" y="138">total_cents</text>
    <rect class="n flow" x="680" y="24" width="240" height="124" rx="10"/><path class="rail" d="M680 62H920"/>
    <text class="t" x="696" y="49">order_items</text>
    <text class="tm" x="696" y="90">order_id</text><text class="tk" x="904" y="90" text-anchor="end">foreign key</text>
    <text class="tm" x="696" y="114">sku</text><text class="tm" x="696" y="138">qty</text>
    <path class="e" d="M284 86H356"/><text class="tm" x="290" y="78">1</text><text class="tm" x="344" y="78" text-anchor="end">n</text><text class="ts c" x="320" y="108">places</text>
    <path class="e" d="M604 86H676"/><text class="tm" x="610" y="78">1</text><text class="tm" x="664" y="78" text-anchor="end">n</text><text class="ts c" x="640" y="108">holds</text>
    <text class="ts" x="30" y="184">Blue marks the new table.</text>
  </svg></div>
  <figcaption><b>Data model.</b> Only the columns this design reads or writes are shown.</figcaption>
</figure>
```

Tips:
- Header band: the title, then a `.rail` across the box. Fields in `.tm`, 24px apart. Add key roles in `.tk`, right-aligned.
- Cardinality `1` and `n` sit above the line, one at each end; the verb goes below it. Gap of 80 is the minimum.
- Entity name length at most about 14 characters inside a 240-wide box.
