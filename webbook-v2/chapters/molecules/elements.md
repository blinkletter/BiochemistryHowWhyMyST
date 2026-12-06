---
title: "The Elements of Life"
label: sec-molecules-elements
numbering:
  title:
    offset: 1
  figure:
    enumerator: "3.%s"
  table:
    enumerator: "3.%s"
  equation:
    enumerator: "3.%s"
---

% Source : textbook/chapters/molecules.tex
% Refs   : bibliography/molecules.bib (listed in myst.yml)
% Images : chapters/molecules/images/ ; plots are made by the code cells of this notebook
% Labels : sec-molecules-*  fig-molecules-*  tab-molecules-*  eq-molecules-*
% A section page of chapter 3, written as a notebook (see STRUCTURE.md §10,
% "Make a page a notebook"). The first cell must stay a markdown cell that
% starts with this frontmatter.


> The thin layer of living chemistry that coats the surface of the Earth is very different from the planet itself. The most obvious difference is the elements involved. 

Is there something special about biochemistry? For one thing, we must embrace water as the solvent for all our reactions. In organic chemistry we can do amazing things with anhydrous conditions, organic solvents, and rare elements for catalysis. Many important elements used by the organic chemist are expensive and require delicate handling. Biochemistry uses light elements like hydrogen, carbon, oxygen, and nitrogen. Base metals and few rare ones provide specialized chemistry.{cite:p}`Remick2023` Let us consider the availability of elements for biochemistry, as expressed by their abundance on Earth in [](#fig-03-elementalabundance)

::::{figure}
:label: fig-03-elementalabundance
:alt: Plot of elemental abundance in the Earth's crust vs the biosphere
:align: center
:::{embed} #fig-molecules-elements-crust-interactive
:remove-input: true
:::
**The abundance of the elements in the crust of the Earth.** The plot above, made with *Plotly*. Hover over a highlighted element to see its name, atomic number and abundance. Data from the CRC Handbook of Chemistry and Physics. See the code that made this plot on [its notebook page](#sec-molecules-elements-abundance), or [open it in Colab](https://colab.research.google.com/github/blinkletter/BiochemistryHowWhyMyST/blob/main/webbook-v2/chapters/molecules/elements-abundance.ipynb) to change it.
::::

It seems that biochemistry favours the lighter elements. Is this simply because they are available? If biochemistry is selecting these elements for chemical reasons, then one might hypothesize that they would become concentrated in biomass relative to the surroundings.

(sec-molecules-elements-activity)=
## Activity: Elements in Biology


We can investigate the hypothesis that life would concentrate essential elements within the biomass of Earth. One method would be to correlate data of elemental abundance in various milieu. There are several sets of data available for elemental abundance in biological and mineral settings that we can compare (see references in the paragraph below).

What do you want to consider? Harte has collected data for elemental abundance in the earth’s biomass and its crust.{cite:p}`Harte1988` We could plot these against each other and see what trends are apparent. We could use different sources for the numbers. The CRC handbook of Chemistry and Physics has tables of abundance data for the Earth’s crust and oceans.{cite:p}`WikiElementAbundance` Hardworking Wikipedia editors have assembled a data set of elemental abundance in humans from diverse sources.{cite:p}`WikiHumanComposition`

For my contribution, I will plot the elemental abundance observed in humans compared to that of seawater in [](#fig-elementalhumansea). The ocean seems to be a good baseline for the chemistry of life. Do you agree?

::::{figure}
:label: fig-elementalhumansea 
:alt: comparing elemental abundance in humans and seawater
:align: center
:::{embed} #fig-molecules-elements-humanseawater-interactive
:remove-input: true
:::
**Comparing elemental abundance in humans and seawater**. *A plot of elemental abundance expressed as mass fraction of an element in human beings against the mass fraction in seawater. The common elements found in biomolecules are highlighted in green; the essential trace elements in red; and important salt ions in blue. For contrast, the most important industrial catalysts are highlighted in orange. Other elements of interest are indicated in black. See the code that made this plot on [its notebook page](#sec-molecules-elements-biosphere), or [open it in Colab](https://colab.research.google.com/github/blinkletter/BiochemistryHowWhyMyST/blob/main/webbook-v2/chapters/molecules/elements-biosphere.ipynb) to change it.
::::

The elemental abundance of hydrogen and oxygen is very similar between humans and the ocean, highlighting the essential role of water in biochemistry. One striking observation is that the abundance of carbon, nitrogen, phosphorus, and iron is $10^{4}$ to $10^{7}$-fold greater in humans than in the sea. These elements are essential to life, and living things must fight for them. Nitrogen, phosphorus, and iron are in low supply in the ocean and are limiting nutrients in most marine ecosystems. Living chemistry is not merely selective for these elements; it must scheme and strategize about how to obtain them. Welcome to the struggle.

:::{admonition} {sc}`Activity opportunity`
:class: bhw-deeper

You can explore the data sets on your own. [Open the page in Colab](https://colab.research.google.com/github/blinkletter/BiochemistryHowWhyMyST/blob/main/webbook-v2/chapters/molecules/elements-biosphere.ipynb) for [](#fig-elementalhumansea). There you will find interactive plots for several data pairings. Poke around these plots and consider what trends are apparent to you. Do you agree that the elements of life are a subset of the elements available? Does living chemistry favour some elements over others? Try combining the data sets differently. How does elemental abundance in the lithosphere correlate to elemental abundance in the biosphere. How does the biosphere compare to human tissue? Have fun with data. Did you find any surprises? What’s up with lead and mercury? Are we poisoning ourselves?
:::

(sec-molecules-periodic)=
## The Periodic Table

% Source : textbook/chapters/molecules.tex
% Refs   : bibliography/molecules.bib (listed in myst.yml)
% Images : chapters/molecules/images/
% Labels : sec-molecules-*  fig-molecules-*  tab-molecules-*  eq-molecules-*
% A section page of chapter 3: the page title is the \section, `##` headings
% are its \subsections. Figure/table/equation numbers continue from the
% previous page; only the chapter landing page sets `start: 1`.

You spent time in your general chemistry course becoming familiar with the periodic table. This table is a graphical arrangement of electron shells in elements. Hydrogen and helium have a shell that can hold 2 electrons. Lithium through Neon have a second shell that can hold eight. You will recall the octet rule that states that elements prefer to have eight electrons in their valence shell (except for hydrogen and helium, of course). This is generally true for the upper rows of the table, before electronic arrangements get complicated. Speaking of complicated, the transition metals, such as iron and copper, have electrons in a shell that can hold ten electrons. Interesting chemistry becomes available here and we see these metals used in special cases where electron transfer reactions occur in biochemistry. For almost every reaction in this textbook, we will need only consider the octet rule and and the Lewis acid/base model.

:::{admonition} {sc}`Review the Lewis acid-base model`
:class: bhw-deeper 

Almost every reaction in biochemistry is simply an acid-base interaction if you use [the Lewis definition of acids and bases](https://openstax.org/books/organic-chemistry/pages/2-11-acids-and-bases-the-lewis-definition) as presented in [chapter 2](https://openstax.org/books/organic-chemistry/pages/2-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
:::



:::{figure} images/AD-White_periodic_table_color.png
:label: fig-03-periodictable
:alt: Periodic Table of the Elements
:width: 80%
**The periodic table of the elements**. *Color highlights are the same as used in [](#fig-03-elementalabundance) and [](#fig-elementalhumansea). The common elements found in biomolecules are highlighted in green; the essential trace elements in red; and important salt ions in blue. For contrast, the most important industrial catalysts are highlighted in orange. Other elements of interest are indicated in black. Extremely rare or non-existent radioactive elements are faded.* &#x2E3A; {span .bhw-small}`Image was obtained from the [Wikimedia commons](https://commons.wikimedia.org/wiki/File:White_periodic_table.svg) on April 30, 2026. Public domain. I edited the image with Affinity Publisher.`
:::


The chemical properties of each element are different and give rise to their roles in biochemistry. The major biochemical elements, CHONPS, form strong covalent bonds with each other. The common salt ions, $\ce{Na+}$,$\ce{K+}$,$\ce{Mg^{+2}}$, and $\ce{Cl-}$, are used to maintain ionic concentrations and overall electrical charge differences between the inside and the outside of a cell. The trace elements are used in specialized chemistry. I included $\ce{Ca^{+2}}$ in this trace element category because of its functional role in signalling. Would you have placed it in a different category?

:::{admonition} {sc}`Review the electronic structure of the atom`
:class: bhw-deeper 
The subject of [electronic structure](https://openstax.org/books/chemistry-atoms-first-2e/pages/3-4-electronic-structure-of-atoms-electron-configurations) of elements, their [properties](https://openstax.org/books/chemistry-atoms-first-2e/pages/3-5-periodic-variations-in-element-properties) , the [periodic table](https://openstax.org/books/chemistry-atoms-first-2e/pages/3-6-the-periodic-table) and the [octet rule](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-4-lewis-symbols-and-structures) can be reviewed in [chapter 3](https://openstax.org/books/chemistry-atoms-first-2e/pages/3-introduction), [chapter 4](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-introduction) and [chapter 5](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.
:::

The other highlighted elements are important elements used in catalysts for industry or as precious metals. Those elements may make some people rich, but they have no role in biochemistry. There are a few elements that are used by living things that are not highlighted because I do not plan to discuss them in this book. For example, silicon is used to make the shells of diatoms. Diatoms are a very important class of algae that make more than a third of the oxygen produced in the oceans {cite:p}`Benoiston2017` and I am not going to mention them again.

:::{admonition} {sc}`Discussion activity`
:class: bhw-aside 

Discuss with your peers whether I made the right choice about how I grouped calcium into the trace elements. After a few weeks, circle back to this topic and see if you have changed your mind.
:::


