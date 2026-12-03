#!/usr/bin/env python3
"""Inject fonts, base.css and runtime.js into a .src.html and write the final single file.
usage: python3 build.py page.src.html [out.html]
       python3 build.py page.src.html [out.html] --artifact "Short Title"   # body-only file for the Artifact tool"""
import argparse, base64, re, sys
from pathlib import Path

ref = Path(__file__).resolve().parent
ap = argparse.ArgumentParser(description="Build an ape-explain page from its .src.html")
ap.add_argument("src", type=Path)
ap.add_argument("out", type=Path, nargs="?")
ap.add_argument("--artifact", metavar="TITLE", help="write a body-only file for the Artifact tool, with this 2 to 4 word title")
a = ap.parse_args()
src, art_title = a.src, a.artifact

if a.out:
    out = a.out
elif src.name.endswith(".src.html"):
    out = src.with_name(src.name[:-len(".src.html")] + (".artifact.html" if art_title else ".html"))
else:
    sys.exit("build.py: %s does not end in .src.html, so the output name is ambiguous. Pass the output path explicitly." % src.name)
if out.resolve() == src.resolve():
    sys.exit("build.py: output would overwrite the source %s. Choose another output path." % src)

FONTS = [  # file, family, weight range
    ("newsreader.woff2", "Newsreader", "200 800"),
    ("instrument-sans.woff2", "Instrument Sans", "400 700"),
    ("jetbrains-mono.woff2", "JetBrains Mono", "100 800"),
]
def font_css():
    css = ""
    for f, fam, w in FONTS:
        b64 = base64.b64encode((ref / "fonts" / f).read_bytes()).decode()
        css += ("@font-face{font-family:'%s';font-style:normal;font-weight:%s;font-display:swap;"
                "src:url(data:font/woff2;base64,%s) format('woff2')}\n" % (fam, w, b64))
    return css

html = src.read_text()
for ph in ("{{BASE_CSS}}", "{{RUNTIME_JS}}"):
    if ph not in html:
        sys.exit("build.py: %s has no %s placeholder. Is it a .src.html made from skeleton.html, or an already built page?" % (src, ph))
if 'id="i-db"' not in html:   # shared system-diagram icons, defined once next to the arrowhead markers
    html = html.replace('</defs></svg>', (ref / 'icons.svgfrag').read_text() + '</defs></svg>', 1)
_n = [0]
def _fig_id(m):
    tag = m.group(0)
    if re.search(r'\sid=', tag): return tag
    _n[0] += 1
    return tag[:-1] + ' id="fig-%d">' % _n[0]
html = re.sub(r"<figure\b[^>]*>", _fig_id, html)   # stable ids so reviewers can pin comments to a figure
def _plain(t): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t)).strip()

def _label_table(m):
    """Copy each column header into data-label on its cells, so a plain table can stack into cards on a phone."""
    table = m.group(0)
    if re.search(r'class="[^"]*\bmatrix\b', table[:table.index(">")]) or re.search(r"\b(col|row)span=", table): return table
    heads = [_plain(h).replace('"', "&quot;") for h in re.findall(r"<th\b[^>]*>(.*?)</th>", table, flags=re.S)]
    if not heads: return table
    def row(r):
        i = [-1]
        def cell(c):
            i[0] += 1
            if "data-label" in c.group(0) or i[0] >= len(heads) or not heads[i[0]]: return c.group(0)
            return c.group(0)[:-1] + ' data-label="%s">' % heads[i[0]]
        return re.sub(r"<td\b[^>]*>", cell, r.group(0))
    return re.sub(r"<tr\b[^>]*>.*?</tr>", row, table, flags=re.S)
html = re.sub(r'<table\b[^>]*class="[^"]*\btbl\b.*?</table>', _label_table, html, flags=re.S)

def _contents(m):
    """Fill <nav class="contents"></nav> with a link to every section heading: the takeaways as a map of the page."""
    items = []
    for sid, body in re.findall(r'<section id="([^"]+)"[^>]*>(.*?)</section>', html, flags=re.S):
        h = re.search(r"<h2[^>]*>(.*?)</h2>", body, flags=re.S)
        if h and sid not in ("sources", "lead"): items.append('<li><a href="#%s">%s</a></li>' % (sid, _plain(h.group(1))))
    if len(items) < 4: return ""                       # a short page needs no map
    ol = "<ol>%s</ol>" % "".join(items)
    # A page that asks for a decision keeps its summary on the first screen: the map is one line that opens.
    t = re.search(r'<meta name="ape-type" content="([^"]*)"', html)
    if t and t.group(1) in ("design", "sysdesign"):
        ol = "<details><summary>On this page</summary>%s</details>" % ol   # no count: a number here would need a ledger row
    return '<nav class="contents" aria-label="On this page">%s</nav>' % ol
html = re.sub(r'<nav class="contents"[^>]*>\s*</nav>', _contents, html)

html = html.replace("{{BASE_CSS}}", font_css() + (ref / "base.css").read_text())
html = html.replace("{{RUNTIME_JS}}", (ref / "runtime.js").read_text())
if art_title:
    # The Artifact tool wraps the page in its own doctype/html/head/body, so drop ours and set a short name.
    head = re.search(r"<head>(.*?)</head>", html, re.S)
    body = re.search(r"<body[^>]*>(.*)</body>", html, re.S)
    if not head or not body:
        sys.exit("build.py: --artifact needs a <head> and a <body> in %s" % src)
    head = re.sub(r"<meta charset[^>]*>|<meta name=\"viewport\"[^>]*>", "", head.group(1))
    head = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % art_title, head, flags=re.S)
    html = head.strip() + "\n" + body.group(1).strip() + "\n"
out.write_text(html)
print(out)
