# Biochemistry: How & Why — LaTeX source

Tufte-book textbook. Copied from `BiochemistryHowWhy/Textbook` on 2026-12-02,
converted to BibTeX-managed references (biblatex + biber) and restructured for growth
(topic-named files, one label scheme, cleveref).

## Build

Needs TeX Live 2025 or later (tested with TeX Live 2026).

```bash
cd textbook
latexmk          # pdflatex → biber → makeindex → pdflatex …, as many passes as needed
latexmk -c       # remove build files, keep main.pdf
```

Before each biber run, latexmk runs `tools/checkbib.py`. A broken `.bib` entry (for example a
missing `}`) stops the build with the file and line. Without the check, biber would fail and
every citation would come out undefined. Warnings are printed and the build continues.
`BHW_NOCHECK=1 latexmk` skips the check.

While writing, uncomment `\includeonly{chapters/<slug>}` in `main.tex` to rebuild only
that chapter. References into other chapters keep the values from the last full build.

## Layout

| Path | Contents |
|---|---|
| `main.tex` | Class, preamble inputs, book metadata, parts, `\include` of each chapter, `\appendix`, index |
| `preamble/fonts.tex` | Fonts |
| `preamble/packages.tex` | General packages, `\graphicspath` |
| `preamble/bibliography.tex` | biblatex setup and the citation commands |
| `preamble/links.tex` | hyperref options, varioref, cleveref, `\sidelabel`, link macros |
| `preamble/macros.tex` | Text macros (`\term`, `\tss`, `\openepigraph`, …) |
| `preamble/index.tex` | makeidx |
| `front/frontmatter.tex` | Title page, copyright, contents, list of figures |
| `chapters/<slug>.tex` | One file per chapter: `introduction`, `foundations`, `molecules`, `water` |
| `appendix/tools/tools.tex` | Appendix A (and its downloadable resources) |
| `chapters/_template.tex`, `bib/_template.bib` | Starting point for a new chapter |
| `bib/<slug>.bib` | **One BibTeX database per chapter/appendix** |
| `graphics/<slug>/` | Figures, one folder per chapter (paths are relative to `graphics/`) |
| `back/bibliography.tex` | Book-wide alphabetical bibliography (back matter) |
| `tools/checkbib.py` | Checks the `.bib` files (see *Checking the `.bib` files*) |
| `refs/` | Source PDFs and publisher `.ris` files collected while writing (PDFs are git-ignored) |
| `attic/` | Files no longer used by the build (old class/styles, cut text) |
| `tufte-book.cls`, `tufte-common.def` | Local copy of tufte-latex, **with one patch** (see below) |

Parts and `\appendix` live in `main.tex`, so chapters can be reordered freely.

### Adding a chapter

1. Pick a one-word slug, e.g. `enzymes`.
2. Copy `chapters/_template.tex` → `chapters/enzymes.tex` and `bib/_template.bib` → `bib/enzymes.bib`;
   replace `slug` with `enzymes` throughout.
3. Add `\include{chapters/enzymes}` to `main.tex`; put figures in `graphics/enzymes/`.

## Cross-references

Label scheme: **`<type>:<chapter-slug>:<name>`**

| Type | Use | Example |
|---|---|---|
| `ch` | chapter | `ch:water` (no name part) |
| `sec` | section *and* subsection | `sec:molecules:bonds-ionic` |
| `fig` | figure (label after `\caption`) | `fig:molecules:butane-pes` |
| `tab` | table | `tab:water:pka` |
| `eq` | equation | `eq:molecules:gibbs` |
| `sn` | a sidenote | `sn:molecules:skiptoend` |

Refer to labels with cleveref; it writes the type name, so never type "Figure~" yourself:

