---
# ======================================================================
#  Section page of a split chapter (one LaTeX \section per page).
#   1. copy to chapters/<slug>/<section-name>.md
#   2. replace "slug", "name" and "N." (the chapter number)
#   3. list it under the chapter's `children:` in the toc in myst.yml
#  The page title is the \section (numbered N.x on the web, \section in the
#  PDF); `##` headings are its \subsections. Figure/table/equation numbers
#  continue from the previous page: only the chapter landing page has `start: 1`.
#  `offset` is the page's depth: 1 for a child of a chapter in a toc part.
# ======================================================================
title: Section Title
label: sec-slug-name
numbering:
  title:
    offset: 1
  figure:
    enumerator: "N.%s"
  table:
    enumerator: "N.%s"
  equation:
    enumerator: "N.%s"
---

% Source : textbook/chapters/slug.tex
% Labels : sec-slug-name-*  fig-slug-*  tab-slug-*  eq-slug-*

TODO: the section's opening text.

(sec-slug-name-first)=
## First Subsection

TODO
