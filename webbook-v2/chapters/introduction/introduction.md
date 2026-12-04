---
title: Introduction
label: ch-introduction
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

% Source : textbook/chapters/introduction.tex
% Refs   : bibliography/introduction.bib (listed in myst.yml)
% Images : chapters/introduction/images/
% Labels : sec-introduction-*  fig-introduction-*  tab-introduction-*  eq-introduction-*

> TODO: opening quote.


I also enjoy telling stories. This book will feature many digressions into stories of how individuals and teams created the knowledge we take for granted today, and how biochemistry has shaped the world. One such story is the idea that biochemistry has been a powerful force in shaping the Earth’s surface.

::::{aside}
No living thing has influenced the Earth’s geological history more than cyanobacteria. Below is a micrograph of *prochlorococcus*, perhaps the most significant contributor to oxygen production in the present day. It’s so small that it was not discovered until 1980. See Partensky F.; Hess W. R.; Vaulot D. “Prochlorococcus, a Marine Photosynthetic Prokaryote of Global Significance.” *Microbiol. Mol. Biol. Rev.*, **1999**, *63*, 106–127. <https://doi.org/10.1128/mmbr.63.1.106-127.1999>. Open access.

```{image} images/Prochlorococcus_marinus.jpg
:alt: Prochlorococcus marinus
:align: center
```

Image of *prochlorococcus* accessed on April 2, 2026 from <https://commons.wikimedia.org/wiki/File:Prochlorococcus_marinus.jpg>. Licence: [CC-0](https://creativecommons.org/public-domain/cc0/)
::::

(sec-intro-story)=
## A Story About the Power of Biochemistry

All living things rely on a surrounding environment that is far from equilibrium. I cannot extract energy from a still pond, but I can power a civilization with a waterfall. In the early moments of life on Earth, many chemical situations could be exploited for energy as they moved toward equilibrium. One such example is electron transfer between elements expelled from volcanic vents in the ocean depths. Living chemistry likely began in these conditions. If life is found elsewhere in our solar system, it will likely be similar to this primitive life on Earth.

What enabled the chemistry of life on Earth to progress past the single-cell stage and fundamentally altered the planet’s geology was the arrival of oxygenic photosynthesis. Three billion years ago, the ability to harness sunlight’s energy to rip electrons from water appeared. This process produced both the energy and the reducing power required to fix atmospheric carbon dioxide and nitrogen gas into the molecules and materials of life. The waste product is oxygen gas.[^refwest]

It took more than two billion years for the waste oxygen to rust the iron out of the oceans and oxidize everything else on the surface of the Earth, such as the oxidation of hydrogen sulphide to make sulphates. Along the way, the environment was greatly altered, and the older forms of living chemistry had to adapt or die out. This change is often called the “Great Oxygen Catastrophe.” The old world was destroyed by toxic oxygen and remade. Simultaneously, atmospheric greenhouse gases were converted to biomass, which was deposited on the ocean floor. The Earth cooled and entered a period of global ice ages that lasted a hundred million years. Living chemistry froze the whole planet solid (perhaps more than once).[^refFischer]

Early archaic life could only exist in places where the Earth served up chemical energy. Later, photosynthetic organisms, which could live anywhere the sun shines, spread across the surface of all the oceans and the world was covered in biological waste, including an oxygen atmosphere. The whole world wanted to burn, and aerobic life forms evolved to help make that happen. The power of oxidative metabolism produced enormous amounts of biological energy, enabling cells to combine into multicellular, mobile organisms. Life exploded and imploded several times along the way.

Oxygen should never have built up to the extent we see today. In photosynthesis, water is converted to oxygen and carbon dioxide is fixed to make biomolecules; aerobic organisms should quickly use that oxygen to consume the biomass and generate energy, returning the $\ce{CO2}$. We should see a closed loop where oxygen is produced and consumed at equal rates. Here we see the consequence of geology upon biochemistry. The biomass sank to the bottom of the oceans, where there was very little oxygen available. There it was eventually buried under continents as continental drift remade the surface of the Earth several times over between the start of photosynthesis and now. The carbon was permanently separated from the oxygen waste product of photosynthesis, and oxygen built up in the atmosphere.

::::{aside}
This statement was presented as a fact, when it is better described as a hypothesis. There is not much evidence available about the Earth in the Archean and Proterozoic eons and what hints can be found are chemical traces, not fossils in organized strata. For a more detailed exploration of this topic, see Canfield, D. E., “Oxygen: A Four Billion Year History.” *Princeton University Press*, **2014**. {sc}`isbn`: 978-0-691-14502-0.

