#!/usr/bin/env python3
"""Chart generator for ape-explain. Emits a static <svg> string that uses the page's classes (base.css),
so every value is real text in the HTML: checkable by numcheck.py, readable in print, editable in review.

    from chart import bars, dots, line
    print(bars([("Full scan", 84), ("Disk index", 61), ("In-process map", 9)],
               unit="ms", highlight="In-process map",
               aria="p99 latency in ms: full scan 84, disk index 61, in-process map 9."))

Pick the chart from the question the reader is asking:
    bars   how big is each thing? Magnitudes that start at zero. Sorted, largest first.
    dots   how far apart are values that sit close together, far from zero (BLEU 23.7 to 28.4)?
           The axis does not start at zero and says so; position, not length, carries the value.
    line   how does one thing change along an ordered axis (time, size, load)? One to four series.

Rules the generator keeps for you: every value is printed, the scale is computed from the data, tick labels
sit in a data-nocheck group (they are scale marks, not claims), the highlighted item is tinted `flow`.
Rules it cannot keep: pass real numbers from the claim ledger, name the unit, and write an `aria` sentence
that states the finding with its numbers. Wrap the result in figure.fig > .fig-scroll with a figcaption."""
import math

W = 960

def _esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def _fmt(v):
    if isinstance(v, str): return v
    if float(v).is_integer(): return f"{int(v):,}"
    return f"{v:,.4g}" if abs(v) < 1000 else f"{v:,.0f}"

def _ticks(lo, hi, n=5):
    """Round tick values covering lo..hi."""
    span = (hi - lo) or abs(hi) or 1
    raw = span / n
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    start = math.floor(lo / step) * step
    out, v = [], start
    while v <= hi + step * 1e-9:
        out.append(round(v, 10)); v += step
    if out[-1] < hi - step * 1e-9: out.append(round(out[-1] + step, 10))
    return out

def _open(h, aria):
    if not aria: raise ValueError("aria is required: one sentence that states the finding, with its numbers")
    return [f'<svg viewBox="0 0 {W} {h}" role="img" aria-label="{_esc(aria)}">']

def _unit(u): return f" {u}" if u else ""

def bars(items, unit="", highlight=None, aria="", sort=True, label_w=200, row=46):
    """Horizontal bars from zero. items: [(label, value)]. highlight: a label, or a list of labels."""
    if any(v < 0 for _, v in items): raise ValueError("bars() is for magnitudes from zero; use dots() for signed or offset values")
    hl = {highlight} if isinstance(highlight, str) else set(highlight or [])
    rows = sorted(items, key=lambda x: -x[1]) if sort else list(items)
    ticks = _ticks(0, max(v for _, v in rows), 4)
    x0, x1 = label_w, W - 110
    sx = lambda v: x0 + (x1 - x0) * v / ticks[-1]
    base = 14 + row * len(rows) + 6
    o = _open(base + 40, aria)
    o.append(f'<path class="rail" d="M{x0} 14V{base}"/><path class="rail" d="M{x0 - 4} {base}H{x1 + 20}"/>')
    o.append('<g data-nocheck="">')
    for t in ticks:
        x = sx(t)
        o.append(f'<path class="rail" d="M{x:.0f} {base}V{base + 6}"/><text class="tm c" x="{x:.0f}" y="{base + 24}">{_fmt(t)}{_unit(unit) if t == ticks[-1] else ""}</text>')
    o.append('</g>')
    for i, (label, v) in enumerate(rows):
        y = 26 + i * row; on = label in hl
        o.append(f'<text class="t r" x="{x0 - 12}" y="{y + 20}" text-anchor="end">{_esc(label)}</text>')
        o.append(f'<rect class="n{" flow" if on else ""}" x="{x0}" y="{y}" width="{max(sx(v) - x0, 2):.0f}" height="30" rx="4"/>')
        o.append(f'<text class="tm{" tb" if on else ""}" x="{sx(v) + 10:.0f}" y="{y + 20}">{_fmt(v)}</text>')
    return "".join(o) + "</svg>"

