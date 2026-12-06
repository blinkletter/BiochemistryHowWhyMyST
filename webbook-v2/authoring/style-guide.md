---
title: Style Guide (for the author)
label: style-guide
numbering:
  title: false
  headings: false
  figure:
    start: 1
    enumerator: "S.%s"
  table:
    start: 1
    enumerator: "S.%s"
  equation:
    start: 1
    enumerator: "S.%s"
---

% This page shows every building block the book uses, rendered. Copy the
% source of a block from this file into a chapter. Remove this page from the
% toc in myst.yml before publishing (it would also print in the PDF).

This page is the snippet library for the webbook. Each block below is shown as it renders; copy its source from `authoring/style-guide.md`.

## Admonitions

There are four kinds, each in three flavours.

| Kind | Directive | Class | Colour | Use for |
| --- | --- | --- | --- | --- |
| Warning | `{warning}` | (none) | theme orange | Safety, common mistakes |
| Fun fact | `{admonition}` | `bhw-funfact` | pink | Curiosities, history, people |
| Going deeper | `{admonition}` | `bhw-deeper` | green | Optional detail, derivations, extra maths |
| Aside | `{admonition}` | `bhw-aside` | purple | What used to be a sidenote or margin note |

| Flavour | Add to `:class:` | Notes |
| --- | --- | --- |
| Standard | (nothing) | Full width of the text column |
| Right half | `bhw-right`, inside a `{div}` with class `bhw-wrap` | Text inside the same div flows around the box; full width on phones |
| Dropdown | `dropdown` | Closed until clicked; add `:open:` to start it open |

In the PDF every flavour prints as an ordinary full-width box, so write each box so that it still reads well on its own.

### Warning

:::{warning} Standard warning
Concentrated sulfuric acid reacts violently with water. Always add acid to water.
:::

::::{div}
:class: bhw-wrap

:::{warning} Right-half warning
:class: bhw-right
Never pipette by mouth.
:::

This paragraph sits inside the same `bhw-wrap` div, so it flows around the box on the right. Put the paragraph or paragraphs that belong beside the box inside the div, after the box. Text after the closing `::::` starts below the box, so a long box never runs into the next section. Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.
::::

:::{warning} Dropdown warning
:class: dropdown
Hidden until the reader opens it.
:::

### Fun fact (pink)

:::{admonition} Fun fact
:class: bhw-funfact
The standard flavour. The title can be anything: "Fun fact", "Did you know?", a name.
:::

::::{div}
:class: bhw-wrap

:::{admonition} Fun fact
:class: bhw-funfact bhw-right
The right-half flavour.
:::

Text that flows beside the box. Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.
::::

:::{admonition} Fun fact
:class: bhw-funfact dropdown
The dropdown flavour.
:::

### Going deeper (green)

:::{admonition} Going deeper
:class: bhw-deeper
The standard flavour. Equations work inside any admonition:

$$
K_\mathrm{eq} = e^{-\Delta G^\circ / RT}
$$ (eq-style-keq)
:::

::::{div}
:class: bhw-wrap

