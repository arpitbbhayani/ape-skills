#!/usr/bin/env python3
"""Recover an editable .src.html from a built page, for revising a page whose source is gone
(for example one pulled back from Slashdocs with reviewer edits).
usage: python3 unbuild.py page.html [page.src.html]
It swaps the embedded fonts + base.css and the runtime back to their placeholders and keeps everything else,
so build.py on the result picks up the current base.css and runtime.js."""
import re, sys
from pathlib import Path
if len(sys.argv) < 2: sys.exit(__doc__)
page = Path(sys.argv[1])
out = Path(sys.argv[2]) if len(sys.argv) > 2 else page.with_name(re.sub(r"(\.src)?\.html$", "", page.name) + ".src.html")
if out.exists(): sys.exit("unbuild.py: %s already exists; not overwriting it. Pass another output path." % out)
html = page.read_text()
if "{{BASE_CSS}}" in html: sys.exit("unbuild.py: %s is already a source file" % page)
html, n1 = re.subn(r"<style>(?:(?!</style>).)*@font-face.*?</style>", lambda m: "<style>\n{{BASE_CSS}}\n</style>", html, count=1, flags=re.S)
html, n2 = re.subn(r"<script>\s*/\* ape-explain runtime.*?</script>", lambda m: "<script>\n{{RUNTIME_JS}}\n</script>", html, count=1, flags=re.S)
html = re.sub(r'<nav class="contents"[^>]*>.*?</nav>', '<nav class="contents"></nav>', html, count=1, flags=re.S)   # build.py regenerates it
if not (n1 and n2): sys.exit("unbuild.py: %s does not look like a page built by build.py (no embedded fonts or runtime found)" % page)
out.write_text(html)
print(out)
