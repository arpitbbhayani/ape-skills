# Independent cold read

The author of a page cannot see its overreach: they know what they meant. So the cold read is done by a reader who has only the page text and the source. If you can start a fresh subagent, hand it this brief. If you cannot, do the same pass yourself after the other review steps and say in the report that the cold read was not independent.

It tests two things. Whether the page is **faithful**: nothing claimed beyond the source. And whether it **lands**: a first-time reader can say back what it is about. A page can pass one and fail the other.

## What to give the reader
- The output of `python3 -I <skill>/reference/readthrough.py page.html`, saved to a file. Regenerate it after every edit; never hand over a stale one. Not the HTML, not your spine, not your ledger, not your opinion of the page.
- The source or sources: file paths, URLs, or the fetched text you worked from, trimmed to the article body.
- Who the page is for, in one line.

## The brief (copy it, fill the three slots)
```
You are a careful first-time reader. The page is written for: <reader>.
Read the page text at <readthrough.txt> first, all of it, before you open any source.

Part 1. Retell. Before opening the source, write three sentences: what this page says, why it
matters to the reader named above, and the one thing you would do or decide differently after
reading it. Then name the part you understood least. Do not look anything up for this part.

Part 2. Check. Now read the source(s): <source paths or URLs>. Do not rewrite the page. Report
what you find, most serious first, quoting the page each time.
1. Overreach: a heading, caption or sentence that says more than the source does. Watch counts,
   scope words ("every", "all", "always"), causes, numbers written as words, and things described
   as decided or done that the source only proposes or plans.
2. Numbers: a number that is absent from the source, differs from it, or lost its unit, baseline,
   qualifier ("at least", "about") or condition. Say whether the page labels it derived or assumed.
3. Unlabelled additions: anything that is the page author's inference, framing or outside knowledge
   but reads as if the source said it.
4. Omitted: something in the source that THIS reader needs and the page leaves out or softens,
   especially caveats, limits and results that cut against the main claim. Leave out detail that
   this reader would not miss.
5. Undefined: a term used before it is explained, for this reader.
6. Unanswered: the question you most wanted answered after reading and did not get.
7. Bloat or analogies: any analogy ("like a...") used instead of a concrete example, any repetition across heading/prose/figure, or any abstract passage that would click faster with one tiny real example.

For each finding give: the quote, what the source says (with its location), and severity
(wrong | misleading | omitted | unclear). If a category has nothing, say "none found".
Do not praise. The page text marks tags as [like this], figures as [FIGURE: ...] and table rows
with | between cells; these are markup, not errors.
```

## What to do with what comes back
- **The retell first.** Compare the three sentences with the `Answer` line of your spine. If the reader's version misses the point, the page did not land: the first screen (H1, dek, first figure) is the usual cause, so fix that before anything else. If the part they understood least is the hard part of the source, that section needs a worked example or a figure, not more words.
- **wrong** and **misleading:** fix on the page, or cut the claim. Update the ledger if a number moved.
- **unlabelled additions:** say in the sentence that they are the page's own, or remove them. Do not add a tag or chip.
- **omitted:** add it only if the stated reader needs it. A finding that restores detail you cut on purpose for this reader goes in the gaps report, not on the page.
- **unclear, undefined, unanswered:** fix if the source answers it; otherwise show it as "not stated" or an open question.
- **bloat or analogies:** cut the filler or repetition, and replace any analogy with a one-line concrete example.
- Rebuild and re-verify. Anything you decide not to act on goes in the gaps report with the reason. Do not drop a finding silently.