def dots(items, unit="", highlight=None, aria="", sort=True, lo=None, hi=None, label_w=240, row=40):
    """Dot plot on an axis that need not start at zero. items: [(label, value)] or [(label, value, note)].
    Use when values are close together and far from zero. The axis break is drawn, so nobody reads length."""
    hl = {highlight} if isinstance(highlight, str) else set(highlight or [])
    rows = [tuple(r) + ("",) * (3 - len(r)) for r in items]
    if sort: rows.sort(key=lambda r: -r[1])
    vals = [r[1] for r in rows]
    pad = (max(vals) - min(vals)) * 0.08 or 1
    ticks = _ticks(min(vals) - pad if lo is None else lo, max(vals) + pad if hi is None else hi, 5)
    x0, x1 = label_w, W - 150
    sx = lambda v: x0 + 30 + (x1 - x0 - 30) * (v - ticks[0]) / (ticks[-1] - ticks[0])
    base = 14 + row * len(rows) + 6
    o = _open(base + 40, aria)
    broken = ticks[0] > 0
    o.append(f'<path class="rail" d="M{x0} {base}H{x0 + 8}{"m4 -6l6 12m2 -12l6 12m4 -6" if broken else ""}H{x1 + 20}"/>')
    o.append('<g data-nocheck="">')
    if broken: o.append(f'<text class="tm c" x="{x0}" y="{base + 24}">0</text>')
    for t in ticks:
        x = sx(t)
        o.append(f'<path class="rail" d="M{x:.0f} {base}V{base + 6}"/><text class="tm c" x="{x:.0f}" y="{base + 24}">{_fmt(t)}{_unit(unit) if t == ticks[-1] else ""}</text>')
    o.append('</g>')
    for i, (label, v, note) in enumerate(rows):
        y = 34 + i * row; on = label in hl
        o.append(f'<text class="t r" x="{x0 - 12}" y="{y + 5}" text-anchor="end">{_esc(label)}</text>')
        o.append(f'<path class="rail" d="M{x0 + 30} {y}H{sx(v) - 9:.0f}"/>')
        o.append(f'<circle class="n{" flow" if on else ""}" cx="{sx(v):.0f}" cy="{y}" r="7"/>')
        o.append(f'<text class="tm{" tb" if on else ""}" x="{sx(v) + 14:.0f}" y="{y + 5}">{_fmt(v)}</text>')
        if note: o.append(f'<text class="ts" x="{sx(v) + 14 + len(_fmt(v)) * 8.4 + 10:.0f}" y="{y + 5}">{_esc(note)}</text>')
    return "".join(o) + "</svg>"

