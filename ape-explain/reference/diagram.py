#!/usr/bin/env python3
"""System-diagram generator for ape-explain.

Emits an <svg> string that uses the page's classes (base.css) and the shared icon symbols (icons.svgfrag,
injected by build.py). Draw a system the same way every time:

    user      stick figure              people and callers
    db        one cylinder icon         every database or datastore
    cloud     sketchy cloud             S3, object stores, CDNs, third-party clouds
    pipe      a horizontal pipe         brokers, queues, streams (lanes = partitions or priorities)
    service   rounded rectangle         services and APIs
    worker    rounded rect + clock      async processors, consumers, jobs

Layout: lanes read left to right, column headers say what
each column means, hairline dividers between lanes (no outer frame), dotted connectors with small open
arrowheads, bold = the part this document is about, dashed = optional or downstream, tinted = destination.

Usage:
    from diagram import Diagram
    d = Diagram(960, 360)
    u = d.user(80, 180, "Customer")
    s = d.service(300, 180, 150, 64, "API", "stateless")
    d.link(u.r, s.l, "request")
    print(d.svg("A customer calls the API"))
"""
class Box:
    def __init__(s, cx, cy, w, h):
        s.cx, s.cy, s.w, s.h = cx, cy, w, h
        s.l, s.r = (cx - w / 2, cy), (cx + w / 2, cy)
        s.t, s.b = (cx, cy - h / 2), (cx, cy + h / 2)
        s.bb = (cx, cy + h / 2 + 44)   # just below the label of an icon, so a line can leave without crossing text
    # offset anchors: several flows into one box (reads and writes) leave at different heights or columns
    def l_at(s, dy=0): return (s.cx - s.w / 2, s.cy + dy)
    def r_at(s, dy=0): return (s.cx + s.w / 2, s.cy + dy)
    def t_at(s, dx=0): return (s.cx + dx, s.cy - s.h / 2)
    def b_at(s, dx=0): return (s.cx + dx, s.cy + s.h / 2)

def _esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

