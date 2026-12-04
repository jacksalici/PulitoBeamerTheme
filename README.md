# Minimal — a Beamer theme

White canvas, Inter type, gray ink, pastel accents. No headers, footers or navigation chrome: just a title, the content and a few rounded building blocks.
Extracted from the *Time Series Analysis: an IoT-oriented overview* lecture slides.

| File | What it is |
|---|---|
| `beamerthememinimal.sty` | the theme |
| `demo.tex` → `demo.pdf` | usage guide + gallery of 13 template pages (each labelled in its footer) |
| `template.tex` | bare starter deck to copy |
| `.latexmkrc` | makes `latexmk` build with LuaLaTeX, aux files in `build/` |

## Requirements

- **LuaLaTeX** (the theme loads `fontspec`; XeLaTeX should also work but is untested)
- **Inter** installed as `.otf` files named `Inter-Regular`, `-Italic`, `-Light`, `-ExtraLight`, `-SemiBold`, `-SemiBoldItalic`, `-Bold` ([rsms.me/inter](https://rsms.me/inter/))
- **Inconsolatazi4** (ships with TeX Live)
- Packages: `tikz`, `pifont`, `twemojis`, `tcolorbox` (with `skins`, `listings`)
- Demo and starter only: [`duckuments`](https://ctan.org/pkg/duckuments) for the sample images (`tlmgr install duckuments`)

## Usage

Put `beamerthememinimal.sty` next to your `.tex` (or in `$(kpsewhich -var-value TEXMFHOME)/tex/latex/`), then:

```latex
\documentclass[aspectratio=169, 11pt, t]{beamer}
\usetheme{minimal}
\graphicspath{{img/}}

\title{Talk title:}            % heavy, 30pt
\subtitle{a lighter subtitle}   % extra-light, 28pt
\institute{Event \\ \textit{Affiliation}}
\author[Short]{Full Name \\ \footnotesize\textit{you@example.org}}
\titlegraphic{\includegraphics[height=12mm]{logo}}
```

Build with `latexmk demo` (or `latexmk template`): `.latexmkrc` selects LuaLaTeX, writes aux files to `build/` and the PDF next to the source. Clean with `latexmk -C`. Start a new deck from `template.tex`.

### Building blocks

| Macro / environment | Purpose |
|---|---|
| `\card[opts]{file}` | image with rounded corners; `opts` go to `\includegraphics` |
| `\placeholder{w}{h}` | empty rounded card with a ghost “?” |
| `graybox[tcb opts]` | rounded, centred box for formulas and definitions |
| `code[listing opts]` | Python listing in a gray box tagged `\codetag` (default `.py`); needs a `[fragile]` frame |
| `\partframe[opts]{kicker}{title}{file}` | complete section-divider frame (use outside a frame); `opts` go to `\card` |
| `\coltitle{title}{subtitle}` | frame title set inside a column, beside a tall card |
| `\cornerlogo[h]{file}` | logo pinned to the bottom-right corner (default 8 mm) |
| `\emo{name}` | text-sized Twemoji, e.g. `\emo{beer mug}` |
| `\light`, `\xlight`, `\heavy` | Inter weight switches (with `\bfseries` = SemiBold) |

Colours: `ink`, `paper`, `faint`, `code`, `link`, `sky`, `orange`; one accent per family `naive`, `stats`, `ml`, `dl`; diagram fills `lilac`, `azure`, `rose`. Accent subtitles: `\begin{frame}{Title:}{\color{stats}Subtitle}`.

Highlight API names in code with `\lstset{emph={[1]fit,predict}, emph={[2]model}}` (red / blue). For other languages: `\begin{code}[language=bash]` and `\renewcommand\codetag{.sh}`.

### Template pages (in `demo.pdf`)

| # | Page | Recipe |
|---|---|---|
| T1 | title | `[plain]` + `\titlepage` |
| T2 | list | `\begin{frame}{Title}` + `itemize` |
| T3 | statement | `[c]` + `\coltitle` + big `\light` text + `\placeholder` |
| T4 | text + card | `[c]` + `\coltitle` + `\card[height=78mm]` |
| T5 | triptych | three `\card[width=.31\linewidth]` |
| T6 | definition | sentence + `\vfill` + wide `graybox` |
| T7 | text + side box | accent subtitle + tall `graybox` |
| T8 | figure build-up | `\only<n>` + `\includegraphics<n>` |
| T9 | part divider | `\partframe` |
| T10 | diagram | TikZ boxes in `lilac` / `azure` / `rose` |
| T11 | code | `[fragile]` + `code` |
| T12 | text + corner logo | `\href` + `\emo` + `\cornerlogo` |
| T13 | closing | `[plain]`, `\xlight` 28pt |

The source of each page is in `demo.tex`, marked by a `% Tn` comment.

## Notes

- Frame options: default `[t]` (from the class option), `[c]` for column layouts, `[plain]` for title/closing, `[fragile]` for code.
- `code` is declared with `\NewTCBListing{code}{ !O{} }` so a first line starting with `#` or `\` is kept (a plain `[1][]` optional argument would swallow it).
- Sample images are the `duckuments` example ducks: `example-image-duck` (landscape) and `example-image-duck-portrait`, each with 128 variants chosen by `page=N`, e.g. `\card[height=78mm, page=8]{example-image-duck-portrait}`. Replace them with your own.
