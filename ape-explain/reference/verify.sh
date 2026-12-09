#!/usr/bin/env bash
# usage: verify.sh page.html [explainer|postmortem|paper|article|pr|design|sysdesign]
# Checks a built ape-explain page. If <page>.ledger.md sits next to it, every number on the page is checked against it.
# The type comes from the argument, else from <meta name="ape-type">,
# else it is guessed from the markup. Hard failures (exit 1) are quality and honesty only; shape is advisory.
set -u
f="${1:?usage: verify.sh page.html [explainer|postmortem|paper|article|pr|design|sysdesign]}"
ref="$(cd "$(dirname "$0")" && pwd)"
python3 -I - "$f" "${2:-auto}" "$ref" <<'PY'
import glob, os, re, sys
from html.parser import HTMLParser
html = open(sys.argv[1]).read()
kind, ref = sys.argv[2], sys.argv[3]
TYPES = ("explainer", "postmortem", "paper", "article", "pr", "design", "sysdesign")
bad = []
def need(c, m):
    if not c: bad.append(m)

if kind == "auto":
    m = re.search(r'<meta name="ape-type" content="([^"]*)"', html)
    if m: kind = m.group(1).strip().lower()
    else: kind = "design" if 'class="docmeta"' in html else ("pr" if 'class="files"' in html else "explainer")
if kind not in TYPES:
    sys.exit("unknown type %r: use one of %s" % (kind, ", ".join(TYPES)))
LONG = kind in ("design", "sysdesign")          # documents a reviewer works through, allowed to run longer
limit = 6500 if LONG else 4500

text_only = re.sub(r"<(style|script).*?</\1>", "", html, flags=re.S)
need("{{" not in html, "leftover {{ placeholder")
need(html.count("<h1") == 1, "exactly one <h1> required, found %d" % html.count("<h1"))
need("<title>" in html and "{{" not in html.split("<title>")[1].split("</title>")[0], "title missing")
need('id="sources"' in html, "sources section missing")

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack=[]; s.svgs=0; s.svg_noalt=0; s.figs=0; s.figs_nocap=0
        s.fig_stack=[]; s.refs=set(); s.targets=set(); s.ids=[]
        s.hex=[]
    VOID={"meta","link","br","img","hr","input","path","rect","circle","line","ellipse","polyline","polygon","use","stop","source"}
    def handle_starttag(s,t,a):
        a=dict(a)
        if "id" in a: s.ids.append(a["id"])
        if t=="svg" and "viewbox" in a:
            s.svgs+=1
            if not (a.get("role")=="img" and a.get("aria-label")) and a.get("aria-hidden")!="true": s.svg_noalt+=1
        if t=="figure":
            s.figs+=1; s.fig_stack.append({"cap":False})
        if t=="figcaption" and s.fig_stack: s.fig_stack[-1]["cap"]=True
        if "data-ref" in a:
            for r in a["data-ref"].split():
                (s.refs if "ref" in (a.get("class") or "").split() else s.targets).add(r)
        if re.search(r"#[0-9a-fA-F]{3,8}\b", (a.get("style") or "") + (a.get("fill") or "") + (a.get("stroke") or "")):
            s.hex.append(t)
        if t not in s.VOID: s.stack.append(t)
    def handle_endtag(s,t):
        if t=="figure" and s.fig_stack:
            f=s.fig_stack.pop()
            if not f["cap"]: s.figs_nocap+=1
        if t in s.stack:
            while s.stack and s.stack.pop()!=t: pass