| Write | Get |
|---|---|
| `\cref{fig:molecules:ethene}` | Figure 3.21 |
| `\cref{fig:a,fig:b}` | Figures 3.21 and 3.22 (ranges are compressed: "Figures 1.4 to 1.7") |
| `\vref{fig:molecules:ethene}` | Figure 3.21 on the next page (page phrase only when it is on another page) |
| `\cref{sec:tools:chemdraw}` | Appendix A.9 |
| `\cref{eq:molecules:gibbs}` | Equation (3.4) |
| `\vref{sn:molecules:skiptoend}` | note 11 on page 43 |
| `\hyperref[sec:introduction:res-bib]{bibliography}` | the word "bibliography" as a link |

**Inside a `\sidenote`, use `\sidelabel{sn:…}` instead of `\label`.** Tufte sidenotes don't
tell cleveref their type or number, so a plain `\label` there resolves to the enclosing section.

### Patch to `tufte-common.def`

From TeX Live 2025, amsmath (loaded by `mhchem` and `mathtools`) resets `\label` inside
every float. tufte-book saves a float's `\label` until its caption has been numbered, so
without the patch every figure label pointed at the *section* number. The fix re-applies
tufte's `\label` capture inside the float (marked `[BHW 2026-12]`). Keep it if you update
the class files.

## Margin material

Margin notes, sidenotes and margin figures are placed by **marginfix**: they stack in
source order and never overlap, and a note that does not fit moves to the next page.
**Do not give them offsets** (`\marginnote[-3em]`, `\sidenote[][-5em]`,
`\sidecite[-2em]`, `\begin{marginfigure}[-4em]`). Under marginfix an offset only
shifts the text inside its box, so a negative one draws the note over its neighbour.
If a note must sit lower, move it later in the source.

| Write | Get |
|---|---|
| `\begin{reviewnote}{Organic Chemistry} … \end{reviewnote}` | Margin box headed "Organic Chemistry Review" |
| `\begin{activitynote} … \end{activitynote}` | Margin box headed "Activity Opportunity" |
| `\begin{asidenote}{LLM confession} … \end{asidenote}` | Margin box with any heading |
| `\figcredit{Image made using ChemDoodle.}` | Small-print credit under a figure, inside a caption, or in a margin note |

The look of all of these is set once in `preamble/macros.tex`.

Captions of in-text figures are part of the float, which marginfix cannot see.
`preamble/packages.tex` reserves the margin beside each figure placed "here" (patch
marked `[BHW 2026-12]`), so notes are not placed over its caption.

## Link macros

| Command | Result |
|---|---|
| `\openstax{organic-chemistry}{7-10-the-hammond-postulate}{Hammond postulate}` | Link to that OpenStax page |
| `\openstaxbook{organic-chemistry}{Organic Chemistry}` | Link to the book's landing page |
| `\imageswebbook` / `\imageswebbook[path/page.html]` | "Images Web Book", linked to its home page or to one page |
| `\term{lattice energy}` / `\term[bond!covalent]{covalent bonds}` | Key term in small caps, added to the index |

## References

Each chapter is wrapped in its own reference section that reads only its own database:

```latex
\chapter{Into Water}
\label{ch:water}
\begin{refsection}[bib/water.bib]
\nocite{*}          % chapter bibliography lists entries in .bib-file order
...
\end{refsection}
```

### Citation commands

| Command | Result |
|---|---|
| `\sidecite{key}` | Full reference in a numbered sidenote |
| `\citefull{key}` | Full reference typeset in place, e.g. inside a sidenote that also has prose or an image |
| `\snlabel{key}` | Inside such a sidenote: record that *this* sidenote cites `key` |
| `\citesn{key1,key2}` | Superscript, linked number(s) of the sidenote(s) citing those keys |
| `\snref{key}` | "note 6 on the previous page"-style reference to that sidenote |
| `\bibtopic{keyword}` | In the chapter's *Bibliography* section: list every entry whose `keywords` contains `keyword` |
| `\bibothers` | After the last `\bibtopic`: list, under *Other references*, every entry of the chapter that no `\bibtopic` printed. Prints nothing if there are none. A chapter without it gets the list at its end |

