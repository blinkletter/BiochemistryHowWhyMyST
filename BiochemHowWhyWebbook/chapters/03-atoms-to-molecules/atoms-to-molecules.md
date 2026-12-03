---
title: From Atoms to Molecules to Reactions
label: ch-atomstowater
---

> Let us begin our journey into biochemistry. We will start with how atoms and molecules are treated in this course. This chapter will mostly be familiar to you and you should review your chemistry knowledge whenever you come across something that you have forgotten. It won’t take much to remind yourself of what you have learned already.
>
> You have explored everything in this chapter before, but I want to express these ideas in the context of biochemistry to lay the table for what is to come.

## Lesson Plan

::::{aside}
:::{figure} images/AA-visualization-of-water.png
:label: fig-03-water
:alt: Water in water
{sc}`A visualization of water` as a liquid. Water is the defining biomolecule of life on Earth. It is the solvent for all biochemical reactions, and a participant in many.

Image produced using *UCSF ChimeraX*. For instructions creating this visualization, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::
::::

Atoms can be combined into molecules and these stable arrangements of nuclei and electrons can change. The energies of each arrangement and the path for changes define how chemistry works. In many ways, biochemistry is a simpler subset of the general and organic chemistry that you have already mastered. Almost everything in this course is from the top two rows of the periodic table and all the reactions must happen in water. We will begin with atoms and end with simplest biomolecule, water.

