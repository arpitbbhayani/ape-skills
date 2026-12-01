# Embedded fonts

Latin subsets (variable weight), inlined as base64 by `build.py` so every page is one file and looks the same on every platform. All three are licensed under the SIL Open Font License 1.1.

| File | Family | Role | Source |
|---|---|---|---|
| `newsreader.woff2` | Newsreader | Headlines, dek, lede, big numbers | fontsource `@fontsource-variable/newsreader` |
| `instrument-sans.woff2` | Instrument Sans | Body, labels in figures | fontsource `@fontsource-variable/instrument-sans` |
| `jetbrains-mono.woff2` | JetBrains Mono | Tags, codes, values, code blocks | fontsource `@fontsource-variable/jetbrains-mono` |

To change a font: replace the file, keep the family name in `build.py`, and update the stacks at the top of `base.css`.
