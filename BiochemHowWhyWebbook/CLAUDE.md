# Biochemistry: How & Why — MyST webbook

This project converts the LaTeX textbook *Biochemistry: How & Why* (Barry Linkletter, UPEI) into a MyST Markdown webbook built with `mystmd`.

## Folders and the read-only rule

| Path | Role |
|---|---|
| `/Users/blink/github/projects/BiochemistryHowWhy/Textbook` | **LaTeX source. READ ONLY. Never edit, create, move, delete, build or run anything in it.** |
| `/Users/blink/github/projects/BiochemistryHowWhyMyST` | The working folder for the conversion. All writing and editing happens here. |
| `BiochemistryHowWhyMyST/BiochemHowWhyWebbook/` (this repo) | The git repository for the webbook. Book files (`myst.yml`, chapters, images, `refs.bib`) go here. |
| `/Users/blink/github/projects/BiochemistryHowWhyImages` | A separate MyST "Images Web Book" (already published). Reference it for conventions; don't edit it unless asked. |

- Read from `Textbook/` freely, but never write to it, not even "harmless" changes such as running `latexmk`, `pdflatex`, image converters or scripts that write output next to the source. To convert an image, write the output inside the webbook repo.
- Copy assets out of `Textbook/graphics/` into the webbook; never move them.
- The rest of `/Users/blink/github/projects/BiochemistryHowWhy/` (`Visualizations/`, `python/`, `styles/`, `Outlines and Notes/`, …) is also source material. Treat it as read-only too unless told otherwise.

## The LaTeX source at a glance

- `main.tex` → `front/00Preamble.tex` (Tufte-book class, custom macros) and `front/00Frontmatter.tex` (title, CC BY-NC-ND 4.0 licence page).
- Chapters: `chapters/01-Introduction.tex`, `02-Foundations.tex`, `03-AtomToMolecules.tex` (the largest, ~200 KB), `04-Water.tex`; appendix `appendix/tools/tools.tex`.
- `chapters/03-AtomToMolecules-cut.txt` is material the author cut. Don't convert it.
- Images in `graphics/<chapter>/`. Many are **PDF** and need converting to PNG or SVG for the web. `graphics/**/files/`, `~unused/` and `.afpub` files are working files, not book content.
- `refs/` holds the author's reading material (PDFs, `.ris`), not a bibliography. `sample-handout.bib` is a template leftover.
- `appendix/tools/resources/` contains bundled JSME/Ketcher web apps. Ask before copying any of it into the webbook.
- `*.aux`, `*.log`, `*.toc`, `main.pdf`, etc. are build output. Ignore them (`main.pdf` is useful to see how a page is meant to look).

## Converting LaTeX to MyST

**Preserve the author's prose exactly.** The author writes all the narrative text himself and does not want it rewritten by an LLM. When converting, change markup only: no rewording, condensing, "improving", reordering or adding sentences. Keep Canadian spelling (litre, microtitre, colour). If text looks wrong (a typo, a broken sentence), leave it as is and list it for the author instead of silently fixing it.

Translation guide for the constructs the source actually uses:

| LaTeX | MyST |
|---|---|
| `\chapter`, `\section`, `\subsection`, `\paragraph` | `#`, `##`, `###`, `####` (one chapter per file or folder) |
| `\label{sec:…}` after a heading | `(sec-…)=` target line before the heading |
| `\ref`, `\vref`, `\autoref` | `[](#label)`; drop varioref's "on the next page" wording |
| `\marginnote{…}`, `\sidenote{…}`, `marginfigure` | `:::{margin}` … `:::` (a numbered `\sidenote` may instead become a footnote `[^n]` if it reads as one) |
| `\textsc{Lead words}` that open a margin note or paragraph | `{smallcaps}`\`Lead words\`, or bold if smallcaps doesn't render well |
| `figure` / `figure*` + `\includegraphics` + `\caption` + `\label` | ```` ```{figure} path ```` with `:label:`, `:alt:`, `:width:`; `figure*` → full width |
| `overpic` (labels drawn over an image) | No direct equivalent: flag it to the author; options are a pre-labelled image or a caption key |
| `\ce{…}` (mhchem) | `$\ce{…}$` (verify it renders in a build) |
| `\qty{10}{\milli\litre}` (siunitx) | Plain text with a non-breaking space, e.g. `10 mL`; inside math use `\mathrm{mL}` |
| `equation`, `align*`, `alignedat` | `$$ … $$ (label)` or ```` ```{math} ```` with `:label:` |
| `itemize`, `compactitem`, `enumerate`, `description` | Markdown lists; `\item[]` headings → a bold line or definition list |
| `quote` (chapter openers) | `>` blockquote, or `:::{epigraph}` |
| `\textit`, `\textbf` | `*…*`, `**…**` |
| `\href{url}{text}`, `\url{…}` | `[text](url)`, `<url>` |
| `\imageswebbook` | Link to the Images Web Book: <https://blinkletter.github.io/BiochemistryHowWhyImages/> |
| `\index{…}` | `{index}` entries (keep them; mystmd index support is limited) |
| `\vspace`, `\smallskip`, `\bigskip`, `\raggedright`, `\centering`, `\tiny`, `\noindent`, `\clearpage`, `\zsavepos`/`\pageparity`/`\checkparity` | Drop: print layout only. `\tiny` image credits → keep the text, as a caption or small note |

- Label naming: keep the author's labels (e.g. `sec:Foundation.Math` → `sec-foundation-math`) so cross-references can be traced back to the LaTeX source.
- Every figure needs `:alt:` text. If it isn't obvious from the caption, draft it and mark it for the author to check.
- Keep image credits and access dates exactly as written.

## Webbook conventions

Follow the Images Web Book (`/Users/blink/github/projects/BiochemistryHowWhyImages/myst.yml`) unless the author decides otherwise:

- `myst.yml` with `site.template: book-theme`, an explicit `toc:`, `bibliography: [refs.bib]`, and author/affiliation as in that file.
- Licence: the LaTeX book says **CC BY-NC-ND 4.0** (the Images book uses CC-BY-NC-4.0). Confirm with the author before setting it.
- Deploy to GitHub Pages with the same workflow as `BiochemistryHowWhyImages/.github/workflows/deploy.yml` (`npm install -g mystmd`, `myst build --html`).
- Suggested layout: `chapters/01-introduction/…`, matching the LaTeX chapter numbers, with each chapter's images beside it in an `images/` folder.
- Interactive and computed content (py3Dmol, matplotlib from `BiochemistryHowWhy/Visualizations/`) may become `.ipynb` pages later. Ask before adding notebooks or Python dependencies.

## Tooling

- `mystmd` is **not installed** yet: `npm install -g mystmd` (Node is at `/usr/local/bin/node`). Preview with `myst start` from the repo root; build with `myst build --html`.
- Jupyter is not installed. Python 3 is `/usr/bin/python3`.
- To convert PDF figures to PNG on macOS: `sips -s format png in.pdf --out <webbook>/…/out.png` (write the output into the webbook, never into `Textbook/`).

## Git

- This repo is `BiochemHowWhyWebbook/` (branch `main`, no remote yet). Commit only when asked.
- The `Edit` deny rule protecting `Textbook/` lives in `/Users/blink/github/projects/BiochemistryHowWhyMyST/.claude/settings.json`, outside this repo.
- `.gitignore` already covers `_build/`, notebook checkpoints, Python/Node clutter and `.DS_Store`.