```{image} images/CanfieldBookCover2.png
:alt: CanfieldBookCover2
:align: center
```

Image of book cover accessed on April 2, 2026 from <https://press.princeton.edu/books/hardcover/9780691145020/oxygen>. Used without permission.
::::

In turn, we see the effect of life on the geology of our planet. Oxygen chemically altered the surfaces of the igneous rocks that made up Earth’s crust. These weathered rocks crumbled more easily, and the rate of erosion increased enormously. The environment was fundamentally changed as essential minerals and nutrients became available where sediment flowed into the oceans. More food, more oxygen—more life.[^refWalton]

The carbon that was buried beneath the Earth’s crust has returned to the surface from time to time during epochs of volcanism and may have been responsible for many of the great extinction events. Life itself may have “gone too far” occasionally, and altered the world in ways that also produced mass extinctions (are we doing this now?). Sometimes, it was no one’s fault—asteroids happen.

(subsec-intro-story-visualize)=
### Visualizing the Story

Consider the information presented in figure [{number}](#fig-00-introearthrocks). I combined a presentation of the changing composition of the Earth’s crust over the eons with a graph of the fraction of the atmosphere composed of oxygen. We see that the rise in oxygen levels coincides with the acceleration of chemical changes in the crust. Did life change the surface and kick-start erosion? Did plate tectonics accelerate and increase carbon sequestration and allow oxygen to build up? I believe both occurred simultaneously and fed into each other. Add in three “snowball Earth” global ice ages as life changed the level of greenhouse gases, and you may start to see the power of living chemistry to change the world.

I’ll end the story here, but the idea of visualizing information leads us to the next topic — how this textbook will be organized and presented.

:::{figure} images/00_Intro_EarthRocks.png
:label: fig-00-introearthrocks
:alt: The history of the rocks and the atmosphere on Earth
{sc}`The history of the rocks and the atmosphere on Earth`.

The colored plot shows the composition of the Earth’s crust represented by four types of rock. The black line expresses the fraction of oxygen in the atmosphere.

The living chemistry of oxygenic photosynthesis likely arose around three billion years ago (bya). The Great Oxygen Catastrophe occurred between 2.4 and 2 bya as the chemistry of photosynthesis became more efficient and Earth’s conditions changed. The arrival of algae and changes in plate tectonics caused an explosion in oxygen levels around 700 mya. Observe the large change in the composition of the crust at that point. Many of the animals in the Cambrian explosion used shells. They laid down enormous amounts of limestone sediment—a product of living chemistry.

I created this figure by using a plot of crust composition extracted from reference [^refWalton] and a [plot of atmospheric oxygen](https://commons.wikimedia.org/wiki/File:Oxygenation-atm.svg) obtained from the Wikimedia Commons. For instructions creating this collage, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/) for more information
:::

% ---- Template stubs: replace them with migrated content, or delete -------

:::{figure} ../../assets/placeholder.png
:label: fig-introduction-example
:alt: TODO: what the image shows, for a reader who cannot see it.
:width: 80%

**Short title.** Caption text. Image credit and access date.
:::

:::{table} **Short title.** Caption text.
:label: tab-introduction-example
:align: center

| Column A | Column B |
| :------- | -------: |
| text     | 1.0      |
:::

TODO: prose. Refer to [](#fig-introduction-example) and [](#tab-introduction-example). Cite in brackets [@Partensky1999] or in the sentence: @Partensky1999 showed that ...

:::{warning} Safety
TODO: a warning (standard flavour).
:::

::::{div}
:class: bhw-wrap

:::{admonition} Fun fact
:class: bhw-funfact bhw-right

TODO: a fun fact (right-half flavour). The paragraph below flows around it.
:::

TODO: the paragraph(s) that wrap around the box go inside the same `bhw-wrap` div.
::::

:::{admonition} Going deeper
:class: bhw-deeper dropdown

TODO: optional detail (dropdown flavour: closed until clicked).
:::

:::{admonition} Aside
:class: bhw-aside

TODO: an aside, the replacement for a sidenote or margin note (standard flavour).
:::


(sec-introduction-res)=
## Resources

(sec-introduction-res-bib)=
### Bibliography

% The annotated reading list, grouped by topic (the `keywords` field in
% bibliography/introduction.bib). Write each annotation here, after the citation.

**Topic group**

- @Lane1986 --- TODO: annotation.

(sec-introduction-res-vis)=
### Notes on the Use of Images

TODO

(sec-introduction-res-link)=
### Notes on Hyperlinks

TODO

(sec-introduction-ques)=
## Questions and Activities

TODO
