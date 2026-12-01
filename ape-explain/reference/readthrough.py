#!/usr/bin/env python3
"""Cold read: print what a reader gets WITHOUT clicking anything, in page order, as plain text.
usage: python3 -I readthrough.py page.html > read.txt

How things are shown, so a reader of this text can tell markup from prose:
  ## / ###            section and sub-section headings
  [FIGURE: ...]       a figure: its description, then every label drawn in it
  a | b | c           one table row
  [assumption]        a tag, chip or TBD marker attached to the sentence before it
  (good) (ok) (bad)   the rating glyph of an options-matrix cell
  Watch: / Try:       the cue line before a stepper or live figure
  Step 1: ...         the visible step list of a stepper
  code is kept verbatim, indented by four spaces"""
import re, sys
from html.parser import HTMLParser

BLOCK = {"p","li","h1","h2","h3","h4","figcaption","div","section","dt","tr","blockquote","summary","details",
         "header","main","ul","ol","dl","table","figure","nav","cite"}
VOID = {"meta","link","br","img","hr","input","path","rect","circle","line","ellipse","polyline","polygon","use","stop","source"}
TAGGED = {"model", "tbd", "chip"}

class Read(HTMLParser):
    def __init__(s):
        super().__init__(); s.out = []; s.stack = []; s.skip = 0; s.svg = None; s.pre = 0; s.cap = 0; s.step = 0
    def w(s, t): s.out.append(t)
    def handle_starttag(s, t, attrs):
        a = dict(attrs); cls = (a.get("class") or "").split()
        if t == "br": s.w("\n")
        if t in VOID and not (t == "use"): return
        hide = t in ("script", "style", "head", "button", "defs") or (t == "nav" and "contents" in cls)
        entry = {"t": t, "hide": hide, "close": "", "fact": "fact" in cls}
        s.stack.append(entry); s.skip += hide
        if s.skip: return
        if t == "svg":
            if a.get("aria-hidden") == "true" or a.get("width") == "0": entry["hide"] = True; s.skip += 1; return
            if s.svg is None: s.svg = {"aria": a.get("aria-label", ""), "labels": [], "depth": len(s.stack)}
            return
        if s.svg is not None: return
        if t in BLOCK and not (t == "div" and s.stack[-2:-1] and s.stack[-2]["t"] == "dl"): s.w("\n")
        if t == "h1": s.w("# ")
        elif t == "h2": s.w("\n## ")
        elif t in ("h3", "h4"): s.w("### ")
        elif t == "pre": s.pre += 1; s.w("\n")
        elif t in ("td", "th"):
            if a.get("data-v"): s.w("(%s) " % a["data-v"])
        elif t == "ol" and "cap" in cls: s.cap += 1; s.step = 0; entry["cap"] = True
        elif t == "dt": entry["close"] = ": "
        elif t == "b" and s.stack[-2:-1] and s.stack[-2].get("fact"): entry["close"] = ": "
        elif t == "li" and s.cap: s.step += 1; s.w("Step %d: " % s.step)
        elif t == "p" and "cue" in cls: s.w("%s: " % a.get("data-l", "Watch"))
        elif t == "p" and "missing" in cls: s.w("[not stated] ")
        elif t == "p" and "ans" in cls: s.w("(answer, hidden until opened) ")
        elif t == "strong" and s.cap: entry["close"] = " "
        if TAGGED & set(cls) and t == "span": s.w(" ["); entry["close"] = "]"
    def handle_endtag(s, t):
        if not any(e["t"] == t for e in s.stack): return
        while s.stack:
            e = s.stack.pop()
            if e["hide"]: s.skip -= 1
            elif not s.skip:
                if s.svg is not None and e["t"] == "svg" and len(s.stack) + 1 == s.svg["depth"]:
                    labels = list(dict.fromkeys(l for l in s.svg["labels"] if l))
                    s.w("\n[FIGURE: %s%s]\n" % (s.svg["aria"], (" Labels: " + " | ".join(labels)) if labels else ""))
                    s.svg = None
                elif s.svg is None:
                    if e["close"]: s.w(e["close"])
                    if e["t"] == "pre": s.pre -= 1; s.w("\n")
                    if e.get("cap"): s.cap -= 1
                    if e["t"] in ("td", "th"): s.w(" | ")
                    if e["t"] in BLOCK and e["t"] != "dt": s.w("\n")
            if e["t"] == t: break
    def handle_data(s, d):
        if s.skip: return
        if s.svg is not None:
            d = re.sub(r"\s+", " ", d).strip()
            if d: s.svg["labels"].append(d)
            return
        if s.pre: s.w("".join("    " + ln + "\n" for ln in d.split("\n")).rstrip("\n") if "\n" in d else d)
        else: s.w(re.sub(r"\s+", " ", d))

def render(html):
    p = Read(); p.feed(html)
    text = "".join(p.out)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r" \|\s*\n", "\n", text)              # no trailing separator on a table row
    text = re.sub(r"\n[ \t]+(?! {3})", "\n", text)        # trim stray indents, keep code's four spaces
    text = re.sub(r" +([\].,;:])", r"\1", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    import html as _h
    sys.stdout.write(_h.unescape(render(open(sys.argv[1]).read())))
