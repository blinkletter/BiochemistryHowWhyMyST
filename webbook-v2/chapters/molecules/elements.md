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