In the chapter bibliography each entry is labelled with the number of the sidenote that
cited it (blank if it was not cited), and ends with linked "cited on page …" back-references.

### `.bib` field conventions

| Field | Use |
|---|---|
| `keywords` | Topic group(s) for `\bibtopic`. An entry whose keywords match no `\bibtopic` in its chapter appears under *Other references*. Use `unlisted` to keep an entry out of the lists on purpose (kept for later, or printed inline with `\citefull`). |
| `addendum` | Access note: `Open access`, `Subscription access`, `Inter-library loan` (may contain `\url`/`\href`). |
| `annotation` | Your commentary. Printed only in the chapter bibliography, never in the sidenote. |
| `journaltitle` | ISO/ACS abbreviation (`J. Chem. Educ.`), as the ACS style expects. |

Keys are `FirstauthorYEAR` (`Partensky1999`) and must be unique across the whole book.
To cite something from another chapter's database, list both files:
`\begin{refsection}[bib/enzymes.bib,bib/molecules.bib]`.

The back matter has a book-wide **Bibliography**: every entry of every chapter,
alphabetical, without annotations (`back/bibliography.tex`; delete its `\input` line in
`main.tex` to drop it). When you add a chapter, add its `.bib` to the file list there.

### Checking the `.bib` files

```bash
python3 tools/checkbib.py
```

Errors (exit status 1): a key used in two files, a cited key missing from the chapter's
database. Warnings: no `keywords` or none that the chapter prints, no `addendum`, no
year, an author without given names, a `.bib` missing from the book-wide list. latexmk runs
it automatically before biber (see *Build*). Run it by hand after an export from your
reference manager.

### Adding a reference

1. Add the entry to the chapter's `.bib` (paste from Zotero/JabRef/BibDesk or the publisher's "export BibTeX"), adding `keywords` and `addendum`.
2. Cite it with `\sidecite{Key}` (or `\citefull` + `\snlabel` in a composite note).
3. If its topic group is new, add `\paragraph{…} … \bibtopic{newgroup}` to the chapter's Bibliography section.

### Managing the `.bib` files with a reference manager

The `.bib` files are plain text, so editing them by hand works. Using a reference manager is easier once a
chapter has more than a few dozen entries. Two setups preserve this book's custom
fields (`keywords`, `addendum`, `annotation`):

**Zotero + Better BibTeX** (best if you collect papers in Zotero already)
1. Install the Better BibTeX plugin. In its settings choose *biblatex* export, and under
   *Citation keys* pin keys so they never change (keys are used in the text).
2. Make one collection per chapter. Import the chapter's existing `.bib` into it
   (*File → Import*, "place in a new collection"), so Zotero starts from the current entries.
3. Store the custom fields in Zotero:
   - `keywords` ← Zotero **tags** (export tags as keywords).
   - `addendum`, `annotation` ← the **Extra** field, one per line:
     `tex.addendum: Open access` and `tex.annotation: My comment…`
   - Journal abbreviation (*J. Chem. Educ.*) ← Zotero's *Journal Abbr* field, with Better
     BibTeX set to use it for `journaltitle`.
4. Right-click the collection → *Export Collection…* → *Better BibLaTeX* with
   **Keep updated**, saving over `bib/<chapter>.bib`. Edits in Zotero now update the file.
5. The exported file is regenerated, so comments and entry order in it are not kept.
   Topic groups are unaffected (they come from `keywords`). Within a group, entries
   print in file order (`sorting=none`), which becomes Zotero's export order.
6. After the first export, run `python3 tools/checkbib.py` and do a full build, and
   compare a chapter bibliography with the previous PDF.

**JabRef** (Windows/macOS/Linux) or **BibDesk** (macOS) edit the `.bib` files directly,
keep any custom field and the entry order, and need no export step. In JabRef, open the
file in *biblatex mode* and add `keywords`, `addendum` and `annotation` to the entry editor's
custom tab.
