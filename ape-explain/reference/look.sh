#!/usr/bin/env bash
# usage: look.sh page.html [outdir]
# Screenshots a built page with headless Chrome, already cut into readable slices:
#   light-01.png ... desktop 1280px, light theme
#   dark-01.png  ... desktop 1280px, dark theme
#   phone-01.png ... 390px wide, dark theme (the page sits at the left of a 500px image)
# Two more views, not shot by default:
#   mid-01.png   ... 800px, light theme: a reader with a comment pane open, or a split window
#   wide-01.png  ... 1760px, light theme: the width where the side nav shows
# Writes to outdir (default: a temp directory) and prints each path. Read every slice.
# Env:
#   VIEWS="light dark phone"   which views to shoot (default these three; also mid, wide)
#   SLASHDOCS=1                add what the Slashdocs reader adds: the "#" link in every heading (slashdocs-sim.js)
#   ONLY=figures               keep only the slices that contain a figure, table, code block or live panel
#   FILM=1                     show every step of each stepper as a row of frames, not just step 1
#   SCRIPT=file.js             run this script in the page before shooting (move a slider, click Next, ...)
#   SLICE=1400                 slice height in px        CHROME=/path/to/browser
set -eu
page="${1:?usage: look.sh page.html [outdir]}"
out="${2:-$(mktemp -d)}"
slice="${SLICE:-1400}"
views="${VIEWS:-light dark phone}"
mkdir -p "$out"
out="$(cd "$out" && pwd)"

CH="${CHROME:-}"
if [ -z "$CH" ]; then
  for c in chromium chromium-browser google-chrome google-chrome-stable chrome \
           "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
           "/Applications/Chromium.app/Contents/MacOS/Chromium" \
           "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"; do
    if command -v "$c" >/dev/null 2>&1; then CH="$c"; break; fi
  done
fi
[ -n "$CH" ] || { echo "look.sh: no Chromium-based browser found. Set CHROME=/path/to/binary." >&2; exit 2; }

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cp "$page" "$work/page.html"
# The page honours an explicit data-theme on <html>, so each theme is forced, not left to the OS.
ref="$(cd "$(dirname "$0")" && pwd)"
python3 -I - "$work" "${FILM:-0}" "${SCRIPT:-}" "${SLASHDOCS:-0}" "$ref" <<'PY'
import re, sys, pathlib
w = pathlib.Path(sys.argv[1]); h = (w / "page.html").read_text()
def themed(t):
    return re.sub(r"<html\b([^>]*)>", lambda m: '<html%s data-theme="%s">' % (re.sub(r'\sdata-theme="[^"]*"', "", m.group(1)), t), h, count=1)
extra = ""
if sys.argv[2] == "1": extra += "<script>document.documentElement.setAttribute('data-film','')</script>"
if sys.argv[4] == "1": extra += "<script>\n" + (pathlib.Path(sys.argv[5]) / "slashdocs-sim.js").read_text() + "\n</script>"
if sys.argv[3]: extra += "<script>\n" + pathlib.Path(sys.argv[3]).read_text() + "\n</script>"
# Report the page height and the vertical span of everything worth looking at closely, for the wrapper to read.
extra += """<script>addEventListener('load',function(){setTimeout(function(){
  var r=[].map.call(document.querySelectorAll('figure,.tblwrap,table,pre,.live,.snaps,.recap,.codewalk,.vs,.multiples'),function(e){
    var b=e.getBoundingClientRect();return [Math.round(b.top+scrollY),Math.round(b.bottom+scrollY)]});
  var last=document.querySelector('main')||document.body;
  document.documentElement.setAttribute('data-ape-h',Math.ceil(last.getBoundingClientRect().bottom+scrollY));
  document.documentElement.setAttribute('data-ape-spans',JSON.stringify(r));},50)});</script>"""
h = h.replace("</body>", extra + "</body>") if "</body>" in h else h + extra
(w / "light.html").write_text(themed("light"))
(w / "dark.html").write_text(themed("dark"))
PY

chrome() { "$CH" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --virtual-time-budget=3000 "$@" 2>/dev/null; }

# frame <file> <src> <width> <height> <offset> [measure]: the page in an iframe of its full height, shifted up by offset.
# Headless Chrome cannot scroll and has a minimum window width, so slices and the phone view both go through this.
frame() {
  local m=""
  [ "${6:-}" = measure ] && m='<script>onload=function(){setTimeout(function(){var d=document.querySelector("iframe").contentDocument.documentElement;document.title="H="+(d.getAttribute("data-ape-h")||d.scrollHeight)+" S="+(d.getAttribute("data-ape-spans")||"[]")},200)}</script>'
  printf '<!doctype html><html><head><title>H=0</title></head><body style="margin:0;overflow:hidden"><iframe src="%s" style="width:%spx;height:%spx;border:0;display:block;margin-top:-%spx"></iframe>%s</body></html>' \
    "$2" "$3" "$4" "$5" "$m" > "$work/$1"
}

for v in $views; do
  case "$v" in
    light) src=light.html; w=1280; win=1280 ;;
    dark)  src=dark.html;  w=1280; win=1280 ;;
    phone) src=dark.html;  w=390;  win=500  ;;
    mid)   src=light.html; w=800;  win=800  ;;
    wide)  src=light.html; w=1760; win=1760 ;;
    *) echo "look.sh: unknown view '$v' (use light, dark, phone, mid, wide)" >&2; exit 2 ;;
  esac
  frame measure.html "$src" "$w" 100 0 measure
  title="$(chrome --window-size="$win,800" --dump-dom "file://$work/measure.html" | sed -n 's/.*<title>\(H=[^<]*\)<\/title>.*/\1/p' | head -1)"
  total="$(printf '%s' "$title" | sed -n 's/^H=\([0-9]*\).*/\1/p')"
  spans="$(printf '%s' "$title" | sed -n 's/.* S=\(.*\)$/\1/p')"
  case "$total" in ''|0) total="${HEIGHT:-7000}"; spans="[]"; echo "look.sh: could not measure the $v page height, using $total" >&2 ;; esac
  total=$((total + 40))                                   # a little air under the last block
  n=$(( (total + slice - 1) / slice )); i=0
  while [ "$i" -lt "$n" ]; do
    top=$((i * slice)); hh=$slice
    [ $((top + hh)) -gt "$total" ] && hh=$((total - top))     # the last slice ends where the page ends
    keep=1
    if [ "${ONLY:-}" = figures ]; then
      keep="$(python3 -I -c "import json,sys;t,b=int(sys.argv[2]),int(sys.argv[3]);print(int(any(a<b and e>t for a,e in json.loads(sys.argv[1] or '[]'))))" "$spans" "$top" $((top + hh)))"
    fi
    if [ "$keep" = 1 ] && [ "$hh" -ge 40 ]; then
      name="$(printf '%s-%02d' "$v" $((i + 1)))"
      frame "$name.html" "$src" "$w" "$total" "$top"
      chrome --window-size="$win,$hh" --screenshot="$out/$name.png" "file://$work/$name.html" >/dev/null
      [ -s "$out/$name.png" ] || { echo "look.sh: $name screenshot failed" >&2; exit 1; }
      echo "$out/$name.png"
    fi
    i=$((i + 1))
  done
done
