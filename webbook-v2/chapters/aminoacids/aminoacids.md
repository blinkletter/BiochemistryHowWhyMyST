---
# ======================================================================
#  Chapter template. To start chapter <N> with slug <slug>:
#   1. mkdir chapters/<slug>/images, copy this file to chapters/<slug>/<slug>.md
#   2. replace every "slug" below with <slug> and every "N." with the chapter number
#   3. add the page to the toc in myst.yml (inside its part, if any), and
#      add ../bibliography/<slug>.bib to `bibliography:` in myst.yml
#   4. keep `offset: 0`: it makes the page a chapter, also inside a toc part
#  A long chapter: keep the opener and lesson plan here and put each section
#  on its own page (copy _templates/section-page.md), listed as `children:`.
#  Full guide: STRUCTURE.md.  Snippets: authoring/style-guide.md
# ======================================================================
title: Amino Acids
short_title: Amino Acids TBA
label: ch-aminoacids
numbering:
  title:
    offset: 0
  figure:
    start: 1
    enumerator: "N.%s"
  table:
    start: 1
    enumerator: "N.%s"
  equation:
    start: 1
    enumerator: "N.%s"
---

% Source : textbook/chapters/slug.tex
% Refs   : bibliography/slug.bib (listed in myst.yml)
% Images : chapters/slug/images/
% Labels : sec-aminoacids-*  fig-aminoacids-*  tab-aminoacids-*  eq-aminoacids-*

> Opening quote.

(sec-aminoacids-plan)=
## Lesson Plan

TODO

(sec-aminoacids-first)=
## First Topic

TODO: prose. Refer to [](#fig-aminoacids-name) and [](#tab-aminoacids-name). Cite in brackets [@Key2024] or in the sentence: @Key2024 showed that ...

:::{figure} images/figure-file.png
:label: fig-aminoacids-name
:alt: What the image shows, for a reader who cannot see it.
:width: 80%

**Short title.** Caption text. Image credit and access date.
:::

:::{table} **Short title.** Caption text.
:label: tab-aminoacids-name
:align: center

| Column A | Column B |
| :------- | -------: |
| text     | 1.0      |
:::

$$
\Delta G = \Delta H - T\Delta S
$$ (eq-aminoacids-name)

% ---- Admonitions: four kinds x three flavours --------------------------
% Kinds:    {warning}  |  {admonition} + class bhw-funfact (pink),
%           bhw-deeper (green), bhw-aside (purple)
% Flavours: standard | dropdown (add class `dropdown`) |
%           right half (add class `bhw-right`, wrap box + paragraphs in a bhw-wrap div)

:::{warning} Title
A warning.
:::

:::{admonition} Fun fact
:class: bhw-funfact
A fun fact.
:::

:::{admonition} Going deeper
:class: bhw-deeper dropdown
Optional detail, closed until clicked.
:::

::::{div}
:class: bhw-wrap

:::{admonition} Aside
:class: bhw-aside bhw-right
An aside in the right half of the text.
:::

The paragraph(s) that flow around the box.
::::

(sec-aminoacids-activities)=
## Activities

TODO

(sec-aminoacids-res)=
## Resources

(sec-aminoacids-res-bib)=
### Bibliography

% The annotated reading list, grouped by topic (the `keywords` field in
% bibliography/slug.bib). Write each annotation after its citation.

**Topic group**

- @Key2024 --- annotation.

(sec-aminoacids-questions)=
## Questions

TODO