p=P(); p.feed(html)
# ---- hard failures: quality and honesty. These never depend on page shape or visual style. ----
need(p.svg_noalt==0, "%d svg without role=img + aria-label" % p.svg_noalt)
need(p.figs_nocap==0, "%d figure without figcaption" % p.figs_nocap)
need(not (p.refs-p.targets), "ref terms with no drawing target: %s" % sorted(p.refs-p.targets))
dup={i for i in p.ids if p.ids.count(i)>1}
need(not dup, "duplicate ids: %s" % sorted(dup))
need('@font-face' in html, "fonts not embedded: build with build.py")
_ids=set(re.findall(r'\bid="([^"]+)"', html))
_dead=sorted({h for h in re.findall(r'<a\b[^>]*href="#([^"]+)"', html) if h not in _ids})
need(not _dead, "links to ids that are not on the page: %s" % ", ".join("#"+d for d in _dead[:6]))
def has(cls): return len(re.findall(r'class="(?:[^"]* )?%s(?: [^"]*)?"' % re.escape(cls), html))
need(not has("tbd"), "inline .tbd chip: leave the slot blank or say \"not decided\"")
need(not re.search(r"\bTBD\b", re.sub(r"<(script|style)\b.*?</\1>","",html,flags=re.S)), "the placeholder TBD is on the page: leave the slot blank or say \"not decided\"")
steppers=len(re.findall(r'<figure[^>]*class="[^"]*\bstepper\b', html))
live=has("live")
# Words a reader reads as prose: body text, tables, captions and hidden answers. Not counted: figure labels, the page <head>, buttons.
prose=re.sub(r"<(svg|head|button)\b.*?</\1>","",text_only,flags=re.S)
words=len(re.sub(r"<[^>]+>"," ",prose).split())
print("type: %s  figures: %d  svgs: %d  words: %d (limit %d, figure labels not counted)" % (kind,p.figs,p.svgs,words,limit))
need(words<limit, "too much text (%d words, limit %d for this type): cut, or split it%s" % (words,limit," into a decision doc and a linked reference doc (recipes/design-doc.md, 'When it runs long')" if LONG else " into two pages"))

# ---- numbers against the claim ledger (page.html -> page.ledger.md) ----
sys.dont_write_bytecode=True; sys.path.insert(0,ref)
import numcheck
ledger=re.sub(r"\.html$","",sys.argv[1])+".ledger.md"
ledger_note=None; ledger_warns=[]
if os.path.exists(ledger):
    errors,warns=numcheck.check(html,open(ledger).read())
    print("ledger: %s  numbers on page: %d" % (os.path.basename(ledger),len(numcheck.page_numbers(html))))
    bad.extend(errors); ledger_warns=warns
else:
    nn=len(numcheck.page_numbers(html))
    if nn>=8: ledger_note="%d distinct numbers on the page and no %s. Save the claim ledger there so each number is checked against its source (reference/claim-ledger.md)." % (nn,os.path.basename(ledger))

# ---- advisories: shape & style. Printed, never fatal. The page decides its own visuals and structure. ----
notes=([ledger_note] if ledger_note else [])+ledger_warns
soft_limit = 4000 if LONG else 2500
if 0.9*limit<=words<limit: notes.append("%d words is within 10 percent of the %d limit. Review fixes usually add words; cut now or plan a split." % (words,limit))
elif words>soft_limit: notes.append("%d words is long for this type (aim under ~%d unless the source truly needs it). Run tighten.md and cut repetition or abstract prose." % (words,soft_limit))
if p.hex: notes.append("literal hex colours in markup (%s): prefer CSS tokens so light/dark themes adapt automatically; fine if domain-meaningful." % p.hex[:5])
extra_css=len(re.findall(r"<style\b", html))-1
if extra_css>0: notes.append("%d custom <style> block%s besides base.css: ensure custom rules use base.css tokens so light and dark themes both stay legible." % (extra_css,"" if extra_css==1 else "s"))
if steppers and not all(re.search(r'<ol[^>]*class="[^"]*\bcap\b', blk) for blk in re.findall(r'<figure[^>]*stepper.*?</figure>', html, flags=re.S)):
    notes.append("stepper without a visible step list (ol.cap): check that skimming or printing still conveys the full story.")
if live and (not has("snaps") or not has("toyrules")):
    notes.append("live figure without .snaps or .toyrules: make sure the model's rules and key outcomes are still readable without clicking.")
dm=re.search(r'<dl[^>]*class="[^"]*\bdocmeta\b[^>]*>(.*?)</dl>', html, flags=re.S)
for dt,dd in (re.findall(r"<dt[^>]*>(.*?)</dt>\s*<dd[^>]*>(.*?)</dd>", dm.group(1), flags=re.S) if dm else []):
    n=len(re.sub(r"<[^>]+>"," ",dd).split())
    if n>12: notes.append("status block: '%s' runs to %d words. Keep each value to a few words; a changelog goes in the version summary when publishing." % (re.sub(r"<[^>]+>","",dt).strip(),n))
