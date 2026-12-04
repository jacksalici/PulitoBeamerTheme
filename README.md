# Pulito 🤌

**A Beamer theme that's actually clean and modern, all'italiana.**

*Pulito* (/puˈliːto/) is Italian for *clean*: tidy, essential, nothing out of place.

White canvas. Inter type in five weights. Gray ink, pastel accents, rounded corners. No header bars, no footers, no navigation clutter: your content, set with care, and a lot of whitespace.
Pulito borrows from the Italian design tradition: few elements, chosen well, each doing one job properly.

→ **See it in action: [`demo.pdf`](demo.pdf)**, the usage guide plus a gallery of 13 ready-to-copy template pages.

## Why Pulito

- **Typography first.** Inter from ExtraLight to Bold, hierarchy built from weight rather than boxes. Math in serif, code in Inconsolata.
- **Calm colour.** Gray ink on white, six accents for when something matters, three pastels for diagrams. Every colour is namespaced `pulito-*`, so nothing clashes with your packages.
- **Building blocks, not boilerplate.** Rounded image cards, formula boxes, code boxes, section dividers, column titles, corner logos and emoji, each one macro away.
- **Proper Beamer.** Split into colour, font, inner and outer themes, uses named templates, and only applies in `presentation` mode. Dividers are real `\section`s, so they show up in the PDF outline and in `\tableofcontents`.

## Quick start

```latex
\documentclass[aspectratio=169, 11pt, t]{beamer}
\usetheme{pulito}

\title{Talk title:}            % heavy, 30pt
\subtitle{a lighter subtitle}   % extra-light, 28pt
\institute{Event \\ \textit{Affiliation}}
\author[Short]{Full Name \\ \footnotesize\textit{you@example.org}}
\titlegraphic{\includegraphics[height=12mm]{logo}}
```

```sh
latexmk demo        # LuaLaTeX via .latexmkrc; aux files in build/, PDF next to the source
latexmk -C demo     # clean
```

Starting a new deck? Copy the preamble above and lift any page from `demo.tex`.

Only want part of the look? Each sub-theme loads on its own: `\usecolortheme{pulito}`, `\usefonttheme{pulito}`, `\useinnertheme{pulito}`, `\useoutertheme{pulito}`.

## Requirements

- **LuaLaTeX** or XeLaTeX. The theme checks the engine at load time and stops with a clear message under pdfLaTeX. The colour theme alone also works with pdfLaTeX.
- **[Inter](https://rsms.me/inter/)** as static `.otf` files (`Inter-Regular`, `-Italic`, `-Light`, `-ExtraLight`, `-SemiBold`, `-SemiBoldItalic`, `-Bold`). If they are missing, Pulito warns and falls back to the default sans font.
- **Inconsolatazi4** (ships with TeX Live), plus `tikz`, `pifont`, `twemojis`, `tcolorbox`.
- Demo only: **[duckuments](https://ctan.org/pkg/duckuments)** for the sample images (`tlmgr install duckuments`).

## The toolkit

| Macro / environment | What it does |
|---|---|
| `\card[opts]{file}` | image with rounded corners; `opts` go to `\includegraphics` |
| `\placeholder{w}{h}` | empty rounded card with a ghost “?”, for images you don't have yet |
| `graybox[tcb opts]` | rounded, centred box for formulas and definitions |
| `code[listing opts]` | Python listing in a gray box, tagged `\codetag` (default `.py`); needs a `[fragile]` frame |
| `\partframe[opts]{kicker}{title}{file}` | full section-divider frame; also starts a `\section` |
| `\coltitle{title}{subtitle}` | frame title set inside a column, beside a tall card |
| `\cornerlogo[h]{file}` | logo pinned to the bottom-right corner (default 8 mm) |
| `\emo{name}` | text-sized Twemoji: `\emo{rocket}`, `\emo{flag: Italy}` |
| `\light`, `\xlight`, `\heavy` | Inter weight switches (`\bfseries` is SemiBold) |

**Palette:** `pulito-` + `ink` · `paper` · `faint` · `code` · `link` (neutrals), `red` · `green` · `blue` · `violet` · `yellow` · `orange` (accents), `lilac` · `azure` · `rose` (fills).
Accent a subtitle with `\begin{frame}{Results:}{\color{pulito-red}first experiment}`.

**Code:** highlight names with `\lstset{emph={[1]fib}, emph={[2]ratio}}` (red / blue). For another language, use `\begin{code}[language=bash]` and `\renewcommand\codetag{.sh}`.

## Template pages

| # | Page | Recipe |
|---|---|---|
| T1 | title | `[plain]` + `\titlepage` |
| T2 | list | `\begin{frame}{Title}` + `itemize` |
| T3 | statement | `[c]` + `\coltitle` + big `\light` text + `\placeholder` |
| T4 | text + card | `[c]` + `\coltitle` + `\card[height=78mm]` |
| T5 | triptych | three `\card[width=.31\linewidth]` |
| T6 | definition | sentence + `\vfill` + full-width `graybox` |
| T7 | text + side box | accent subtitle + tall `graybox` |
| T8 | figure build-up | `\only<n>` + `\includegraphics<n>` |
| T9 | section divider | `\partframe` |
| T10 | diagram | TikZ boxes in `pulito-lilac` / `-azure` / `-rose` |
| T11 | code | `[fragile]` + `code` |
| T12 | text + corner logo | `\href` + `\emo` + `\cornerlogo` |
| T13 | closing | `[plain]`, `\xlight` 28pt |

Each page's source is in `demo.tex`, marked by a `% Tn` comment.

## Files

| File | |
|---|---|
| `beamerthemepulito.sty` | entry point: checks the engine, loads the four parts |
| `beamercolorthemepulito.sty` | palette and Beamer colours |
| `beamerfontthemepulito.sty` | Inter, Inconsolata, weight switches, title fonts |
| `beamerouterthemepulito.sty` | margins, frame title, corner logo |
| `beamerinnerthemepulito.sty` | lists, title page, building blocks |
| `demo.tex` / `demo.pdf` | usage guide + template gallery |
| `.latexmkrc` | LuaLaTeX, aux files in `build/` |

## Good to know

- Pulito's look applies in `presentation` mode only. In `beamerarticle` handouts, the macros are not defined.
- Font sizes are fixed (titles at 16 pt, title page at 30 pt) and do not scale with the class size option.
- The `code` environment keeps a first line that starts with `#` or `\` intact (it uses `\NewTCBListing` with `!O{}`).
- The sample images are the `duckuments` ducks: `page=N` picks one of 128 variants. Swap in your own photos.

*Fatto con cura.*
