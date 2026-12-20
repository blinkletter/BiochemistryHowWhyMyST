# Webbook v2: structure, reasons, and how to grow it

*Biochemistry: How & Why*, MyST webbook, version 2. Set up 2026-12-04 with mystmd 1.15.0.

This folder is a template for the book. It has every chapter of the LaTeX textbook (`../textbook/`) as an empty page, with the textbook's headings and labels but none of its prose. The content is to be migrated by hand. Everything below was built and checked: the HTML site and the PDF both build with no warnings or errors.

---

## 1. Quick start

```bash
cd webbook-v2
../tools/node_modules/.bin/myst start          # live preview at http://localhost:3000
../tools/node_modules/.bin/myst build --html   # static site in _build/html
../tools/node_modules/.bin/myst build --pdf    # book PDF in exports/biochemistry-how-why.pdf
python3 tools/check.py                         # house-rule checks (run before committing)
```

mystmd is installed locally in `../tools/node_modules` (it isn't installed globally). `npm install -g mystmd` lets you type plain `myst`.

---

## 2. Layout

```
webbook-v2/
├── myst.yml                    project config: toc, bibliography, numbering, PDF export
├── index.md                    home page (front matter, contents)
├── STRUCTURE.md                this report (excluded from the build)
├── README.md                   short pointer to this file (excluded)
├── styles/bhw.css              web styling: admonition colours, right-half boxes, no bottom reference list
├── assets/placeholder.png      shared placeholder image for figure stubs
├── chapters/
│   ├── introduction/           one folder per chapter, named by the textbook slug
│   │   ├── introduction.md     the chapter page
│   │   ├── notebooks/          this chapter's Jupyter notebooks (.ipynb), with their own data/ and images/
│   │   └── images/             web images (PNG/JPG/SVG) used by this chapter's .md pages
│   ├── foundations/
│   ├── molecules/              a long chapter, split into pages:
│   │   ├── molecules.md        landing page: opener and Lesson Plan (3.1)
│   │   ├── elements.ipynb      one page per LaTeX \section (3.2, 3.3, ...); this one is a notebook
│   │   ├── ...
│   │   └── resources.md
│   └── water/
├── appendix/
│   └── tools/                  Appendix A
├── authoring/style-guide.md    every building block, rendered: the snippet library
├── _templates/                 copy-from templates (excluded from the build)
│   ├── chapter.md
│   ├── section-page.md
│   └── notebook-page.ipynb     a section page as a notebook (copy of elements.ipynb)
├── templates/latex-book/       local copy of the PDF template (adds mhchem, siunitx)
└── tools/check.py              checks labels, citations, numbering, forbidden syntax
```

The `.bib` files are not here: `myst.yml` reads them from the shared top-level `../bibliography/` folder (§6).

### Why this layout

| Decision | Reason |
| --- | --- |
| **One folder per chapter, named by slug** (`chapters/water/`), not by number (`04-water/`) | Same slugs as the LaTeX book (`textbook/chapters/water.tex`, `bibliography/water.bib`, `textbook/graphics/water/`), so a file in one edition points to its twin in the other. Chapters can be reordered without renaming folders, which would change every URL and image path. |
| **Images inside the chapter folder** | A chapter folder can be moved, copied or split as a unit. Paths in the page stay short (`images/x.png`). |
| **Long chapters split into section pages** | `molecules.tex` is about 1800 lines (around 200 KB). As one web page that means slow loading, a long scroll and a crowded contents sidebar. One page per `\section` keeps pages readable, and the PDF puts them back together as one chapter (§7). |
| **Parts are toc groups** (`title: Molecules`) | Same as `\part` in `main.tex`. Parts live only in `myst.yml`, so chapters move between parts without editing the pages. |
| **`_templates/` and `authoring/`** | The templates are what you copy. The style guide shows how each block renders and is the source to copy blocks from. |
| **`templates/latex-book/` in the project** | The stock template can't typeset `\ce{}` and has nowhere to style the PDF. A local copy fixes both and doesn't change when the online template changes. |

---

## 3. Pages, toc and URLs

The toc in `myst.yml` is the single list of what is in the book and in what order:

```yaml
toc:
  - file: index.md
  - file: chapters/introduction/introduction.md
  - file: chapters/foundations/foundations.md
  - title: Molecules                       # a part
    children:
      - file: chapters/molecules/molecules.md
        children:                          # a split chapter
          - file: chapters/molecules/elements.ipynb
          ...
      - file: chapters/water/water.md
  - title: Appendices
    children:
      - file: appendix/tools/tools.md
  - file: authoring/style-guide.md         # remove before publishing (§7)
```

`site.options.folders: true` gives URLs that follow the folders: `/chapters/molecules/bonds`. **Once the book is published, don't rename a slug or a page file.** Readers' links and bookmarks point to these URLs.

---

## 4. Numbering

Numbers match the LaTeX book: chapter 3, section 3.5, subsection 3.5.1, Figure 3.12, Table 3.2, Equation (3.4), Appendix A, section A.1, Figure A.1.

MyST numbers chapters and sections automatically from the toc order (`numbering: title: true, headings: true` in `myst.yml`). It can't prefix **figures, tables and equations** with the chapter number, and by default it restarts their count on every page. So each page carries a small numbering block in its frontmatter:

```yaml
# chapter page (single page, or the landing page of a split chapter)
numbering:
  title:
    offset: 0          # "this page is a chapter", even inside a part
  figure:   { start: 1, enumerator: "3.%s" }   # restart, prefix with 3
  table:    { start: 1, enumerator: "3.%s" }
  equation: { start: 1, enumerator: "3.%s" }

# section page of a split chapter
numbering:
  title:
    offset: 1          # "this page is a section of the chapter above"
  figure:   { enumerator: "3.%s" }             # no start: carry on counting
  table:    { enumerator: "3.%s" }
  equation: { enumerator: "3.%s" }
```

`myst.yml` sets `continue: true` for figures, tables and equations, so the count runs on across the pages of a split chapter (Figure 3.1 on `elements.ipynb`, then 3.2 on `periodic-table.md`). The next chapter's `start: 1` resets it.

**Why `offset`?** A toc group (a part) adds a level, so without `offset: 0` the first chapter in *Molecules* was numbered 2.7 instead of 3.

**Appendices** turn off title numbering and put the letter in the enumerators (`heading_1`/`heading_2: "A.%s"`, `figure: "A.%s"`). See `appendix/tools/tools.md`.

**Cost of this approach:** the chapter number is written into the frontmatter of each of the chapter's pages. If you reorder chapters, update those numbers. `tools/check.py` reports a folder whose pages disagree, and a chapter whose first page does not reset the counters.

The home page and style guide turn numbering off (`title: false`), so they don't take chapter numbers.

---

## 5. Labels and cross-references

The scheme is the LaTeX book's `<type>:<chapter>:<name>` with hyphens:

| Type | Example | Where |
| --- | --- | --- |
| chapter | `ch-water` | `label:` in the frontmatter |
| section (any depth) | `sec-molecules-bonds-ionic` | `(sec-molecules-bonds-ionic)=` on the line before the heading; on a section page, `label:` in its frontmatter |
| figure | `fig-water-pka` | `:label:` |
| table | `tab-water-pka` | `:label:` |
| equation | `eq-molecules-gibbs` | `$$ … $$ (eq-molecules-gibbs)` |
| admonition | `aside-water-name`, `fact-…`, `deeper-…`, `warn-…` | `:label:` (optional) |

The textbook's existing labels were carried over (`sec:introduction:why` → `sec-introduction-why`). Sections that had no label in LaTeX got one in the same pattern.

Labels are global across the whole book, so `[](#fig-water-pka)` works from any page and writes "Figure 4.3" itself (like `\cref`). Use `[your words](#label)` for a custom link text. Never type "Figure 4.3" by hand.

---

## 6. References

### Where the references come from

Each chapter keeps its own BibTeX file in the top-level `bibliography/` folder, **shared with the LaTeX book**. Both read the same files in place:

```yaml
bibliography:
  - ../bibliography/introduction.bib   # chapters/introduction
  - ../bibliography/foundations.bib    # chapters/foundations
  ...
```

You edit a reference once (in Zotero, JabRef or by hand), and both editions pick it up. The field conventions, key format and Zotero/Better BibTeX setup are in `bibliography/README.md`. `textbook/tools/checkbib.py` checks every file in the folder.

**What was tested:** a `bibliography:` field in a page's frontmatter does **not** make that page's citations resolve; only the list in `myst.yml` does. MyST merges all the listed files into one pool. So "one `.bib` per chapter" is an organisational rule, not a scope rule, and keys must be unique across the book. The LaTeX book already requires that, and `checkbib.py` and `tools/check.py` both check for it.

> **Note:** `introduction.bib` is a Zotero export with three keys in lowercase (`burns2009`, `catling2020`, `lyons2024`). Cite them exactly like that (`[@burns2009]`), or rename them to `Burns2009` etc. in the `.bib` and in `textbook/chapters/introduction.tex` together.

### How citations appear (no reference list at the bottom)

| Write | Web |
| --- | --- |
| `[@Lane1986]` | (Lane & Talalay, 1986) |
| `@Lane1986` | Lane & Talalay (1986) |
| `[@Lane1986; @Partensky1999]` | two citations in one bracket |
| `[see @Lane1986, p. 194]` | with prefix and page |
| `` {cite:t}`Lane1986` `` | narrative, role syntax (works inside admonitions and tables) |

Hovering over a citation shows the full entry, and clicking it opens the DOI or URL. `styles/bhw.css` hides the theme's automatic reference list at the bottom of each page (`section.myst-bibliography`), as you asked. Footnotes aren't used. A note that would have been a `\sidenote` or footnote becomes an **aside** admonition in the text (§7), and `tools/check.py` reports any `[^1]` footnote it finds.

The chapter's **Resources > Bibliography** section (the annotated, topic-grouped reading list) is your own content, not the automatic list, so the stubs keep it. Write it as a list: `- @Key --- annotation`. The `.bib` `annotation` field isn't printed by MyST, so the annotation text goes in the page.

The PDF gets an ordinary bibliography at the end of the book.

### LaTeX → MyST for citations

| LaTeX | MyST |
| --- | --- |
| `\sidecite{Key}` | `[@Key]` in the sentence; if the sidenote also had text, an aside with `` {cite:t}`Key` `` and the text |
| `\citefull{Key}` + `\snlabel` | aside admonition: `` {cite:t}`Key` `` plus your text |
| `\citesn`, `\snref` | `[](#aside-chapter-name)`, a link to a labelled aside |
| `\bibtopic{kw}` | a bold topic line and a bullet list of `@Key --- annotation` |

---

## 7. Admonitions

Four kinds, each in three flavours. All of them render on `authoring/style-guide.md`.

| Kind | Source | Colour |
| --- | --- | --- |
| Warning | `:::{warning} Title` | theme orange |
| Fun fact | `:::{admonition} Fun fact` + `:class: bhw-funfact` | pink `#db2777` |
| Going deeper | `:::{admonition} Going deeper` + `:class: bhw-deeper` | green `#16a34a` |
| Aside | `:::{admonition} Aside` + `:class: bhw-aside` | purple `#7c3aed` |

| Flavour | Add | Example |
| --- | --- | --- |
| Standard | nothing | `:class: bhw-aside` |
| Dropdown | `dropdown` (built into MyST; add `:open:` to start open) | `:class: bhw-deeper dropdown` |
| Right half | `bhw-right`, **and** put the box and the paragraphs beside it in a `bhw-wrap` div | see below |

```markdown
::::{div}
:class: bhw-wrap

:::{admonition} Fun fact
:class: bhw-funfact bhw-right
The box.
:::

The paragraph(s) that flow around the box.
::::
```

**Why the wrapper div?** The book theme lays each page out as a CSS grid, and a grid item can't float, so a bare `bhw-right` box sits on the right with empty space beside it. Inside the `bhw-wrap` div the box floats normally. The div also ends the float: text after `::::` always starts below the box, so a long box never runs into the next heading. On phones (narrower than 768 px) the box goes full width. `tools/check.py` warns about a `bhw-right` box outside a wrapper. Figures can float the same way with `:class: bhw-right-figure`. A small image with no caption (an `{image}` directive) floats right with `:class: bhw-right-image`, or left with `:class: bhw-left-image`. It keeps its `:width:` on phones too, so give it a small one, such as `100px`. Leave out `:align:`.

The titles ("Fun fact", "Going deeper", "Aside") are free text. Change them per box ("Did you know?", "The maths") and the colour still comes from the class.

### Mapping the LaTeX margin material

| LaTeX | Webbook |
| --- | --- |
| `\sidenote{…}`, `\marginnote{…}` | aside (standard, or right-half when it is short and belongs beside a paragraph) |
| `reviewnote` ("Organic Chemistry Review") | going deeper, titled "Organic Chemistry Review", often a dropdown |
| `activitynote` | an admonition titled "Activity Opportunity" (aside, or add a fifth class if you want a colour of its own) |
| `asidenote{Heading}` | aside titled with that heading |
| `marginfigure` | a figure with `:class: bhw-right-figure` in a `bhw-wrap` div, or an ordinary figure |

### In the PDF

The LaTeX export turns every admonition into a plain framed box with a bold title. Colours, the right-half float and dropdowns don't carry over: dropdowns print expanded, so nothing is lost, and right-half boxes print full width before their paragraph. Write each box so it reads well on its own, and let the title say what kind of box it is. To colour the boxes in print, edit `templates/latex-book/template.tex` (§9, recommendation 6).

---

## 8. Figures and tables

```markdown
:::{figure} images/ab-elements-earth.png
:label: fig-molecules-elements-earth
:alt: Bar chart of the abundance of the elements in the Earth's crust.
:width: 80%

**Elements of the Earth.** Caption text. Image credit and access date.
:::

:::{table} **Short title.** Caption text.
:label: tab-water-pka
:align: center

| Acid | p$K_\mathrm{a}$ |
| :--- | ---: |
| Acetic acid | 4.76 |
:::
```

- Every figure has `:label:` and `:alt:` (`tools/check.py` enforces both). Captions start with a bold short title, the web version of the textbook's `\textsc{Short title}`.
- Images go in the chapter's `images/` folder. Most textbook graphics are PDF, which browsers can't show inline. Convert them to PNG (about 1600 px wide for full-width figures) with the existing `../tools/convert_images.py` / `pdf2png`, writing into `chapters/<slug>/images/`. PNG works in both the web and the PDF builds. SVG is sharper on the web but needs Inkscape or rsvg-convert for the PDF.
- The stubs point to `../../assets/placeholder.png`. Replace the path when the real image arrives.
- **Multi-panel figures:** make one image with the panels lettered in it. MyST's nested sub-figures render on the web but **break the LaTeX export** (tested: "Not in outer par mode").
- For bigger tables use `{list-table}` or `{csv-table}` (examples in the style guide). Data you plot can stay as CSV beside the images.

---

## 9. PDF export

`myst build --pdf` builds the whole toc as one book (`exports/biochemistry-how-why.pdf`, git-ignored), using the local template `templates/latex-book/` (myst-templates' `plain_latex_book` plus `mhchem` and `siunitx`). Settings in `myst.yml`:

- `top_level: parts`: toc groups become `\part`, pages become `\chapter`, child pages become `\section`. Without it every chapter came out as `\section` numbered 0.1, 0.2, …
- `title: 'Biochemistry: How \& Why'`: the template prints the title raw, and a bare `&` stops LaTeX.
- `\appendix`: a `{raw:latex}` block at the very end of `chapters/water/water.md`, the last main-matter chapter, so the appendix part is lettered A, B, …. It doesn't show on the web. **If you add a chapter after Water, move this block to the end of the new last chapter.**

Verified: the PDF builds with no LaTeX errors or undefined references. Parts, chapters, sections, figure and table numbers match the web, and citations resolve to a bibliography at the end.

Known limits: margin-style layout (Tufte) isn't reproduced, and admonitions print as plain boxes (§7). **Remove `authoring/style-guide.md` from the toc before you make a PDF or publish.** Otherwise it becomes Appendix B.

---

## 10. How to grow the book

### Migrate a chapter (the main job)

1. Open `textbook/chapters/<slug>.tex` beside `chapters/<slug>/<slug>.md`.
2. Replace each `TODO` under the existing headings with the prose. Keep the labels: other chapters may already link to them.
3. Convert the margin material with the table in §7 and the citations with the table in §6.
4. Convert each figure's image into `images/`, then fill in the figure stub (label, alt, caption). Delete any unused template stubs.
5. Run `python3 tools/check.py` and `myst build --html`, and fix every warning about the page.

### Add a chapter

1. Pick a one-word slug (`enzymes`), the same as in the LaTeX book.
2. `mkdir -p chapters/enzymes/images`, then copy `_templates/chapter.md` to `chapters/enzymes/enzymes.md`. Replace `slug` with `enzymes` and `N.` with the chapter number.
3. Add `- file: chapters/enzymes/enzymes.md` to the toc in `myst.yml`, inside its part.
4. Add `- ../bibliography/enzymes.bib` to `bibliography:` in `myst.yml` (create the `.bib` from `../bibliography/_template.bib` if the LaTeX chapter doesn't exist yet).
5. If the new chapter comes after the chapters that follow it in numbering, renumber their enumerators (`tools/check.py` helps). If it is now the last main chapter, move the `\appendix` block (§9).

### Split a chapter into section pages

Split when a chapter passes about 5,000 words or about 15 figures, or when its sections are read separately.

1. Keep the opener and lesson plan in `chapters/<slug>/<slug>.md`.
2. For each `\section`, copy `_templates/section-page.md` to `chapters/<slug>/<section-name>.md`. Set `title:`, `label: sec-<slug>-<name>` and the chapter number.
3. List them as `children:` of the chapter in the toc. Nothing else changes: labels stay the same, so links elsewhere keep working.

### Make a page a notebook (plots from code, Colab link)

`chapters/molecules/elements.ipynb` is the worked example, and `_templates/notebook-page.ipynb` is a copy to start from. To turn a `.md` page into a notebook:

1. The **first cell must be a markdown cell that starts with the page's frontmatter** (`---` … `---`), the same frontmatter as the `.md` page. In the toc, change the file name to `.ipynb`.
2. Under the frontmatter, the Colab link sits in a `bhw-colab` div. The web shows it as a button, and the PDF prints a plain link:

   ```markdown
   :::{div}
   :class: bhw-colab
   [Open in Colab](https://colab.research.google.com/github/<owner>/<repo>/blob/main/webbook-v2/chapters/molecules/elements.ipynb) Run and change the code behind this page's plots in Google Colab.
   :::
   ```

3. **A code cell that makes a figure** is itself the figure. Its first lines are MyST cell options, and the cell has the tag `remove-input`, so the book shows the plot but not the code:

   ```python
   #| label: fig-molecules-elements-example
   #| fig-cap: "**Short title.** Caption text. [Open in Colab](<colab url>) to see and change the code."
   ```

   It is numbered (Figure 3.1) and linked (`[](#fig-molecules-elements-example)`) like any other figure. Tags are set in Jupyter or VS Code (cell tags), or in the `.ipynb` JSON (`"metadata": {"tags": ["remove-input"]}`).
4. **Alt text:** the theme uses the output's `text/plain` as the image's alt text. A plain `plt.show()` gives `<Figure size …>`, so the example cell displays the plot together with an `ALT` string instead (last lines of the cell). `tools/check.py` reports a figure cell without alt text.
5. **Outputs are stored, not computed.** mystmd shows the outputs saved in the `.ipynb` and doesn't run the code (no Jupyter needed to build). After changing the code, run the notebook (in Jupyter, VS Code, or Colab and then *File → Download .ipynb*) and save it, so the new plot is stored.

What was tried and dropped:
- **A separate `{figure}` that embeds the cell output** (`:::{figure} #cell-label`) showed the plot twice, even with `remove-output`/`remove-cell` tags.
- **Colab badge images** break the PDF in two ways. The remote SVG needs ImageMagick, and mystmd turns a linked image into broken LaTeX.

**The Colab URL is a guess.** The repository has no GitHub remote yet. The links assume `github.com/blinkletter/BiochemistryHowWhyMyST`, branch `main`. Colab opens a notebook only from a public GitHub repository, so fix the URL in each notebook (top link and figure captions) once the repository is pushed. A search for `colab.research.google.com/github/` finds every one.

### Add a part

Add a toc group: `- title: Metabolism` with `children:`. Chapters in it keep `offset: 0` (already in the template).

### Add an appendix

Copy `appendix/tools/tools.md` to `appendix/<slug>/<slug>.md`. Change the letter in its enumerators (`"B.%s"`) and list it under *Appendices* in the toc.

### Add a reference

Add the entry to the chapter's `bibliography/<slug>.bib` (with `keywords` and `addendum`, as in `bibliography/README.md`). Cite it with `[@Key]`. Run `textbook/tools/checkbib.py` and `webbook-v2/tools/check.py`.

### Publish (GitHub Pages)

The git repository is `BiochemistryHowWhyMyST/`, so the workflow goes in `BiochemistryHowWhyMyST/.github/workflows/` and runs in `webbook-v2`. The checkout contains the top-level `bibliography/` folder, so the relative bibliography paths work in CI. Start from `BiochemHowWhyWebbook/.github/workflows/deploy.yml` and change two things:

```yaml
      - name: Build HTML Assets
        working-directory: webbook-v2
        run: myst build --html
      - name: Upload artifact
        uses: actions/upload-pages-artifact@v5
        with:
          path: './webbook-v2/_build/html'
```

---

## 11. Evaluation and recommendations

The current structure is meant to scale to about 20 chapters, each with its own references and figures, and still export to PDF. These recommendations are in priority order:

1. **Settle the three lowercase keys in `introduction.bib`** (§6) before migrating the introduction's citations, so the pages cite the final spelling.
2. **Run `tools/check.py` before every commit** (or as a pre-commit hook). It catches what MyST only warns about quietly: missing alt text, unknown citation keys, duplicate labels, footnotes or margin directives that slipped in, numbering prefixes that disagree, and right-half boxes without a wrapper.
3. **Keep chapter numbers in one place when the book stabilises.** The per-page enumerators (§4) are the one part of the setup that needs manual care. If chapters move often, a small script could fill them in from the toc order: the information is all in `myst.yml`, and `check.py` already reads it.
4. **Split long chapters early.** Splitting `molecules` now costs nothing, and splitting it after publishing changes URLs. Do the same for any future chapter that will be long (metabolism chapters will be).
5. **Use MyST's exercise directives for "Questions" sections.** `{exercise}` and `{solution}` are numbered and can be linked to, and a solution can be a dropdown on the web. Try one in the PDF before you use them widely.
6. **Give the PDF its own look in `templates/latex-book/template.tex`.** Options: a coloured `framed` style, Palatino (`mathpazo`) to match the web, a smaller page size. If the Tufte look matters for print, the LaTeX book stays the print edition and the webbook's PDF is a convenience copy. Decide which PDF is the one students get.
7. **Add a glossary and index later.** MyST supports `{glossary}` with `{term}` links and `{index}` entries, which replace `\term` and `\index`. Project-wide `abbreviations:` in `myst.yml` were tried, but the LaTeX export warned about duplicate definitions, so they were left out for now.
8. **Keep images web-ready in the webbook and the originals in the textbook.** Don't point figure paths into `../textbook/graphics/`, because most of those files are PDFs. Re-run the converter when an original changes.
9. **Notebook pages:** put a chapter's notebooks in a `notebooks/` folder inside the chapter folder (for example `chapters/frontmatter/notebooks/`), and list them in the toc by that path. They still number and link like any other page, because links use labels, not file paths. Files a notebook uses (data, images in its markdown, images it saves) go in folders inside `notebooks/` (for example `notebooks/data/` and `notebooks/images/`). Files the chapter's `.md` pages use stay in folders in the chapter folder (for example `images/`). Code in a notebook reaches the book's styles at `../../../styles/`. Keep stored outputs and don't let the build execute code (§10, *Make a page a notebook*). That way the deployment needs no Jupyter. If a notebook needs packages that Colab doesn't have, add a `%pip install` cell tagged `remove-cell`.
10. **Retire one webbook.** `BiochemHowWhyWebbook/` (v1) and `webbook-v2/` will drift apart. Once v2 has the migrated content, archive v1 so there is one source.

---

## 12. What was verified

- `myst build --html`: 20 pages, no warnings. Checked in a browser: the colours of all four kinds; the right-half float with text wrapping; dropdowns; no reference list at the bottom of the page; citation text and links; numbering of chapters (1–4, A), sections (3.5.1), figures and tables (4.1, 3.3, A.1) and equations; cross-page links.
- `myst build --pdf`: builds with no LaTeX errors. Part I *Molecules*, Part II *Appendices*, chapters 1–4, Appendix A; sections numbered as on the web; admonitions as framed boxes; bibliography at the end.
- `python3 tools/check.py`: no errors. The warnings are the TODOs in the stubs. A test page with a footnote, a margin directive and an unknown citation was caught, and so was a numbering prefix that disagreed.
- Dark mode: checked on screen; the colours stay readable.
- `elements.ipynb`: the plot is shown once, as Figure 3.1, with no code, its alt text, and the Colab link in the caption; the Colab button is at the top. The cell's code was run under IPython without errors. The PDF has the plot as Figure 3.1 with the caption link. The Colab links themselves can't work until the repository is on GitHub.
- Not verified: the GitHub Pages workflow wasn't run, and `myst start` (live preview) was not tried; only `myst build` was.

One file outside this folder was changed: `BiochemistryHowWhyMyST/.claude/launch.json` got a `webbook-v2-static` entry, which previews `_build/html` on port 8766.
