# Pulito 🤌

**A Beamer theme that's actually clean and modern, all'italiana.**

*Pulito* (/puˈliːto/) is Italian for *clean*: tidy, essential, nothing out of place.

White canvas. Inter type in five weights. Gray ink, pastel accents, rounded corners. No header bars, no footers, no navigation clutter: your content, set with care, and a lot of whitespace.
Pulito borrows from the Italian design tradition: few elements, chosen well, each doing one job properly.

→ **See it in action: [`demo/demo.pdf`](demo/demo.pdf)**, the usage guide plus a gallery of 13 ready-to-copy template pages.

## Why Pulito

- **Typography first.** Inter from ExtraLight to Bold, hierarchy built from weight rather than boxes. Math in serif, code in Inconsolata. Both fonts come from TeX Live: no font installer needed.
- **Calm colour.** Gray ink on white, six accents for when something matters, three pastels for diagrams. Every colour is namespaced `pulito-*`, so nothing clashes with your packages.
- **Building blocks, not boilerplate.** Rounded image cards, formula boxes, code boxes, section dividers, column titles, corner logos and emoji, each one macro away.
- **Proper Beamer.** Split into colour, font, inner and outer themes, uses named templates, and only applies in `presentation` mode. Dividers are real `\section`s, so they show up in the PDF outline and in `\tableofcontents`.

## Install

### 1. The TeX side

Pulito runs on **LuaLaTeX** (or XeLaTeX). The fonts come straight from CTAN, so there's nothing to install system-wide: Inter from the [`inter`](https://ctan.org/pkg/inter) package, Inconsolata from [`inconsolata`](https://ctan.org/pkg/inconsolata).

- **Full TeX Live / MacTeX:** you already have everything.
- **TinyTeX, BasicTeX or a smaller scheme:** grab the extras in one go:

  ```sh
  tlmgr install beamer fontspec inter inconsolata xkeyval tcolorbox tikzfill environ trimspaces \
                listings twemojis psnfss zapfding symbol
  tlmgr install duckuments   # only to build the demo
  ```

### 2. The theme

Pick the way that fits how you work.

**Everywhere on your machine** *(recommended)*: clone it straight into your personal TeX tree. Every deck you write can then just `\usetheme{pulito}`, and updating is one `git pull`.

```sh
git clone https://github.com/jacksalici/PulitoBeamerTheme.git \
    "$(kpsewhich -var-value TEXMFHOME)/tex/latex/pulito"
(cd ~ && kpsewhich beamerthemepulito.sty)   # prints the installed path: you're set
```

**Pinned inside a talk repo** *(reproducible, shareable)*: add Pulito as a git submodule, so the talk always builds with the exact theme version it was written with.

```sh
git submodule add https://github.com/jacksalici/PulitoBeamerTheme.git pulito
```

Then tell LaTeX where to look, with either line:

```perl
ensure_path('TEXINPUTS', './pulito//');   # in .latexmkrc, if you build with latexmk
```

```latex
\makeatletter\def\input@path{{pulito/}}\makeatother   % first line of the .tex, works with any build tool
```

Collaborators clone with `git clone --recurse-submodules …` (a plain clone leaves `pulito/` empty). Upgrade with `git submodule update --remote pulito`.

**Overleaf:** upload the five `beamer*themepulito.sty` files to your project and set *Menu → Compiler → LuaLaTeX*. If the project is synced with GitHub, vendor the theme with `git subtree add --prefix pulito https://github.com/jacksalici/PulitoBeamerTheme.git main --squash` plus the `\input@path` line above, since Overleaf works with plain files, not submodules.

**Quick and dirty:** drop the five `.sty` files next to your `.tex`.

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
cd demo
latexmk             # LuaLaTeX via demo/.latexmkrc; aux files in demo/build/, PDF next to the source
latexmk -C          # clean
```

Starting a new deck? Copy the preamble above and lift any page from `demo/demo.tex`.

Only want part of the look? Each sub-theme loads on its own: `\usecolortheme{pulito}`, `\usefonttheme{pulito}`, `\useinnertheme{pulito}`, `\useoutertheme{pulito}`.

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

Each page's source is in `demo/demo.tex`, marked by a `% Tn` comment.

## Files

| File | |
|---|---|
| `beamerthemepulito.sty` | entry point: checks the engine, loads the four parts |
| `beamercolorthemepulito.sty` | palette and Beamer colours |
| `beamerfontthemepulito.sty` | Inter (`inter` package), Inconsolata, weight switches, title fonts |
| `beamerouterthemepulito.sty` | margins, frame title, corner logo |
| `beamerinnerthemepulito.sty` | lists, title page, building blocks |
| `demo/demo.tex` / `demo.pdf` | usage guide + template gallery |
| `demo/.latexmkrc` | builds the demo: LuaLaTeX, aux files in `build/`, theme from the repo root |
| `.vscode/settings.json` | makes LaTeX Workshop build with `demo/.latexmkrc` (its default recipe forces pdfLaTeX) |
| `LICENSE` | LPPL 1.3c |

## Good to know

- Under pdfLaTeX the theme stops right away with “LuaTeX or XeTeX is required”. The colour theme alone also works with pdfLaTeX.
- Pulito's look applies in `presentation` mode only. In `beamerarticle` handouts, the macros are not defined.
- Font sizes are fixed (titles at 16 pt, title page at 30 pt) and do not scale with the class size option.
- The `code` environment keeps a first line that starts with `#` or `\` intact (it uses `\NewTCBListing` with `!O{}`).
- The sample images are the `duckuments` ducks: `page=N` picks one of 128 variants. Swap in your own photos.
- Using `\emo` in your slides? The emoji are Twemoji graphics under CC BY 4.0, so credit them somewhere in your deck, e.g. *“Emoji: Twemoji by Twitter, Inc and other contributors, CC BY 4.0.”*

## License

Pulito is released under the [LaTeX Project Public License](https://www.latex-project.org/lppl.txt), version 1.3c or (at your option) any later version. See [`LICENSE`](LICENSE).
Use it for any talk, commercial or not, with no credit required on your slides. You may also modify and redistribute it; the LPPL asks that a modified version clearly identifies itself as modified (renaming the files is the simplest way), so it can't be mistaken for Pulito.

Copyright © 2026 Giacomo Salici. This work has the LPPL maintenance status *maintained*; the Current Maintainer is Giacomo Salici.

## Credits

Pulito stands on the shoulders of these, none of which is bundled in this repo:

- **[Inter](https://rsms.me/inter/)** typeface by Rasmus Andersson (SIL Open Font License 1.1), via the [`inter`](https://ctan.org/pkg/inter) LaTeX package by Carl-Clemens Ebinger.
- **[Inconsolata](https://ctan.org/pkg/inconsolata)** by Raph Levien, in Michael Sharpe's `zi4` version (SIL Open Font License 1.1).
- **[Twemoji](https://github.com/twitter/twemoji)** graphics © Twitter, Inc and other contributors, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), via the [`twemojis`](https://ctan.org/pkg/twemojis) package by Jost Rossel. `demo/demo.pdf` contains unmodified Twemoji graphics.
- **[duckuments](https://ctan.org/pkg/duckuments)** by Jonathan P. Spratte (LPPL 1.3c): the sample ducks in the demo.
- **[Beamer](https://ctan.org/pkg/beamer)**, **[PGF/TikZ](https://ctan.org/pkg/pgf)** and **[tcolorbox](https://ctan.org/pkg/tcolorbox)**, which do the heavy lifting.

*Designed by hand / Fatto con cura.*
