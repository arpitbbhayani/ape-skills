#!/usr/bin/env python3
"""Check a page's numbers against its claim ledger.
usage: python3 numcheck.py page.html [page.ledger.md]

The ledger is the Markdown table from claim-ledger.md, saved next to the source as <name>.ledger.md:
    | claim | value | where it comes from | status |
Fails when:
  - a number a reader can see is not in the `value` column of any row that is not `dropped`;
  - a number appears only in `dropped` rows but is on the page;
  - a number carries a unit on the page that no ledger row gives it (30 minutes on the page, 30 s in the ledger).
Warns when a number on the page is in both a kept and a dropped row: the check cannot tell which claim it is.

What counts as a page number: digits in visible text and figure labels. A single digit counts only when it
has a unit (3 days, 6x, 4 %), a decimal (6.0), or sits in the fact strip. Not counted: <code>, <pre>,
<script>, <style>, the Sources section, anything inside an element with data-nocheck (axis ticks, scale
marks), numbers glued to a letter (p99, v2, S3, 2xx), and references (section 6.1, Table 3, step 2, page 14).
Clock times (9:16) and ISO dates (2026-12-01) are one number each. Numbers written as words are not seen."""
import re, sys
from html.parser import HTMLParser

NUM = re.compile(r"(?<![A-Za-z\d.,:\-])(?:\d{4}-\d{2}-\d{2}|\d(?:[\d,]*\d)?(?:\.\d+)?(?::\d\d)*)(?!\d)")
REF = re.compile(r"(?:sections?|sec\.|tables?|figures?|fig\.|steps?|pages?|p\.|rows?|chapters?|lines?|items?|notes?|appendix|§|#)\s*$", re.I)
UNITS = {
    "%": "%", "percent": "%", "x": "x", "×": "x", "times": "x",
    "ms": "ms", "millisecond": "ms", "milliseconds": "ms", "µs": "us", "us": "us", "ns": "ns",
    "s": "s", "sec": "s", "secs": "s", "second": "s", "seconds": "s",
    "min": "min", "mins": "min", "minute": "min", "minutes": "min",
    "h": "h", "hr": "h", "hrs": "h", "hour": "h", "hours": "h",
    "day": "d", "days": "d", "d": "d", "week": "wk", "weeks": "wk", "month": "mo", "months": "mo", "year": "yr", "years": "yr",
    "b": "b", "bit": "bit", "bits": "bit", "byte": "byte", "bytes": "byte",
    "kb": "kb", "mb": "mb", "gb": "gb", "tb": "tb", "pb": "pb", "kib": "kib", "mib": "mib", "gib": "gib",
    "mbps": "mbps", "gbps": "gbps", "kbps": "kbps", "qps": "qps", "rps": "rps", "tps": "tps", "hz": "hz",
    "k": "k", "m": "m", "bn": "bn", "million": "million", "billion": "billion", "thousand": "thousand",
    "px": "px", "rem": "rem", "am": "am", "pm": "pm",
}
UNIT_AFTER = re.compile(r"^\s?([%×]|[A-Za-zµ]+)")
VOID = {"meta","link","br","img","hr","input","path","rect","circle","line","ellipse","polyline","polygon","use","stop","source"}

def norm(tok):
    t = tok.replace(",", "").rstrip(".")
    if ":" in t or "-" in t: return t                 # a clock time or ISO date is compared as written
    if "." in t: t = t.rstrip("0").rstrip(".")
    if "." in t: return ("0" + t.lstrip("0")) if t.lstrip("0").startswith(".") else t.lstrip("0")
    return t.lstrip("0") or "0"

def _unit(text, end):
    m = UNIT_AFTER.match(text[end:end + 14])
    return UNITS.get(m.group(1).lower()) if m else None

def _plural(text, end):
    """A bare glued "s" is a plural as often as seconds ("only 1s", "the 404s"): count the number, claim no unit."""
    return text[end:end + 1] == "s" and not text[end + 1:end + 2].isalpha()

def tokens(text):
    """Yield (match, unit or None) for every number. A number glued to letters counts only if they are a unit (10x, 5k, 40ms)."""
    for m in NUM.finditer(text):
        unit = None if _plural(text, m.end()) else _unit(text, m.end())
        if text[m.end():m.end() + 1].isalpha() and not unit and not _plural(text, m.end()): continue      # 2xx, 3rd, 1e9
        yield m, unit

