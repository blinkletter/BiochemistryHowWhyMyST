---
title: Introduction Images
label: images-frontmatter
numbering:
  title:
    offset: 0
  figure:
    start: 1
    enumerator: "1.%s"
  table:
    start: 1
    enumerator: "1.%s"
  equation:
    start: 1
    enumerator: "1.%s"
---

% Source : textbook/chapters/frontmatter.tex
% Refs   : bibliography/frontmatter.bib (listed in myst.yml)
% Images : chapters/frontmatter/images/
% Labels : sec-frontmatter-*  fig-frontmatter-*  tab-frontmatter-*  eq-frontmatter-*

> It is always important to give credit where credit is due.

This page details the sources for the images in the [](#ch-frontmatter) chapter.

(sec-images-frontmatter-books)=
## Textbook covers

The images for these two textbook covers for Lehninger and Stryer are taken from the [Open Library](https://openlibrary.org/books/OL58598508M/Biochemistry) (accessed Dec. 7, 2026) and from [Abe Books](https://www.abebooks.com/9780716701743/Biochemistry-Stryer-Lubert-071670174X/plp) (accessed Dec. 7, 2026). Both images were used without permission. They were edited and combined into a single image using [*Affinity Publsiher*](https://www.affinity.studio)

:::{image} textbook-covers.png
:label: frontmatter-image-00-textbooks
:width: 50%
:alt: Biochemistry Textbook Covers
:::

**Better and much more famous textbooks for biochemistry.** Here are the first editions of Lehninger (1970) and Stryer (1975). Keep your eye out in used bookstores for these classics.

(sec-images-frontmatter-libretext)=
## Librebooks logo

Image obtained from the [LibreBooks website](https://www.libretexts.org) on April 30, 2026. Used without permission, but ‘libre’ is in their name so I’m guessing they’re OK with it.

:::{image} LibreTextLogo.png
:label: frontmatter-image-00-librebooks
:width: 50%
:alt: LibreBooks options for textbooks
:::

**The LibreBooks project** strives to provide open educational resources for university courses.

(sec-images-frontmatter-byauthor)=
## Image created by author

All Lewis structures and reaction schemes are made using [*Chemdoodle*](https://www.chemdoodle.com). Diagrams are made using *Affinty Designer 2.0* or *Affinity Publisher 2.0*. Both are no longer available and have been replaced by a free offering, [Affinity Studio](https://www.affinity.studio). I prefer the previous versions and continue to use them. Many chemical siagrams were made in *Chemdoodle* and edited in *Affinity Publisher*.

Fonts used in diagrams and chemical structures are standard web fonts like Helvetica, Time New Roman and Symbol. The handwriting font used for sidenotes in some diagrams is [Architect's Daughter](https://fonts.google.com/specimen/Architects+Daughter), designed by Kimberly Geswein. It is an open source font available for free use under the [SIL Open Font License](https://openfontlicense.org).

All images are released under the [Creative Commons BY-NC-SA license](https://creativecommons.org/cc-licenses/). Share and share-alike.


(sec-images-frontmatter-geis)=
## Trypsin by Geis

Image of *Trypsin* by Irving Geis was obtained from the [RCSB Irving Geis archives](https://pdb101.rcsb.org/sci-art/geis-archive/about). It was used without permission. The image was edited using *Affinty Publisher*.



:::{image} geis.png
:label: frontmatter-image-geis
:width: 60%
:alt: Trypsin by Irving Geis
:::
***Trypsin* by Irving Geis**. Irving Geis’ 1974 drawing of the structure of* trypsin. *Scientists and artists have been making visualizations of biomolecules for more than half a century. 

(sec-images-frontmatter-proteinchimeraX)=
## Protein Images

I made this image of *trypsin* using the [*UCSF ChimeraX*](https://www.cgl.ucsf.edu/chimerax/) program. I tried to make it as similar to the classic Irving Geis image as possible. The [command file](2ptn_trace.cxc) use to make the image can be downloaded. The contents of the file are reproduced in the [expandable link](#sec-images-frontmatter-trypsinchimera1) below. The image is available under the [Creative Commons BY-NC-SA license](https://creativecommons.org/cc-licenses/). 

:::{image} 2ptn_trace.png
:width: 50%
:alt: Trypsin using ChimeraX
:::
**A visualization of *trypsin*** made with UCSF ChimeraX in the style of Irving Geis. 

::::{admonition} {sc}`ChimeraX Commands`
:class: dropdown
:label: sec-images-frontmatter-trypsinchimera1

```{literalinclude} 2ptn_trace.cxc
:lang: text
```
::::