:::{admonition} Going deeper
:class: bhw-deeper bhw-right
The right-half flavour. Equation [](#eq-style-keq) is numbered and can be referred to from anywhere in the book.
:::

Text that flows beside the box. Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.
::::

:::{admonition} Going deeper
:class: bhw-deeper dropdown
The dropdown flavour: the natural home for a derivation that most readers will skip.
:::

### Aside (purple)

Asides replace the LaTeX book's `\sidenote`, `\marginnote` and the text part of `\sidecite`. Put the aside right after the paragraph it comments on.

:::{admonition} Aside
:class: bhw-aside
The standard flavour.
:::

::::{div}
:class: bhw-wrap

:::{admonition} Aside
:class: bhw-aside bhw-right
The right-half flavour: closest to a Tufte margin note.
:::

Text that flows beside the box. Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.
::::

:::{admonition} Aside
:class: bhw-aside dropdown
The dropdown flavour.
:::

### A labelled admonition

Give an admonition a `:label:` to link to it, as with [this one](#aside-style-labelled).

:::{admonition} Aside with a label
:class: bhw-aside
:label: aside-style-labelled
Labels for admonitions follow the same scheme: `aside-<chapter>-<name>`, `fact-…`, `deeper-…`, `warn-…`.
:::

## References

The chapter `.bib` files in `bibliography/` are listed in `myst.yml`. Cite any key from any of them:

| Write | Renders as |
| --- | --- |
| `[@Lane1986]` | [@Lane1986] |
| `@Lane1986` | @Lane1986 |
| `[@Lane1986; @Partensky1999]` | [@Lane1986; @Partensky1999] |
| `[see @Lane1986, p. 194]` | [see @Lane1986, p. 194] |
| `{cite:t}` + backticked key | {cite:t}`Partensky1999` |

Hover over a citation to see the full entry; click it to follow the DOI or URL. There is no reference list at the bottom of the page. When a reference needs a comment, put the comment in an aside:

:::{admonition} Reference
:class: bhw-aside
{cite:t}`Lane1986` is a short biography of Albert Lehninger. Open access.
:::

## Figures

:::{figure} ../assets/placeholder.png
:label: fig-style-example
:alt: A grey placeholder rectangle with the words "Placeholder figure".
:width: 70%

**Short title.** Caption text. Image credit and access date.
:::

A figure needs `:label:` (`fig-<chapter>-<name>`) and `:alt:`. Refer to it with `[](#fig-style-example)`, giving [](#fig-style-example), or with your own words: `[the placeholder](#fig-style-example)`.

A figure with several panels: make the panels one image file, labelled (a), (b) … in the image, and describe them in the caption. MyST's nested sub-figures look good on the web but break the PDF export.

A figure can also go in the right half, beside the text:

::::{div}
:class: bhw-wrap

:::{figure} ../assets/placeholder.png
:label: fig-style-right
:alt: Placeholder.
:class: bhw-right-figure
Small figure on the right.
:::

Text that flows beside the figure. Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.
::::

## Tables

:::{table} **Short title.** Caption text.
:label: tab-style-example
:align: center

| Acid | p$K_\mathrm{a}$ |
| :--- | ---: |
| Acetic acid | 4.76 |
| Ammonium | 9.25 |
:::

For merged cells, wide tables or tables built from data, use `{list-table}` (shown below) or `{csv-table}`. Refer to tables with `[](#tab-style-example)`: [](#tab-style-example).

:::{list-table} **List table.** The same data as a list.
:label: tab-style-list
:header-rows: 1
:align: center

* - Acid
  - p$K_\mathrm{a}$
* - Acetic acid
  - 4.76
:::

## Equations

$$
\Delta G = \Delta H - T\Delta S
$$ (eq-style-gibbs)

Label equations `eq-<chapter>-<name>` and refer to them with `[](#eq-style-gibbs)`: [](#eq-style-gibbs). Chemistry uses mhchem: $\ce{CO2 + H2O <=> H2CO3}$.

## Cross-references between pages

Every label is global, so the same syntax works across pages: [](#ch-water), [](#sec-molecules-react), [](#sec-molecules-morefungroups). To link with your own words, write `[the bonds section](#sec-molecules-morefungroups)`: [the bonds section](#sec-molecules-morefungroups).

## Notebook pages

A page can be a Jupyter notebook whose code cells make the plots, with the code hidden in the book and a Colab link at the top and in the captions. The example is `chapters/molecules/elements.ipynb` ([](#fig-03-water)); how to do it is in STRUCTURE.md §10.

:::{div}
:class: bhw-colab
[Open in Colab](https://colab.research.google.com/) The top-of-page link, as a `bhw-colab` div.
:::

## Key terms

Mark key terms in bold (the LaTeX `\term{}`). A glossary and abbreviations can be added later (STRUCTURE.md §9).

## Small text

Inline: {span .bhw-small}`this text is smaller`, written ``{span .bhw-small}`this text is smaller` ``.

A block:

```markdown
:::{div}
:class: bhw-small
A paragraph or more of smaller text.
:::
```

:::{div}
:class: bhw-small
A paragraph or more of smaller text.
:::

HTML `<small>` does not work: MyST drops the tag and keeps the text at normal size. The PDF ignores the class and prints the text at normal size.



&#x2E3A; {span .bhw-small}`