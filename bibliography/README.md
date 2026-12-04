# Bibliography: shared reference databases

One BibTeX database per chapter or appendix, used by **both** editions of
*Biochemistry: How & Why*:

| Reader | How it reads these files |
|---|---|
| `../textbook/` (LaTeX, biblatex + biber) | `\begin{refsection}[../bibliography/<slug>.bib]` in each chapter; all files in `back/bibliography.tex` |
| `../webbook-v2/` (MyST) | `bibliography:` list in `myst.yml` |

Edit a reference here once and both books pick it up at their next build.

| File | Chapter |
|---|---|
| `introduction.bib` | Introduction |
| `foundations.bib` | Foundations |
| `molecules.bib` | From Atoms to Molecules to Reactions |
| `water.bib` | Into Water |
| `tools.bib` | Appendix A: Computer Tools |
| `_template.bib` | Starting point for a new chapter's file (not read by either book) |

The file name is the chapter's slug, the same as `textbook/chapters/<slug>.tex` and
`webbook-v2/chapters/<slug>/`.

## Adding a chapter's file

1. Copy `_template.bib` to `<slug>.bib`.
2. Textbook: `\begin{refsection}[../bibliography/<slug>.bib]` in the new chapter, and add
   the file to the list in `textbook/back/bibliography.tex`.
3. Webbook: add `- ../bibliography/<slug>.bib` to `bibliography:` in `webbook-v2/myst.yml`.

## Keys

Keys are **`FirstauthorYEAR`** (`Partensky1999`; same author and year twice gives
`Lane1986a`, `Lane1986b`) and must be **unique across all files**. Both books merge the
files: the textbook's book-wide bibliography reads them all, and MyST pools every file
listed in `myst.yml`. A key cited in a book must match its spelling here exactly, case included.

## Field conventions

| Field | Use |
|---|---|
| `keywords` | Topic group(s). The textbook prints a chapter's entries by topic with `\bibtopic{keyword}`; an entry whose keywords match no `\bibtopic` in its chapter appears under *Other references*. Use `unlisted` to keep an entry out of the lists on purpose (kept for later, or printed inline with `\citefull`). |
| `addendum` | Access note: `Open access`, `Subscription access`, `Inter-library loan` (may contain `\url`/`\href`). |
| `annotation` | Your commentary. The textbook prints it only in the chapter bibliography, never in the sidenote. MyST does not print it: in the webbook, write the annotation in the page. |
| `journaltitle` | ISO/ACS abbreviation (`J. Chem. Educ.`), as the ACS style expects. |

Within a topic group, the textbook prints entries in file order (`sorting=none` +
`\nocite{*}`), so the order of entries in a file matters.

## Checking

```bash
cd ../textbook && python3 tools/checkbib.py     # every .bib here: syntax, duplicate keys, conventions,
                                                # and the textbook's citations against them
cd ../webbook-v2 && python3 tools/check.py      # the webbook's citations against the files in myst.yml
```

`latexmk` runs `checkbib.py` automatically before biber. Run both after an export from
your reference manager.

## Managing the files with a reference manager

The `.bib` files are plain text, so editing them by hand works. Using a reference manager is easier once a
chapter has more than a few dozen entries. Two setups preserve the custom
fields (`keywords`, `addendum`, `annotation`):

**Zotero + Better BibTeX** (best if you collect papers in Zotero already)
1. Install the Better BibTeX plugin. In its settings choose *biblatex* export, and under
   *Citation keys* set the **citation key formula** to `auth + year`, so new items get
   the `FirstauthorYEAR` keys (`Canfield2014`). Out of the box it makes keys like
   `canfieldOxygenFourBillion2014`, which the text does not cite. Items imported from a
   `.bib` keep their key (it is pinned, shown in *Extra* as `Citation Key: …`). For items
   added before the change, select them and choose *Better BibTeX → Refresh BibTeX key*.
2. Make one collection per chapter. Import the chapter's existing `.bib` into it
   (*File → Import*, "place in a new collection"), so Zotero starts from the current entries.
3. Store the custom fields in Zotero:
   - `keywords` ← Zotero **tags** (export tags as keywords).
   - `addendum`, `annotation` ← the **Extra** field, one per line:
     `tex.addendum: Open access` and `tex.annotation: My comment…`
   - Journal abbreviation (*J. Chem. Educ.*) ← Zotero's *Journal Abbr* field, with Better
     BibTeX set to use it for `journaltitle`.
4. Right-click the collection → *Export Collection…* → *Better BibLaTeX* with
   **Keep updated**, saving over `bibliography/<chapter>.bib` (this folder). Edits in
   Zotero now update the file. *If an auto-export was set up before the move to this
   folder, it still writes to the old `textbook/bib/` path: point it here.*
5. The exported file is regenerated, so comments and entry order in it are not kept.
   Topic groups are unaffected (they come from `keywords`). Within a group, entries
   print in file order, which becomes Zotero's export order.
6. After the first export, run the checks above, do a full textbook build, and
   compare a chapter bibliography with the previous PDF.

**JabRef** (Windows/macOS/Linux) or **BibDesk** (macOS) edit the `.bib` files directly,
keep any custom field and the entry order, and need no export step. In JabRef, open the
file in *biblatex mode* and add `keywords`, `addendum` and `annotation` to the entry editor's
custom tab.

## History

Moved here from `textbook/bib/` on 2026-12-04. `introduction.bib` is the former
`introduction2.bib` (the Zotero export the textbook was reading); the earlier
hand-written `introduction.bib` was discarded.