secs=re.findall(r'<section id="([^"]+)"[^>]*>(.*?)</section>', html, flags=re.S)
body=[(i,t) for i,t in secs if i not in ("sources","lead")]
if p.svgs==0 and "<canvas" not in html:
    notes.append("no visual figure on the page. Right for an essay or a pure argument; check whether a diagram, split visual, or interactive would make any mechanism clearer.")
for i,t in body:
    w=len(re.sub(r'<[^>]+>',' ',t).split())
    if w>250 and '<svg' not in t and '<canvas' not in t and '<table' not in t and '<ul' not in t and '<ol' not in t and '<pre' not in t and '<blockquote' not in t and 'callout' not in t:
        notes.append('section %s has %d words and no visual, callout, table, list, quote or code. Tighten it, add a concrete example, or pair it with a diagram (.split).' % (i,w))

# headings copied from a shipped example (the example itself, matched by title, is exempt)
def h2s(s): return {re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",h)).strip() for h in re.findall(r"<h2[^>]*>(.*?)</h2>", s, flags=re.S)}
def title(s):
    m=re.search(r"<title>(.*?)</title>", s, flags=re.S); return m.group(1).strip() if m else ""
skel=os.path.join(ref,"skeleton.html")
stock=h2s(open(skel).read()) if os.path.exists(skel) else set()
mine=h2s(html)-stock
for ex in sorted(glob.glob(os.path.join(ref,"examples","*.src.html"))):
    src=open(ex).read()
    if title(src)==title(html): continue
    hit=sorted(mine & h2s(src))
    if hit: notes.append("headings copied from %s: %s. State something specific to this source." % (os.path.basename(ex),hit))

if kind=="pr":
    for pat,msg in [(r'class="files',"file map"),(r'class="tbl',"risk table"),(r'class="qs',"open questions")]:
        if not re.search(pat,html): notes.append("PR guide has no " + msg)
elif kind=="design":
    for cls,msg in [("docmeta","status block"),("tldr","summary"),("decision","decision block"),("goals","goals and non-goals"),("matrix","options compared"),("qs","open questions")]:
        if not re.search(r'class="[^"]*\b%s\b' % cls, html): notes.append("design doc has no " + msg + " (fine if it truly does not apply)")
elif kind=="sysdesign":
    if not re.search(r'<svg|<canvas', html): notes.append("system design with no visual architecture diagram")
    if not re.search(r'class="[^"]*\b(matrix|ba)\b', html): notes.append("system design shows no trade-off (options matrix or before/after). Fine if one sentence settles it.")
elif kind!="article":      # an article page follows its author's argument; a recap or glossary is not expected
    if not has("recap"): notes.append("no recap strip. Fine if the dek already carries the whole point; otherwise add a one-row overview.")
    if not has("concept") and not has("terms"): notes.append("no prerequisite cards or glossary. Fine if the audience knows the terms; check the cold read.")
if re.search(r'</(?:figure|table|div)>\s*<aside class="mnote"', html):
    notes.append("a margin note follows a figure: it rises beside the block above it and can cover it. Put it after a paragraph.")
if LONG:
    ph=re.search(r'<ol[^>]*class="[^"]*\bphases\b[^>]*>(.*?)</ol>', html, flags=re.S)
    if ph and len(re.findall(r'class="when">\s*</span>', ph.group(1))) == len(re.findall(r"<li\b", ph.group(1))) and 'class="gate"' not in ph.group(1):
        notes.append("the phases have no dates and no exit gates: write the rollout as two or three sentences until there is something to put in them.")
    tb=re.search(r'class="[^"]*\btldr\b', html)
    if tb and "Decisions needed" not in html: notes.append("no Decisions needed table under the summary: list each decision the reviewer must make, its options, the lean and a link.")
    oq=re.search(r'<ul[^>]*class="[^"]*\bqs\b[^>]*>(.*?)</ul>', html, flags=re.S)
    print("open questions: %d" % (len(re.findall(r"<li\b", oq.group(1))) if oq else 0))
for n in notes: print("note:", n)
if bad:
    print("FAIL"); [print(" -",b) for b in bad]; sys.exit(1)
print("OK")
PY