class Diagram:
    def __init__(s, w=960, h=400):
        s.w, s.h, s.out = w, h, []

    # ---- primitives ----
    def add(s, x): s.out.append(x)
    def group(s, attrs=""):
        """Wrap everything drawn inside in <g ...>, e.g. for stepper states:
            with d.group('data-at="1 2"'):
                d.db(...)
        """
        d = s
        class _G:
            def __enter__(self): d.add(f"<g {attrs}>")
            def __exit__(self, *a): d.add("</g>")
        return _G()
    def text(s, x, y, t, cls="t", anchor="c", extra=""):
        a = {"c": " c", "l": "", "r": ""}[anchor]
        end = ' text-anchor="end"' if anchor == "r" else ""
        s.add(f'<text class="{cls}{a}" x="{x:.0f}" y="{y:.0f}"{end}{extra}>{_esc(t)}</text>')
    def labels(s, cx, y, label, sub=None, cls="t"):
        s.text(cx, y, label, cls)
        if sub: s.text(cx, y + 18, sub, "ts")

    # ---- components ----
    def user(s, cx, cy, label, sub=None, state=""):
        w, h = 44, 52
        s.add(f'<use href="#i-user" class="ic sk {state}" x="{cx-w/2:.0f}" y="{cy-h/2:.0f}" width="{w}" height="{h}"/>')
        s.labels(cx, cy + h / 2 + 18, label, sub)
        b = Box(cx, cy, 28, 48); b.bb = (cx, cy + h / 2 + 44)   # anchors hug the figure
        return b

    def _icon(s, sym, cx, cy, label, sub, state, size=60, glyph=(38, 47)):
        s.add(f'<use href="#{sym}" class="ic {state}" x="{cx-size/2:.0f}" y="{cy-size/2:.0f}" width="{size}" height="{size}"/>')
        s.labels(cx, cy + size / 2 + 18, label, sub)
        b = Box(cx, cy, glyph[0], glyph[1]); b.bb = (cx, cy + size / 2 + 44)   # anchors hug the glyph, not the cell
        return b
    def db(s, cx, cy, label, sub=None, state=""): return s._icon("i-db", cx, cy, label, sub, state, 60, (40, 48))
    def cloud(s, cx, cy, label, sub=None, state=""): return s._icon("i-cloud", cx, cy, label, sub, state, 68, (58, 40))

    def pipe(s, cx, cy, w, label, sub=None, lanes=1, state="", lane_labels=None, inner_labels=None, label_pos="below"):
        """A horizontal pipe. lanes > 1 stacks pipes (partitions, priorities).
        inner_labels: names written inside each lane (best, since a left label collides with the incoming line).
        label_pos: "below" or "above" the stack, so a connector entering from the other side does not cross it."""
        h, gap, rx = 26, 12, 9
        total = lanes * h + (lanes - 1) * gap
        x0, x1 = cx - w / 2, cx + w / 2
        top = cy - total / 2
        for i in range(lanes):
            y0 = top + i * (h + gap)
            s.add(f'<path class="pipe-body {state}" d="M{x0+rx:.0f} {y0:.0f}H{x1-rx:.0f}A{rx} {h/2:.0f} 0 0 1 {x1-rx:.0f} {y0+h:.0f}H{x0+rx:.0f}Z"/>')
            s.add(f'<ellipse class="pipe-mouth {state}" cx="{x0+rx:.0f}" cy="{y0+h/2:.0f}" rx="{rx}" ry="{h/2:.0f}"/>')
            start = x0 + 34
            if inner_labels:
                s.text(x0 + rx + 10, y0 + h / 2 + 4, inner_labels[i], "ts", anchor="l", extra=' style="font-size:12px"')
                start = x0 + rx + 22 + len(inner_labels[i]) * 7
            n = max(1, int((x1 - 30 - start) // 30))
            for k in range(n):
                x = start + k * ((x1 - 30 - start) / max(n - 1, 1)) if n > 1 else x1 - 30
                s.add(f'<path class="pipe-chev" d="M{x:.0f} {y0+h/2-4:.0f}L{x+5:.0f} {y0+h/2:.0f}L{x:.0f} {y0+h/2+4:.0f}"/>')
            if lane_labels:
                s.text(x0 - 10, y0 + h / 2 + 5, lane_labels[i], "ts", anchor="r")
        if label_pos == "above": s.labels(cx, cy - total / 2 - 26, label, sub)
        else: s.labels(cx, cy + total / 2 + 20, label, sub)
        b = Box(cx, cy, w, total)
        b.lane = lambda i: top + i * (h + gap) + h / 2
        return b

    def service(s, cx, cy, w, h, label, sub=None, state="", style=""):
        """Rounded rectangle. style: '' | 'bold' (the part this page is about) | 'dashed' (optional or downstream)."""
        cls = f"n {state}".strip()
        if style == "dashed": cls = "n gone" if not state else f"n {state} dashed"
        extra = ' style="stroke-width:2.4"' if style == "bold" else (' style="stroke-dasharray:5 4"' if style == "dashed" else "")
        s.add(f'<rect class="{cls}" x="{cx-w/2:.0f}" y="{cy-h/2:.0f}" width="{w}" height="{h}" rx="12"{extra}/>')
        if sub:
            s.text(cx, cy - 2, label, "t"); s.text(cx, cy + 17, sub, "ts")
        else:
            s.text(cx, cy + 5, label, "t")
        return Box(cx, cy, w, h)

    def worker(s, cx, cy, w, h, label, sub=None, state=""):
        """Async processor: a rounded rectangle with a clock mark and two offset outlines behind it (many consumers)."""
        for d in (10, 5):
            s.add(f'<rect class="n {state}" x="{cx-w/2+d:.0f}" y="{cy-h/2-d:.0f}" width="{w}" height="{h}" rx="12" style="opacity:.55"/>')
        s.add(f'<rect class="n {state}" x="{cx-w/2:.0f}" y="{cy-h/2:.0f}" width="{w}" height="{h}" rx="12"/>')
        s.add(f'<use href="#i-async" class="ic sk {state}" x="{cx-w/2+10:.0f}" y="{cy-h/2+9:.0f}" width="16" height="16"/>')
        if sub:
            s.text(cx + 6, cy + 1, label, "t"); s.text(cx + 6, cy + 20, sub, "ts")
        else:
            s.text(cx + 6, cy + 6, label, "t")
        b = Box(cx, cy, w, h)
        b.r_out = (cx + w / 2 + 10, cy)     # leave from here so a line does not cut across the offset outlines
        b.t_out = (cx, cy - h / 2 - 10)
        return b

    # ---- connectors ----
    def link(s, a, b, verb=None, kind="", dotted=False, both=False, via="h", dy=-9, arrow=True, ymid=None, xmid=None):
        """Connector from point a=(x,y) to b=(x,y). Straight if aligned, otherwise one orthogonal elbow.
        via: 'h' (across, step, across), 'v' (down, across, down), 'vh' (vertical then across), 'hv' (across then vertical),
        'vhv' (up/down, across, up/down at height ymid: routes around boxes), 'hvh' (like 'h' but steps at xmid).
        Leave a box from the side that faces the target so lines never cross a label or another box.
        dy moves the verb (negative = above the line). Use it when two edges share a row. arrow=False draws a plain
        association line. Use box.l_at(dy), r_at(dy), t_at(dx), b_at(dx) for several flows into one box."""
        (x1, y1), (x2, y2) = a, b
        if abs(y1 - y2) < 1 or abs(x1 - x2) < 1:
            d = f"M{x1:.0f} {y1:.0f}L{x2-1:.0f} {y2:.0f}" if abs(y1 - y2) < 1 else f"M{x1:.0f} {y1:.0f}L{x2:.0f} {y2-1:.0f}"
            lx, ly = (x1 + x2) / 2, (y1 + y2) / 2
        elif via == "h":
            mx = (x1 + x2) / 2
            d = f"M{x1:.0f} {y1:.0f}H{mx:.0f}V{y2:.0f}H{x2-1:.0f}"; lx, ly = mx, y2
        elif via == "vh":      # up or down first, then across (leave a box's top or bottom, enter another's side)
            d = f"M{x1:.0f} {y1:.0f}V{y2:.0f}H{x2-1:.0f}"; lx, ly = (x1 + x2) / 2, y2
        elif via == "vhv":     # up/down, across, up/down: a three-segment route around other boxes (set ymid)
            my = ymid if ymid is not None else (y1 + y2) / 2
            d = f"M{x1:.0f} {y1:.0f}V{my:.0f}H{x2:.0f}V{y2-1:.0f}"; lx, ly = (x1 + x2) / 2, my
        elif via == "hvh":     # across, up/down, across (the default shape for via="h", with xmid to choose where it steps)
            mx = xmid if xmid is not None else (x1 + x2) / 2
            d = f"M{x1:.0f} {y1:.0f}H{mx:.0f}V{y2:.0f}H{x2-1:.0f}"; lx, ly = mx, y2
        elif via == "hv":      # across first, then up or down into a box's top or bottom
            d = f"M{x1:.0f} {y1:.0f}H{x2:.0f}V{y2-1:.0f}"; lx, ly = (x1 + x2) / 2, y1
        else:
            my = (y1 + y2) / 2
            d = f"M{x1:.0f} {y1:.0f}V{my:.0f}H{x2:.0f}V{y2-1:.0f}"; lx, ly = (x1 + x2) / 2, my
        cls = " ".join(x for x in ["e", kind, "dot" if dotted else "", "both" if both else "", "" if arrow else "plain"] if x)
        s.add(f'<path class="{cls}" d="{d}"/>')
        if verb: s.text(lx, ly + dy, verb, "ts")

    # ---- layout furniture ----
    def header(s, x, name, sub=None, anchor="c", y=34):
        s.text(x, y, name, "t", anchor="c" if anchor == "c" else "l")
        if sub: s.text(x, y + 18, sub, "ts", anchor="c" if anchor == "c" else "l")
    def divider(s, y, x1=40, x2=None): s.add(f'<path class="hair" d="M{x1} {y}H{(x2 or s.w-40)}"/>')
    def boundary(s, x, y, w, h, label=None):
        s.add(f'<rect class="bnd" x="{x}" y="{y}" width="{w}" height="{h}" rx="16"/>')
        if label: s.text(x + 16, y + 24, label, "ts", anchor="l")
    def legend(s, y, items, x=40):
        """items: (state, label), state in '', flow, ok, warn, fault, gone."""
        for state, label in items:
            s.add(f'<rect class="n {state}" x="{x}" y="{y-10}" width="18" height="12" rx="3"/>')
            s.text(x + 26, y, label, "ts", anchor="l"); x += 26 + len(label) * 7 + 26

    def svg(s, aria):
        return f'<svg viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{_esc(aria)}">' + "".join(s.out) + "</svg>"

if __name__ == "__main__":
    d = Diagram(960, 420)
    for x, n, sub in ((90, "caller", "who"), (250, "edge", "where it lands"), (420, "service", "what runs"),
                      (590, "broker", "what waits"), (760, "worker", "what runs later"), (905, "store", "what remains")):
        d.header(x, n, sub)
    u = d.user(90, 190, "Customer", "browser")
    cdn = d.cloud(250, 92, "CDN", "static files"); s3 = d.cloud(250, 290, "S3", "uploads")
    api = d.service(420, 190, 120, 66, "API", "stateless", state="flow", style="bold")
    q = d.pipe(590, 190, 110, "Events", "3 priority lanes", lanes=3)
    w = d.worker(760, 190, 100, 56, "Sender", "async")
    db = d.db(905, 190, "Postgres", "ledger")
    d.link(u.t, cdn.l, "GET", dotted=True, via="vh"); d.link(u.bb, s3.l, "upload", dotted=True, via="vh")
    d.link(u.r, api.l, "POST", dy=18)
    d.link(api.r, q.l, "publish", kind="flow"); d.link(q.r, w.l, "pull", kind="flow"); d.link(w.r_out, db.l, "write", kind="ok")
    d.divider(392); d.legend(412, [("flow", "the part this page is about"), ("", "existing")])
    print(d.svg("A customer reaches a CDN and an API. The API publishes events to a three-lane broker. A sender pulls them and writes to a database. Uploads go to S3."))