def line(series, x_label="", unit="", highlight=None, aria="", h=320, zero=True, label_points="ends"):
    """Line chart. series: {name: [(x, y), ...]}; x is numeric, or any labels if every series shares them.
    label_points: "ends" prints the first and last value of each series, "all" prints every value.
    zero=False lets the y axis start near the data; the break is drawn."""
    names = list(series)
    if not 1 <= len(names) <= 4: raise ValueError("line() draws one to four series; more than that is a table")
    xs_all = [p[0] for n in names for p in series[n]]
    numeric = all(isinstance(x, (int, float)) for x in xs_all)
    cats = None if numeric else list(dict.fromkeys(xs_all))
    ys = [p[1] for n in names for p in series[n]]
    yt = _ticks(0 if zero else min(ys), max(ys), 4)
    left, right, top, base = 70, W - 190, 20, h - 50
    if numeric:
        xt = _ticks(min(xs_all), max(xs_all), 6)
        sx = lambda x: left + (right - left) * (x - xt[0]) / (xt[-1] - xt[0])
    else:
        xt = cats
        sx = lambda x: left + (right - left) * (cats.index(x) + 0.5) / len(cats)
    sy = lambda y: base - (base - top) * (y - yt[0]) / (yt[-1] - yt[0])
    o = _open(h, aria)
    broken = yt[0] > 0
    o.append(f'<path class="rail" d="M{left} {top}V{base - 22 if broken else base}{"m-6 4l12 6m-12 2l12 6m-6 4" if broken else ""}V{base}H{right}"/>')
    o.append('<g data-nocheck="">')
    for t in yt:
        o.append(f'<path class="rail" d="M{left - 6} {sy(t):.0f}H{left}"/><text class="tm" x="{left - 12}" y="{sy(t) + 4:.0f}" text-anchor="end">{_fmt(t)}</text>')
    for t in xt:
        o.append(f'<path class="rail" d="M{sx(t):.0f} {base}V{base + 6}"/><text class="tm c" x="{sx(t):.0f}" y="{base + 24}">{_esc(_fmt(t))}</text>')
    o.append('</g>')
    if unit: o.append(f'<text class="ts" x="{left}" y="{top - 6}">{_esc(unit)}</text>')
    if x_label: o.append(f'<text class="ts" x="{right}" y="{base + 44}" text-anchor="end">{_esc(x_label)}</text>')
    dash = ["", "6 5", "2 4", "10 4 2 4"]                      # state in shape, not colour alone
    hl = highlight if highlight in names else (names[0] if len(names) == 1 else None)
    last_y = []
    for i, n in enumerate(names):
        pts = series[n]; on = n == hl
        d = "M" + "L".join(f"{sx(x):.1f} {sy(y):.1f}" for x, y in pts)
        da = ' stroke-dasharray="%s"' % dash[i] if dash[i] else ""
        o.append(f'<path class="e plain{" flow" if on else ""}" d="{d}"{da}/>')
        for j, (x, y) in enumerate(pts):
            o.append(f'<circle class="pkt{"" if on else " mute"}" cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="3.5"/>')
            if label_points == "all" or j == 0:
                # a first-point label goes below its point when a higher series starts within reach above it
                crowded = j == 0 and any(0 < sy(y) - sy(series[m][0][1]) < 30 for m in names if m != n)
                o.append(f'<text class="tm{" tb" if on else ""} c" x="{sx(x):.1f}" y="{sy(y) + (20 if crowded else -10):.1f}">{_fmt(y)}</text>')
        ex, ey = pts[-1]; ly = sy(ey) + 4
        for py in last_y:                                       # keep end labels from colliding
            if abs(ly - py) < 30: ly = py + 30 if ly >= py else py - 30
        last_y.append(ly)
        o.append(f'<text class="t{" tb" if on else ""}" x="{right + 12}" y="{ly:.0f}">{_esc(n)}</text>')
        if label_points != "all":
            o.append(f'<text class="tm{" tb" if on else ""}" x="{right + 12}" y="{ly + 17:.0f}">{_fmt(ey)}</text>')
    return "".join(o) + "</svg>"

if __name__ == "__main__":
    print(bars([("Full scan", 84), ("Disk index", 61), ("Remote cache", 47), ("Local cache", 22), ("In-process map", 9)],
               unit="ms", highlight="In-process map", aria="Illustrative p99 latency in ms, largest first: 84, 61, 47, 22 and 9."))
    print(dots([("Model A", 28.4, "big"), ("Model B", 26.36), ("Model C", 25.16), ("Model D", 23.75)],
               unit="BLEU", highlight="Model A", aria="Illustrative scores between 23.75 and 28.4 on an axis that does not start at zero."))
    print(line({"cached": [(1, 12), (2, 14), (4, 15), (8, 19)], "uncached": [(1, 40), (2, 78), (4, 160), (8, 310)]},
               x_label="concurrent clients", unit="ms", highlight="cached",
               aria="Illustrative latency against concurrency: cached rises from 12 to 19 ms, uncached from 40 to 310 ms."))
