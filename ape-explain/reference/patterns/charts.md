# Pattern: Charts from real numbers (`chart.py`)

For anything with a scale, generate the SVG with `reference/chart.py`. It computes the scale and ticks from the data, prints every value as real text, and uses the page's classes, so the numbers stay checkable by `numcheck.py` and readable in print. Hand-draw a chart only for two or three bars.

Pick the chart from the question the reader is asking:

| The reader asks | Chart | Call |
|---|---|---|
| how big is each thing? | bars from zero | `bars(items, unit=, highlight=, aria=)` |
| how far apart are values that sit close together, far from zero? | dot plot, axis break drawn | `dots(items, unit=, highlight=, aria=)` |
| how does it change along an ordered axis? | line, one to four series | `line(series, x_label=, unit=, highlight=, aria=)` |

```python
# gen.py, run with: python3 -B gen.py   (-B keeps bytecode out of the skill directory)
import sys; sys.path.insert(0, "<skill>/reference")
from chart import bars, dots, line

print(dots([("Transformer (big)", 28.4), ("ConvS2S ensemble", 26.36), ("GNMT + RL ensemble", 26.3)],
           unit="BLEU", highlight="Transformer (big)",
           aria="English to German BLEU: Transformer big 28.4, ConvS2S ensemble 26.36, GNMT + RL ensemble 26.3."))
```
Paste the output inside `figure.fig > div.fig-scroll`, and add the `figcaption` yourself: a bold label, then the source of the numbers (the table, the run) or the word "illustrative".

Rules:
- **Bars start at zero, always.** If that makes the bars look identical, the reader's question is about the gap, not the size: use `dots`. A dot plot may start its axis near the data because position, not length, carries the value, and the generator draws the axis break.
- **Every value comes from the ledger.** The value labels are checked; the tick labels are in a `data-nocheck` group because they are scale marks, not claims.
- Sorted largest first unless the order means something (time, size); pass `sort=False` then.
- One highlight: the item the page's claim is about. `items` may carry a third element as a short note beside the value in `dots` (for example the model's cost).
- `line` distinguishes series by dash pattern as well as colour, labels each series at its right end, and prints the first and last value (`label_points="all"` for every point). More than four series is a table.
- `aria` is required and states the finding with its numbers, not "a bar chart".
- Not covered: histograms, stacked bars, log axes, scatter plots. If the source's point needs one, draw it from the same classes (`.rail`, `.n`, `.tm`) and print every value.