First, we will consider the atoms of life ([](#sec-maw-atomsoflife)) and then we will consider the periodic table ([](#sec-maw-periodic)) and what it reveals about opportunities to extract energy from the elements alone. Electron transfer between elements is an example of oxidation and reduction ([](#sec-maw-ox)). We will describe the nature of covalent bonds and use VSEPR theory and Lewis structure to present molecules ([](#sec-maw-bonds)). We will then briefly explore the idea of molecular orbitals and how they explain observations in structure and bonding that Lewis structure alone cannot ([](#sec-maw-mo) and [](#sec-maw-hybridmo)).

The structure and chemistry of a short list of important functional groups will be discussed ([](#sec-maw-fungroups) and [](#sec-maw-morefungroups)) followed by the effect of conjugation on the structure and reactivity of functional groups ([](#sec-maw-conjugation)).

Bonding in molecules can be changed in a chemical reaction and we will explore the idea of moving electrons around to change bonds ([](#sec-maw-react)). The new arrangement will have a different energy and so we will discuss thermodynamics and equilibrium ([](#sec-maw-equil)). The kinetics of these reactions and the pathways by which they occur are discussed with the first hints of how we can use that knowledge to understand the function of enzymes ([](#sec-maw-mech)).

You will have seen all of these topics in greater detail in your previous general chemistry and organic chemistry courses, so I will try to be a brief as possible. Please review these topics on your own as necessary.

(sec-maw-atomsoflife)=
## The Elements of Life

Is there something special about biochemistry? For one thing, we must embrace water as the solvent for all our reactions. In organic chemistry we can do amazing things with anhydrous conditions, organic solvents, and rare elements for catalysis. Many important elements used by the organic chemist are expensive and require delicate handling. Biochemistry uses light elements like hydrogen, carbon, oxygen, and nitrogen. Base metals and few rare ones provide specialized chemistry.[^refremick] Let us consider the availability of elements for biochemistry, as expressed by their abundance on Earth in Figure [{number}](#fig-03-elementalabundance)

:::{figure} images/AB-ElementsEarth.png
:label: fig-03-elementalabundance
:alt: The abundance of the elements in the crust of the Earth
{sc}`The abundance of the elements in the crust of the Earth`.

A plot of elemental abundance expressed as mass fraction of an element in the Earth’s crust.

The common elements found in biomolecules are highlighted in green; the essential trace elements in red; and important salt ions in blue. For contrast, the most important industrial catalysts are highlighted in orange. Other elements of interest are indicated in black.

Data is from the Wikipedia data page[^refWikielements] for elemental abundance and uses the data sets sourced from the CRC handbook of Chemistry and Physics. I created this image using *MatPlotLib*. It was inspired by a similar image from [Wikipedia](https://en.wikipedia.org/wiki/Abundance_of_elements_in_Earth%27s_crust). For instructions creating this plot, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/) for more information
:::

It seems that biochemistry favours the lighter elements. Is this simply because they are available? If biochemistry is selecting these elements for chemical reasons, then one might hypothesize that they would become concentrated in biomass relative to the surroundings.

### Activity: Elements in Biology

We can investigate the hypothesis that life would concentrate essential elements within the biomass of Earth. One method would be to correlate data of elemental abundance in various milieu. There are several sets of data available for elemental abundance in biological and mineral settings that we can compare.[^refWikielements][^refWikihumanelements][^refhartecows]

What do you want to consider? Harte has collected data for elemental abundance in the earth’s biomass and its crust.[^refhartecows] We could plot these against each other and see what trends are apparent. We could use different sources for the numbers. The CRC handbook of Chemistry and Physics has tables of abundance data for the Earth’s crust and oceans.[^refWikielements] Hardworking Wikipedia editors have assembled a data set of elemental abundance in humans from diverse sources.[^refWikihumanelements]

For my contribution, I will plot the elemental abundance observed in humans compared to that of seawater in Figure [{number}](#fig-elementalhumansea). The ocean seems to be a good baseline for the chemistry of life. Do you agree?

:::{figure} images/AC-ElementsHumanSeawater.png
:label: fig-elementalhumansea
:alt: Comparing elemental abundance in humans and seawater
{sc}`Comparing elemental abundance in humans and seawater`.

A plot of elemental abundance expressed as mass fraction of an element in human beings against the mass fraction in seawater.

The common elements found in biomolecules are highlighted in green; the essential trace elements in red; and important salt ions in blue. For contrast, the most important industrial catalysts are highlighted in orange. Other elements of interest are indicated in black.

Data sets were sourced from Wikipedia.[^refWikielements][^refWikihumanelements] I created this image using *MatPlotLib*. For instructions creating this plot, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/) for more information
:::

The elemental abundance of hydrogen and oxygen is very similar between humans and the ocean, highlighting the essential role of water in biochemistry. One striking observation is that the abundance of carbon, nitrogen, phosphorus, and iron is $10^{4}$ to $10^{7}$-fold greater in humans than in the sea. These elements are essential to life, and living things must fight for them. Nitrogen, phosphorus, and iron are in low supply in the ocean and are limiting nutrients in most marine ecosystems. Living chemistry is not merely selective for these elements; it must scheme and strategize about how to obtain them. Welcome to the struggle.

::::{aside}
{sc}`Activity Opportunity`

You can explore the data sets on your own. Go to the workbook page in the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/) for Figure [{number}](#fig-elementalhumansea). There you will find interactive plots for several data pairings. Poke around these plots and consider what trends are apparent to you. Do you agree that the elements of life are a subset of the elements available? Does living chemistry favour some elements over others? Try combining the data sets differently. How does elemental abundance in the lithosphere correlate to elemental abundance in the biosphere. How does the biosphere compare to human tissue? Have fun with data. Did you find any surprises? What’s up with lead and mercury? Are we poisoning ourselves?
::::

(sec-maw-periodic)=
## The Periodic table

You spent time in your general chemistry course becoming familiar with the periodic table. This table is a graphical arrangement of electron shells in elements. Hydrogen and helium have a shell that can hold 2 electrons. Lithium through Neon have a second shell that can hold eight. You will recall the {sc}`octet rule` that states that elements prefer to have eight electrons in their valence shell (except for hydrogen and helium, of course). This is generally true for the upper rows of the table, before electronic arrangements get complicated. Speaking of complicated, the transition metals, such as iron and copper, have electrons in a shell that can hold ten electrons. Interesting chemistry becomes available here and we see these metals used in special cases where electron transfer reactions occur in biochemistry. For almost every reaction in this textbook, we will need only consider the octet rule and and the Lewis acid/base model.

::::{aside}
{sc}`Organic Chemistry Review`

Almost every reaction in biochemistry is simply an acid-base interaction if you use [the Lewis definition of acids and bases](https://openstax.org/books/organic-chemistry/pages/2-11-acids-and-bases-the-lewis-definition) as presented in [chapter 2](https://openstax.org/books/organic-chemistry/pages/2-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

:::{figure} images/AD-White_periodic_table_color.png
:label: fig-03-periodictable
:alt: Periodic Table of the Elements
{sc}`The periodic table of the elements`.

Color highlights are the same as used in Figure [{number}](#fig-03-elementalabundance) and [{number}](#fig-elementalhumansea).

The common elements found in biomolecules are highlighted in green; the essential trace elements in red; and important salt ions in blue. For contrast, the most important industrial catalysts are highlighted in orange. Other elements of interest are indicated in black. Extremely rare or non-existent radioactive elements are faded.

Image was obtained from the [Wikimedia commons](https://commons.wikimedia.org/wiki/File:White_periodic_table.svg) on April 30, 2026. Public domain. I edited the image with Affinity Publisher.
:::

::::{aside}
{sc}`General Chemistry Review`

The subject of [electronic structure](https://openstax.org/books/chemistry-atoms-first-2e/pages/3-4-electronic-structure-of-atoms-electron-configurations) of elements, their [properties](https://openstax.org/books/chemistry-atoms-first-2e/pages/3-5-periodic-variations-in-element-properties) , the [periodic table](https://openstax.org/books/chemistry-atoms-first-2e/pages/3-6-the-periodic-table) and the [octet rule](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-4-lewis-symbols-and-structures) can be reviewed in [chapter 3](https://openstax.org/books/chemistry-atoms-first-2e/pages/3-introduction), [chapter 4](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-introduction) and [chapter 5](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.
::::

The chemical properties of each element are different and give rise to their roles in biochemistry. The major biochemical elements, CHONPS, form strong covalent bonds with each other. The common salt ions, $\ce{Na+}$,$\ce{K+}$,$\ce{Mg^{+2}}$, and $\ce{Cl-}$, are used to maintain ionic concentrations and overall electrical charge differences between the inside and the outside of a cell. The trace elements are used in specialized chemistry. I included $\ce{Ca^{+2}}$ in this trace element category because of its functional role in signalling. Would you have placed it in a different category?

::::{aside}
{sc}`Activity Opportunity`

Discuss with your peers whether I made the right choice about how I grouped calcium into the trace elements. After a few weeks, circle back to this topic and see if you have changed your mind.
::::

The other highlighted elements are important elements used in catalysts for industry or as precious metals. Those elements may make some people rich, but they have no role in biochemistry. There are a few elements that are used by living things that are not highlighted because I do not plan to discuss them in this book. For example, silicon is used to make the shells of diatoms. Diatoms are a very important class of algae that make more than a third of the oxygen produced in the oceans[^Benoiston] and I am not going to mention them again.

(sec-maw-ox)=
## Oxidation and Reduction

Living chemistry works by taking advantage of systems that are far from equilibrium and catalyzing the movement toward that equilibrium. Along the way, the machinery of life uses this downhill movement to a lower energy state to power the processes of life.

::::{aside}
:::{figure} images/AE-tube_worms.jpg
:label: fig-03-worms
:alt: Image of Hydrothermal Vent Worms
{sc}`Weird worms` living near hydrothermal vents in the deep ocean have a symbiotic relationship with bacteria that power their metabolism by transferring electrons from sulphur to oxygen.

Image from [oceaninfo.com](https://oceaninfo.com/animals/giant-tube-worm/). Open access CC BY-NC-SA 2.0.
:::
::::

I was not around four billion year ago, but you can imagine that the Earth was very different with lots of fresh chemical elements available and wanting to reach a lower energy state. Today, at deep ocean thermal vents, elements are being released from the Earth’s mantle and can react with other elements in seawater to reach that lower energy state. Microorganisms are there to help and capture that energy to grow.

Here is a bad example.[^fn6] Metallic sodium is high in energy and so is chlorine gas. Neither exists on Earth unless manufactured by industry using large amounts of electricity. Look at the periodic table; sodium has a single electron in its outer valence shell. Right beneath that shell is a shell with eight electrons. If that one electron could leave we would have $\ce{Na+}$, with a new outer valence shell of eight electrons. Chlorine has seven electrons in its outer valence shell. If it could gain one electron, it would have a filled shell of eight. Sound’s like these two should meet. Wear your safety goggles! After the explosion and fire, we will have $\ce{Na+}$ and $\ce{Cl-}$, a low-energy salt. We have started at a high-energy state and reached a low energy state. That is the goal of all of living chemistry. Along that road from high to low, we can make amazing things happen.

::::{aside}
{sc}`General Chemistry Review`

You can review [redox half reactions](https://openstax.org/books/chemistry-atoms-first-2e/pages/16-3-electrode-and-cell-potentials) and converting [electrical potential to free energy](https://openstax.org/books/chemistry-atoms-first-2e/pages/16-4-potential-free-energy-and-equilibrium) in chapter 16 of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.

We can express the exchange of electrons between $\ce{Na}$ and $\ce{Cl2}$ as half reactions.

```{math}
:enumerated: false
\begin{alignedat}{2}
\ce{Na} &\ce{-> Na+ + e-} \qquad & \Delta E^\circ &= +2.71\ \mathrm{V} \\
\ce{Cl2 + 2e-} &\ce{-> 2Cl-} \qquad & \Delta E^\circ &= +1.36\ \mathrm{V}
\end{alignedat}
```

Each half reaction produces energy, as expressed in volts. Add the voltages together and we get 4.07 V of electromotive energy per electron.

The balanced equation is…

```{math}
:enumerated: false
\begin{alignedat}{2}
\ce{2Na} &\ce{-> 2Na+ + 2e-} \qquad & \Delta E^\circ &= +2.71\ \mathrm{V} \\
\ce{Cl2 + 2e-} &\ce{-> 2Cl-} \qquad & \Delta E^\circ &= +1.36\ \mathrm{V} \\
\ce{2Na + Cl2} &\ce{-> 2Na+ +2Cl-} \qquad & \Delta E^\circ &= +4.07\ \mathrm{V}
\end{alignedat}
```

We can convert this electron transfer energy from volts to Joules.

```{math}
:enumerated: false
\begin{aligned}
\Delta G^\circ &= -nF\Delta E^\circ \\
\Delta G^\circ &= -2 \cdot 96500\ \mathrm{J\,mol^{-1}\,V^{-1}} \cdot 4.07\ \mathrm{V} \\
\Delta G^\circ &= -785\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
```

That’s a lot of energy. This is more like a bomb than a battery.
::::

When an element loses an electron, we say that it is {sc}`oxidized` ($\ce{Na+}$ is the oxidized form of $\ce{Na}$). When an element gains an electron, we say that it is {sc}`reduced` ($\ce{Cl-}$ is the reduced form of $\ce{Cl}$).

Oxidation and reduction are very important in biochemistry. Not the above example, though. It’s spectacular, but it does not occur in biochemistry. We will revisit the idea of oxidation and reduction later in the course.

(sec-maw-bonds)=
## Bonds and Lewis Structure

In biochemistry, we construct bonds using the valence bond model and visualize the electrons around elements with Lewis structure diagrams. A simple set of rules explains most structures and reactions in biochemistry. But first, we will consider a connection that is not a bond—the ionic bond (it’s not a bond).

(subsec-maw-bonds-ionic)=
### Ionic Bonding

One observation in the periodic table is the trend in electronegativity. This is a measure of the affinity of an element for electrons. In general, electronegativity increase left-to-right and bottom-to-top on the table.[^WikiElectronegativity] Chlorine is much more electronegative than sodium and the electron will stay with the chloride anion. Nevertheless, rock salt is called “rock” for a reason. The formation of $\ce{NaCl}$ in the redox reaction presented in Section [](#sec-maw-ox) did not create any bonds. The chloride anion will not share any electrons with the sodium cation. The ions of $\ce{NaCl}$ can arrange in a crystal lattice of alternating charges. A separated ion is a very, very high-energy thing. There is a large preference for the oppositely charged ions to pair up in a crystal.

:::{figure} images/AF-PaulingPlot.png
:label: fig-03-electronegplot
:alt: Electronegativity Trends in the Periodic table
{sc}`Electronegativity trends` across the rows of the periodic table.

A plot of Pauling electronegativity values along the periodic table. The common elements found in biomolecules are highlighted in green; the essential trace elements in red; and important salt ions in blue.

Pauling electronegativity values were sourced from Wikipedia.[^WikiElectronegativity] and are also available in [Chapter 4.2](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-2-covalent-bonding) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax. I created this image using *MatPlotLib* and edited it in Affinity Publisher. For instructions creating this plot, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::

::::{aside}
{sc}`General Chemistry Review`

The subjects of [ionic bonds](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-1-ionic-bonding) and [covalent bonds](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-2-covalent-bonding) are discussed in [chapter 4](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.
::::

The energy to break up the ions in a salt crystal, the {sc}`lattice energy`, is 788 kJ mol⁻¹. The energy to separate a $\ce{NaCl}$ pair in gas phase is 590 kJ mol⁻¹. This is a very strong connection and is sometimes called an {sc}`ionic bond`. It’s not a bond though; it is a favourable association that can be out-competed by a better offer. We will soon see that water can provide similar interaction energies for the ions and allow them to separate into aqueous solution.

:::{figure} images/AG-Ionicbonds.png
:label: fig-03-sodiumchlorineboom
:alt: Ionic Bonding in NaCl
{sc}`Ionic bonding in` $\ce{NaCl}$.

Separating a pair of ions in gas phase take a large amount of energy. It takes even more energy to separate ions from a crystal lattice. Water is highly polar and can provide similar electrostatic stabilization compared to the crystal lattice and many ionic solids easily dissociate in water. In organic solvent, separating the ions takes a large amount of energy. We will see that effect in the non-polar environment present in the centre of many proteins.

Image was made using ChemDoodle and then edited the image with Affinity Publisher.
:::

(subsec-maw-bonds-covalent)=
### Covalent Bonding

A bond can be imagined as a pair of electrons that is being shared between the atoms. Gilbert Lewis would depict methane as a carbon atom, with four electrons in its outer valence shell, interacting with four hydrogen atoms, each with one electron in their valence shell. Lewis would propose that this makes four {sc}`covalent bonds`, each composed of a shared pair of electrons. Carbon has a similar electronegativity to hydrogen. Carbon and hydrogen atoms can share electrons almost equally in a covalent bond. By sharing the electrons, the atoms are able to satisfy their valence shells: eight electrons for the carbon and two each for the hydrogens. Lewis structures use a line to represent each electron pair in a bond. The energy required to separate the four covalent $\ce{C-H}$ bonds in methane is 415 kJ mol⁻¹ per bond. This is the {sc}`dissociation energy` for the covalent bond. Although this takes slightly less energy than separating the ionic pair of $\ce{NaCl}$, there will be no better offers. Covalent bonds make molecules that will not separate. The molecule could rearrange or exchange covalent bonds and become something new, but it won’t just separate in solvent like salt can. Covalent bonds define separate discrete assemblies of atoms that we call {sc}`molecules`.

:::{figure} images/AH-methanecovalent2.png
:label: fig-03-covalentmethane
:alt: Covalent Bonds in Methane
{sc}`Covalent bonds in methane`

The valence electrons of hydrogen and carbon pair up perfectly in $\ce{CH4}$.

Image was made using ChemDoodle and then edited the image with Affinity Publisher.
:::

In Figure [{number}](#fig-03-covalentmethane), the structure of methane is shown in the classic Lewis dot structure as well as other versions of the Lewis structure. The Kekulé style is named after August Kekulé, who first drew atoms connected by lines long before electrons were discovered. Donald Cram popularized the “dash and wedge” style that denotes relative positions of atoms in 3D space. The tetrahedron reveals the tetrahedral structure of methane.

(subsec-maw-bonds-polar)=
### Polar Covalent Bonding

::::{aside}
{sc}`General Chemistry Review`

The subject of [polar bonds](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-6-molecular-structure-and-polarity) and the net polarity of a molecule is discussed in [chapter 4](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax. [Intermolecular forces](https://openstax.org/books/chemistry-atoms-first-2e/pages/10-1-intermolecular-forces) in solution, such as van der Waals, dipole-dipole, ion interactions and hydrogen-bonding forces are discussed in [chapter 10](https://openstax.org/books/chemistry-atoms-first-2e/pages/10-introduction).
::::

Oxygen can share electrons with hydrogen or carbon and make a covalent bond. Oxygen is significantly more electronegative, and a bond to hydrogen or carbon will have electron sharing that is unequal. The electrons will favour the electronegative oxygen and it will have slightly higher electron density. This results in a small negative charge on the oxygen and a small positive on the carbon or hydrogen. This is a {sc}`polar covalent bond`.

:::{figure} images/AI-waterpolarbond2.png
:label: fig-03-polarcovalentbonds
:alt: Polar Covalent Bonds
{sc}`Polar Covalent Bonds`

Oxygen is more electronegative than hydrogen and the $\ce{O-H}$ bonds of water are highly polar.

Observe that in the Kekulé style we often do not show the lone pairs.

Image was made using ChemDoodle and then edited the image with Affinity Publisher.
:::

The slight difference in charge means that the bond generates a weak electric field called a {sc}`dipole`. The dipoles of several polar bonds in a molecule will add up to a {sc}`net dipole` for a molecule. Assuming that the dipoles do not cancel out, the molecule will have a net electric field that will result in weak attractive forces between other dipoles, just like a bag of magnets might all stick together.[^fn8] The dissociation energies for the $\ce{C-O}$ and $\ce{O-H}$ polar bonds in methanol are 385 kJ mol⁻¹ and 440 kJ mol⁻¹, respectively. The $\ce{O-H}$ bond is slightly stronger than the $\ce{C-H}$ bond. This has been interpreted as the weak opposite charges adding some extra attractive force between the atoms, but the real answer is more complicated.

(subsec-maw-bonds-dipoles)=
### Dipoles and Hydrogen Bonds

::::{aside}
:::{figure} images/AJ-waterHbonds.png
:label: fig-03-hydrogenbondswater
:alt: Hydrogen Bonding
{sc}`Hydrogen bonding in water`. Each molecule has two lone pairs that can accept H-bonds and two $\ce{O-H}$ bonds that can donate H-bonds. An extensive network of H-bonds defines the physical properties of water.

Image was made using ChemDoodle.
:::
::::

Polar bonds between hydrogen and oxygen or nitrogen can align dipoles to orient the weakly electropositive hydrogen toward the weakly electronegative heteroatom. This dipole-dipole interaction is weakly stabilizing. But these groups can have a further, stronger association—the {sc}`hydrogen bond`. A hydrogen bond results when the electron-dense oxygen or nitrogen of one group donates a small amount of electron density to the electron-poor hydrogen atom on the adjacent group. This relaxes the uneven electron density and results in lower energy because electrons hate each other.[^fn9] The energy required to separate the hydrogen bond is highly dependant on the situation, but can be ball-parked at about 20 kJ mol⁻¹.

In water, we will see that ionic bonds have almost no importance. Ask the rock salt what happened to it in water. Hydrogen bonds, although weak, have an important role in enabling and organizing the associations of molecules in water. We will return to this subject in [](#sec-maw-water).

(subsec-maw-bonds-activity)=
### Activity: Making Molecules

This activity will review the rules of valence bond theory, Lewis structure diagrams, polar bonds and molecular dipole moments. The short discussion above cannot truly review this subject; I wrote it to remind you that you have seen it all of this before. By practicing, you will quickly remind yourself of this very important topic. In biochemistry, molecules are constantly changing in chemical reactions that manipulate the building blocks of life. To understand these reactions, you must first be able to interpret the structure of a molecule; especially where the electrons are.

You will recall that covalent bonds can be predicted using valence bond theory. Every atom needs four pairs of electrons around it (the octet rule) and hydrogen needs a single pair.

::::{aside}
{sc}`Organic Chemistry Review`

The subjects of [bonds in molecules](https://openstax.org/books/organic-chemistry/pages/1-4-development-of-chemical-bonding-theory), [polar covalent bonds](https://openstax.org/books/organic-chemistry/pages/2-1-polar-covalent-bonds-and-electronegativity), and [dipoles](https://openstax.org/books/organic-chemistry/pages/2-2-polar-covalent-bonds-and-dipole-moments) are discussed in [chapter 1](https://openstax.org/books/organic-chemistry/pages/1-why-this-chapter) and [chapter 2](https://openstax.org/books/organic-chemistry/pages/2-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

In this activity, we will consider ammonia ($\ce{NH3}$). Nitrogen has five valence electrons. We place them in four groups spaced around the nitrogen atom. We see that we have one pair and three single electrons. Hydrogen has a single valence electron. Let us match the three hydrogens, each with a single valence electron, to the three single electrons of nitrogen. We now have ammonia. It has three covalent bonds between nitrogen and hydrogen. There are four clouds of electrons around the nitrogen centre: three pairs of electrons in bonds, and the lone pair of electrons. VSEPR theory states that these electron clouds need to be as-far-apart-as-possible.[^fn10] The geometry that accomplishes that goal is the corners of a tetrahedron. The $\ce{N-H}$ bonds are polar. The three dipoles of these bonds add up to a net dipole moment aligned with the main axis of rotation (the symmetry axis where you could spin the ammonia molecule one third of a full turn and it would look the same). Figure [{number}](#fig-03-activitylewisstructure) shows the results.

:::{figure} images/AK-ammoniabonds.png
:label: fig-03-activitylewisstructure
:alt: Activity: Lewis Structure
{sc}`Making molecules`.

A nitrogen atom and three hydrogen atoms are combined to make ammonia. The Lewis structure and VSEPR theory reveal the electronic structure and shape of the molecule. By applying electronegativity, we can identify polar bonds and the dipole moment of the molecule. Hydrogen bonding acceptors and donors are identified.

Image was made using ChemDoodle and then edited the image with Affinity Publisher.
:::

Important features have been revealed. Ammonia is polar. We know the relative positions of the atoms. Ammonia has a lone pair; you will recall that a lone pair could push toward the nucleus of another atom to make a new bond (we would say that it is a nucleophile). The lone pair could also participate in a hydrogen bond with a $\ce{N-H}$ or $\ce{O-H}$ hydrogen bond donor, and we would call it a hydrogen bond acceptor. Speaking of H-bonds, ammonia has three $\ce{N-H}$ bonds that can be H-bond donors.

::::{aside}
{sc}`General Chemistry Review`

The subjects of [valence bond theory](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-1-valence-bond-theory), [hybrid atomic orbitals](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-2-hybrid-atomic-orbitals), [double & triple bonds](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-3-multiple-bonds), and [molecular orbitals](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-4-molecular-orbital-theory), are discussed in [chapter 5](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax. The treatment of these topics is a general one, suitable for both organic and inorganic chemistry. An organic chemistry textbook would have a view focussed more on the second row elements.
::::

Now repeat this activity with methane ($\ce{CH4}$) and water ($\ce{H2O}$). Are they polar, potential nucleophiles, H-bond acceptors or donors?

(sec-maw-mo)=
## Molecular Orbitals

You likely have fond memories of VSEPR theory from your previous chemistry courses. VSEPR theory is very important because it explains the shapes of molecules (most of the time). There is one more layer of sophistication—molecular orbital theory. I’m sure you loved it last time around; again, in this course, you will see how it provides real answers.

For most cases, simple Lewis structures and arrow pushing to show electron movement in changing bonds is all we will ever need in this course.[^MAWskiptoend] But, an understanding of molecular orbital theory will explain some important and consequential observations. The idea of conjugation, resonance structures and aromatic rings are best expressed using MO theory. That is why you learned it in preparation for biochemistry. You did not study organic chemistry for its own sake; you studied it for biochemistry.[^fn12] This is the only subject that matters.

(subsec-maw-mo-math)=
### Molecular Orbital Mathematics

Lewis structure is almost all we will need, but to understand the nuances of biochemistry we need an appreciation of {sc}`molecular orbital theory`. Let us use a simple set of rules for combining $s$ and $p$-atomic orbitals into molecular orbitals. The rules are simple.

1. Two atomic orbitals (AOs) can combine to make two molecular orbitals (MOs).

   - Add the two AOs together to produce a lower-energy MO
   - Subtract the two AOs from each other to produce a higher-energy MO
2. The effectiveness of the combination is dependant on…

   - Matching symmetry—the two AOs must align along the same kind of axis of symmetry
   - Matching size—the interaction is more significant when there is a close match in size
   - Matching energy—the interaction is better when the energy levels are similar
   - more of the lower energy AO will contribute to the lower energy MO and vice-versa. MOs have more resemblance to the AO contributors that are closer in energy.
3. Its rarely just a pair of orbitals. All atomic orbitals must be used to describe the molecular orbital system. Combining AOs will give you the same number of MOs. The math gets complicated quickly.[^fn13]

:::{figure} images/BA-hydrogenMOs.png
:label: fig-03-h2mo
:alt: Molecular Orbital Diagram for H2
Molecular orbital diagram for $\ce{H2}$.

Two $1s$ atomic orbitals (AOs) from a pair of hydrogen atoms combine to make the molecular orbital (MO) system that describes the hydrogen molecule.

Image was made using Affinity Publisher.
:::

Let us consider the example of the hydrogen molecule, $\ce{H2}$, as presented in Figure [{number}](#fig-03-h2mo). If we take two hydrogen atoms and place them at a bond-distance from each other, the $s$-orbitals will overlap. In Figure [{number}](#fig-03-h2mo), the simple math of creating MOs is shown. We start with an $s$ AO on each of the two hydrogen atoms. The orbitals have the same symmetry along the bond axis: they are both circular along that axis. They are the same size and have the same energy. We expect a significant interaction energy.

We will now combine the two AOs to make two new MOs. We just add the two shapes together or subtract the two shapes from each other. In the diagram, I showed a positive combination as two circle of the same colour being added together. We can express that as just drawing two overlapping circles or we can imagine that they add up to an oval shape. This is the {sc}`bonding orbital`. It is larger than the two circles combined and so the two electrons in the bond have slightly more room to avoid one another. As a result, positive combinations of atomic orbitals lower the energy of the resulting bonding molecular orbital.

The negative combination is depicted as one circle having an opposite sign.[^fn14] The two AOs will cancel out at the midpoint of the bond. This is the {sc}`anti-bonding orbital`. You can see that we have lost volume in the orbital and any electrons here would be forced to spend more time closer to each other. If this orbital were occupied, it would have a higher energy than the AOs that combined to form it.

::::{aside}
{sc}`General Chemistry Review`

The subject of [bond-dissociation energy](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-2-covalent-bonding) in diatomic molecules is discussed in [chapter 4](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax. [Molecular orbital theory](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-4-molecular-orbital-theory) is presented in [chapter 5](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-introduction).
::::

Both MOs have circular symmetry along the bond axis. Designating them as $\sigma$-MOs is how we describe this circular symmetry. A circle can rotate a little or a lot and the result is the same circle. We observe that $\sigma$-bonds may rotate freely.

The two electrons that come with two hydrogen atoms will occupy the lowest energy MO. Overall, the energy of electrons in molecular $\ce{H2}$ is much lower than the energy of two separated hydrogen atoms. The bond-dissociation energy (BDE) for $\ce{H2}$ is 430 J mol⁻¹ K⁻¹. The lower energy of the bonding MO is the reason that covalent bonds exist.

(subsec-maw-mo-methane1)=
### Molecular Orbitals of Methane

::::{aside}
{sc}`Organic Chemistry Review`

The structure, naming and properties of alkanes are presented in [chapter 3](https://openstax.org/books/organic-chemistry/pages/3-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

If we were to follow the same simple math outlined above for methane, we quickly see that the world gets complicated fast. The bonds of methane are at 109 ° from each other in a tetrahedral arrangement. The AOs on the central carbon do not align to that symmetry. The three $p$-AOs of carbon are at 90 ° w.r.t. each other.

Let us ignore this more complicated math and shapes of these orbitals for now, and state that eight AOs that combine together will result in eight MOs. There will be four bonding orbitals and four anti-bonding orbitals. Experiments with powerful X-ray equipment and theoretical calculations with super computers have established the relative energies of the orbitals. Figure [{number}](#fig-03-methanemos) shows a MO diagram for methane. There is a single bonding MO at the lowest energy and three bonding MOs of identical energy slightly higher. All of the eight electrons that are in the valence shell of methane are in lower energy orbitals than the original atomic orbitals. This is why the universe is made of molecules.

:::{figure} images/BB-MethaneMOs.png
:label: fig-03-methanemos
:alt: The Molecular Orbital Diagram for Methane
{sc}`Molecular orbital diagram for methane`.

The four AOs of carbon do not align with the observed positions of the hydrogen atoms. We can combine the four AOs from carbon with the four separate AOs of the four hydrogens and, using real math, produce a set of molecular orbitals that describe the system. We won’t be doing that math. We will use a less accurate, but more instructive approximation: hybrid atomic orbitals that follow the bond angles.

Image was made using ChemDoodle and then edited the image with Affinity Publisher.
:::

(sec-maw-hybridmo)=
## Hybrid Atomic Orbitals

Although the diagram in Figure [{number}](#fig-03-methanemos) is the truth, there is a simpler way to describe bonding in the molecules of biochemistry. Rather than use the AOs of carbon as nature presents them, let us use mathematical derivatives of them that align with the four bonds of methane. We will take the four AOs of carbon and recalculate them to produce four hybrid AOs (HAOs) that we can use with the same simple math demonstrated above with the hydrogen atom.

::::{aside}
{sc}`General Chemistry Review`

The subject of [molecular orbitals in methane](https://sites.science.oregonstate.edu/~gablek/CH334/Chapter1/methane_MOs.htm) is discussed in a set of resources for an organic chemistry course taught by Kevin Gable at [Oregon State University](https://sites.science.oregonstate.edu/~gablek/CH334/default.htm). As noted previously, the topic of hybrid orbitals is presented in [chapter 1](https://openstax.org/books/organic-chemistry/pages/1-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

(subsec-maw-mo-hybridtetrahedral)=
### Hybrid Atomic Orbitals for Tetrahedral Systems

You will recall that methane is considered to be an $sp^3$ hybridized system. All this means is that the bonds are arranged in a tetrahedral, 3-dimensional setup that requires the use of all four AOs on the carbon. We need an AO on a carbon to overlap with an AO on the other atom (in this case, hydrogen and its $s$-orbital). There are four AOs on carbon in the outer valence shell: the $s$-orbital and the three $p$-orbitals. None of them align with the bonds observed in methane. To keep things simple, we will use pre-calculated AOs that align with the bonds.

Now we must add the idea of {sc}`hybrid AOs` to our set of tools. Linus Pauling did the math for us in 1930[^refHAOGlendening] and so I’ll present this subject in a simple graphical manner; a much better presentation can be found in textbooks for general and organic chemistry. We will start with the cases of methane and ethane.

Hybrid orbitals are a set of imaginary orbitals calculated from the contributions of each $p$-orbital (plus a share of the $s$-orbital) along the four tetrahedral bonds. It’s just trigonometry (and quantum mechanics). In then end, four different carbon AOs that are at the wrong angles can be pre-combined into four identical $sp^3$ hybrid orbitals that are aligned with the bonds and are much simpler to imagine connecting with each of their corresponding hydrogen atoms in the $\ce{C-H}$ bonds of methane.

To construct a set of four $sp^3$ hybrid orbitals, we will consider how the set of AOs on carbon align with each bond. Let us make a simple case by aligning one of the $\ce{C-H}$ bonds along the $x$-axis of our system. Two of the $p$-orbitals, $p_y$ and $p_z$, are at 90 ° to the $x$-axis and will not contribute. The circular axis of the $p_x$ orbital is aligned with the bond and it will contribute fully, as will the $s$-orbital (which, being a sphere, will align with the circular hydrogen orbital not matter what the angle). Figure [{number}](#fig-03-carbon-aos) shows how we have set up our system of orbitals for this calculation.

:::{figure} images/BC-MethaneHAO_1.png
:label: fig-03-carbon-aos
:alt: Atomic Orbitals on a Carbon Atom
{sc}`Atomic orbitals` available for constructing molecular orbitals.

a) I have chosen to align one of the bonds along the $x$-axis; b) All of the AOs in placed. The H 1s AOs do not align with the C 2p orbitals; c) We can consider the MO for each bond separately using hybrid atomic orbitals for carbon and here we will consider the bond aligned with the $x$-axis.

Image was made using ChemDoodle and Affinity Publisher.
:::

Figure [{number}](#fig-03-carbon-haos) shows only the atomic orbitals on carbon that align with the $\ce{C-H}$ bond along the $x$-axis. Two of the $p$-orbitals are at 90 ° to the axis of the bond so only the $p_x$ and $s$-orbital on the carbon can contribute to the bond. If we add them together we get an $sp^3$ hybrid atomic orbital (HAO). It resembles a $p$-orbital mixed with an $s$-orbital, and that is exactly what it is. The proportion of s and p is 25 % s and 75 % p for the case of $sp^3$ HAO. All four will be identical in shape and aligned with each of the fours $\ce{C-H}$ in tetrahedral methane.

:::{figure} images/BD-MethaneHAO_2.png
:label: fig-03-carbon-haos
:alt: sp3 Hybrid Orbital on a Carbon Atom
SP{sup}`3` Hybrid atomic orbital available for constructing molecular orbitals. in methane

We will have four of these HAOs. The set of four $sp^3$ HAOs required using all four AOs (s, p{sup}`x`, p{sup}`y`, and p{sup}`z`). We can use this set of HAOs to construct MOs in a tetrahedral system.

Image was made using Affinity Publisher.
:::

In the end, $sp^3$ means a tetrahedral atom. Figure [{number}](#fig-03-carbon-haos-all) shows how we combined four AOs into four HAO for tetrahedral carbon.

:::{figure} images/BE-MethaneHAO_3.png
:label: fig-03-carbon-haos-all
:alt: sp3 Hybrid Orbital basis Set a Carbon Atom
All sp{sup}`3` hybrid atomic orbitals available for constructing molecular orbitals in tetrahedral carbon systems.

We started with four AOs that each had a different relationship with each bonded atom: the 2s and the 3p orbitals. We mathematically combined them into imaginary hybrid orbitals that align with each bond. Each of these four new $sp^3$ HAOs is identical in energy and aligned with each of the four bonds.

Image was made using ChemDoodle and Affinity Publisher.
:::

(subsec-maw-mo-methanemos)=
### Molecular Orbitals for Methane Using HAO Theory

The MOs that describe the bonds are imagined to be each one of the four hybrid $sp^3$ AOs interacting with the $s$-orbital of the corresponding hydrogen atom in the bond. HAOs keep things simple when constructing MOs. We make a separate MO for each bond from a pair of AOs (in this case, one HOA and the AO of hydrogen). We did not do the complicated math to make a holistic combination of all the AOs to make global MOs (the truth). Instead, we made local MOs describing each bond separately (a lie, but a very useful lie).

:::{figure} images/BF-MethaneHAO_4.png
:label: fig-03-methanemosfromhoas
:alt: MOs for Methane
{sc}`MOs for methane.`

If we use $sp^3$ HOAs for carbon and combine them with the corresponding $s$-orbital in each $\ce{C-H}$ bond, we can quickly create a set of MOs that approximate the bonding and antibonding MOs of methane. Compare this with the true MO system described in Figure [{number}](#fig-03-methanemos).

Image was made using ChemDoodle and Affinity Publisher.
:::

All of these bonding MOs constructed from $sp^3$ hybrid orbitals have circular symmetry along the bond axis. If we rotate one atom in the bond, it’s still a circle; no difference. Bonds that have circular symmetry along their axis are called $\sigma$-bonds and can rotate freely.

(subsec-maw-mo-ethanemos)=
### Molecular Orbitals for Ethane—$\sigma$ bonds

Let us now interpret the structure of ethane using Lewis structure as shown in Figure [{number}](#fig-03-ethane). Ethane is very straightforward; we just plug the bonds together. Each carbon has four electron groups (all bonds; no lone pairs in this case) around it and so we can say that each is tetrahedral. The carbon-carbon bond rotates freely, not because it is drawn as a single line, but because it is described by a $\sigma$-bonding molecular orbital.

::::{aside}
:::{figure} images/BG-EthaneMolecule.png
:label: fig-03-ethane
:alt: Lewis Structure of Ethane
{sc}`Lewis structure of ethane`.

Image was made using ChemDoodle
:::
::::

In ethane, each of the two carbons bond with three hydrogens, as discussed above. The difference is the $\ce{C-C}$ bond. Here, we imagine the fourth $sp^3$ AO on each carbon interacting with a matching $sp^3$ AO from the other carbon to make the $\sigma$-orbital that describes the $\ce{C-C}$ bond. Figure [{number}](#fig-03-ethanehaos) depicts constructing molecular orbitals for ethane using a set of $sp^3$ HAOs.

:::{figure} images/BH-EthaneHAO_01.png
:label: fig-03-ethanehaos
:alt: Electronic Structure of Ethane
{sc}`Electronic structure of ethane`.

Each carbon is tetrahedral, so we are using $sp^3$ HAOs to construct the molecular orbitals. There are eight $sp^3$ HAOs in total (four from each carbon). Six will be used in constructing $\ce{C-H}$ bonds and two (one from each carbon) will be combined to construct the $\ce{C-C}$ bond. We will have six $sigma$-bonding MOs and six $\sigma^*$-antibonding MOs describing the six $\ce{C-H}$ bonds. There will be one $\sigma$-bonding MO and one $\sigma^*$-antibonding MO describing the $\ce{C-C}$ bond. Because the $\ce{C-C}$ $\sigma$-bonding MO has circular symmetry along the axis of the bond, the central bond in ethane can rotate.

Image was made using ChemDoodle and Affinity Publisher.
:::

::::{aside}
{sc}`Organic Chemistry Review`

The subjects of [hybrid atomic orbitals](https://openstax.org/books/organic-chemistry/pages/1-5-describing-chemical-bonds-valence-bond-theory) in the cases of [methane](https://openstax.org/books/organic-chemistry/pages/1-6-sp3-hybrid-orbitals-and-the-structure-of-methane), [ethane](https://openstax.org/books/organic-chemistry/pages/1-7-sp3-hybrid-orbitals-and-the-structure-of-ethane), & [ethene](https://openstax.org/books/organic-chemistry/pages/1-8-sp2-hybrid-orbitals-and-the-structure-of-ethylene), and how these hydrid orbital combine to make the [molecular orbitals](https://openstax.org/books/organic-chemistry/pages/1-11-describing-chemical-bonds-molecular-orbital-theory), are discussed in [chapter 1](https://openstax.org/books/organic-chemistry/pages/1-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. The nature of the $\ce{C-C}$ bond rotation in ethane and [Newman projection](https://openstax.org/books/organic-chemistry/pages/3-6-conformations-of-ethane) is presented in [chapter 3](https://openstax.org/books/organic-chemistry/pages/3-why-this-chapter)
::::

(subsec-maw-mo-ethanemos-b)=
### Molecular Orbitals for Ethene—$\pi$ Bonds

In the case of ethene, the molecular formula has two fewer hydrogen atoms. If we take $\ce{C2H4}$ and just plug the atoms together we end up with two single electrons, one on each carbon. The rules of Lewis structure say to avoid single electrons if possible and to fill the valence shells. We can accomplish both goals by placing two electron pairs between the carbon atoms. This is the famous double bond. You will recall the idea of double and triple bonds from your previous chemistry courses. The Lewis diagram is presented in Figure [{number}](#fig-03-ethene)

:::{figure} images/CA-EtheneBonds.png
:label: fig-03-ethene
:alt: Lewis Structure of Ethene
{sc}`Lewis structure of ethene`.

To satisfy the octet rule and other rules of Lewis structure, proposing the two pairs of electrons between the carbon atoms, the classic double bond, is the only option.

Image was made using ChemDoodle and edited with Affinity Publisher.
:::

There are three groups of electrons around each carbon atom: the two $\ce{C-H}$ bonds and the grouping of two electron pairs in the double bond. VSEPR theory states that the shape around each carbon will place these groups as-far-apart-as-possible and the location of the groups around the carbon will be described by a flat triangle. We were able to predict the electron arrangement and structure of ethene using only Lewis structure and VSEPR theory, but we cannot explain why the double bond between the carbon atoms will not rotate.

We know from VSEPR theory that the carbons in ethene are triangular. But VSEPR theory does not explain why all atoms of ethene are in the same plane and why the central carbon-to-carbon bond cannot rotate.

::::{aside}
{sc}`Organic Chemistry Review`

The structure, naming and properties of alkenes are presented in [chapter 7](https://openstax.org/books/organic-chemistry/pages/7-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

We model planar triangular carbon atoms as being $sp^2$-hybridized. If the three groups around a carbon are in a 2-dimensional plane, we only need the atomic orbitals aligned with the $x$ and $y$ axes, not $z$. So we need only three of the four available AOs of the carbon: the $s$-orbital and the two $p$-orbitals in the $xy$ plane. These three AOs can be mathematically combined along each of the three bonds to create the three $sp^2$ hybrid AOs. Three orbitals gave us three orbitals. What about the unused $p$-orbital?

:::{figure} images/CB-EtheneHAO_01.png
:label: fig-03-haosethene
:alt: sp2 HAOs of Ethene
{sc}`Hybrid Atomic Orbitals` for planar carbon systems.

$sp^2$ HAOs are constructed by useing all the AOs that can interact with other atoms in the planar triangular system. Only orbitals aligned with the $xy$ plane are used in this system. The unused $p$-orbital aligned with the $z$-axis is unchanged.

Image was made using ChemDoodle and Affinity Publisher.
:::

The extra $p$-orbital will be the one perpendicular to the $xy$ plane and it is unchanged. The other triangular carbon in ethene will also have a spare $p$-orbital perpendicular to the plane. If the planes of each triangle line up, then the two $p$-orbitals will be parallel along their two-fold axes of symmetry. Orbitals can combine if they have the same symmetry along a bond. Circles match with circles and dumbbells can match with dumbbells. This combination of two $p$-orbitals will create the famous $\pi$-orbital. This molecular orbital is lower in energy than the two original $p$-orbitals. If I were to rotate the triangular planes by spinning the bond, I would be moving the $p$-orbitals out of alignment and breaking the $\pi$-bond. This is why double bonds cannot rotate; we must break the bond and reform it as the rotation completes. That is a very high energy barrier,

:::{figure} images/CC-EtheneHAO_02.png
:label: fig-03-mosethene
:alt: Molecular Orbitals of Ethene
{sc}`Molecular orbitals of ethene`.

VSEPR theory shows us that the carbon atoms are planar triangular. We will use the three AOs in the $xy$ plane to make $sp^2$ HAOs. Combining these HAOs along their corresponding bonds gives us the $\sigma$-AOs that describe the connectivity of the molecule. Two $p$-AOs remain; one on each carbon. If the two planar carbons are coplanar, the two $p$-AOs can combine along their two-fold axis of symmetry to make the famous $\pi$ molecular orbital system.

The interaction energy for the $\pi$ MO system is less than for the $\sigma$ MO system, so the energies of the $\pi$ bonding and $\pi^*$ antibonding MOs can be estimated to be placed between the low energy $\sigma$ bonding MOs and the high-energy $\sigma^*$ antibonding MOs.

Image was made using ChemDoodle and Affinity Publisher.
:::

In the end, all $sp^2$-hybridized means is a planar atom with a triangular set of three $\sigma$ bonds and a $\pi$-bond.

Observe that in the orbital energy diagram, the electrons in the bonding $\pi$-MO are higher in energy than the bonding $\sigma$-orbitals. Electrons in $\sigma$ bonding MOs tend to be low in energy and the corresponding anti-bonding orbitals are high in energy. Both are far away in energy from where orbitals of other molecules might interact with them. $\sigma$ bonds in alkanes are very nonreactive. The $\pi$-bonds have higher-energy electrons in the bonding orbitals and corresponding lower anti-bonding orbitals. They can react, given the right partner. Recall the bromination of alkenes from organic chemistry.

Groups of atoms that feature electronic arrangements that are more prone to changing than the $\sigma$ bonds of alkanes are called {sc}`functional groups`. They put the function into biochemistry; I also like to say that they bring the fun.

(subsec-maw-mo-tldr)=
### TLDR

I wrote a lot about molecular orbitals and the simplified method of constructing them using hybrid atomic orbitals for the geometry of the system ($sp^3$ for tetrahedral and $sp^2$ for for trigonal planar). When I began, I suggested that you might just skip to the end of this section and read this last part.[^fn16] While we will use Lewis diagrams almost exclusively in this book, the idea of the electronic structure of a molecule will be essential to understanding molecular structures that involve resonance[^fn17] and the chemistry of enzyme catalysis.

To summarize the previous two sections, let us take Figure [{number}](#fig-03-mosethene) and simplify it using a set of rules that will directly translate Lewis structure to the local molecular orbitals (MOs that describe individual bonds) constructed using hybrid atomic orbitals (atomic orbitals pre-calculated to align with the bonds).

The rules are…

- All single bonds are the same—combine two AOs or HAOs with circular symmetry along the bond.

  - The resulting bonding and anti-bonding $\sigma$-MOs will be at the top and bottom of the energy diagram for the MO system.
- All double bonds are the same—combine two $p$ AOs with two-fold symmetry along the bond.

  - The resulting bonding and anti-bonding $\pi$-MOs will lower and higher than the initial $p$-AO and will be above and below the centre of the MO energy diagram.
  - Conjugated systems occur when three or more $p$-AOs can line up on adjacent atoms. Three $p$-AOs produce three $\pi$-MOs. The math is simple: The lowest MO is simple addition. The next one has a node in the middle with opposite signs at each end and the next has two nodes (switches in sign), etc.
- All lone pairs are the same—leave them in the HAO they started in and don’t change them.

  - The resulting lone pair non-bonding MOs will be at the centre of the MO energy diagram.
- Electronegative elements like oxygen lower the energy of MOs that they are involved with. Just move these MOs downward in the diagram.

Observe how these rules are applied in the case of ethylene as presented in Figure [{number}](#fig-03-mosethenesimple). We will see these rules applied further as we discuss functional groups in section [](#sec-maw-fungroups).

:::{figure} images/CD-EtheneHAOSimple_01.png
:label: fig-03-mosethenesimple
:alt: Molecular Orbitals of Ethene
{sc}`Molecular orbitals of ethene`.

This is a simplified version of Figure [{number}](#fig-03-mosethene). The $\sigma$ bonds are described by bonding and anti-bonding MOs that are usually very high or low in energy. MOs from a reactant that is approaching are usually too far away in energy to significantly interact. The MOs available for interaction are in the middle of most MO energy diagrams; here it is the $\pi$ MOs that are most likely to be involved in reactions.

MOs at intermediate energy levels can interact better with incoming MOs of nucleophiles MOs in the middle of our diagram are usually the ones associated with functional groups.

Image was made using ChemDoodle and Affinity Publisher.
:::

The $\pi$ MO system of the double bond defines the reactivity of ethylene. The $\sigma$ bonds are too far removed from energy levels that match up with likely reactants and we do not see them involved in reactions that occur in biochemistry.[^fn18] The alkene group was likely the first functional group that you explored in your previous organic chemistry education and it is also the first functional group that I chose to review in this course.

(sec-maw-fungroups)=
## Two Functional groups

Simple alkenes are normally not reactants in biochemistry. When we see alkenes as reactants, we will find them always in combination with other functional groups that enhance their reactivity. Let us now consider two functional groups that are very common in biochemistry, They are both versions of a carbon-oxygen group: alcohol groups and carbonyl groups.

(subsec-maw-fungroups-alcohol)=
### Alcohol Group

::::{aside}
:::{figure} images/CE-FunctionalGroups_01.png
:label: fig-03-fungroupexamples
:alt: Example Functional Groups
{sc}`Functional groups`.

After constructing the Lewis diagram, we observe that $sp^3$ HAOs are best used to describe the oxygen AOs in methanol and that $sp^2$ HAOs are best used to describe the oxygen AOs in formaldehyde.

Image was made using ChemDoodle.
:::
::::

The {sc}`alcohol group` is a carbon atom connected to a hydroxide group by a $\sigma$ bond. Both the carbon atom and the oxygen atom are tetrahedral (four sets of electrons around each) and therefore $sp^3$ hybridized. The oxygen atom has two pairs of electrons that we can represent as being in $sp^3$ AOs. We often call these {sc}`lone pairs` of electrons. The bonding $\sigma$ MOs are low in energy and the corresponding anti-bonding MOs are high. But, the lone pairs were never combined with orbitals of another atom and so remain in the middle. These lone pairs are the highest energy electrons in the molecule, and are available for reactions. We will see the lone pairs of oxygens atoms are able to push into other atoms to make bonds. We often say that alcohol groups are {sc}`nucleophilic`.

:::{figure} images/CF-FunctionalGroups_alcoholMOs.png
:label: fig-03-alcohol
:alt: The Alcohol Functional Group
{sc}`Example of an alcohol`.

In methanol, the MOs that matter are again the ones at intermediate energies. The lone pairs are in $sp^3$ HAOs and do not change in energy because they do not interact to make bonds. The MOs that describe the lone pairs are called non-bonding MOs. In an alcohol group, these lone pairs are the most likely nucleophiles. The lowest-energy empty MO is the $\sigma^*$ anti-bonding orbital for the $\ce{O-H}$ bond. It has the largest value at the hydrogen atom because the orbital is close in energy to the original AO on the hydrogen atom. An incoming nucleophile (such as a strong base) could attack into the hydrogen end of the bond.

Image was made using ChemDoodle and Affinity Publisher.
:::

::::{aside}
{sc}`Organic Chemistry Review`

An introduction to the structure, naming and chemistry of alcohol groups is presented in [chapter 17](https://openstax.org/books/organic-chemistry/pages/17-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. The structure, naming and chemistry of carbonyl groups is discussed in [chapter 19](https://openstax.org/books/organic-chemistry/pages/19-why-this-chapter).
::::

(subsec-maw-fungroups-carbonyl)=
### Carbonyl Group

{sc}`Carbonyl groups` are oxygen atoms connected to triangular carbon atoms. The carbon atoms is $sp^2$ hybridized and the oxygen atom must be $sp^2$ hybridized as well. It is a high-energy situation to have a lone $p$-orbital that cannot participate in a bond. One of the $p$-orbitals of the oxygen will overlap with the spare $p$-orbital of the carbon to make that $\pi$ bond. This means that there are only three AOs left to participate in bonding and that means we will have $sp^2$ hybridization. The two lone pairs of the oxygen are in the same plane as the $\sigma$-bonds of the carbon. The energy split when the $p$-orbital on carbon and the $p$-orbital on oxygen combine is not as large as in the case of the alkene. The energies of the AOs of oxygen are lower than on carbon and the energy difference reduces the magnitude of the combination. The result is that the empty anti-bonding $\pi^*$ MO is low enough to be attacked by a nucleophilic lone pair of electrons, like those on an alcohol group.

:::{figure} images/CG-FunctionalGroups_carbonylMOs.png
:label: fig-03-carbonyl
:alt: The Carbonyl Functional Group
{sc}`Example of a carbonyl group`.

The important MOs in the carbonyl functional group are the $\pi$ system and the lone pairs. In this diagram we can model the system as a collection of local MOs representing each bond or lone pair of electrons.

The $\sigma$ bonds are not reactive. The chemistry of the carbonyl group comes from the intermediate energy MOs. The electrons in the $\pi$ bonding MO are not nucleophilic. The lone pairs are in higher-energy non-bonding MOs and are in the plane of the bonds. When a carbonyl group donates electrons (accepting an acid proton or hydrogen bonding to an $\ce{N-H}$ group, the electrons come from these in-plane lone pairs.

When accepting electrons from a nucleophile, the electrons will enter at the $\pi^*$ MO. Here, the MO has a larger value at the carbon atom and the asymmetry of the $pi^*$ MO results in the angle of approach being tilted away from the oxygen atom.

Image was made using ChemDoodle and Affinity Publisher.
:::

::::{aside}
{sc}`Organic Chemistry Review`

A [list of functional groups](https://openstax.org/books/organic-chemistry/pages/3-1-functional-groups) is presented in [chapter 3](https://openstax.org/books/organic-chemistry/pages/3-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. The [addition of bromine](https://openstax.org/books/organic-chemistry/pages/3-1-functional-groups) or [hydrogen bromide](https://openstax.org/books/organic-chemistry/pages/7-7-electrophilic-addition-reactions-of-alkenes) to an alkene and other reactions with alkenes are discussed in [chapter 7](https://openstax.org/books/organic-chemistry/pages/7-why-this-chapter) and [chapter 8](https://openstax.org/books/organic-chemistry/pages/8-why-this-chapter) of McMurry.
::::

(subsec-maw-fungroups-reactalcoholtocarbonyladdition)=
### Our First Reaction: Nucleophilic Addition to a Carbonyl Group

An alcohol group can push a lone pair of electrons into the empty $\pi^*$ orbital of a carbonyl group. This is an example of a {sc}`nucleophilic addition` reaction. We added the oxygen of the alcohol to the carbon of the carbonyl and made a new bond. Functional groups are where the action is in biochemistry and the reactions that you learned in organic chemistry are all going to come back and show how they matter in the real world of living chemistry. Who cares about synthesizing medicines or making plastics?[^fn19] We’re talking about real life here! That is why biochemistry is the most important course that you will ever take.[^fn20]

Neutral alcohol groups are poor nucleophiles, but carbonyl groups are generally good electrophiles. The addition reaction is slow unless the carbonyl group is activated by protonation. Acid helps these addition reactions and we will revisit the idea of acid (and base) catalysis many times in this course. For now, I will present the acid-catalyzed addition reaction. First, a proton is transferred from an acid, perhaps hydronium ion, to the oxygen of the carbonyl group. It is one of the lone pairs that accepts the proton, not the $\pi$-bond. The lone pairs are the highest occupied molecular orbitals and the most likely source of electrons to make a bond. This means that the proton approaches along the axis of the non-bonding MO in the plane of the carbonyl group. Simple Lewis structure predicts the reactivity but not the directionality.

:::{figure} images/CH-FunctionalGroups_carbonyl_addition.png
:label: fig-03-nucadditioncarbonyl01
:alt: Protonation of a Carbonyl Group
{sc}`Protonation of a carbonyl group` by a strong acid.

Observe how the molecular orbitals of the starting materials that are involved—the highest occupied MO of the nucleophile and the Lowest unoccupied MO of the electrophile—define the initial path of the reaction. We can predict which bonds are made or broken using Lewis diagrams. Applying MO theory allows us to predict the physical arrangement within the reaction. Helping create this physical positioning is one strategy observed in enzyme catalysis.

Image was made using ChemDoodle and Affinity Publisher.
:::

The activated, protonated carbonyl now has much lower-energy MOs (the positive charge lowers the energy levels of all MOs and makes the anti-bonding $\pi^*$ MO more reachable). The lone pair on the alcohol oxygen can begin to associate with the $\pi^*$ anti-bonding MO of the carbonyl group. Obviously, the reaction will involve a transition at the carbon and oxygen of the carbonyl group from $sp^2$ hybridization (planar) to $sp^3$ hybridization. Modelling the initial approach based on the MOs of the starting materials is called Frontier Molecular Orbital Theory (FMOT). FMOT is based on the idea that, if things start well, they tend to end well. We see that the larger lobe of the $\pi^*$ MO has circular symmetry along its axis, and that the axis is slightly tilted away from the oxygen atom. The filled non-bonding lone-pair MO of the alcohol group can align to interact with this lobe, and that is the best way to start forming the bond. That means the reaction will be fastest if the oxygen nucleophile of the alcohol approaches the carbon atom from above the plane, slightly to the back of the carbonyl double bond.

:::{figure} images/CI-FunctionalGroups_carbonyl_addition2.png
:label: fig-03-nucadditioncarbonyl02
:alt: Addition to a Carbonyl Group
{sc}`Addition to a carbonyl group` by an alcohol nucleophile.

As in Figure [{number}](#fig-03-nucadditioncarbonyl01), we observe how MO theory predicts the physical arrangement of the starting materials as they begin the reaction.

Image was made using ChemDoodle and Affinity Publisher.
:::

These positional issues are unimportant in a bulk solvent, where everything is random collisions. Eventually, something will align with the best route to reaction as molecules bang around. We could accelerate the reaction if everything were aligned in advance, and that is one way enzymes can speed up reactions in biochemistry. One could easily imagine that an enzyme might have a pocket that holds the alcohol with the oxygen group positioned above and slightly to the back of the carbonyl group.[^fn21][^refBruice]

An acidic group could also be present in this enzyme pocket and aligned with the carbonyl group’s lone pair. In addition to all of that, a group that can accept an acidic proton (a base) could be positioned so that it can accept the proton from the alcohol group. These positions matter because of the molecular orbital arrangements of the reactants. We will see later that the real thing that we need to think about is the nature of the transition state for the reaction, but using FMOT and considering only the starting materials is a fine way to appreciate how an enzyme can use precise positioning of reactants and other functional groups to catalyze the reactions of living chemistry.

(subsec-maw-fungroups-reactmech)=
### Our First Mechanism

The reaction of an alcohol group pushing electrons into a $\pi$ bond of a carbonyl group to give the addition product proceeds by a path that provides the lowest energy barrier to the change. This path is called the reaction mechanism. A mechanism describes the steps and the electron movement as bonds change in a reaction.

For the addition of an alcohol to carbonyl group, let us consider the addition of methanol to acetone (propanone). The reaction, as it occurs in the presence of acid, is shown in Figure [{number}](#fig-03-nucadditioncarbonylmech01). Add the acetone to methanol solvent and put in a dash of sulphuric acid. The mechanism can be interpreted as protonation of the carbonyl group followed by addition of a methanol nucleophile to the activated carbonyl electrophile. In a final step, the proton on the oxygen in the product is donated back to the solvent system. I will imagine it returns to the sulphate ion to regenerate the sulphuric acid, but the acid proton likely is accepted by a methanol solvent molecule where it will bounce around from methanol to methanol until it ends up on a another carbonyl group. The amount of acid proton ion the system remains constant, a hallmark of a catalytic system.

:::{figure} images/CJ-FunctionalGroups_mechanism1.png
:label: fig-03-nucadditioncarbonylmech01
:alt: Mechanism for Addition to a Carbonyl Group in Acid
{sc}`Mechanism for acid-catalyzed addition to a carbonyl group` by an alcohol nucleophile.

This reaction in proposed to occur in three steps: 1) protonation of the carbonyl group by the acid; 2) Nucleophilic addition of the alcohol nucleophile to the carbonyl group; and 3) Transfer of the proton on the product back to the acidic medium. The acid is returned, making this a reaction that was catalyzed by the acid.

Image was made using ChemDoodle and edited with Affinity Publisher.
:::

Now compare that stepwise mechanism from Figure [{number}](#fig-03-nucadditioncarbonylmech01) with an imaginary enzyme mechanism that uses careful positioning of the reactants and acidic and basic groups from the enzyme to achieve this in a single concerted step as presented in Figure [{number}](#fig-03-nucadditioncarbonylmech02). Here we need to keep in mind the molecular orbital requirements that enforce the three-dimensional plan for catalysis. If we position all groups to follow the frontier molecular orbitals, we will be able to smoothly approach the transition state of the reaction without creating any high-energy acidic or basic groups. We are, in fact, optimizing the binding pocket of the enzyme to best interact with the transition state. A major strategy for accelerating biological reactions to have an enzyme that enables the transition state for a reaction to be reached more easily.

:::{figure} images/CK-FunctionalGroups_mechanism2.png
:label: fig-03-nucadditioncarbonylmech02
:alt: Addition to a Carbonyl Group in a Hypothetical Enzyme
{sc}`Enzyme catalysis of addition to a carbonyl group` by an alcohol nucleophile.

Image was made using ChemDoodle and edited with Affinity Publisher.
:::

In the mechanism presented in Figure [{number}](#fig-03-nucadditioncarbonylmech02), we imagine a pocket in an enzyme that holds the two reactants positioned on the reaction coordinate.[^fn23] In additions, two carboxylic acid groups that are part of the enzyme can act as an acid or a base to transfer protons as the reaction proceeds. Compare this to the stepwise mechanism presented in Figure [{number}](#fig-03-nucadditioncarbonylmech01). Here, we do not need a very strong acid to enable equilibrium protonation of the carbonyl group ahead of nucleophilic addition. We have put this reaction "on rails" by aligning the reactants so that they are already positioned at the entry point of the reaction coordinate for the reaction.

As the electrons of the alcohol oxygen push into the carbonyl group of the aldehyde, the alcohol group will become more acidic and the carbonyl oxygen will become more basic. During the reaction, the acidity and basicity change of the groups are changing and protons will transfer when they are acidic or basic enough to do so. It can all happen in a single step, without needing high-energy strongly acidic/basic intermediates.

By physically aligning everything with the electronic structure of the eventual transition state for the reaction, the reaction can proceed via a smooth, concerted process that would be highly unlikely (I say impossible) in bulk solvent. This whole book is about that very idea. There will be more on this subject…much more.

As we move forward in biochemistry, we will see many more reactions that you have seen already, and none that you have not. We will always pause to recall an example from your organic chemistry experience when we encounter a similar reaction in biochemistry. We will see the example that we just explored again when we discuss the chemistry of sugars.

(sec-maw-morefungroups)=
## More Functional Groups

In [](#sec-maw-hybridmo), we examined simple alkanes, which some would say have no functional groups. We drew the conclusion that the electrons in alkanes are in very low-energy $\sigma$-bonding molecular orbitals (MOs) and the anti-bonding MOs are very high in energy. They are out of the range of room temperature reactivity. Alkanes are considered to be nonreactive and make great solvents for chemistry.[^fn24]

We also explored the electronic structure to alkenes, our first functional group. They have a $\pi$-molecular orbital system. The bonding and anti-bonding MOs are at intermediate energies. Simple alkenes are at the limits of accessible reactivity, but can donate electrons into strong electrophiles such as activated molecular bromine or very strong acids. The structure of alkenes and alkanes could be predicted using VSEPR theory but the reason for their relative reactivity is best interpreted using MO theory.

We then considered two more functional groups, alcohol groups and carbonyl groups, in [](#sec-maw-fungroups). The presence of the electronegative oxygen atoms lowers the energy level of the molecular orbitals and brings the $\pi$ anti-bonding MOs of the carbonyl group into the range of reactivity. Carbonyl groups are an electrophile that can accept electrons in bond-forming reactions. Oxygen atoms in molecules will have two lone pairs of electrons in non-bonding MOs that are near the midpoint in energy of the system and can be nucleophiles.

We will discuss other functional groups as we move forward. Rather than explore each in this chapter, we will discuss each as we need them. To whet your appetite, here is an incomplete list of functional groups that you will encounter in biochemistry.

::::{aside}
:::{figure} images/CL-FunctionalGroupsList1.png
:label: fig-03-fungroupslist1
:alt: Examples of Functional Groups
{sc}`Examples of functional groups` are shown below.

Image produced using Chemdoodle and edited with Affinity Publisher, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::
::::

- **Alkane** The base case of a hydrocarbon (a molecule made of carbon and hydrogen) with all single bonds. I consider this to be a molecule with no functional groups.
- **Alkene** A double bond in a hydrocarbon. The $\pi$ molecular orbitals are accessible for chemistry and require a planar structure.
- **Hydroxyl** An oxygen atom bonded to a hydrogen atom and one other atom. Hydroxyl groups can donate a proton to a base or a lone pair could donate a pair of electrons acting as a nucleophile.
- **Alcohol** An alkane atom carbon bonded to a hydroxyl group. Alcohol groups include the carbon in their definition.
- **Carbonyl** A carbonyl group is a carbon atom connected to an oxygen atom with a double bond and to two other atoms. The $\pi$ molecular orbitals are lower in energy and the empty anti-bonding $\pi$ MO is able to accept electrons from nucleophiles, such as alcohol groups. See [](#subsec-maw-fungroups-reactalcoholtocarbonyladdition) for an example.
- **Aldehyde** A carbonyl group with the carbon atom bonded to a carbon atom and a hydrogen atom. Aldehydes are common electrophiles in biochemistry and easily accept electrons from nucleophiles like alcohols.
- **Ketone** A carbonyl group with carbon atom bonded to two other carbon atoms. Alkyl groups are slightly electron-donating toward $\pi$ systems and ketones will be weaker electrophiles than aldehydes.
- **Carboxylic Acid** A carbonyl group bonded to a hydroxyl group and another carbon group. The hydroxyl group is a much stronger acid in carboxylic acids compared to alcohols. In neutral water, carboxylic acids will have given up their proton to a base and will be negatively charged.
- **Amine** A nitrogen atom connected to three other carbon or hydrogen atoms. The lone pair of the nitrogen atom is a stronger nucleophile than an alcohol group. It is also a base and can accept a proton from an acid. In neutral water, most amines will have accepted a proton from an acid and will be positively charged.

There are many more functional groups to come. We will list more functional groups after discussing some reactions in [](#sec-maw-react). We can combine the functional groups above to make new groups like esters and amides, which we’ll see soon.

(sec-maw-conjugation)=
## Conjugation

Functional groups with $\pi$ molecular orbital systems can combine their $\pi$ MOs if they are connected to each other. Groups with lone pairs that are adjacent to $\pi$ MOs have the option to adopt an electronic structure that makes a $p$ AO available to conjugate.

:::{figure} images/DA-Conjugation-01.png
:label: fig-03-conjugation-01
:alt: Examples of Conjugation
{sc}`Examples of conjugation`

The left two molecules do not have conjugation. Conjugation requires two or more adjacent $\pi$ MO systems.

Image was made using ChemDoodle and edited with Affinity Publisher.
:::

(subsec-maw-conjugation-example1)=
### An Example of Conjugation

First let us consider the observation that butane rotates around the central bond to adopt conformers with minimal steric clash and butadiene prefers a planar structure that maximizes steric clash. There is clearly more going on in that central bond than just a $\sigma$ bond.

::::{aside}
{sc}`Organic Chemistry Review`

The subject of [conjugation of $\pi$-bonds](https://openstax.org/books/organic-chemistry/pages/14-1-stability-of-conjugated-dienes-molecular-orbital-theory) is presented in [chapter 14](https://openstax.org/books/organic-chemistry/pages/14-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. The biologically relevant reaction of [nucleophilic addition to an alkene conjugated with a carbonyl group](https://openstax.org/books/organic-chemistry/pages/19-13-conjugate-nucleophilic-addition-to-a-b-unsaturated-aldehydes-and-ketones) is presented in [chapter 19](https://openstax.org/books/organic-chemistry/pages/19-why-this-chapter) .
::::

Here we will need MO theory to fully explain the observations. Lewis structure is often invoked to explain the preference for overall planar structure in butadiene through the use of resonance structures. I don’t like this approach because it sometimes requires us to propose ridiculously high-energy resonance contributors and then hand-wave how they are “minor” contributors (because they are ridiculous) but still important enough to cause the observed effect. Let us start with some observations that highlight the effect of conjugation on molecular structure.

The central $\ce{C-C}$ bond of butane can rotate freely at room temperature. It is a $\sigma$-bond with circular symmetry along the bond axis and the bond remains the same no matter how it spins. The maximum energy barrier to rotation is about 20 kJ mol⁻¹ and is due to steric clash of the methyl groups. This value is widely agreed and easily determined by experimental or computational methods.[^refMurko] The central $\ce{C-C}$ bond of butadiene can also rotate freely, but the most stable conformations are when there is maximum steric interactions between the groups on either end of that bond. The energy maximum is about 25 kJ mol⁻¹ and occurs at a torsion angle where steric clash is minimal. The energy required for bond rotation in butadiene is dominated by the electronic effect of conjugation and not steric interactions.

::::{aside}
{sc}`Activity Opportunity`

Go to the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/) and use the *Python* notebooks there to repeat the calculation for the rotational energy profile of butane and butadiene. Try alternate molecules like ethane and propane for non-conjugated cases, and acrolein or an amide for the effect of conjugation on the energy of rotation. All the information you need will be in the notebooks.
::::

We can visualize this by comparing the energy profile for bond rotation in the cases of butane and butadiene. We can calculate the energies with the central bond rotation set to any value using a computational chemistry tool. In this activity, I used the *Psi4* package to perform quantum calculations to obtain the energies at a set of torsional angle between zero and 180 °. In butane, this will take us from a *syn* conformation, where the bulky carbon groups are clashing, to the *anti* conformation, where the bulky groups are as far apart as possible.

::::{aside}
{sc}`Organic Chemistry Review`

The subjects of [alkane conformations](https://openstax.org/books/organic-chemistry/pages/3-6-conformations-of-ethane) and the [conformational energy profile of butane](https://openstax.org/books/organic-chemistry/pages/3-7-conformations-of-other-alkanes) is presented in [chapter 3](https://openstax.org/books/organic-chemistry/pages/3-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. Conformations in cycloalkanes are explored in [chapter 4](https://openstax.org/books/organic-chemistry/pages/4-why-this-chapter).
::::

Figure [{number}](#fig-03-butane-pes) shows the result of the calculations for butane. We already know how this should appear and we see the expected result. Butane was a major example in conformational analysis in your previous organic chemistry studies. It’s all coming back and it’s all going to actually be useful this time around. Understanding preferred conformations of flexible molecules will help us to interpret sugar chemistry and protein structure. Every course that you have ever taken has been to prepare you for biochemistry.

:::{figure} images/DC-butadiene_scan_hf-6-31G.png
:label: fig-03-butadiene-pes
:alt: Rotation in Butadiene
{sc}`Rotational energy profile for butadiene`.

Results of a potential energy scan for torsional rotation at the central bond of butane. The conformations that have steric clash are lower in energy than the conformation with the least steric clash. Calculations were performed using *Psi4* at the $\rm HF/6\text{-}31^*$ level of theory.

I created this image using *MatPlotLib* and data produced from the calculation. I then edited it in Affinity Publisher to add chemical structures made using ChemDoodle. For instructions creating this plot, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::

:::{figure} images/DB-butane_scan_hf-631G.png
:label: fig-03-butane-pes
:alt: Rotation in Butane
{sc}`Rotational energy profile for butane`.

Results of a potential energy scan for torsional rotation at the central bond of butane. Calculations were performed using *Psi4* at the $\rm HF/6\text{-}31^*$ level of theory. This is a low level and the calculation took over 30 minutes to complete on my humble laptop computer. The results are close to experimental values.

I created this image using *MatPlotLib* and data produced from the calculation. I then edited it in Affinity Publisher to add chemical structures made using ChemDoodle. For instructions creating this plot, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::

Now compare the plot in Figure [{number}](#fig-03-butane-pes) to the rotational energy scan for butadiene presented in Figure [{number}](#fig-03-butadiene-pes). We observe that the *syn* and *anti* conformers, both of which have significant steric clash, are the lowest in energy. To be conjugated, all of the atoms of the alkene groups must be in the same plane. The *syn* conformation shows the most steric clash and this pushes the stable conformation away from perfectly planar. Yet, we still see the demands of conjugation here; the system is trying to be planar and a dihedral angle of about 40 ° is a close as it can get. When the torsion angle approaches 90 °, we see an energy maximum. We are as far away from the planar ideal as possible here, and the two double bonds no longer have an electronic connection. They are now truly two separate $pi$-systems.

Conjugation of the two double bonds can create a larger, lower-energy $\pi$ system if the two double bonds are in the same plane. When the torsional angle is at 90 °, the $\pi$ systems of the double bonds cannot interact and we lose the stabilization of conjugation. In butadiene, conjugation has a greater effect on conformation than steric clash. Now that we have a greater faith that conjugation is a real observable phenomenon, let us propose some models to explain it. We can then hypothesize observations based on these models and test our hypotheses from the comfort of our chairs using computational chemistry.

(subsec-maw-conjugation-visualize)=
### Visualizing the Effect of Conjugation

We can visualize the effect of conjugation in the case of bond rotation in butane compared to butadiene. In Figures [{number}](#fig-03-butane-gaussian) and [{number}](#fig-03-butadiene-gaussian), I am attempting to show the contribution of steric and electronic effects that define the shape of the potential energy curves for bond rotation. In butane, we have the two steric effects of the two types of steric clash in the molecule: the $\ce{CH3}$ vs $\ce{CH3}$ clash and the lesser $\ce{H}$ vs $\ce{CH3}$ clash. In butadiene we have similar clashes when the terminal methylene ($\ce{CH2}$) groups are in a *syn* conformation, and when they are in an *anti* conformation where the steric clash is between the methylene group and a hydrogen atom.

In butane, the maximum steric clash costs about 25 kJ mol⁻¹ (according to the quantum calculation using a low level of theory). The steric clashes account for all the features of the potential energy profile for the bond rotation. In butadiene, the steric clashes cost less energy. The larger bond angles in the $sp^2$ carbon systems results in the groups being farther apart when they come toward each other. The maximum steric clash seems to cost about 15 kJ mol⁻¹. However, steric clash alone does not explain the energy profile. There is an increase in energy of the system as the stabilizing benefits of conjugation are lost when the bond torsion approaches 90 °. The cost of breaking conjugation seems to be about 25 kJ mol⁻¹, making it the largest effect in determining the stable conformations of butadiene.

:::{figure} images/DD-butane_scan_gaussian2.png
:label: fig-03-butane-gaussian
:alt: Rotation in Butane with Components
{sc}`Rotational energy profile for butane`.

This is a version of Figure [{number}](#fig-03-butane-pes) in which I have added the individual contributions to the energy of rotation. Here we see that there are two kinds of steric clash that combine to create the energy profile: The $\ce{CH3-CH3}$ clash of the terminal methyl groups is the major energy barrier and the $\ce{H-CH3}$ clash of a terminal methyl group with one of the two hydrogen atoms is the other energy barrier. When combined, they account for the shape of the energy profile.

I created this image using *MatPlotLib* and data produced from the calculation. I then edited it in Affinity Publisher. For instructions creating this plot, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::

:::{figure} images/DE-butadiene_scan_Gaussian2.png
:label: fig-03-butadiene-gaussian
:alt: Rotation in Butadiene with Components
{sc}`Rotational energy profile for butadiene`.

This is a version of Figure [{number}](#fig-03-butadiene-pes) in which I have added the individual contributions to the energy of rotation. Here we see that there are two kinds of steric clash that combine to create the energy profile: The $\ce{CH2-CH2}$ clash of the terminal methylene groups is the major energy barrier and the $\ce{H-CH2}$ clash of a terminal methylene group with one of the two hydrogen atoms is the other energy barrier. When combined, they do not account for the shape of the energy profile. There is a third contribution. A destabilization of the molecule occurs around 90 °. This is the electronic cost of breaking conjugation as the bond is twisted out of the planar ideal.

I created this image using *MatPlotLib* and data produced from the calculation. I then edited it in Affinity Publisher. For instructions creating this plot, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::

Conjugation can trump VSEPR considerations when proposing structures. The most stable conformations in butane prefer groups on the two central carbons to be staggered to minimize steric clash. This follows the “as far apart as possible” goals defined in VSEPR theory. In the case of butadiene, the terminal groups prefer to be in the same plane and will be eclipsed. This is because the energy stabilization due to combining the two $\pi$ systems into a single, larger system is greater than the costs incurred by adopting the required planar conformation.

This idea of conjugation enforcing a planar arrangement in a system that might otherwise prefer another conformation due to steric clash or VSEPR theory will be important when we explore the structure of amide groups in proteins and nucleotide bases in DNA and RNA. The idea of conjugation that you learned in your organic chemistry studies and have explored again in this chapter will return several times throughout this course.

In kindergarten, you learned the alphabet so that you could eventually read this book. Now, you are benefitting from the organic chemistry that you learned as a foundation for biochemistry. We will keep building on our previous knowledge throughout this course. From the English alphabet to the basic reactions of organic chemistry and into the world of living chemistry, there is only forward. Knowledge has no reverse gear.

(subsec-maw-conjugation-lewis)=
### Interpreting Conjugation Using Lewis Diagrams

I told you above that I disapprove of using Lewis structures to express conjugation. However, this is probably how it was taught to you, so I’ll hold my tongue and present it for you again.

The Lewis structure for butadiene can be expressed in the standard manner and can also be presented as alternate “resonance structures.” Figure [{number}](#fig-03-butadiene-resonance) presents some options for different electronic structures that can interconvert by resonance. The major contributor is the canonical Lewis structure in the middle of the diagram. The two other resonance contributors imagine splitting charges and are much less likely electronic arrangements. Both of those resonance contributors feature a double bond in the centre of the butadiene. We observe that butadiene prefers to be planar across all four carbon atoms. That fact supports the idea that, at least to a minor extent, the two alternative contributors allow electron delocalization and lower the energy of the system. Remember, electrons prefer to be as far apart as possible, and delocalization gives them more room.

::::{aside}
{sc}`Organic Chemistry Review`

The subjects of [resonance](https://openstax.org/books/organic-chemistry/pages/2-4-resonance), [resonance structures](https://openstax.org/books/organic-chemistry/pages/2-5-rules-for-resonance-forms) and [expressing resonance structures](https://openstax.org/books/organic-chemistry/pages/2-6-drawing-resonance-forms) is presented in [chapter 2](https://openstax.org/books/organic-chemistry/pages/2-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

:::{figure} images/DF-resonance_structure1.png
:label: fig-03-butadiene-resonance
:alt: Resonance in Butadiene
{sc}`Resonance contributors for butadiene`.

The two resonance contributors with split charges violate the rules of Lewis structure by splitting charges in the molecule. Still, they contribute enough to the system that we observe the effect of resonance in the preference for a planar system across the molecule.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

The key realization of these Lewis structure resonance contributors is that if an atom is drawn as $sp^2$ hybridized in any one contributor, it must be $sp^2$ in every other contributor. Resonance is movement of electrons, not movement of atoms; the atoms must already be where they need to be. To enjoy the benefits of conjugation the structure of butadiene must be planar at every carbon, and the central carbons are coplanar with the terminal carbons. If this is true, we can then draw the three resonance contributors presented in Figure [{number}](#fig-03-butadiene-resonance)

(subsec-maw-conjugation-mo)=
### Interpreting Conjugation Using MO Diagrams

::::{aside}
{sc}`Organic Chemistry Review`

The subject of conjugation and the [MO theory of resonance](https://openstax.org/books/organic-chemistry/pages/14-1-stability-of-conjugated-dienes-molecular-orbital-theory) is presented in [chapter 14](https://openstax.org/books/organic-chemistry/pages/14-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

The alternate resonance structures expressing conjugation within butadiene that were presented in Figure [{number}](#fig-03-butadiene-resonance) are patently ridiculous. Splitting charges for no reason makes no sense. However, we do observe the effects of conjugation as demonstrated by our bond rotation experiments presented in Figures [{number}](#fig-03-butane-pes) and [{number}](#fig-03-butadiene-pes) and in Figures [{number}](#fig-03-butane-gaussian) and [{number}](#fig-03-butadiene-gaussian). Proposing resonance contributors is a fine “hand waving” argument to explain the observation associated with conjugation, however molecular orbital theory will get us closer to the truth.

Let us reconsider the $\pi$-MO system for ethylene, as presented in Figure [{number}](#fig-03-mosethene) and Figure [{number}](#fig-03-mosethenesimple), we took two adjacent $p$-atomic orbitals (AOs) and combined them to make two $\pi$-MOs. Recall how, when combining two AOs, the two new MOs are higher and lower in energy than the original AOs. Adding two $p$-orbitals together creates the bonding MO and subtracting them creates the anti-bonding MO. Observe that the positive combination yielded an MO with a continuous lobe of electron density and the negative combination split the lobe with a node, where the sign changes. How much is the energy split? We can estimate it using a mathematical trick called Hückel molecular orbital theory (HMOT). I won’t describe it here, but the result is that, if we say the splitting for a two-carbon $\pi$-system has a value of 1.0, we can calculate the relative splitting of more extended $\pi$-systems.

Let us now compare a molecule with two separated alkene functional groups, 1,4-pentadiene, with a similar molecule in which there are two conjugate alkene groups, butadiene. The MO energy diagrams for the $\pi$ MO systems of these two cases are presented in Figures [{number}](#fig-03-conjugationmos1) and [{number}](#fig-03-conjugationmos2).

:::{figure} images/DG-ConjugationMOs1.png
:label: fig-03-conjugationmos1
:alt: Molecular Orbitals in Non-conjugated System
{sc}`Molecular orbitals in a non-conjugated system`.

The two alkene groups each have a pair of $\pi$ MOs from the combination of the two $p$ AOs that combine to make each separated $\pi$ system.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

:::{figure} images/DH-ConjugationMOs2.png
:label: fig-03-conjugationmos2
:alt: Molecular Orbitals in a Conjugated System
{sc}`Molecular orbitals in a conjugated system`.

The two alkene groups are adjacent and, if coplanar, conjugated. The four $p$ AOs combine into four $\pi$ MOs. This is a different electronic arrangement than in the non-conjugated case. This system is lower in energy than two separate alkene groups.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

In the non-conjugated case of 1,4-pentadiene, we observe that the two separate alkene groups have MO systems nearly identical to the case of ethylene. In the conjugated case of butadiene, we observe that the $\pi$ MO system of four MOs requires a more complicated set of combinations. However, it can be simply modelled by starting with the lowest energy MO as the result of a total positive combination and placing a node in the next MO and adding nodes as we move up the diagram. Take note that the signs of the lobes for the highest-occupied molecular orbital are opposite. This is important in interpreting electrocyclic reactions like the Diels-Alder reaction, which I am sure you fondly remember and will never see in this course.[^fn26]

::::{aside}
{sc}`Organic Chemistry Review`

The [Diels-Alder reaction](https://openstax.org/books/organic-chemistry/pages/14-4-the-diels-alder-cycloaddition-reaction) and the ideas of highest occupied and lowest unoccupied MOs (HOMOs and LUMOs) is presented in [chapter 14](https://openstax.org/books/organic-chemistry/pages/14-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

The point of the two energy diagrams that I presented in Figures [{number}](#fig-03-conjugationmos1) and [{number}](#fig-03-conjugationmos2) is to demonstrate the effect of conjugation on the energy of the system. The energy of the $\pi$ system will be set by the energy of the electrons involved. In the non-conjugated case, the electrons are in two identical $\pi$ MOs representative of the two separate alkene groups. If we say that these are at $-1.0$ energy units (relative to the initial $p$-AOs) we can then observe from the HMOT calculations that the relative energies of the two occupied MOs in the butadiene system are at $-0.62$ and $-1.62$ energy units. If we add up the energies of all the electrons in each case we get a bonding energy of $-4.0$ energy units for the non-conjugated pentadiene and $-4.48$ energy units for the conjugated butadiene. We could thus say that conjugating the two double bonds provided an extra $0.48$ energy units of stabilization energy compared to when they are not conjugated. Breaking up the conjugation by rotating the central bond of butadiene raised the energy of the system. This extra stabilization due to conjugation is why butadiene prefers a planar conformation.

::::{aside}
If you want to see results for HMOT these calculations yourself you can use the free HULIS app from Aix Marseilees Université at <https://ctom-ism2.github.io/hulis/index.shtml>. The screenshot below shows the result for the lowest-energy $\pi$-MO in butadiene. Compare this to the lowest MO in Figure [{number}](#fig-03-conjugationmos2). See the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/) for instructions on using the HULIS app.

```{image} images/DI-Hulis.png
:alt: DI Hulis
:align: center
```
::::

(subsec-maw-conjugation-conjugation)=
### A Conclusion for Conjugation

::::{aside}
{sc}`Activity Opportunity`

Go to the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/) for the calculations presented in Figures[{number}](#fig-03-butane-pes) and  [{number}](#fig-03-butadiene-pes) and use the data for the structure of butadiene to look up the length of the central $\ce{C-C}$ bond of butadiene and butane at various torsional angles. What do you observe? Does this back up any of the ideas presented above about the conjugation in butadiene?
::::

In [](#subsec-maw-conjugation-example1) we demonstrated the effect of conjugation in the case of butadiene using a computational chemistry experiment. We calculated the energy of butadiene as the central bond was rotated. It is drawn as a single bond in Lewis structure and should rotate easily. We observed a large energy cost for moving the two alkene groups out-of-plane with each other. The explanation is the electronic effect of conjugation. In [](#subsec-maw-conjugation-visualize) we analyzed the data from the experiment and showed that the energy barrier for rotation of butadiene was not due to steric effects and must be due to an electronic preference for a planar structure. Again, the reason was interpreted to be conjugation. To explain these observations, we invoked the idea of resonance contributors to show that the central bond had partial double-bond character in [](#subsec-maw-conjugation-lewis). In [](#subsec-maw-conjugation-mo), I used a “back-of-the-envelope” numerical method to estimate the relative energies of the $\pi$-MO systems in conjugated and non-conjugated molecules and showed that conjugation provides an extra stabilization.

As we move forward in this course, we will observe that amine groups in DNA and RNA bases are planar, due to conjugation. We will soon be exploring why the amide group, which connects amino acids together in protein chains, is planar and highly polar. We will never leave organic chemistry behind in this course; it will be our trusty sidekick throughout our biochemistry adventure.

(sec-maw-react)=
## Reactions

In [](#sec-maw-hybridmo) we were introduced to our first functional group, the alkene group. In [](#sec-maw-fungroups), we were introduced to two functional groups, alcohols and carbonyl groups and examined our first reaction, the addition of an alcohol nucleophile to a carbonyl group. In [](#sec-maw-morefungroups) we defined more functional groups. In [](#sec-maw-conjugation) we explored consequences of conjugation on molecular structure and reactivity. Now let us review reactions from your previous organic chemistry training that will enable us to combine the functional groups that we know to make new molecules containing new functional groups.

::::{aside}
{sc}`Organic Chemistry Review`

An introduction to [reactions in organic chemistry](https://openstax.org/books/organic-chemistry/pages/6-1-kinds-of-organic-reactions) is presented in [chapter 6](https://openstax.org/books/organic-chemistry/pages/6-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

It is a key concept in organic chemistry and biochemistry that covalent bonds can be rearranged in reactions to produce products with lower net energy. Rearranging glucose to make two molecules of lactic acid does not change the atoms or the number of electrons, yet this conversion releases energy that is captured in two molecules of ATP.[^fn27] The reactions of biochemistry extract energy and use that energy to build the structures essential for living chemistry to continue. To understand how life can capture energy from the environment to grow, fight, and reproduce, we must use the tools of organic chemistry.

We will now embark on an incomplete survey of reactions that you have learned and that we will see again in this course.

(subsec-maw-react-acidbase)=
### Acids and Bases

The following chapter on the chemistry of water explores the concept of acids and bases more deeply, but here we will present it as a simple reaction. A base is something with a pair of electrons that can be donated into something else. An acid is something that can accept that pair of electrons. In water, the proton is that something. The Brønsted-Lowry concept of acids and bases uses the proton as the thing transferred between acids and bases.

Consider the dissociation of hydrochloric acid in water. The hydrogen in $\ce{HCl}$ participates in a covalent bond with the chlorine. In water, the lone pair on a water molecule can donate to that proton[^fn28] and the $\ce{H-Cl}$ bond breaks to give a solvated chloride ion and the famous hydronium ion. As you know, the equilibrium constant for this reaction is very large and we generally consider this to be a one-way reaction that proceeds completely to the dissociated products.

:::{figure} images/EB-Acid_Dissociation.png
:label: fig-03-reactions-acidbase1
:alt: Example Acid-Base Reaction
{sc}`An example acid-base reaction`.

Dissociation of $\ce{HCl}$ in water.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

Figure [{number}](#fig-03-reactions-acidbase1) presents the dissociation of $\ce{HCl}$ in water. Take note of the electron flow described using the curved arrows. The lone pair of the oxygen atom in water pushes into the proton and forms a new $\ce{O-H}$ covalent bond. The bond to the chlorine atom breaks and becomes a lone pair on that atom.

We will discuss many more acid-base reactions in the next chapter.

(subsec-maw-react-substitution)=
### Substitution Reactions

::::{aside}
{sc}`Organic Chemistry Review`

A review of [$\rm S_N2$](https://openstax.org/books/organic-chemistry/pages/11-2-the-sn2-reaction) and [$\rm S_N1$](https://openstax.org/books/organic-chemistry/pages/11-4-the-sn1-reaction) reactions for alkyl halides can be found in [chapter 11](https://openstax.org/books/organic-chemistry/pages/11-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

In organic chemistry, you became familiar with substitution reactions where one group attached to a given atom was replaced by another group. The incoming group is the nucleophile and will donate electrons into the atom at the centre of the substitution to make a new covalent bond. The bond to the departing group will break and we will refer to the group that leaves as the leaving group (LG). The nucleophile substitutes the leaving group. For this to happen, the leaving group must be a “good” leaving group; it must be a low-energy group in water after it leaves. There are only a handful of good leaving groups and, in organic chemistry, the leaving groups that you encountered were likely the halogen groups: chloride, bromide and iodide.[^fn29]

The process for the substitution can be stepwise, with the leaving group departing, followed by the nucleophile adding, or it can be in a concerted single step where the nucleophile adds while the leaving group is leaving. Recall that the first case is the $\rm S_N1$ mechanism, and the second is the $\rm S_N2$ mechanism.

:::{figure} images/EC-SN1.png
:label: fig-03-reactions-sn1
:alt: Example of an SN1 Substitution Reaction
An $\rm S_N1$ substitution reaction.

A good leaving group can depart if the cationic intermediate is relatively low in energy. The cationic intermediate is very reactive and poor nucleophiles can easily add to make a new bond.

Observe that the comments about arrow pushing are the same as in Figure [{number}](#fig-03-reactions-acidbase1)

Image created in ChemDoodle and edited in Affinity Publisher.
:::

In Figure [{number}](#fig-03-reactions-sn1), I present an example $\rm S_N1$ mechanism. The bromide ion is a good leaving group and can depart if the high-energy cationic intermediate is relatively low in energy. A highly substituted carbon group, like the tertiary butyl group in this case, is stable enough to form the cation. It is also too bulky to allow for the $\rm S_N2$ option and the slow $\rm S_N1$ mechanism is the only possible path for substitution. Poor nucleophiles can add to the cation, which is a very strong electrophile. A neutral alcohol group is an example of a poor nucleophile. We have connected two molecules together and the product is an ether functional group.

:::{figure} images/EC-SN2.png
:label: fig-03-reactions-sn2
:alt: Example of an SN2 Substitution Reaction
An $\rm S_N2$ substitution reaction.

A good leaving group can pushed out be a strong nucleophile.

Observe that the comments about arrow pushing are the same as in Figures [{number}](#fig-03-reactions-acidbase1) and [{number}](#fig-03-reactions-sn1). The rules of arrow pushing are simple and always the same in every case.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

An example of an $\rm S_N2$ substitution reaction is presented in Figure [{number}](#fig-03-reactions-sn2). A strong nucleophile can push out a good leaving group. The primary alkyl bromide presented here cannot form a cationic intermediate because less substituted cationic carbon atoms are extremely high in energy. The $\rm S_N2$ mechanism is the only possible path for substitution in this case. Amines are stronger nucleophiles than alcohol groups and in this example we connect two molecules together and make a product that contains a secondary amine functional group.

(subsec-maw-react-eliminations)=
### Elimination Reactions

::::{aside}
{sc}`Organic Chemistry Review`

[Elimination reactions](https://openstax.org/books/organic-chemistry/pages/11-7-elimination-reactions-zaitsevs-rule) can proceed via an [$\rm E2$ mechanism](https://openstax.org/books/organic-chemistry/pages/11-8-the-e2-reaction-and-the-deuterium-isotope-effect), an [$\rm E1$ mechanism](https://openstax.org/books/organic-chemistry/pages/11-10-the-e1-and-e1cb-reactions) or an [$\rm E1cb$ mechanism](https://openstax.org/books/organic-chemistry/pages/11-11-biological-elimination-reactions). All of these topics are explored in [chapter 11](https://openstax.org/books/organic-chemistry/pages/11-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

In alkanes with a leaving group we might observe an elimination reaction rather than substitution. The proton on the carbon adjacent to the leaving group can be transferred to a base and the leaving group can be eliminated to make an alkene. The reaction can occur in two steps, with departure of the leaving group followed by transfer of the proton, or in a single step where both occur simultaneously. You will recall the $\rm E1$ and $\rm E2$ mechanisms for elimination from your organic chemistry studies.

If the reactant also contains a carbonyl group there is the possibility of an $\rm E1cb$ mechanism where the proton is transferred first. Most introductory organic chemistry courses don’t spend much time on that option, but it is the most common pathway for elimination in biochemistry. We will review that mechanism again when we encounter it later in this course.

:::{figure} images/EE-E2.png
:label: fig-03-reactions-e2
:alt: Example of an E2 Elimination Reaction
An $\rm E2$ elimination reaction.

A strong base can accept the proton simultaneously as the leaving group is departing.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

:::{figure} images/EF-E1.png
:label: fig-03-reactions-e1
:alt: Example of an E1 Elimination Reaction
An $\rm E1$ elimination reaction.

If the cationic intermediate is stabilized, a good leaving group can depart in an initial step, followed by a base accepting the proton.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

:::{figure} images/EG-E1cb.png
:label: fig-03-reactions-e1cb
:alt: Example of an E1cb Elimination Reaction
An $\rm E1cb$ substitution reaction.

This mechanism can eliminate a poor leaving group if the anionic intermediate can be formed by a base accepting the proton. An adjacent carbonyl group can make that proton acidic enough to be transferred to a strong base.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

(subsec-maw-react-elimorsub)=
### Substitution or Elimination

You will recall spending some time in your organic chemistry course on cases where both substitution and elimination reactions are possible for a given reactant. It is conceivable to have cases where $\rm S_N1$, $\rm S_N2$, $\rm E1$, and $\rm E2$ mechanisms are all providing some portion of the observed substitution and elimination products. There are ways to control this, for example, if you wanted to favour elimination, you would use a base that cannot act as a nucleophile. In enzyme-catalyzed biochemical reactions, we don’t have to worry about these many options. The enzyme will catalyze a single route to the only product. Understanding these mechanisms will help you to interpret how enzyme catalysis can accelerate reactions like these. Organic chemistry is the foundation for understanding biochemistry.

(subsec-maw-react-addtocarbonyl)=
### Addition to Carbonyl Groups

::::{aside}
{sc}`Organic Chemistry Review`

It may seem like half of the reactions in this course involve a carbonyl group. [Chapter 19](https://openstax.org/books/organic-chemistry/pages/19-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry covers the chemistry of aldehyde and ketone groups. The addition of an alcohol to an aldehyde to make a [hemiacetal](https://openstax.org/books/organic-chemistry/pages/19-10-nucleophilic-addition-of-alcohols-acetal-formation) is presented in that chapter.
::::

Aldehydes and ketones can undergo addition reactions. We have already discussed an example in [](#subsec-maw-fungroups-reactalcoholtocarbonyladdition) and [](#subsec-maw-fungroups-reactmech) where an alcohol group is the nucleophile that adds to an aldehyde group to produce a new bond. The new functional group is a hemiacetal, an ether with a hydroxyl group on the carbon atom of the original aldehyde. If a ketone was used, then the product is a hemiketal.

:::{figure} images/EH.png
:label: fig-03-reactions-cyclicglc
:alt: Example of a Hemiacetal Formation
{sc}`Formation of a hemiacetal`.

An alcohol adds to an aldehyde group to form a cyclic version of glucose. This is actually the most stable form of glucose and is the major reason why glucose does not kill you quickly. I hope you are looking forward to an explanation of that statement.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

(subsec-maw-react-redox)=
### Oxidation and Reduction

Most biological oxidation and reduction reactions in metabolism involve oxidizing alcohols to make aldehydes or ketones and reducing aldehydes or ketones to make alcohols.

In organic chemistry, you would have seen a reaction where carbonyl groups are reduced to make alcohols using a hydride donor, like lithium aluminum hydride ($\ce{LiAlH4-}$). The hydride group adds as a nucleophile to the carbonyl carbon and the result is an alkoxide group, which easily accepts a proton when the reaction conditions are neutralized. $\ce{LiAlH4-}$ is a high-energy reactant and will push the hydride onto carbonyl groups in a irreversible reaction. The reaction must be carried out in anhydrous conditions with some care. We will see this exact reaction performed in biochemistry using a lower-energy hydride carrier, NADH, in an enzyme-catalyzed reaction.

:::{figure} images/EI.png
:label: fig-03-reactions-lialh4
:alt: Example of a Reduction Reaction
{sc}`A reduction reaction`.

The hydride group of $\ce{LiAlH4}$ is transferred to the carbonyl group to make an alcohol.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

::::{aside}
{sc}`Organic Chemistry Review`

As always, “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry is a great resource for review. The [oxidation of an alcohol](https://openstax.org/books/organic-chemistry/pages/17-7-oxidation-of-alcohols) to make an aldehyde or ketone and the [reduction of those carbonyl groups](https://openstax.org/books/organic-chemistry/pages/17-4-alcohols-from-carbonyl-compounds-reduction) to make an alcohols presented in [Chapter 17](https://openstax.org/books/organic-chemistry/pages/17-why-this-chapter).
::::

Count the number of electrons in the ketone starting material shown in Figure [{number}](#fig-03-reactions-lialh4) and compare to the number of electrons in the alcohol product. Be sure to count all the pairs of electrons in bonds and don’t forget that all oxygen groups will have two lone pairs. You will see that the alcohol product has two more electrons than the aldehyde. The hydride group is a proton with two electrons and it made the new bond to the carbonyl carbon using those two electrons. Recall that the definition of reduction is the addition of electrons to a molecule or group. We added two electrons to a carbonyl group and made an alcohol group.

This exact reaction is carried out in nature using molecules that can donate hydride groups. NADH is an example of such a biological hydride carrier. NADH has a 6-membered ring that has a conjugated $\pi$-system. After donating the hydride to an acceptor, the NAD$^+$ product now possesses an aromatic ring. Acheiving aromaticity is a powerful driving force for the hydride transfer. But, the aromatic ring is positively charged, which raises it’s energy and pushed back on that driving force so that the reaction can be reversed. We will see many examples of oxidations of alcohols to make ketones using $\ce{NAD+}$ as the oxidant in biochemistry.

:::{figure} images/EJ-B.png
:label: fig-03-reactions-oxidize
:alt: Example of a Biological Reduction Reaction
{sc}`A biological oxidation reaction`: the reduction of dihydroxyacetone to glycerol

The NADH donates a hydride as a nucleophile to a carbonyl group. This is only possible due to careful alignment of the frontier molecular orbitals, and an enzyme can do that for us. This is an example of a biological reduction catalyzed by the enzyme *glycerol dehydrogenase*. Take note that the enzyme was named for the reverse direction of this reversible reaction.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

::::{aside}
{sc}`Biology Review`

You already know a lot of the basic of biochemistry. Introductory biology is full of it. You can review the basics of metabolism, including [the role of $\ce{NAD+}$/$\ce{NADH}$](https://openstax.org/books/biology-2e/pages/7-1-energy-in-living-systems) in oxidation/reduction reactions in [chapter 7](https://openstax.org/books/biology-2e/pages/7-introduction) of “[Biology](https://openstax.org/details/books/biology-2e)” by Clark et al, at OpenStax.
::::

Again, count electrons in the reactant and the product, and you will see that there are two additional electrons in glycerol compared to dihydroxyacetone (glycerone); a reduction.

(subsec-maw-react-condense)=
### Condensation Reactions and Hydrolysis Reactions

A condensation reaction is when two molecules combine to make a new bond and water is one of the products. We saw in [](#subsec-maw-react-substitution) an example of a substitution reaction making an ether group as a new connection between the reactants. Consider the same goal accomplished using a condensation reaction in acidic conditions as shown in Figure [{number}](#fig-03-reactions-ethercond).

:::{figure} images/EK.png
:label: fig-03-reactions-ethercond
:alt: Synthesis of an Ether via a Condensation Reaction
{sc}`Synthesis of an ether via a condensation reaction`.

The protonated hydroxide is a good leaving group, and can be substituted by another alcohol to make the ether. This reaction is completely reversible and conditions will determine which side is prevalent. If we remove water, the reaction will proceed toward products as shown.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

::::{aside}
{sc}`Organic Chemistry Review`

[Carboxylic acids](https://openstax.org/books/organic-chemistry/pages/20-2-structure-and-properties-of-carboxylic-acids) are a very important class of molecules in biochemistry and are explored in [chapter 20](https://openstax.org/books/organic-chemistry/pages/20-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

In Figure [{number}](#fig-03-reactions-examplecond), I present some other condensation reactions. All of these are impossible in water. If the solvent is one of the products in a reversible reaction, the reaction would favour the reactants. In fact, placing an amide in acidic water will result in the separate amine and carboxylic acid only. This would be an example of the acid hydrolysis of an amide. All groups that are possible products of condensation reactions, ethers, esters, amide and anhydrides, are subject to hydrolysis in biochemical conditions. We cut up starch (ethers), protein (amides) and fats (esters) using these hydrolysis reactions.

:::{figure} images/EL.png
:label: fig-03-reactions-examplecond
:alt: Examples of Condensation Reactions
{sc}`Examples of condensation reactions`.

a) Ether synthesis, b) ester synthesis, c) amide synthesis, d) anhydride synthesis, e) acetal synthesis. These are all important classes of functional groups in biochemistry and none of them are made using condensation reactions. Later in this course you will see how these are achieved by coupling these reactions with another reaction, e.g. phosphate transfer from ATP.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

::::{aside}
{sc}`Organic Chemistry Review`

The hydrolysis of [anhydrides](https://openstax.org/books/organic-chemistry/pages/21-5-chemistry-of-acid-anhydrides), [esters](https://openstax.org/books/organic-chemistry/pages/21-6-chemistry-of-esters), and [amides](https://openstax.org/books/organic-chemistry/pages/21-7-chemistry-of-amides) is discussed in [chapter 21](https://openstax.org/books/organic-chemistry/pages/21-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

The above discussion of condensation reactions actually just introduced examples of the hydrolysis reactions that we observe in biochemistry. I started with the concept of the condensation reaction because that is likely how these were presented to you in your organic chemistry course. These reactions only proceed in the reverse direction in biochemistry. In Figure [{number}](#fig-03-reactions-examplehydrolysis), the reactions presented in Figures [{number}](#fig-03-reactions-ethercond) and [{number}](#fig-03-reactions-examplecond) are shown as hydrolysis reactions.

:::{figure} images/EM.png
:label: fig-03-reactions-examplehydrolysis
:alt: Examples of Hydrolysis Reactions
{sc}`Examples of hydrolysis reactions`.

a) Ether hydrolysis, b) ester hydrolysis, c) amide hydrolysis, d) anhydride hydrolysis, e) acetal hydrolysis.

In water, all of these reactions proceed completely to product. They would require strongly acidic or basic conditions to occur with any measurable rate (except for the anhydride reaction, which would be fairly rapid in neutral water). Later in this course we will see how enzymes can vastly increase the rate of hydrolysis in neutral conditions.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

(subsec-maw-react-acylsubs)=
### Acyl Substitution Reactions

::::{aside}
{sc}`Organic Chemistry Review`

The synthesis of [acyl chlorides](https://openstax.org/books/organic-chemistry/pages/21-4-chemistry-of-acid-halides) and their use in [acyl substitution reactions](https://openstax.org/books/organic-chemistry/pages/21-2-nucleophilic-acyl-substitution-reactions) to make [esters](https://openstax.org/books/organic-chemistry/pages/21-6-chemistry-of-esters), [amides](https://openstax.org/books/organic-chemistry/pages/21-7-chemistry-of-amides), and [anhydrides](https://openstax.org/books/organic-chemistry/pages/21-5-chemistry-of-acid-anhydrides) are presented in [chapter 21](https://openstax.org/books/organic-chemistry/pages/21-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

An acyl substitution reaction is the exchange of a group attached to a carbonyl group with another group. The condensation reactions in Figure [{number}](#fig-03-reactions-examplecond) are examples of acyl substitution: the hydroxyl group of the carboxylic acid is exchanged for some other group. The hydrolysis reactions of esters, amides and anhydrides presented in Figure [{number}](#fig-03-reactions-examplehydrolysis) are also acyl substitutions: in hydrolysis, a group is exchanged for a hydroxyl group from water.

Organic chemists crave control, and so do biochemists; biochemists do it better. In organic chemistry, we prefer to synthesize condensation products in unidirectional reactions using high-energy intermediates. You will recall the example of acyl chlorides that you learned previously. We can use a high-energy thionyl chloride ($\ce{SOCl2}$)[^fn30] to convert a carboxylic acid to a high-energy acyl chloride. Acid chlorides undergo acyl substitution easily with even weak nucleophiles. Alcohols, amides and carboxylic acids can replace the chloride group to make esters, amides and anhydrides.[^fn31] Observe that the $\ce{SOCl2}$ incorporates the oxygen of the hydroxyl group of the carboxylic acid. Instead of leaving as water in a condensation reaction, the hydroxide group departs as part of the sulphur dioxide product. You could consider that the $\ce{SOCl2}$ acted as a dehydration agent in the condensation reaction of a carboxylic acid and an alcohol to make an ester (and similarly for amides and anhydrides). We will see later how ATP is nature’s dehydrating agent that drives these condensation reactions forward. An example of ester synthesis using thionyl chloride is presented in Figure [{number}](#fig-03-reactions-thionylchloride).

:::{figure} images/EN.png
:label: fig-03-reactions-thionylchloride
:alt: Thionyl Chloride in Acyl Substitution
{sc}`Thionyl chloride in acyl substitution`.

Thionyl chloride can convert carboxylic acids to acyl chlorides, which can react with an alcohol to make an ester. Both reactions are unidirectional and are pushed forward by the high-energy nature of the reactants.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

:::{figure} images/EO.png
:label: fig-03-reactions-thionylchloridebutatp
:alt: Acyl Substitution in Biochemistry
{sc}`Acyl substitution in biochemistry`

The same approach as Figure [{number}](#fig-03-reactions-thionylchloride) is used in ester synthesis in biochemistry. Enzymes involved in triglyceride synthesis make esters by activating a carboxylic acid and substituting the leaving group with an alcohol. Here we use ATP to create a highly activated mixed anhydride which is used to make a high-energy thioester group, which can be substituted by an alcohol to make an ester.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

(subsec-maw-react-kingcarbonyl)=
### Carbonyls and Making Carbon-Carbon Bonds

::::{aside}
{sc}`Organic Chemistry Review`

The subjects of making a nucleophilic carbon adjacent to a carbonyl group and using it to create a new carbon-carbon bond in synthesis reactions are presented in [chapter 22](https://openstax.org/books/organic-chemistry/pages/22-why-this-chapter) and [chapter 23](https://openstax.org/books/organic-chemistry/pages/23-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

Esters and amides all include carbonyl groups, and carbonyl groups are almost always adjacent to where carbon-carbon bonds are made in biochemical reactions. You will recall the {sc}`aldol reaction` and the {sc}`Claisen condensation` from the last few days of your organic chemistry course. These are very important reactions to understand, and you just had a few moments with them before your final exam. We will need to spend some time on these important reactions, but I will wait until later, when they become relevant to understanding the reactions of metabolism. Figure [{number}](#fig-03-reactions-aldol) shows an example aldol reaction that we will see in biochemistry.

There is much more organic chemistry to explore as we journey through biochemistry. The short review presented here has just scratched the surface of the organic chemistry that you spent months learning as you prepared for this biochemistry course, the only course that matters.

:::{figure} images/EP.png
:label: fig-03-reactions-aldol
:alt: Example of Aldol Reaction in Biochemistry
{sc}`The aldol reaction in biochemistry`.

In the biosynthesis of glucose, two small sugars are combined to make fructose using the aldol reaction. The enzyme that catalyzes this reaction is called *aldolase*.

In the aldol reactions, the carbon next to a carbonyl group can be made into a nucleophile with acid-base chemistry. Then this nucleophile can add to an aldehyde to make the new carbon-carbon bond. many biosynthesis reactions involve using the carbon adjacent to a carbonyl group as a nucleophile.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

(sec-maw-equil)=
## Equilibrium

Imagine a river that flows slowly down a gentle valley and kayakers can paddle downstream and upstream.[^fn32] There will likely be more paddlers downstream because that is the easier direction to go, but kayakers like room around themselves, so there will be lots upstream as well. When we have a large number of kayakers, we might observe that the ratio of downstream to upstream eventually stabilizes at 10 to 1. The two groups could be considered to be in equilibrium if the ratio is not changing over time. Chemical reactions that do not have large differences in energy between reactants and products can also reach a final state where concentrations are not changing but measurable amounts of both are observed. Reactions that reach equilibrium like this are reversible in biochemistry.

::::{aside}
{sc}`General Chemistry Review`

You will recall these concepts of thermodynamics from your general chemistry courses. You can review [enthalpy](https://openstax.org/books/chemistry-atoms-first-2e/pages/9-3-enthalpy), [entropy](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-2-entropy), [free energy](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-4-free-energy), and [equilibrium constants](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-2-equilibrium-constants) in [chapter 9](https://openstax.org/books/chemistry-atoms-first-2e/pages/9-introduction), [chapter 12](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-introduction), and [chapter 13](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.
::::

Now imagine a waterfall. Kayakers love plunging down waterfalls. In this situation we might observe that all the kayakers end up at the bottom of the waterfall over time. Chemical reactions that have a large difference in energy are often considered to be unidirectional. If no reactant can be detected then we don’t have a measurable equilibrium, we have a one-way trip.

How is equilibrium even possible? Any energy difference at all should result in a process sliding completely downhill. If my pool table is not level, all the balls end up at one end. The answer lies in the laws of thermodynamics.

(subsec-maw-equil-thermo)=
### Thermodynamics

Taxes and statistics both enable the decisions of your government; enthalpy and entropy both decide the fate of a chemical change.[^fn33] {sc}`Enthalpy` is the energy difference between the initial state and the final state. As bonds change, the energy of the molecule is changing. If the system is to remain at room temperature then it will need to give off heat (an exothermic reaction) or absorb heat (an endothermic reaction). A negative enthalpy change from reactant to product is an exothermic change; the system contains less energy after the change and that energy was released as heat. We might say the reaction change was “downhill” in energy in that case. {sc}`Entropy` arises from the statistics of a system. A state that has more arrangements at the same energy level is more likely than a state that has fewer arrangements. A negative change in entropy means that there are fewer equivalent states available in the system and that it is statistically “less likely”. Both enthalpy and entropy must be considered to evaluate an equilibrium.

::::{aside}
{sc}`Organic Chemistry Review`

An very brief introduction to the concepts of [thermodynamics and equilibrium](https://openstax.org/books/organic-chemistry/pages/6-7-describing-a-reaction-equilibria-rates-and-energy-changes) is presented in [chapter 6](https://openstax.org/books/organic-chemistry/pages/6-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

Let us consider the analogy of kayakers on a slow river. We found that the equilibrium ratio was 10 to 1, favouring downstream. Why are all the kayakers not down the river. The answer is that kayakers like to spread out. If they were in a flat pond, they would likely be evenly distributed across the surface. On a river with a small energy difference between upstream and down, they are mostly downstream at equilibrium but some are upstream.

Every reaction will have a value for the change in standard enthalpy, $\Delta H^\circ$, and a change in standard entropy, $\Delta S^\circ$. The small circle above each symbol indicates that the value is for standard conditions. Standard conditions are standard temperature (25 °C or 298 K), standard air pressure (1 atm or 101 kPa) and setting all concentrations in the observed system to a value of 1 mol L⁻¹.

(subsec-maw-equil-keq)=
### Equilibrium Constants

You will recall the idea of equilibrium constants. When a reaction reaches a point where concentrations of reactants and products are no longer changing, we are at equilibrium. If were are able to measure all concentrations then we can calculate the equilibrium constant, $K_{eq}$. For a simple change between two different states, A and B, we can define an equilibrium as… Recall that the value of the equilibrium constant is the concentrations of the product divided by the concentrations of the reactants. For an example of how enthalpy and entropy combine to define chemical equilibrium, let us consider the energy profile for bond rotation of butane that was presented in [](#subsec-maw-conjugation-example1) and presented again in Figure [{number}](#fig-03-butane-equilibrium).

```{math}
K_{eq} = \frac{[A]}{[B]}
```

```{math}
\ce{A <=>[K_{eq}] B}
```

If we measure the ratio of the two conformations of butane at standard temperature, we would observe that the value of the equilibrium constant for the change from *gauche* to *anti* is $K_{eq} = 0.26\ \mathrm{}$. That corresponds to an energy difference of −3.4 kJ mol⁻¹. We have used quantum calculations to show that the enthalpy difference is −3.8 kJ mol⁻¹, as shown previously in Figure [{number}](#fig-03-butane-pes), and presented again for the full bond rotation in Figure [{number}](#fig-03-butane-equilibrium). The real, measurable heat energy for the difference between the *gauche* and *anti* conformations is that enthalpy value of $\Delta H^\circ = -3.8\ \mathrm{kJ\,mol^{-1}}$ and yet the equilibrium is behaving as if that energy difference was −3.4 kJ mol⁻¹. The reason for this discrepancy is entropy.

:::{figure} images/EA-butane_scan_hf-631G-previous3.png
:label: fig-03-butane-equilibrium
:alt: Full Rotation in Butane with Components
{sc}`Complete rotational energy profile for butane`.

This is a version of Figure [{number}](#fig-03-butane-pes) in which I have extended the $x$-axis to include the full turn of the central bond of butane. There is one state (*anti*) that is the energy minimum and two equivalent states that represent a second stable conformation (*gauche*). The enthalpy difference between the two options is 3.8 kJ mol⁻¹.

I created this image using *MatPlotLib* and data produced from the calculation. I then edited it in Affinity Publisher. For instructions creating this plot, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::

(subsec-maw-equil-freeenergy)=
### Entropy and Free Energy

The calculated enthalpy difference between the two stable conformers, *gauche* and *anti*, is about −3.8 kJ mol⁻¹ and the equilibrium constant disagrees with this value[^fn34] and indicates that the difference in energy is −3.4 kJ mol⁻¹.

Remember that the equilibrium constant is not defined by enthalpy only. It is related to a combination of enthalpy (real energy of the change) and entropy (statistical likelihood for the change) and this combination is called *free energy*. The standard free energy, $\Delta G^\circ$, for a change is related to equilibrium constant, $K_{eq}$, by the following equation… where R is the gas constant and T is the absolute temperature.

```{math}
K_{eq} = e^{-\frac{\Delta G^\circ}{RT}}
```

The energy that defines the equilibrium constant, $\Delta G^\circ$ for the change from *gauche* and *anti*, has been revealed to be −3.4 kJ mol⁻¹. We have calculated the change in standard enthalpy, $\Delta H^\circ$ to be −3.8 kJ mol⁻¹. We can now calculate the change in standard entropy, $\Delta S^\circ$, using the Gibbs equation. Let us do the math. We know the following values… Using [{number}](#eq-03-gibbs), we calculate that the value of $\Delta S^\circ$ is −1.3 J mol⁻¹ K⁻¹. Is this a reasonable value?

```{math}
:enumerated: false
\begin{aligned}
\Delta G^\circ &= -3.4\ \mathrm{kJ\,mol^{-1}} \\
\Delta H^\circ &= -3.8\ \mathrm{kJ\,mol^{-1}} \\
T &= 298\ \mathrm{K} \\
\end{aligned}
```

```{math}
:label: eq-03-gibbs
\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ
```

::::{aside}
{sc}`General Chemistry Review`

The math of the [Gibbs equation](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-4-free-energy) is discussed in [chapter 12](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.
::::

The change in entropy of a system can be calculated by comparing the total number of states in the reactants to the products. In a simple case, like the bond rotation between the *gauche* and *anti* conformations, we may be able to estimate the entropy change using such a statistical treatment. The *gauche* state has two equivalent states and the most stable *anti* conformation is a single state. If a state can exist in more arrangements compared to another state, it is statistically more likely. Entropy can be calculated from the number of microstates (arrangements) using an equation derived from the third law of thermodynamics. where R is the gas constant, $W_R$ is the number of energy-equivalent states in the reactant and $W_P$ is the number of energy-equivalent states in the product. In our case we can say that $W_R$ represents the number of equivalent *gauche* states and $W_P$ represents the number of equivalent *anti* states. So $W_R = 2$ and $W_P = 1$.

```{math}
:label: eq-03-entropyeqn
\Delta S^\circ = R\ln{\frac{W_P}{W_R}}
```

::::{aside}
{sc}`Chemistry & Physics Review`

Entropy was discussed in both your introductory chemistry and physics courses. Every course you have ever taken has prepared you for biochemistry. Biochemistry has always been your destiny; embrace it.

You can review how to [calculate entropy](https://openstax.org/books/college-physics-2e/pages/15-7-statistical-interpretation-of-entropy-and-the-second-law-of-thermodynamics-the-underlying-explanation) from populations of equivalent states in [Chapter 15](https://openstax.org/books/college-physics-2e/pages/15-introduction-to-thermodynamics) of “[College Physics, 2{sup}`nd` ed.](https://openstax.org/details/books/college-physics-2e)” by Dirk et al. at OpenStax. A shorter treatment of the [subject of entropy](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-3-the-second-and-third-laws-of-thermodynamics) is also presented in [chapter 12](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.

Take note that in both of those textbooks, the authors use the Boltzmann constant, $k_B$, rather than the gas constant, $R$. They get entropy in units of J K⁻¹. If we want units of J mol⁻¹ K⁻¹, we will need to divide by Avogadro’s number, $N$. You might recall that ${}^{k_B}\!/_{N} = R$.
::::

Using those values we can calculate that $\Delta S^\circ = -5.8\ \mathrm{J\,mol^{-1}\,K^{-1}}$. This is lower than the observed value, but it is in the ball park. The real world is more complicated than can be captured in our simple idea of two states vs one. Butane has many vibrating bonds. The *gauche* conformation experiences more steric strain and this constrains some of the bond vibrations compared to the *anti* conformation. We can say that the *gauche* conformation is higher in entropy, but this is counteracted by the fact that its bond vibrations have fewer options, and represent a lower entropy. We can conclude that the true entropy change will be higher than −5.8 J mol⁻¹ K⁻¹ and the value of −1.3 J mol⁻¹ K⁻¹ is consistent with that.

(subsec-maw-equil-freeenergyinbiochem)=
### Free Energy in Biochemistry

The standard free energy, $\Delta G^\circ$, is a combination of the enthalpy and entropy of the reaction. The standard value is only true if all concentrations are unity. What is the actual free energy difference between the initial and final state of a reaction in a real cell, where concentrations are never anywhere near 1 mol L⁻¹? There is another aspect of chemical energy—concentration.

You will recall the idea of the reaction quotient for a reaction, $Q$. It is the ratio of the products and reactants. When $Q$ has the same value as $K_{eq}$, we are at equilibrium. I like to refer to $Q$ as “chemical pressure.” If there is more product than reactant, there is a “pressure” pushing the reaction toward product. Pressure[^fn35] is energy and that energy component due to the reaction quotient is captured in the equation for nonstandard free energy… [{number}](#eq-03-nonstandardg) can be used to explain how reactions are reversible. The thermodynamic parameters for almost all of the biochemical reactions that you will see in this course are already known. If we know the concentrations of the reactants and products, then we can calculate the actual free energy difference at that moment in the cell. If the $\Delta G$ is negative, then the reaction is proceeding toward products; if the $\Delta G$ is positive, then the reaction is proceeding in the reverse (as written) and the concentration of reactants will be increasing.

::::{aside}
{sc}`General Chemistry Review`

The concept of the [reaction quotient](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-2-equilibrium-constants) and how it can be used to [interpret whether a system is at equilibrium](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-3-shifting-equilibria-le-chateliers-principle) or [calculate the nonstandard free energy](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-4-equilibrium-calculations) of a reaction is discussed in [chapter 13](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.
::::

```{math}
:label: eq-03-nonstandardg
\Delta G = \Delta G^\circ + RT\ln{\frac{P}{R}}
```

[{number}](#eq-03-nonstandardg) will be used extensively as we interpret the reactions of metabolism and the driving forces that push them forward, or the lack thereof that permits them to be easily reversed. This is a central idea for understanding cellular chemistry and how it is driven by energy metabolism and regulated by several different systems. Thermodynamics will be back. We’ll review it again before we apply it.

(sec-maw-mech)=
## Reaction Mechanisms and Kinetics

Chemical reactions usually involve structural change in a molecule. As new bonds are made and others are broken, the energy of the system changes. Molecules are most stable when the octet rule is obeyed and all atoms are at their preferred bond distances from each other. The process of making and breaking bonds requires energy to stretch a bond to the breaking point or to push the electrons of a nucleophile into a happy octet to start the formation of a new bond. While bonds are breaking and forming, we will be at much higher energies than the initial or final states.

(subsec-maw-mech-ts)=
### The Transition State

::::{aside}
{sc}`Organic Chemistry Review`

The subject of [transition states and reaction coordinates](https://openstax.org/books/organic-chemistry/pages/6-9-describing-a-reaction-energy-diagrams-and-transition-states) is presented in [chapter 6](https://openstax.org/books/organic-chemistry/pages/6-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

Somewhere between the start and finish of a change will be the highest energy point. Before this point, the system would relax back to starting material; after this point it will fall forward to product; at this exact point, we don’t know which way it will go. This is the {sc}`transition state`.

Let us return to the concerted addition of an alcohol to an aldehyde that was presented in [](#subsec-maw-fungroups-reactmech) and Figure [{number}](#fig-03-nucadditioncarbonylmech02). I will present that reaction again using a reaction coordinate diagram in Figure [{number}](#fig-03-reaction-coord-concerted). The initial state and the final state are low in energy. The transition state is high in energy and has many partially formed and broken bonds. Observe that all the dotted lines in the transition state structure correspond to the curved arrows of the reaction mechanism. “Arrow pushing” in organic chemistry is just a way of showing what bonds are breaking or forming as the change occurs (and exactly where the electrons are coming from and going to).

:::{figure} images/FA-coordinatediagramCK.png
:label: fig-03-reaction-coord-concerted
:alt: Reaction Coordinate for a Concerted Reaction
{sc}`Reaction coordinate for a concerted reaction`.

This addition reaction occurs in a single step. The diagram is based on the reaction scheme presented in [{number}](#fig-03-nucadditioncarbonylmech02), which imagines an enzyme catalyzing the addition. Observe that the structures of the initial and final states as well as the transition state are different. They are each located in distinct regions of the reaction coordinate.

We will soon be discussing enzyme catalysis and will learn that enzymes are generally observed to interact most strongly with the transition state of a reaction. We can design inhibitors to interfere with enzyme activity by matching them to the structure of the transition state rather than the starting material.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

(subsec-maw-mech-ts-b)=
### Reaction Rates

::::{aside}
{sc}`General Chemistry Review`

The subjects of [rate laws](https://openstax.org/books/chemistry-atoms-first-2e/pages/17-3-rate-laws) and the [Arrhenius equation](https://openstax.org/books/chemistry-atoms-first-2e/pages/17-5-collision-theory) are presented in [chapter 17](https://openstax.org/books/chemistry-atoms-first-2e/pages/17-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.
::::

The standard free energy difference between initial and final state will define the equilibrium constant for this reaction. However, just because a reaction wants to move forward to reach equilibrium does not mean that it will get there in your lifetime. The rate of the change is defined by the energy required to reach the transition state. This is the free energy of activation, $\Delta G^\ddagger$. The rate constant of the reaction is related to $\Delta G^\ddagger$ by the Eyring equation as shown in [{number}](#eq-03-eyringeq). where $k_B$ is the Boltzmann constant, $h$ is the Planck constant, $T$ is the absolute temperature and $k$ is the rate constant for the reaction. This might be the first time that you have seen the Erying equation. You were probably taught collision theory and how energy affects reaction rates using the Arrhenius equation shown in [{number}](#eq-03-eyringeq). where $A$ is the ill-defined “pre-exponential factor” and $E_a$ is the activation energy for the reaction.

```{math}
:label: eq-03-arrheniuseq
k = Ae^{-\frac{E_a}{RT}}
```

```{math}
:label: eq-03-eyringeq
k = \frac{k_B T}{h}e^{-\frac{\Delta G^\ddagger}{RT}}
```

You will note that both equations have the same exponential relationship to the energy barrier for the reaction. The Erying equation applies only to discrete single steps in a reaction. Because $\Delta G^\ddagger$ can be broken down to its constituent $\Delta H^\ddagger$ and $T \Delta S^\ddagger$, we can use it to evaluate the enthalpy and entropy changes in the transition state. The Arrhenius equation is suitable for any reaction, even multi-step ones, over a narrow range of temperature. The pre-exponential factor, $A$, is largely influenced by the entropy changes and the activation energy, $E_a$, contains both elements of enthalpy and entropy.

In both cases, the energy that it takes to reach the transition state will govern the rate of reaction. A catalyst, like an enzyme, reduces the energy difference between the reactants and the transition state. To do this, a catalyst must stabilize the transition state more than the ground state. Enzymes are usually designed to stabilize the transition state of a reaction more than the reactants or products. Understanding the nature of the transition state for a reaction will help you to understand how an enzyme works.

(subsec-maw-mech-whichts)=
### More than One Transition State?

Most reactions in biochemistry are multi-step mechanisms. For example, the $\rm S_N1$ mechanism is by far the most common path for substitution reactions in enzyme-catalyzed reactions. In Figure [{number}](#fig-03-reactions-sn1), I presented an $\rm S_N1$ reaction for the substitution of a bromide by an alcohol group. The reaction coordinate for a similar two-step reaction is now presented in Figure [{number}](#fig-03-reactions-sn1-coord)

:::{figure} images/FB-coordinatediagram.png
:label: fig-03-reactions-sn1-coord
:alt: Reaction Coordinate for a Two-Step Reaction
{sc}`Reaction coordinate for a two-step reaction`.

This is an example of an $\rm S_N1$-like mechanism. The departure of the leaving group to form a high-energy intermediate is the first step. We see a similar mechanism in enzymes that cut sugar polymers, like starch or cellulose. There are a large variety of these enzymes and they all have subtle differences to their mechanisms. But, thanks to the Hammond postulate, we can propose that the transition state resembles the cationic intermediate.

Later in this course, when we are examining a few examples of enzyme mechanism in more detail, we will return to this topic.

Image created in ChemDoodle and edited in Affinity Publisher.
:::

There are two transition states in the diagram, but which is the most important? the answer is that the highest energy point in the diagram controls the rate of the reaction. The transition state that represents this point is the TS for the {sc}`rate-determining step`. In the case of $\rm S_N1$ substitution involving a stabilized carbocation intermediate, the formation of the carbocation is the rate-determining step. The subsequent addition of a nucleophile is generally very rapid.

::::{aside}
{sc}`Organic Chemistry Review`

A discussion of the [Hammond postulate](https://openstax.org/books/organic-chemistry/pages/7-10-the-hammond-postulate) is presented in [chapter 7](https://openstax.org/books/organic-chemistry/pages/7-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. An [interpretation of the $\rm S_N1$ mechanism](https://openstax.org/books/organic-chemistry/pages/11-5-characteristics-of-the-sn1-reaction) using the Hammond Postulate is presented in [chapter 11](https://openstax.org/books/organic-chemistry/pages/11-why-this-chapter)
::::

In this case, we have a fairly good idea of what the TS looks like. It will closely resemble the carbocation intermediate. High-energy intermediates are similar in energy to the transition state. The structure of the transition state will therefore will be more closely related to the intermediate compared to the products (or reactants) that are greatly different in energy. Recall Hammond’s postulate and how it predicts that the transition state leading to and from the carbocation intermediate is very similar to the two nearby transition states. This means that anything that lowers the energy of the intermediate will lower the energy of the transition states by a similar amount.

Enzymes in biochemistry usually are designed to provide the greatest effect on the energy of high-energy intermediates or their related transition states. Lowering the energy of the intermediate and the transition states on either side will accelerate the reaction.

(sec-maw-lastword)=
## A Final Word

This chapter was a review of a few selected topics from your previous chemistry and biology (and physics) courses. In the end, the key idea is that structure results in function. A $\ce{CH3}$ group adjacent to a carbonyl group is very different compared to the same next to an alcohol group. Placing acidic and basic groups in exactly the right location relative to a molecule can enable a reaction to happen much more easily compared to the when we rely only on random collisions. When we are thinking about this exact positioning, we are thinking about structure.

Recalling your training in organic chemistry will allow you to interpret the structure and the reactivity of the molecules of biochemistry. Next, we will explore another subject that you already know; the chemistry of water. Water is the most important biomolecule and biochemistry is the most important subject that you will encounter in university. So try to contain your enthusiasm and consider the resources and notes below before you jump ahead into the water.

(sec-maw-res)=
## Resources

Here, I will present resources to help you explore the topics in a chapter, should you be inspired to learn more.

(subsec-maw-res-bib)=
### Bibliography

In the bibliography for each chapter, I will repeat any literature references that were used. This will help to quickly find any reading resources you have been inspired to investigate further. I will also present suggested readings for exploring the ideas that were presented in this chapter. I will organize this section by topic.

**Elements of Life and the Periodic Table** Below are references that were used in this chapter for data about the elements on Earth.

- [^refremick] Remick, K; Helmann, J.D., “The Elements of Life: A Biocentric Tour of the Periodic Table.” *Adv. Microb. Physiol.*, **2023**, *82*, 1–127. <https://doi.org/10.1016/bs.ampbs.2022.11.001>. Subscription access. Open access available at <https://pmc.ncbi.nlm.nih.gov/articles/PMC10727122/>.
- Haxel, G.B.; Hedrick, J.B.; Orris, G.J., "Rare Earth Elements—Critical Resources for High Technology: USGS Fact Sheet 087-02". **2002**, <https://pubs.usgs.gov/fs/2002/fs087-02/>. Accessed April 30, 2026. Open access. This paper is the source of the famous image for elemental abundance in the Earth’s crust. That image is now freely available via [Wikipedia](https://en.wikipedia.org/wiki/Abundance_of_elements_in_Earth%27s_crust)
- Hamilton, E.I., "Geobiocoenosis: The chemical elements and relative abundance in biotic and abiotic systems." *Sci. Total Environ.*, **1988**, *71*, 253–267. <https://doi.org/10.1016/0048-9697(88)90197-0>. Interlibrary loan.
- [^Benoiston] Benoiston, A.-S.; Ibarbalz, F.M. et al., “The evolution of diatoms and their biogeochemical functions.” *Phil. Trans. R. Soc. B*, **2017**, *372*, 20160397. <https://doi.org/10.1098/rstb.2016.0397>. Subscription access

**Datasets** Below are sources of data that I used for elemental abundance in the Earth, in living things, and electronegativity values.

- [^refhartecows] Harte, J., “Consider a Spherical Cow: A Course in Environmental Problem Solving.” *University Science Books, Berkeley* **1988**, p.243. {sc}`isbn`: 978-0935702583. Borrow it from [the UPEI Library, QH541.15.M34 H37 1985](https://islandpines.roblib.upei.ca/eg/opac/record/75522). Data is available at [https://bionumbers.hms.harvard.edu](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=103490&ver=13&trm=abundance&org=). Open access.
- [^refWikihumanelements] Wikipedia contributors. “Composition of the human body.” In *Wikipedia, The Free Encyclopedia.* **2026**, Accessed April 30, 2026. <https://w.wiki/5Kc>. Open access.
- [^refWikielements] Wikipedia contributors. “Abundances of the elements (data page).” In *Wikipedia, The Free Encyclopedia.* **2025**, Accessed April 30, 2026. <https://w.wiki/MLu9>. Open access.
- [^WikiElectronegativity] Wikipedia contributors. “Electronegativities of the elements (data page).” In *Wikipedia, The Free Encyclopedia.* **2025**, Accessed May 15, 2026. <https://w.wiki/Mr93>. Open access.
- "Abundance of Elements in the Earth’s Crust and in the Sea," in *CRC Handbook of Chemistry and Physics, 106{sup}`th` Edition*, **2025**, John R. Rumble, ed., CRC Press/Taylor & Francis, Boca Raton, FL. Subscription access via [UPEI library](https://hbcp-chemnetbase-com.proxy.library.upei.ca/contents/InteractiveTable.xhtml?dswid=-5842). This data is collected on the Wikipedia data page for elemental abundance.[^refWikielements]
- Blanksby, S.J.; Ellison, G.B., “Bond Dissociation Energies of Organic Molecules.” *Acc. Chem. Res.*, **2003**, *36*, 255-263. <https://doi.org/10.1021/ar020230d>. Subscription access
- Darwent, B.deB., “Bond Dissociations Energies in Simple Molecules.” *Nat. Stand. Ref. Data Ser., Nat. Bur. Stand. (U.S.)*, **1970**, 31, 52 pages. <https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds31.pdf> (accessed July 4, 2026). This government publication is available via the library of congress. I found access to a copy at the url given above. It seems to be freely available.

**Limiting Nutrients** Nitrogen and Phosphorous are limiting nutrients for plant growth. They are the chief limits to biomass in the ocean.

- Du, E.; Terrer, C.; Pellegrini, A.F.A. et al. “Global patterns of terrestrial nitrogen and phosphorus limitation.” *Nat. Geosci.*, **2020**, *13*, 221–226. <https://doi.org/10.1038/s41561-019-0530-4>. Subscription access.
- Elser, J.J.; “Phosphorus: a limiting nutrient for humanity?” *Curr. Opin. Biotechnol.*, **2012**, *23*, 833-8. <https://doi.org/10.1016/j.copbio.2012.03.001>. Subscription access.
- Wade, J.; Byrne, D.J.; Ballentine, C.J.; Drakesmith, H., “Temporal variation of planetary iron as a driver of evolution.”, *Proc. Natl. Acad. Sci. U.S.A.*, **2021**, *118*, e2109865118. <https://doi.org/10.1073/pnas.2109865118>. Open access

**Simple Molecules** Simple molecules and their chemistry are the setting for complex life.

- Stuhr, R.; Bayer, P.; von Wangelin, A.J., “The Diverse Modes of Oxygen Reactivity in Life & Chemistry.” *ChemSusChem*, **2022**, *15*, e202201323. <https://doi.org/10.1002/cssc.202201323>. Open access.
- DiGiacomo, J.; Rose, G.D.; Williams, L.D., “The master molecule that built biology: How water shaped the chemistry of life.” *Protein Science*, **2026**, *35* e70532. <https://doi.org/10.1002/pro.70532>. Open access.

**Hybrid Atomic Orbitals** are not uncontroversial. The first contribution below argues that HAO theory should no longer be used; the second celebrates how useful HAO theory is, even when compared to modern quantum computational methods. The key is to not take HAO theory too seriously. It is just a tool to help understand observations—it is not a real theory that can predict structure. It is the quantum equivalent of a naughty rhyme that helps you remember the names of the amino acids.

- Lamoureux, G.; Ogilvie, J.F., “A Critical History of Hybrid Atomic Orbitals and Hybridization.” *J. Chem. Rev.*, **2022**, *4*, 120-146. <https://doi.org/10.22034/JCR.2022.330720.1144>. Open access.
- [^refHAOGlendening] Glendening, E.D.; Weinhold, F., “Pauling’s Conceptions of Hybridization and Resonance in Modern Quantum Chemistry.” *Molecules*, **2021**, *26*, 4110. <https://doi.org/10.3390/molecules26144110>. Open access

**Linus Pauling** was the greatest chemist ever—at least he was the coolest. He was a physical chemist and wrote the book on chemical structure in the 1930’s. Biochemists didn’t read his book, otherwise the field would have understood protein structure much earlier than it did. Pauling himself became interested in biochemistry in the 1940s as part of his studies into the molecular causes of sickle cell anemia. Once he entered the room, he educated biochemists on the chemistry of biochemistry and changed the field. Below are some short career biographies of Pauling that highlight his biochemical contributions.

- Strasser, B.J., “Linus Pauling’s “molecular diseases”: Between history and memory” *Am. J. Med. Genet.*, **2002**, *115*, 83-93. <https://doi.org/10.1002/ajmg.10542>. Subscription access
- Manchester, K., “Linus Pauling and biochemistry: how things were shaping up 50 years ago.” *S. Afr. J. Sci.*, **1999**, *95*, 5-7. <https://hdl.handle.net/10520/AJA00382353_7820>. Open access

**Thomas C. Bruice** was a giant in the field of bio-organic chemistry (he named it himself). I had the privilege of working in his lab for five years from 1995 to 2000. Buy me a beer and I’ll tell you some stories that must never be written down. His later work on enzyme catalysis was mentioned in this chapter. Read more about his life and his arguments for the near-attack-conformation in enzyme catalysis in the publications below.

- Benkovic, S.J.; Bruice, P.Y., “Thomas Charles Bruice, 1925–2019.” *Biog. Mem. Natl. Acad. Sci.*, **2021**, <http://biographicalmemoirs.org/pdfs/bruice-thomas-c.pdf>. Open access
- [^refBruice] Bruice, Thomas C., “A View at the Millennium: the Efficiency of Enzymatic Catalysis.” *Acc. Chem. Res.*, **2002**, *35*, 139-148. <https://doi.org/10.1021/ar0001665>. Subscription access The concept of the near-attack-conformation has gained traction and is being used in current research.
- Yurenko, Y., et al., “Catalytic Mechanism of Formate Dehydrogenase: Does Rotation of Formate Provide the Impetus for Surmounting the Activation Energy Barrier?” *ChemistrySelect*, **2024**, *9*, e202402979. <https://doi.org/10.1002/slct.202402979> Open access

**Computational Chemistry** was used to visualize the rotational energy profiles of butane and butadiene. Below are some relevant references.

- [^refMurko] Murcko, M.A.; Castejon, H.; Wiberg, K.B., “Carbon-Carbon Rotational Barriers in Butane, 1-Butene, and 1,3-Butadiene.” *J. Phys. Chem.*, **1996**, *100*, 16162-16168. <https://doi.org/10.1021/jp9621742>. Subscription access
- Smith; D.G.A., et al., “Psi4 1.4: Open-Source Software for High-Throughput Quantum Chemistry.” *J. Chem. Phys.*, *152*, 184108. **2020** <https://doi.org/10.1063/5.0006002>. Inter-library loan
- More information about the *Psi4* package can be found at <https://psicode.org>

**Hückel Molecular Orbital Theory** was briefly described and the HULIS app was used to investigate the excess stabilization energy imparted by conjugation of $\pi$ systems. The authors of the HULIS app used the math that underpins that tool to calculate the relative contributions of resonance contributors to the overall electronic structure of a conjugated $\pi$ system.

- Carissan, Y.; Hagebaum-Reignier, D.; Humbel, S.; Goudard, N., “Weight Watchers électronique : calculez votre poids de formes résonantes” *L’Actualité Chimique*, **2016**, *406*, 36-40. <https://amu.hal.science/hal-01347244/document>. Open access.

  The app was published by the authors of the above paper and is available via the link below.
- Carissan, Y.; Hagebaum-Reignier, D.; Goudard, N.; Humbel, S. “HuLiS Program: Lewis embedded in Hückel Theory.” <https://ctom-ism2.github.io/hulis/index.shtml>. Accessed June 23, 2026. While reading about the HULIS app, I came across a more recent project based in *Python*. It is hosted on an AI platform and already seems to be abandoned. I plan to look into it and see what I can learn. It’s referenced here mostly for my own information, but you might find it interesting also.
- Menezes, F.; Slugocka, E; Wieckowska,A., “Hückel Beyond Quantum”, *J. Chem. Ed.*, **2025**, *102*, 2144-2150. <https://doi.org/10.1021/acs.jchemed.4c01495>. Subscription access

**Organic Chemistry Reactions** are in your head. All of the organic chemistry presented in this chapter was explored in your previous courses. Below are some references for reactions mentioned in this chapter, in case you want to read about the exact conditions and methods. Consider these examples when we discuss similar reactions in biochemical pathways.

- {sc}`Method for synthesis of acyl chlorides`. Thionyl chloride is the organic chemistry version of ATP. It is a high-energy molecule used to activate carboxylic acids for acyl substitution reactions.

  Yazzie, M.T.; Wilkins, M.E. et al., “An Expedient Undergraduate Synthesis of Glycerol Phenylbutyrate, One of the Most Expensive Medications in the United States.” *J. Chem. Educ*, **2024**, *101*, 578–586. <https://doi.org/10.1021/acs.jchemed.3c00811>. Subscription access
- {sc}`Carbon-carbon bond-forming reactions` are important in organic chemistry and biosynthesis. The aldol reaction is seen in glycolysis/gluconeogenesis; the benzoin reaction is similar to reactions that use thiamine in biochemistry.

  Han, H; Ye, X. et al., “A Comparative Aldol and Benzoin Reaction Design for the Undergraduate Organic Laboratory.” *J. Chem. Educ.*, **2026**, *103*, 3798–3804. <https://doi.org/10.1021/acs.jchemed.5c01183>. Subscription access
- {sc}`Catalysis using enamines` is demonstrated in the enzyme-catalyzed aldol reaction observed in glycolysis/gluconeogenesis.

  Puigcerver, J; Martinez-Cuezva, A., “Optimizing an Organocatalyzed Process in an Undergraduate Laboratory: A Solvent Screening.” *J. Chem. Educ.*, **2024**, *101*, 5444–5448. <https://doi.org/10.1021/acs.jchemed.4c00731>. Subscription access
- {sc}`More carbon-carbon bond-forming reactions` are in your wheelhouse. You might recall the Claisen reaction for synthesis. It is used in fatty acid biosynthesis.

  Duff, D.B.; Abbe, T.G.; Goess, B.C., “A Multistep Synthesis Featuring Classic Carbonyl Chemistry for the Advanced Organic Chemistry Laboratory.” *J. Chem. Educ.*, **2012**, *89*, 406–408. <https://doi.org/10.1021/ed2003687>. Subscription access

[^refremick]: Remick, K; Helmann, J.D., “The Elements of Life: A Biocentric Tour of the Periodic Table.” *Adv. Microb. Physiol.*, **2023**, *82*, 1–127. <https://doi.org/10.1016/bs.ampbs.2022.11.001>. Subscription access. Open access available at <https://pmc.ncbi.nlm.nih.gov/articles/PMC10727122/>.
[^refWikielements]: Wikipedia contributors. “Abundances of the elements (data page).” In *Wikipedia, The Free Encyclopedia.* **2025**, Accessed April 30, 2026. <https://w.wiki/MLu9>. Open access.
[^refWikihumanelements]: Wikipedia contributors. “Composition of the human body.” In *Wikipedia, The Free Encyclopedia.* **2026**, Accessed April 30, 2026. <https://w.wiki/5Kc>. Open access.
[^refhartecows]: Harte, J., “Consider a Spherical Cow: A Course in Environmental Problem Solving.” *University Science Books, Berkeley* **1988**, p.243. {sc}`isbn`: 978-0935702583. Borrow it from [the UPEI Library, QH541.15.M34 H37 1985](https://islandpines.roblib.upei.ca/eg/opac/record/75522). Data is available at [https://bionumbers.hms.harvard.edu](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=103490&ver=13&trm=abundance&org=). Open access.
[^Benoiston]: Benoiston, A.-S.; Ibarbalz, F.M. et al., “The evolution of diatoms and their biogeochemical functions.” *Phil. Trans. R. Soc. B*, **2017**, *372*, 20160397. <https://doi.org/10.1098/rstb.2016.0397>. Subscription access
[^fn6]: Bad examples and bad analogies are my favourite kinds.
[^WikiElectronegativity]: Wikipedia contributors. “Electronegativities of the elements (data page).” In *Wikipedia, The Free Encyclopedia.* **2025**, Accessed May 15, 2026. <https://w.wiki/Mr93>. Open access.
[^fn8]: This is a classic bad analogy. Magnetic fields and electric fields, although related, are very different.
[^fn9]: That was another bad analogy. Electrons are lower in energy if they can find a way to be farther apart. Spreading out along a hydrogen bond is one way to do this. Electrons do not feel love or hate. They are the uncaring automatons that power our AI overlords.
[^fn10]: I want to rename VSEPR theory to be AFAAP (as-far-apart-as-possible). Are you on board? We’ll stick with VSEPR for now, until IUPAC gets back to me.
[^MAWskiptoend]: I wrote sections [](#sec-maw-mo) and [](#sec-maw-hybridmo) to express my belief that MO theory needs to be appreciated to better use the shortcuts of Lewis structures and arrow pushing. You could skip to the end of section [](#sec-maw-hybridmo) ([](#subsec-maw-mo-tldr) and just read the conclusion, but I hope that you are curious as to why I put some effort into these sections. You will be a better biochemist when you are curious about the chemistry as well as the biology. In the end, Lewis structures and arrow pushing are all we need for this course—except when we need more. The following two chapter sections are all about that “more.”
[^fn12]: Is biochemistry the sole reason for coming to university? I like to think so. It is the bedrock for all of biology and medicine. Unless you are planning a career in astronomy, this course is the most important brick in your academic foundation. Prepare a speech on this subject and deliver it to all your friends; get a soapbox and preach it to the masses. The world must know about biochemistry and you are part of that project now.
[^fn13]: Everything we do in this course will always be combining pairs of atomic orbitals. That is why we will quickly be turning to hybrid atomic orbitals to keep the math easy.
[^fn14]: Negative is the opposite of positive. You get to decide which colour is which.
[^refHAOGlendening]: Glendening, E.D.; Weinhold, F., “Pauling’s Conceptions of Hybridization and Resonance in Modern Quantum Chemistry.” *Molecules*, **2021**, *26*, 4110. <https://doi.org/10.3390/molecules26144110>. Open access
[^fn16]: You might recall reference [^MAWskiptoend]. I hope this paragraph will inspire you to embrace the truth of the universe and retrace your steps in this textbook to review MO theory.
[^fn17]: Because of his intuitive understanding of MO theory, Linus Pauling knew the truth about amide bonds and that enabled him to scoop the entire field of protein chemistry in the 1950’s, when he proposed the structures for the famous $\alpha$-helix and $\beta$-sheet.
[^fn18]: There is a whole field in chemistry dedicated to accessing these $\sigma$ bonds in chemical transformations using heavy metals and their freaky atomic orbitals to do amazing things. Some of these metals are used in biochemistry for similar purposes. I hope you are looking forward to our discussion vitamin B{sub}`12` and the role of cobalt later in the course.
[^fn19]: Both of these fields or organic chemistry make a lot of people very rich. Biochemistry will make you richer and cooler.
[^fn20]: Am I overselling it? I can’t stop myself.
[^fn21]: The angle of approach to a carbonyl carbon was an active area of investigation for many years. Do enzymes take advantage of this by creating a physical arrangement that leads directly into the transition state? This was posited as a "near-attack-conformation" by Thomas Bruice in the 1990s. His group used computational chemistry to show that the conformational arrangement of a nucleophile and a carbonyl group in enzyme catalysis benefitted from enforcing the best angle of attack.
[^refBruice]: Bruice, Thomas C., “A View at the Millennium: the Efficiency of Enzymatic Catalysis.” *Acc. Chem. Res.*, **2002**, *35*, 139-148. <https://doi.org/10.1021/ar0001665>. Subscription access
[^fn23]: “Positioned on the reaction coordinate” is the same as saying “on the railroad tracks that lead directly to the transition state.”
[^fn24]: Nothing is truly nonreactive. Alkanes mixed with liquid oxygen are used for rocket fuel. In biochemistry, alkanes can be reactants when high-energy free radicals are present. These are reactions that are so wild, they cannot be controlled (that is why they clear the area around a rocket launch for miles in every direction). In biochemistry, we will see such reactions tamed by metal cofactors safely held apart from other molecules in the reactive sites of enzymes. Vitamin B{sub}`12` is one such system. Never to be outdone, chemists have also made many amazing metal-based catalysts for doing chemistry with these nonreactive alkanes. Talk to an inorganic chemist and they will have tales to tell.
[^refMurko]: Murcko, M.A.; Castejon, H.; Wiberg, K.B., “Carbon-Carbon Rotational Barriers in Butane, 1-Butene, and 1,3-Butadiene.” *J. Phys. Chem.*, **1996**, *100*, 16162-16168. <https://doi.org/10.1021/jp9621742>. Subscription access
[^fn26]: Cycloaddition reactions like the Diels-Alder reaction are important in the biosynthesis of natural products from terpenes (a type of lipid). We will not explore that interesting subject in this course. I had to leave something on the cutting room floor.
[^fn27]: You will recall from your biology classes that the famous glycolysis pathway performs the highly endothermic conversion of two ADP molecules to make two ATP. The rearrangement of glucose into two molecules of lactate is very exothermic. These reactions occur as part of the eleven steps of the glycolysis pathway and the total energy change is negative. Everything in biochemistry goes downhill.
[^fn28]: The proton moves and makes a bond with the lone pair from the base. It leaves behind the two electrons of the former bond. So the hydrogen atom moves as a proton, from one pair of electrons to another. That is why the Brønsted-Lowry model speaks of proton transfer in acid-base reactions.
[^fn29]: How can a single atom be a group? A group can be any number and you can have a group of one. I dare you to dine alone at a fancy restaurant once in your life. A reservation of a lone diner might get you the VIP treatment reserved for food critics.
[^fn30]: Thionyl chloride is very high in energy and is classified as a chemical weapon. In organic chemistry, we buy the energy that drives our reactions forward from chemical suppliers. In biochemistry, we will see that ATP takes on the role of high-energy reactants like thionyl chloride for driving reactions forward.
[^fn31]: There are much better methods for coupling derivatives of carboxylic acids to make esters and amides. I hope you will take more advanced organic chemistry courses and see how we can make anything, including sequences of proteins, DNA and RNA using the full power of organic chemistry.
[^fn32]: Another bad analogy for biochemistry. Keep track of my bad analogies and see if your count is the same as your peers’.
[^fn33]: Was this a bad analogy or a great one? Read on before you judge me.
[^fn34]: The computational methods that I used calculate only electronic energy, not the whole system. I am missing vibrational and rotational components to the total energy, although these are usually very small. Most importantly, a single molecule has no concept of entropy. The universe cannot perform statistics with a sample of one. Entropy arises from populations of molecules. There are ways to calculate the entropy within the molecule using vibrational analysis, but we will always be missing the effects of interactions with other molecules in a condensed phase. The value given here represents enthalpy only.
[^fn35]: Beware! Bad analogy alert!