def scan(text, fact=False):
    """Yield (number, unit or None, context) for every countable number in text."""
    for m, unit in tokens(text):
        raw = m.group(0)
        if REF.search(text[max(0, m.start() - 12):m.start()]): continue
        if len(raw) == 1 and not unit and not fact: continue
        ctx = re.sub(r"\s+", " ", text[max(0, m.start() - 30): m.end() + 30]).strip()
        yield norm(raw), unit, ctx

class _Text(HTMLParser):
    """Visible text chunks, skipping exempt regions; remembers which chunks sit in the fact strip."""
    def __init__(s):
        super().__init__(); s.stack = []; s.skip = 0; s.fact = 0; s.chunks = []
    def handle_starttag(s, t, attrs):
        if t in VOID: return
        a = dict(attrs)
        ex = (t in ("code", "pre", "script", "style", "title") or "data-nocheck" in a
              or (t == "section" and a.get("id") == "sources"))
        fact = "fact" in (a.get("class") or "").split()
        s.stack.append((t, ex, fact)); s.skip += ex; s.fact += fact
    def handle_endtag(s, t):
        if not any(tt == t for tt, _, _ in s.stack): return
        while s.stack:
            tt, ex, fact = s.stack.pop(); s.skip -= ex; s.fact -= fact
            if tt == t: break
    def handle_data(s, d):
        if not s.skip and d.strip(): s.chunks.append((d, s.fact > 0))

def page_numbers(html):
    """{number: {"ctx": first context, "units": set of units it carries on the page}}"""
    p = _Text(); p.feed(html)
    found = {}
    for chunk, fact in p.chunks:
        for n, unit, ctx in scan(chunk, fact):
            e = found.setdefault(n, {"ctx": ctx, "units": set(), "unit_ctx": {}})
            if unit: e["units"].add(unit); e["unit_ctx"].setdefault(unit, ctx)
    return found

def ledger_numbers(text):
    """Return (kept, dropped): {number: set of units}. Reads the `value` column when the table has one."""
    kept, dropped, col = {}, {}, None
    for line in text.splitlines():
        if not line.lstrip().startswith("|") or re.match(r"^\s*\|[\s:|-]+\|\s*$", line): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        low = [c.lower() for c in cells]
        if "value" in low and ("status" in low or "claim" in low): col = low.index("value"); continue
        status = low[-1] if low else ""
        src = cells[col] if col is not None and col < len(cells) else " | ".join(cells)
        bucket = dropped if status.startswith("dropped") else kept
        for m, unit in tokens(src):
            bucket.setdefault(norm(m.group(0)), set()).update(filter(None, [unit]))
    return kept, dropped

def check(html, ledger_text):
    """Return (errors, warnings): lists of strings."""
    page = page_numbers(html)
    kept, dropped = ledger_numbers(ledger_text)
    errors, warnings = [], []
    for n, e in sorted(page.items()):
        if n in kept:
            lu = kept[n]
            for u in sorted(e["units"] - lu) if lu else []:
                errors.append("number %s has the unit '%s' on the page but only %s in the ledger: ...%s..." % (n, u, ", ".join("'%s'" % x for x in sorted(lu)), e["unit_ctx"][u]))
            if n in dropped:
                warnings.append("number %s is in a kept row and a dropped row; make sure the page shows the kept claim: ...%s..." % (n, e["ctx"]))
        elif n in dropped:
            errors.append("number %s is marked dropped in the ledger but is on the page: ...%s..." % (n, e["ctx"]))
        else:
            errors.append("number %s is on the page but not in the ledger's value column: ...%s..." % (n, e["ctx"]))
    return errors, warnings

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    html = open(sys.argv[1]).read()
    led = sys.argv[2] if len(sys.argv) > 2 else re.sub(r"(\.src)?\.html$", "", sys.argv[1]) + ".ledger.md"
    try: text = open(led).read()
    except OSError: sys.exit("numcheck: no ledger at %s (the page has %d distinct numbers)" % (led, len(page_numbers(html))))
    errors, warnings = check(html, text)
    for w in warnings: print("warn:", w)
    for e in errors: print(e)
    if errors: sys.exit(1)
    print("numbers OK: %d on the page, all in the ledger" % len(page_numbers(html)))
