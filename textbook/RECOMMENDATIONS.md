# LaTeX review: compiling cleanly and growing the book

Review of the textbook as copied on 2026-12-02 (4 chapters + 1 appendix, ~4,000 lines).
Part 1 lists what was already changed. Part 2 lists recommendations, most important first.

Before: compiles with 9 duplicate labels, no index generated, 196 warnings, references typed by hand.
After sections 1–5: 0 errors, 0 undefined or duplicate references, 0 "Marginpar moved" or float warnings, index built, references in BibTeX.

**Still open (2026-12-03):**
1. Chapter 4's *Lesson Plan* is still a copy of chapter 3's (`TODO` in `chapters/water.tex`).
2. `\imageswebbook` links go to the Images Web Book's home page (0 of 21 have a page path);
   waits on the web book having one page per figure.
3. The index has 38 entries; `glossaries-extra` for acronyms (AO, MO, HAO, TS…) is not set up.
4. Check by eye where marginfix placed notes lower than before; move a note's source
   earlier where it reads badly.
5. Check the four corrections made while converting references (Part 1, below).

---

## Part 1 — Already done

| Change | Where |
|---|---|
| All references (64 entries in total) moved from `\newcommand{\refXxx}{…}` macros into **one BibTeX file per chapter** (`bib/`). Full author lists taken from your `.ris` files where the text said "et al." | `bib/*.bib` |
| biblatex + biber (`chem-acs` style tuned to your existing look): full reference in the sidenote, topic-grouped chapter bibliography, entries labelled by sidenote number, linked "cited on page …" back-references | `front/00Bibliography.tex`, every chapter |
| `tufte-book` now loads with `nobib` so it no longer pulls in natbib/bibentry (that removed the old `\nobibliography*` warning) | `front/00Preamble.tex` |
| Fixed 9 duplicate labels (e.g. the *Ethene* subsection reused `subsec:MAW.mo.ethaneMOs`; chapter 4 reused chapter 3's labels; the Fischer macro planted a label each time it was used) | ch. 1–4 |
| PDF metadata title was `Mechanisms`, now the book title | `front/00Preamble.tex` |
| `../graphics/…` image path made relative to `graphicspath` | ch. 3 |
| Chapter 2 given the same *Resources → Bibliography* section as the others (Deevey + the OpenStax review books) | ch. 2 |
| `latexmkrc` (one-command build; also runs makeindex, which never ran before, so `\printindex` was empty) and `.gitignore` (build files, and the copyrighted PDFs in `refs/`) | `textbook/` |
| Long DOIs/URLs may break anywhere in the margin column (overfull lines 19 → 15) | `front/00Bibliography.tex` |

Corrections made while converting (please check): *J. Membrain Biol.* → *J. Membr. Biol.*; "Daniel Lane, M." → "Lane, M. Daniel"; *J. Chem. Ed.* → *J. Chem. Educ.*; macro `\refMurko` → key `Murcko1996`.
`Catling2020` (*Sci. Adv.*, fully open access) was marked "Subscription access": corrected to *Open access* in section 5.
`Humbel2007` and `Carissan2008` were defined but never used; they are in the `.bib` with no keyword.
The OpenStax entries (now `bib/foundations.bib`) were given full names and years in section 5.

---

## Part 2 — Recommendations

### 1. Toolchain — done

* TeX Live 2026 is installed and its `biber` works; the README workaround was removed.
* Build with `latexmk` (configured), never by hand.

### 2. Book structure — done (2026-12-02)

| Change | Where |
|---|---|
| `\documentclass` is in `main.tex`; the preamble is split into `preamble/{fonts,packages,bibliography,links,macros,index}.tex`; makeidx moved out of `main.tex` | `main.tex`, `preamble/` |
| `\part{Molecules}`, `\appendix` and `\part{Appendices}` moved into `main.tex`. The tools appendix is now **Appendix A** (title no longer needs "Appendix:"), and references into it say "Appendix A.9" | `main.tex`, ch. 3, appendix |
| Files named by topic: `chapters/{introduction,foundations,molecules,water}.tex`, matching `bib/<slug>.bib` and `graphics/<slug>/` | everywhere |
| `\includeonly{…}` line ready to uncomment | `main.tex` |
| Chapter template + template `.bib` with the refsection, label prefixes and section stubs | `chapters/_template.tex`, `bib/_template.bib` |
| Unused files moved to `attic/` (`tufte-handout.cls`, `tufte.bst`, `sample-handout.bib`, `JAmChemSoc.bst`, `chembst/`, `CitationZoteroStyle.csl`, the cut text of ch. 3) | `attic/` |

Still yours to do: chapter 4's *Lesson Plan* is still a copy of chapter 3's (marked `TODO` in `chapters/water.tex`).

### 3. Cross-references and navigation — done (2026-12-02)

| Change | Where |
|---|---|
| All labels renamed to `<type>:<chapter>:<name>` (`sec:molecules:bonds-ionic`, `fig:introduction:earth-rocks`, `eq:molecules:gibbs`, `sn:molecules:skiptoend`); subsections use `sec:` too | every chapter |
| `cleveref` loaded (`capitalise, noabbrev, nameinlink`). All 148 `\ref`/`\vref`/`\autoref` uses converted; hand-typed "Figure~", "section~", "chapter~" removed. Lists merged: `\cref{fig:a,fig:b}` → "Figures 1.4 to 1.7" | every chapter, `preamble/links.tex` |
| `\sidelabel{…}` for labels inside sidenotes (`\snlabel`/`\snref` use it), so they read "note 13 on the previous page" | `preamble/links.tex` |
| 7 `\hypertarget` + `\href{#…}` pairs replaced by plain labels and one `\hyperref[…]{…}` | ch. 1, 3, 4, appendix |
| 162 OpenStax links now use `\openstax{book}{page}{text}` / `\openstaxbook{book}{text}` | ch. 2, 3 |
| `\imageswebbook[path]` can link to one page of the Images Web Book (existing uses unchanged) | `preamble/links.tex` |
| `\term{…}` (small caps + index entry) defined and applied to the 26 key terms already set in lowercase `\textsc` | ch. 1, 3 |

**Bugs found and fixed while doing this**

* **TeX Live 2025+ broke every figure reference.** amsmath now resets `\label` inside floats, which defeats tufte-book's deferred-label trick, so "Figure~\ref{…}" printed the *section* number (e.g. "Figure 3.6.1"). Patched in `tufte-common.def` (marked `[BHW 2026-12]`).
* The Earth-rocks figure (ch. 1) had resolved to "1.2" (the section) even before; it now reads "Figure 1.3".
* Seven chapter-2 cover images had `fig:` labels but are captionless margin notes, so the labels could only point at the section. Nothing referred to them; they were removed. Use `marginfigure` + `\caption` if you want to refer to them.

Still open from this section:
* Give the `\imageswebbook` calls a page path once the Images Web Book has one page per figure.
* Only ~40 index entries so far. Use `\term` for new key terms; consider `glossaries-extra` for acronyms (AO, MO, HAO, TS…).

### 4. Markup that will not scale — done (2026-12-03)

| Change | Where |
|---|---|
| **marginfix** loaded: margin notes, sidenotes and margin figures stack without overlapping. **"Marginpar moved" warnings: 169 → 0** | `preamble/packages.tex` |
| All manual offsets removed (69 `\marginnote[…]`, 57 `\sidenote[][…]`, 7 `\sidecite[…]`, 14 `\begin{marginfigure}[…]`); under marginfix, negative offsets draw a note over its neighbour | every chapter |
| Margin boxes are environments: `reviewnote` (37: Organic/General Chemistry, Biology, Chemistry & Physics), `activitynote` (4), `asidenote` (2: Review Opportunity, LLM confession) | every chapter, `preamble/macros.tex` |
| `\figcredit{…}` replaces all 73 hand-made `\vspace…\\ \raggedright \tiny …` credit tails | every chapter, `preamble/macros.tex` |
| Small fixes: `\center` → `\centering` (61); `$\rm 8^{th}$`, `$\rm S_N1$` … → text (28); `[h!]` → `[htbp]` (51 floats, 14 warnings gone); `mhchem` `version=4`; `\texorpdfstring` for σ/π in headings; plain title for the PDF metadata (hyperref warning gone); Markdown `*UCSF ChimeraX*` → `\textit`; "Bibiography" typo | ch. 1–4, appendix, `main.tex` |

**Found and fixed while doing this:** marginfix cannot see tufte's captions of in-text
figures (tufte `\smash`es them into the margin), so it slid notes up over them. A patch in
`preamble/packages.tex` (marked `[BHW 2026-12]`) reserves the margin beside every figure
placed "here", using the caption's real height. Figures at the top or bottom of a page
did not need this.

Result: 0 errors, 0 undefined references, 0 "Marginpar moved", 0 float warnings; 109 pages
(was 107, because notes no longer overlap). An automated check of the PDF finds no
overlapping margin text.

Still yours to do:
* ~~134 `\vspace` remain~~ Done (2026-12-03): all removed. Zero-width and trailing gaps
  (end of notes and figures) deleted; real gaps are `\smallskip`/`\medskip`; the gap between
  margin notes is one setting, `\marginparpush` (18pt) in `preamble/packages.tex`.
* ~~Hand-typed caption arrows~~ Done (2026-12-03): all 73 (`\\ $\longleftarrow$ \\`,
  `$\uparrow$`, `$\downarrow$`) are now `\figpointer{left|right|up|down}`, an arrow on its
  own line, defined in `preamble/macros.tex`. While doing this, the margin reservation was
  extended to full-width figures (`figure*`), whose captions hang in the margin below the
  image; a margin figure had been placed over one.
* Some notes now sit lower than before, next to the following paragraph, because
  marginfix places them at their anchor. Where that reads badly, move the note's source
  earlier.

### 5. Managing references with BibTeX — done (2026-12-03)

| Change | Where |
|---|---|
| **Safety net:** `\bibothers` lists, under *Other references*, any entry that no `\bibtopic` in the chapter printed. It prints nothing when there are none, and runs at the chapter's end if a chapter forgets it. Keyword `unlisted` opts an entry out on purpose | `preamble/bibliography.tex`, every chapter, template |
| **Checker:** `python3 tools/checkbib.py` flags duplicate keys, cited keys missing from the chapter's database, entries that would land in *Other references*, missing access notes, years and given names, and `.bib` files missing from the book-wide list | `tools/checkbib.py` |
| **Book-wide bibliography** in the back matter: all 64 entries, alphabetical, no annotations | `back/bibliography.tex`, `main.tex` |
| Workflow for Zotero + Better BibTeX (auto-export per chapter, tags → `keywords`, Extra → `addendum`/`annotation`), or JabRef/BibDesk | README, *Managing the `.bib` files* |
| OpenStax entries completed: full author names; years for Calculus (2016), Biology 2e (2018), Chemistry: Atoms First 2e (2019, which also has a fifth author, E. J. Neth), Organic Chemistry (2023) | `bib/foundations.bib` |
| Access notes added where certain: `Catling2020` → Open access (*Sci. Adv.* is fully open access); Vaswani2017, Zhang2023 (MDPI), Darwent1970 (NIST PDF), Nobel pages, HuLiS → Open access; Harned1932 → Subscription access | `bib/*.bib` |
| Keyword `unlisted` given to the 6 entries in the annotated reactions list and the 3 "kept for later" entries (Humbel2007, Carissan2008, Harned1932), which were never meant to be listed | `bib/molecules.bib`, `bib/water.bib` |

Since then the 8 remaining warnings were resolved (keywords, access notes and years
filled in), and latexmk runs the checker before every biber run, stopping the build on a
broken entry. `tools/checkbib.py` now reports 0 errors and 0 warnings.
