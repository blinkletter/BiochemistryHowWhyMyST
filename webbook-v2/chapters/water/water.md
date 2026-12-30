---
title: Water
subtitle: The Most Important Molecule
short_title: Water TBA
label: ch-water
numbering:
  title:
    offset: 0
  heading_3: false
  heading_4: false
  figure:
    start: 1
    enumerator: "5.%s"
  table:
    start: 1
    enumerator: "5.%s"
  equation:
    start: 1
    enumerator: "5.%s"
---

% Source : textbook/chapters/water.tex
% Refs   : bibliography/water.bib (listed in myst.yml)
% Images : chapters/water/images/
% Labels : sec-water-*  fig-water-*  tab-water-*  eq-water-*

> Water defines living chemistry like no other molecule. It is a reactant or a product in many biological transformations; it is an acid and a base; and it is an environment that alters the chemical amd material properties of other molcules of life. In this chapter we will explore the nature of the both molecule and material that we call water.

(sec-water-plan)=
## Lesson Plan

% Water three ways: as a molecule, as a material, and as a participant in
% reactions (acid, base, reactant, product).


(sec-water-molecule)=
## Water, the Molecule

% One small molecule: its bonding, its hydrogen bonds, and its two-sided
% acid/base character. Builds on the Bonds page (sec-molecules-*).

Water is different than the other molecules; it is the solvent of life. All living chemistry requires the presence of water. What makes water so different? 
I will be comparing water with methane throughout this chapter. They have the same molecular weight, but very different properties. One burns spectacularly and the other extinquishes fires. One is a gas and the other a liquid.


:::{figure} images/spacX.webp
:label: fig-water-molecule-image-spacewater
:alt: Rocket liftoff
:width: 100%
**Methane as rocket fuel, water as fire suppressant.** There is no better example of the difference between methane and water than how they are used very differently in launching rockets. Here, a SpaceX booster is returning home atop a pillar of blazing methane fire. Take note of the water deluge system in use at the landing pad and all the water near which they chose to build. If there is a disaster, the fire won't spread. ([Source](#sec-images-water-spacewater)) 
:::



(sec-water-molecule-stability)=
### Stability of Water

% O–H bonds and electronegativity; bent geometry, lone pairs, dipole moment.
% Possible notebook: electrostatic potential of water.

When that first star went supernova and seeded space with the atoms of life, the gas cloud would have been rich in hydrogen, carbon and oxygen. In the high-energy environment of that cosmic blast we can expect that these elements would combine to form water and methane, and many other molecules. We don't see any methane floating around on the surface of the earth today, but we see water everywhere. Water is a stable molecule; everything is uphill from water.

You may recall from your previous experience in organic chemistry that the $\ce{O-H}$ [bonds of water](#fig-03-polarcovalentbonds) are stronger than the $\ce{C-H}$ [bonds of methane](#fig-03-covalentmethane). This is due to the polar nature of the bonds. Likewise a $\ce{C-O}$ bond is stronger than a $\ce{C-C}$ bond. In the presence of oxygen (and a spark), methane will combine with oxygen to make $\ce{H2O}$ and $\ce{CO2}$ in a highly exothermic reaction.

Water is already at that destination. The combination of $\ce{H2}$ and $\ce{O2}$ is very exothermic. It stands to reason that there is no way to oxidize water further; but there is! Water can combine with oxygen to make hydrogen peroxide. This is a very endothermic reaction and, if you should every be holding some pure hydrogen peroxide, you will find that it prefers to rearrange itself back to water and oxygen, usually in an explosion. 

:::{list-table} **Heats of reaction** for oxidation of methane and water in gas phase.
:label: tab-water-molecule-heatsofreaction
:align: center

* - **Reaction**
  - **∆H° (kJ/mol)**
* - $\ce{CH4 + 2O2 -> CO2 + 2H2O}$
  - $-802$
* - $\ce{2H2O + O2 -> 2H2O2}$
  - $+211$
:::

From the data in [](#tab-water-molecule-heatsofreaction), we see why methane burns in our oxygen atmosphere and water does not. In the [exploration of heats of reaction](#deeper-water-structure-heatsofreaction) below, you can review how these values can be calculated from standard data tables. Later in this book, we will be able to calculate the thermodynamic driving forces in the pathwasy of living chemistry. I hope you will take advantage of this first example.

::::{admonition} {sc}`Review: Heats of reaction`
:class: bhw-deeper dropdown
:label: deeper-water-structure-heatsofreaction

We can calculate the heat of a reaction (in gas-phase standard state: one atmosphere of pressure for all gasses, room temperature, yada, yada) using data from standard tables. One place to find such data is the National Institute for Standards and Technology's Chemistry Webbook {cite:p}`Burgess2025`. From this source, I have collected the thermodynamic parameters in [](#tab-water-molecule-thermodata). You will recall that the heat of formations, $\Delta H_f^\circ$, for an element in its standard state is zero. 
:::{list-table} **Gas-phase thermodynamic Data** for selected elements and molecules.
:label: tab-water-molecule-thermodata
:align: center

* - **Reaction**
  - ${\Delta H_f^\circ\;\text{ (kJ/mol)}}$
  - ${S^\circ\ \text{ (J/mol\; K)}}$
* - $\ce{H2O}$
  - $-241.8$
  - $188.8$
* - $\ce{CH4}$
  - $-74.6$
  - $188.7$
* - $\ce{CO2}$
  - $-393.5$
  - $213.8$
* - $\ce{H2O2}$
  - $-136.1$
  - $233.0$
* - $\ce{O2}$
  - $0$
  - $205.2$
* - $\ce{H2}$
  - $0$
  - $130.7$
:::
 The standard heat of combustion of methane is simply calculated as the total heat in the products minus the reactants.
 $$\Delta H_c^\circ = \sum{\Delta H_{products}^\circ} - \sum{\Delta H_{reactants}^\circ}$$
 For methane we inspect the reaction scheme from [](#tab-water-molecule-heatsofreaction) and see that we can total things up as so...
 \begin{align}
 \Delta H_c^\circ &= (-393.5 + 2\cdot(-241.8) ) - (-74.6 + 2\cdot 0) \\
 \Delta H_c^\circ &= -877.1 - (-74.6) \\
 \Delta H_c^\circ &= -802.5 \text{ kJ/mol}
 \end{align}

 [More calculations and data sources](#sec-water-molecule-thermochem-notebook) are detailed in a workbook.
::::

(sec-water-molecule-structure)=
### Structure and Bonding

Water is a small molecule with a mass of 18 AMU. I will be comparing the structure, chemistry and physical properties of water with methane, which is also a small molecule and has a mass of 16 AMU.

:::{figure} images/molecules1.png
:label: fig-water-molecule-image-watermethanelewis
:alt: Water and mwthane in Lewis structure
:width: 40%
**Water and methane.** They are similar in size and mass, but they couldn't be more different. {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
:::

Both are hydrides of 2nd-row elements, both have eight electrons in their valence shells. Methane is tetrahedral, as predicted by VSEPR theory. Each C–H bond is 1.087 Å in length, and all $\ce{H-C-H}$ bond angles are a perfect 109.45° {cite:p}`RusselD.JohnsonIII2022`. Water appears to be a bent molecule. The $\ce{O-H}$ bonds are slightly shorter, 0.958 Å long. The oxygen atom is smaller than carbon due to its higher nuclear charge pulling the electron shells closer to the nucleus. The $\ce{H-O-H}$ bond angle is also smaller. It is 104.47°. 

:::{admonition} {sc}`Review: The bond angle in water`
:label: sec--water-bond-angle-aside
:class: bhw-deeper dropdown
The $\ce{H-O-H}$ bond angle is 104.5°, while in methane it is 109.5°. Often this observation is handwaved as being due to the electron clouds of the lone pairs being more difuse that electron pairs in bonds and taking up more space in the tetrahedron. That is an effective and incorrect explanation. 

The truth is that hydrid atomic orbitals are fictional. We invoke them to simplify the construction of molecular orbitals. The $p$-atomic orbitals in oxygen are at 90° to each other and do not align with the bond angles of 109.5° or 104.5°, and so we use the $sp^3$ hybrid orbitals, which are mathematically derived from the $s$ and $p$ atomic orbitals to match the tetrahedral VSEPR structure that is observed. Sulfur is in the same column of the periodic table as oxygen and we see the $\ce{H-S-H}$ bond angle in hydrogen sulfide to be 92°. We don't need to use hybrid orbitals there. We use them when we need them. You can [review this topic from your general chemistry course in the textbook Chemistry: Atoms First](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-2-hybrid-atomic-orbitals).

Even though we use the $sp^3$ hybrid orbital model, it is not exactly correct when bond angles deviate from 109.5°. It's good enough for our purposes though and we can use the $sp^3$ as a qualitative guide with good results. The reason for this deviation from perfect tetrahedral geometry is that lone pairs are different than bonds. Lone-pair electrons have only one nucleus to which they are connected and so seek as much connection to that nucleus as possible. The best way to maximize connection is to cheat into the $s$ atomic orbital of oxygen. The $sp^3$ hybrid orbitals that represent the lone pairs could be said to be "more $s$" in character, compared to the $sp^3$ hybrid orbitals involved in the $\ce{O-H}$ bonds. There is only one $s$ orbital in the valence shell of oxygen and if more of it is involved in the lone pairs, then less of it is involved in the bonds. The bonds are, as a result, enriched in $p$ orbital characted and the bond angle moves from the perfectly tetrahedral value of 109.5° toward the angle of the $p$ orbitals, 90°. We observe the angle of 104.5° in water.

The argument above is an interpretation of [Bent's rule](https://en.wikipedia.org/wiki/Bent%27s_rule), which lays out a theory for understanding these deviations from the predictions of VSEPR theory. VSEPR is not a robus theory; it is a set of guidelines that explains experimental observations until it does not. After that we must turn to quantum mechanics. In between those two extremes are rules and caveats like Bent's rule. Rules of thumb are very useful tools, but we must always be ready to drop them when reality demands more. 



:::

In [](#fig-water-methane-compare-structure) are representations of water and methane in a "ball and stick" style. This shows the connectivity for the atoms and their relative positioning in 3D space. Spin them around and have a look.

::::{figure}
:label: fig-water-methane-compare-structure
:alt: Two linked interactive ball-and-stick models side by side, water on the left and methane on the right; rotating one rotates the other
:align: center
:width: 100%
:::{embed} #water-structure-compare-molecules
:remove-input: true
:::
**Water and methane side by side**. The structures of water (left) and methane (right), drawn at the same scale. Rotate the molecules with your pointer. See the code that made these models on [its notebook page](#water-structure-compare-molecules). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

The polar nature of water can be visualized by mapping the electrostatic potential (ESP) onto the van der Waals surface of the molecule. The VDW surface is approximated by creating a surface at a given value of electron density. Then an imaginary positive charge is traced over the surface and the energy calculated. Slightly positively-charged areas will have a higehr potential energy (like charges repel) and slightly negative areas will have a lower potential energy (opposites attract). In [](#fig-water-methane-compare-esp), I display water and methane with the ESP visualized. i am using the same colour scale in each. You can see thet water has a significant charge gradient along the $\ce{O-H}$ bonds, with the hydrogens being slightly positively charged and the oxygen, which is pulling the electrons in the bonds toward itself, is slightly negatively charged. Water is a polar molecule. Methane has very little charge difference along its bonds; it is a non-polar molecule.


::::{figure}
:label: fig-water-methane-compare-esp
:alt: Two linked interactive electrostatic potential surfaces side by side: water on the left, red over oxygen and blue over the hydrogens; methane on the right, pale all over; rotating one rotates the other
:align: center
:width: 100%
:::{embed} #water-structure-compare-esp
:remove-input: true
:::
**The electrostatic potentials of water and methane side by side**. Electron density surfaces of water (left) and methane (right), coloured by electrostatic potential on the same scale: red is negative and blue is positive. Water is strongly negative at the oxygen atom and positive at the hydrogen atoms; methane is non-polar. See the code that made these surfaces on [its notebook page](#water-structure-compare-esp). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

We will discuss the importance of polarity and its role in defining the chemical and physical properties of water later in this chapter.

### Electronic Structure

Methane has four electron pairs around the carbon atom; each pair is in one of the $\ce{C-H}$ bonds. VSEPR theory predicts that these domains of electrons will arrange themselves to be [as far apart as possible](#bhw-funfact-water-arthurcclarke). Water also has four pairs of electrons around the central oxygen; the two bonds and the two lone pairs. These will also want to be as far apart as possible. We can imagine this to be a pseudo-tetrahedral arrangement with the lone pairs as two corners of the tetrahedron. We observe the $\ce{H-O-H}$ bonds as being in a bent arrangement, but they are really two corners of an almost-tetrahedron. Did I say "almost"? It won't be a perfect tetrahdedron because lone pairs are different than bonds. The bond angle is observed to be smaller in water compared to methane. 

:::{admonition} {sc}`Are we still reviewing?`
:class: bhw-funfact dropdown
:label: bhw-funfact-water-arthurcclarke
VSEPR theory has been mentions a few times already in this chapter. You may recall [my little joke](#funfact-maw-bonds-AFAAP) about VSEPR in the previous chapter. You also may recall other topics from the [previous chapter](#sec-molecules-contents): bonds and polar bonds, hybrid orbitals, hydrogen bonds, and the list goes on. Do you feel a sense of *deja vue*? Not only have you seen these topics before during your previous studies, you have seen them before in this book and you will see them again.  

In fact, this chapter on water contains nothing new. I will argue that your existing knowledge about molecular structure and properties is going to serve you well in biochemistry and remind you about what you already know. We can never review our foundational knowledge enough. I hope that you will carry on and explore how everything that you already know about water explains why it is the medium for all living chemistry on Earth or anywhere else in the universe. That is just how unique and essential the properties of water are to living chemistry. 

For a vision of life that might exist without water, read [Arthur C. Clarke's short story, "Out of the Sun"](https://www.quotev.com/story/13834974/Out-of-the-Sun-by-Arthur-C-Clarke) (it's only 800 words). Clarke imagined a very different kind of life; and it tragically did not last long.
:::

Electronic structure of a tetrahedral arrangement can be modelled using $sp^3$ [hybrid atomic orbitals](#sec-molecules-hao). We have already see this approach applied to methane in [](#fig-03-methanemosfromhoas). Now compare that to the MO scheme for water presented in [](#fig-water-mos-rabbit). This diagram is not accurate; it is a model. It provides a simplified set of molecular orbitals that align with bonds and lone pairs. We can use computational methods to calculate localized molecular orbitals and these resemble the MOs in our simplified diagram. We don't need to get into it, but these local MOs can be derived from the actual MOs. Visualizations of localized bonding molecular orbitals are more informative when evaluating reactivity in molecules.


::::{figure} images/hybrid_orbitals_water.png
:label: fig-water-mos-rabbit
:alt: Rabbit ears model for molecular orbital system of water.
:align: center
:width: 80%
**Hybrid orbitals and molecular orbitals in water**. The four $sp^3$ atomic orbitals of tetrahedral oxygen and the two $s$ atomic orbitals of the two hydrogen atoms are shown. When combined along bonds we will have two bonding and two anti-bonding MOs and two unchanged $sp^3$ AOs that are the non-bonding lone pairs. This concept for the electronic structure of water is called the "rabbit ears" model. {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

The $sp^3$ orbitals for the lone pairs align with observed interactions of water with other molecules and we will explore this idea in more detail in this chapter. Consider how the calculate localized bonding MOs for water in [Figures {number}](#fig-water-methane-compare-boys-bonds) and [{number}](#fig-water-methane-compare-boys) align with the hand-waved diagram in [](#fig-water-mos-rabbit). Take note of the relative positioning of the localized orbital representing a lone pair in water. It is aligned with the overall tetrahedral arrangement of a $sp^3$ hybridized system.


::::{figure}
:label: fig-water-methane-compare-boys-bonds
:alt: Two linked interactive models side by side: on the left, water with the localized orbital of one O–H bond, a blue lobe surrounding the lower-left hydrogen and a small red lobe behind the oxygen; on the right, methane with the localized orbital of the matching C–H bond, drawn the same way; rotating one model rotates the other
:align: center
:width: 100%
:::{embed} #water-structure-compare-boys-bonds
:remove-input: true
:::
**An O–H bond of water and a C–H bond of methane**. Localized orbitals from the same calculations as [](#fig-water-methane-compare-boys), for the bond to the same hydrogen in each molecule: an O–H bond of water (left) and a C–H bond of methane (right). You can spin the images with your pointer. See the code that made these orbitals on [its notebook page](#water-structure-compare-boys-bonds). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::



::::{figure}
:label: fig-water-methane-compare-boys
:alt: Two linked interactive models side by side, seen from the side: on the left, water with one localized lone-pair orbital bulging out from the oxygen away from the hydrogens; on the right, methane with the localized orbital of one C–H bond pointing the same way and enclosing that hydrogen. Positive lobes are blue and small negative lobes are red; rotating one model rotates the other
:align: center
:width: 100%
:::{embed} #water-structure-compare-boys
:remove-input: true
:::
**A lone pair of water and a C–H bond of methane**. Localized orbitals from the same calculations as [](#fig-water-methane-compare-esp): one of the two lone pairs of water (left) and one of the four C–H bonds of methane (right), with the molecules in the same orientation. You can spin the images with your pointer. See the code that made these orbitals on [its notebook page](#water-structure-compare-boys). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::



:::{warning} {sc}`Danger: Hybrid orbitals do not exist`
:label: warning-water-methane-hybrid-orbitals
:class: dropdown
As explained previously, [hydrid atomic orbitals](#sec-molecules-hao) are calculated versions of the atomic orbitals that align with observed bond angles. They are not the set of true atomic orbital, but they are a more convenient set. The localized bonding molecular orbitals that one can construct using pairs of hybrid atomic orbitals are easier to interpret visually. Like VSEPR theory, hydrid orbitals work when they work. When they fail to predict observations, we can easily return to using the actual orbitals. 

VSEPR theory and the concept of hybrid orbitals ($sp$, $sp^2$ and $sp^3$) enable hand-waving arguments that are qualitatively accurate and often give better insight into structure and reactivity compared to the actual molecular orbital system. These tools are not reliable past the second row of the periodic table, but biochemistry stays very close to the surface of that table. You will find that we do not need to consider more sophisticated theory in 99% of examples in this course. 

I have stated already that I will use bad analogies throughout this book. VSEPR and hybrid atomic orbitals are some great examples of bad analogies that have proved themselves to be effective and useful in interpreting and teaching structure and reactivity. The depths will always be there for those of you who seek the truth, and you will find the gurus who can lead you when you are ready to take that dive.
:::

(sec-water-molecule-intermolecular)=
## Intermolecular Forces

Within any condensed group of molecules, like liquid water or liquid methane, there will exist forces between the molecules. There is a repulsion between the electrons that define the bonds and lone pairs in the molecules. Molecules will "bounce off" each other and the average distance that this occurs at defines what we call the Van der Waals surface of a molecule. But molecules in the liquid or solid state are also attracted to each other by a set of attractive forces.

:::{admonition} {sc}`Review: Intermolecular forces`
:class: bhw-deeper dropdown
You have seen all of this before, twice. You can [review intermolecular forces](https://openstax.org/books/chemistry-atoms-first-2e/pages/10-1-intermolecular-forces) from the point of view of general chemistry in [Chapter 10](https://openstax.org/books/chemistry-atoms-first-2e/pages/10-introduction) of “[Chemistry, Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.

You can also [review intermolecular forces](https://openstax.org/books/organic-chemistry/pages/2-12-noncovalent-interactions-between-molecules) from the point of view of organic chemistry in [Chapter 2](https://openstax.org/books/organic-chemistry/pages/2-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
:::

These forces are listed below.

(sec-water-intermolecular-listofforces)=
Dispersion forces
: Also known as Van der Waals interactions. This is a very weak force that exists between any molecules as they approach one another. It is the result of weak electrostatic attraction of the electrons in one molecule to the nuclei in another. 

Dipole interactions
: Electrostatic field interactions between polar molecules. Like a pair of magnets aligning north and south poles, we see molecules with dipoles align to maximize the favourable interactions of directional electric fields.

Ionic interactions
: monopolar electric fields of ions (such as chloride ions) can interact with dipoles of other molecules and the system will arrange to maximize favourable interactions.

Hydrogen bonds
: Note that we used the word "bond" here. This intramolecular interaction is by far the most important force between molecules in biochemistry. It is a significant force that developes between the oxygen atom in a water molecule and the $\ce{O-H}$ bond in another water molecule. 

All of these forces are important in considering the behaviour of molecules in water, and the nature of water itself. We will revisit each as we discuss the chemical and physical properties of water in this chapter.

There is one more very important "force" to introduce here: the hydrophobic effect.

The hydrophobic effect
: This is not an intermolecular force; it is a statistical effect. We will discuss this in more detail soon. As we will see, the hydrophobic effect is driven by the material nature of water. This effect is perhaps the most important driver of protein folding, and proteins are the central molecules in living chemistry. This is another reason why I believe that we will never find living chemistry outside of water. 

(sec-water-molecule-comparewater)=
### Comparing Water and Methane

Water has a molecular weight of 18&nbsp;g/mol; methane is 18&nbsp;g/mol. Both are small molecules. We might predict that they would have similar bulk properties but we know that they are very different. 

:::{list-table} **Physical properties of water and methane**. Melting and boiling points are at 1 atm, and heats of vaporization are at the boiling point. Liquid water is at 25 °C. Liquid methane is at its boiling point, because it is a gas at 25 °C.
:label: tab-water-methane-properties
:align: center

* - **Property**
  - **Water,** $\ce{H2O}$
  - **Methane,** $\ce{CH4}$
* - Molar mass (g/mol)
  - $18.02$
  - $16.04$
* - Melting point (°C)
  - $0.0$
  - $-182.5$
* - Boiling point (°C)
  - $100.0$
  - $-161.5$
* - Heat of fusion (kJ/mol)
  - $6.01$
  - $0.94$
* - Heat of vaporization (kJ/mol)
  - $40.7$
  - $8.2$
* - Density of the liquid (g/mL)
  - $1.00$
  - $0.42$
* - Dipole moment (D)
  - $1.85$
  - $0$
* - Dielectric constant of the liquid
  - $78$
  - $1.7$
:::


 The large differences in melting point and boiling point indcicate that, despite the similar mass and size, methane is very different than water. The reason for this observation is the difference in the intermolcular forces available.

 Methane has a very low melting and boiling point. The forces between methane molecules are very weak and it is a gas in the standard state (1 atm, 25°C). The forces between water molecules are much stronger; its boiling point is 260°C higher than for methane. The intermolecular forces also hold water molecules closer together as evidenced by the much higher density of water compared to methane in the liquid state.

 Let us catalog the contributions of the forces [listed above](#sec-water-intermolecular-listofforces).

 Dispersion forces
: All molecules will have dispersion forces between them. Both water and methane have similar sizes and so have similar attraction due to dispersion. Dispersion forces are weak. This is the only intramolecular force present in methane and we see that methane is a gas and water is a liquid in the standard state.

Dipole interactions
: Methane is not polar, and water is very polar. We see that water has a dipole moment of 1.85&nbsp;debye and methane has no dipole moment. Methane is symmetrical and any slight diploes in the four bonds cancel perfectly. Water is a "bent" molecule and the two dipolar bonds row in the same direction and add up to the net dipole value. 

    The dipole-dipole interactions in water will hold the molecules near each other with the preferred orientation aligning the dipoles so as to minimize the overall electric field. Within water, this sea of dipoles creates a medium with a high dielectric constant. This is the ability of a material to oppose charges within it. Any charges that appears in water (e.g. a sodium ion and a chloride ion) will be quenched by water aligning its dipole moments to negate those charges. Ions in water do not experience the same interactive forces as they would in a non-polar medium. 

Ionic interactions
: Ionic forces between charged or partially charged groups can stabilize interactions. The hydrogen atoms of water have a partial positive charge and the oxygens atoms are neagtively charged to match. These charegs can experience electrostatic attraction that will align the hydrogen atoms of water molecules toward the oxygen atoms of others.

Hydrogen bonds
: Explaining a boiling point difference of 260°C between methane and water requires discussing something more than weak electrostatic forces. The strongest intramolecular force between water molecules is the hydrogen bond. We will analyze hydrogens bonds in water in the [next section](#sec-water-molecule-hbond).


::::{admonition} {sc}`Review: Distances between molecules in a crystal`
:class: bhw-deeper
:label: aside-water-intramolecular-density
:class: dropdown

I stated above that water molecules must be closer together in liquid water compared to liquid methane. The densities of liquid water is more than twice that of liquid methane. this difference cannot be rationalized by the small difference in molecular weight.

What is the spacing between water and methane molecules in the liquid state? I could not find experimental evidence in five minutes of searching, but I quickly came across lots of data for the solid state. Distances between atoms in crystals are easily measured by x-ray diffraction.

For methane, I came across of recent paper that analyzed the crystal stryctures of solid methane and nitrogen {cite:p}`Maynard-Casely2020`. In a graph expressing the volume occupied by the methane unit cell at various temperatures within the face-centered cubic crystal lattice, I took the value of 210&nbsp;Å{sup}`3`. That means that each side of the cubic unit cell is 5.94&nbsp;Å. In a face-centered arrangement, There is a molecule of methane at each corner of the cube and in the center of each square face. that means that the sitance between carbon atoms in a methane crystal is half the diagonal of a square face. We can use the Pythagorean theorem to determine that value.
\begin{align}
a^2 + a^2 &= c^2 \\
2(5.94^2) &= c^2 \\
8.40 &= c
\end{align}
So the diagonal is 8.40&nbsp;Å and the spacing between the carbon atoms (the center of each metahn molecule) is 4.20&nbsp;Å.

We can perform a quick sanity check on this data. There would be a total of four methane molecules in a face-centered cubic unit cell. We have the vulme of the cell and the mass within it. Can we obtain the density?
\begin{align}
d &= \frac{\text{mass}}{\text{volume}} \\
d &= \frac{4\;\text{molecules}\times 16\;\text{g/mol}\times \frac{1 mol}{6.022\times 10^{23}\;\text{molecules}}}{210\;\AA^3 \times \left(\frac{10^{-8}\;\text{cm}}{1\;\AA} \right)^3}\\
d &= 0.51\;\text{g/cm}^3
\end{align}

The CRC handbook reports the density of liquid methane to be 0.42&nbsp;g/cm{sup}`3`. I would expect that solid methane is denser, so it appears that the data for the unit cell was reasonable. 

All of these calculations can be found in your textbook from general chemistry. See [Chapter 10.6](https://openstax.org/books/chemistry-atoms-first-2e/pages/10-6-lattice-structures-in-crystalline-solids) of  “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.

We have calculated a value for the spacing between the center of each methane molecule in a solid crystal calculated to be about 4.2 Å. The value for the distance between oxygen atoms in ice is much more readily available, and I will use the [value reported on Wikipedia](https://en.wikipedia.org/wiki/Phases_of_ice) of 2.75 Å. The bond length to the hydrogen atoms is very similar in both methane and water. The lone pairs of water are smaller than the electron cloude associated with a bonded atom, but the difference in spacing seems to be too large to explain by that fact alone. Could stronger intramolecular forces be pulling water molecules a little closer together than their van der Waals surfaces would be expected to allow?

:::{admonition} {sc}`Was that too much?`
:class:bhw-funfact
Calculating parameters from crystal data is not a part of this course, but it is a skill you may recall from your general chemistry. Crystallography is a major part of experimental biochemistry and we will see how the detailed structures of proteins can be determined using data from X-ray crystallography. We won't spend much time on the methodology of crystallography in this course, and will take the data sets as gospel. We shouldn't. If you ever take graduate-level courses in protein crystallography you will learn that the data sets are noisy. Sometimes, they must be "interpreted" by biochemists using their lifetime of experience to peer through the fog. Always know that when someone says "the answer is ${5}$", they may have left off the fact that the answer is $5\pm 6$". 
:::
::::

(sec-water-molecule-hbond)=
## The Hydrogen Bond

It's a result of the large dipole moment and uneven electron sharing in bonds between hydrogen and electronegative second-row elements: oxygen, nitrogen and fluorine. The dipoles will align but there is also a weak donation of electron density from the non-bonding molecular orbital for the lone pair on the electronegative atom and the empty antibonding MO for the bond to a hydrogen atom on the other molecule. Relaxing the high electron density on the electronegative atom will lower the energy of the system {cite:p}`Herschlag2018`. 

There are two major drivers of the hydrogen bond: electrostatic forces and charge-transfer stabilization.

:::{figure} images/water-forces.png
:label: fig-water-hbonds-forces
:width: 400px
:alt: The important intramolecular forces in liquid water
**Attractive forces between water molecules**. Dipole-dipole, electrostaic attraction, and hydrogen bonds provide the intermolecular interactions that hold liquid water together at room temperature. {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
:::

A hydrogen bond is defined as a relatively strong, directional attraction between a hydrogen atom covalently attached to a very electronegative "donor" atom—usually nitrogen (N) or oxygen (O) and a lone pair of electrons on another electronegative "acceptor" atom. Most of the energy that creates a hydrogen bond is derived from opposite-charge attraction (electrostatic interaction) but a significant portion is derived from a weak electron sharing interaction that helps relax the charge difference across the hydrogen bond. So, hydrogen bonds can be said to have a slight covalent character. There has been decades of arguments about the exact nature of the hydrogen bond {cite:p}`Scheiner2019, Huggins1971`. 

A hydrogen bond donor is the $\ce{X-H}$ bond and the hydrogen bond acceptor is the electronegative atom and its lone pair. Remember, the donor has the hydrogen.

The electrostatic contribution is due to the polar hydrogen bond donor and acceptor aligning their partial charges so as to put opposite charges next to each other. The charge-transfer interaction is best explained using molecular orbital theory. In [](#fig-water-hbonds-MOs), I will present the MOs using the local MOs constructed from pairs of $sp^3$ HAOs. We can imagine that, after the electrstatic attraction pulls a slightly positively charged hydrogen close to a sightly negatively charged oxygen atom on an adjacent water, th molecules could interact further if they pulled in a little closer so that the filled NBO of the lone pair of one water interacted with the vacant anti-bonding MO of the bond in the other water. When two orbitals interact we het two new orbitals. One is lowered and the other raised in energy. In this case, the interaction is weak. The hydrogen bond is much longer than a covalent bond and the orbitals are at a greater distance than in bonding interactions. The energy difference between the orbitals is also large. Nevertheless, the weak interaction does lower and raise the NBO and the antibonding MO of the two water molecules. The NBO is filled and the lowering of that energy level provides a real lowering of the overall electronic energy of the system.

:::{figure} images/H-bondingMOs.png
:label: fig-water-hbonds-MOs
:width: 500px
:alt: Molecular orbital interactions in hydrogen bonds
**Molecular orbital interactions in hydrogen bonds**. Weak donation of electron density from the non-bonding MO of one water (a lone pair of electrons) into the anti-bonding MO for the $\ce{O-H}$ bond of the other will lower the energy of the system slightly. {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
:::

If we push the water molecules together so that the orbitals in [](#fig-water-hbonds-MOs) interact, we might ask about the electrons in the filled bonding MO for that $\ce{O-H}$ bond. That MO of the hydrogen bond donor will also be interacting with the NBO of the lone pair of the acceptor. Yes, the interaction between two filled orbitals will have a destabilizing effect. Repulsion between filled orbitals is the reason for the preferred van der Waals distance we see between molecules. When the distance between water molecules is shortened slightly, we observe that the stabilizing interaction is greater than the destabilizing electron repulsion. The lone pair NBO is smaller and has greater electron density than the bonding MO of the donor $\ce{O-H}$ bond. So interacting with the empty anti-bonding MO will have more stabilizing effect than the destabilizing interaction of the filled bonding MO. The hydrogen bond cannot be pushed any closer, however. The small stabilizing interaction will be overwhelmed by the respulsion bewteen collection of electrons in both molecules. 

Does this charge-transfer effect indicate a covalent component to the hydrogen bond? Some say yes, some say no. It really depends on what definition you use to define covalency. We will not explore those arguments. Examine [](#fig-water-hbonds-MOs) again. The overalp between the two MOs is weak. The combined MOs will more closely resemble the contributing MO that is nearer in energy. In this case, the stabilizing MO will look almost exactly like the original lone pair NBO. So it is not a covalent ineraction, but there is a weakly stabilizing combination of a filled NBO and an empty MO that results in a sharing of electron density from one molecule to the other. 

### Exploring the Hydrogen Bond

With the definitions of the hydrogen bond in mind, we can state a few predictions and ask some questions.

1. **Covalent bond vs hydrogen bond**. The energy of hydrogen bond between two water molecules will be significant, but will be much, much weaker than a covalent bond. Its length should be much longer. I also expect that the slight electron donation into the antibonding MO for the $\ce{O-H}$ bond of the acceptor will slightly weaken and lengthen that bond.
    - What evidence is there for the bond angles in hydrogen bonding?
    - What evidence is there for the bond lengths?
2. **A flexible connection?**. The anti-bonding MO and the filled NBO will have more interaction if they are aligned along a mutual axis of symmetry. I expect that hydrogen bonds will be strongest when the $\ce{H\bond{...}O-H}$ bond angle is straight (180°).
    - What evidence is there for the bond angle? How flexible is that bond angle?
    - The $\ce{H\bond{...}O-H}$ bond angle can be straight even as the donor moves over the surface of the acceptor. Is there evidence for the bond aligning with the lone pairs? 
3. **Cooperation in connection**. When a hydrogen bond connects, the electron density of the hydrogen bond acceptor is shared into the hydrogen bond donor. This would seem to indicate that the other hydrogen on the acceptor would have a larger positive charge and the tha oxygen atom of the donor would likewise become more negative. While we relax the charge gradient at the hydrogen bond, we increase it elsewhere in the dimer. Subsequent hydrogen bonds to this dimer would therefore be stronger. 
    - Can we find evidence that hydrogen bonding in water is a cooperative system and that chains of hydrogen bonds are stronger than separated hydrogen bonds?

We can explore these ideas using data sets from the literature and using computational models for hydrogen bonding. 

### Covalent or Not?

We can investigate that first question by using computational chemistry. First let us calculate an optimized structure for a pair of water molecules connected by a hydrogen bond. the result is shown in [](#fig-water-hbond-optimized1). You can perform the calculations yourself using the *Python* notebooks for this exploration. So, you don't have to take my word for it. 

::::{figure}
:label: fig-water-hbond-optimized1
:alt: A water dimer with the structure optimized
:align: center
:width: 100%
:::{embed} #water-dimer-show-molecule
:remove-input: true
:::
**A pair of water molecules with a hydrogen bond.** Two water molecules joined by a hydrogen bond (dashed line), optimized in the gas phase at the MP2/aug-cc-pVDZ level of theory. The donor is on the left and the acceptor is on the right. Drag to rotate the molecules. See the code on [its notebook page](#water-dimer-show-molecule). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

#### Bond lengths

The distance between the donor hydrogen and the acceptor oxygen is one way to measure the length of a hydrogen bond. The value in this calculation was found to be 


(sec-water-material)=
## Water as a Material

% Many molecules together: the hydrogen-bond network and the bulk
% properties that make water the medium of life. Previews the Materials part.

(sec-water-material-liquid)=
### From Molecule to Liquid

% The short-lived hydrogen-bond network; ice compared with liquid water;
% the density anomaly.

TODO

(sec-water-material-properties)=
### Bulk Properties and Life

% Heat capacity, heat of vaporization, surface tension and cohesion,
% dielectric constant and charge screening.

TODO

(sec-water-material-solvent)=
### Water as a Solvent

% Hydration shells; hydrophilic and hydrophobic; the hydrophobic effect as
% an entropy story (back to Equilibrium: Entropy and Free Energy), setting up
% membranes and protein folding.

TODO

(sec-water-material-bound)=
### Water in Tight Spots

% Bound and structural water in proteins and DNA; water channels.

TODO

(sec-water-participant)=
## Water as a Participant

% Water in reactions: as acid and base, as reactant, as product, and in
% redox. Applies the Reactions, Equilibrium and Kinetics pages to one molecule.

(sec-water-amphoteric)=
### Acid and Base in One Molecule

% Amphoteric water: H2O/OH- and H3O+/H2O conjugate pairs. Water as a
% nucleophile (lone pairs) and as a proton donor.

TODO

(sec-water-plan-mechanism)=
### Our First Mechanism

% Autoionization of water: one water acts as a base, another as an acid.
% Sets up arrow-pushing for later chapters; revisited in sec-water-participant-autoion.

TODO

(sec-water-participant-autoion)=
### Autoionization and pH

% The equilibrium constant K_w, pH, what "neutral" means (and its temperature
% dependence). Grotthuss proton hopping. Returns to Our First Mechanism.

TODO

(sec-water-participant-acidbase)=
### Water as Acid and Base Toward Other Molecules

% pKa, Henderson–Hasselbalch, buffers (phosphate, bicarbonate in blood);
% functional-group pKa values needed for amino acids. Possible notebook:
% titration curves.

TODO

(sec-water-participant-hydrolysis)=
### Water as a Reactant: Hydrolysis

% Esters, amides (peptides), glycosidic bonds, phosphoanhydrides (ATP).
% Favourable but often slow: back to Kinetics, and why enzymes exist.

TODO

(sec-water-participant-condensation)=
### Water as a Product: Condensation

% Making peptide, glycosidic and phosphodiester bonds; how cells pay for
% condensation in water.

TODO

(sec-water-participant-redox)=
### Water in Redox

% Oxidation of water in photosynthesis (O2 evolved); reduction of O2 to water
% in respiration. Details come in the Machinery part.

TODO

(sec-water-summary)=
## Summary and Connections

% A table of water's three roles (molecule, material, participant) with
% forward links to the chapters where each matters.

TODO

(sec-water-activities)=
## Activities

TODO

(sec-water-res)=
## Resources

(sec-water-res-bib)=
### Bibliography

% The annotated reading list, grouped by topic (the `keywords` field in
% bibliography/water.bib). Write each annotation here, after the citation.

**Data**

Thermodynamic data used in this chapter was obtained from the NIST Chemistry Webbook.

- Burgess, D. R. (2025). Thermochemical Data. In P. J. Linstrom & W. G. Mallard (Eds.), *NIST Chemistry WebBook, NIST Standard Reference Database Number 69.* National Institute of Standards and Technology. [10.18434/T4D303](https://hdl.handle.net/10.18434/T4D303)

Structural data was taken from the NIST Computational Chemistry Comparison and Benchmark DataBase.

- Johnson III, R.F., (2022). *Computational Chemistry Comparison and Benchmark DataBase, NIST Standard Reference Database Number 101: Release 22*. National Institute of Standards and Technology. [10.18434/T47C7Z](https://hdl.handle.net/10.18434/T47C7Z)

**Science Fiction**

I pointed the reader to a classic science fiction story, "Out of the Sun", written by Arthur C. Clarke in 1958. In this story, researchers observing the planet Mercury see a doomed electricity-based life form travelling within a coronal mass ejection from the sun. [The link that I sent you to](https://www.quotev.com/story/13834974/Out-of-the-Sun-by-Arthur-C-Clarke) presents the whole short story. I don't think they have permission to use that copyright-protected work. Is it ethical to link to that site? I claim fair dealing for educational purposes.


::::{div}
:class: bhw-wrap
:::{image} images/Ifcover.png
:class: bhw-right-image
:width: 150px
:alt: Cover of the February 1958 issue of If magazine
:::

- Clark, A.C. (1958), Out of the Sun, *If (magazine)*, *8(2)* Quinn, J.L. (Ed). Quinn Publishing Co. Inc., Buffalo, NY. Out of print.

The story was first published in *If* magazine and subsequently collected in *The Other Side of the Sky*, Harcourt, Brace & Co., 1958. I first read it when I picked up a later compilation, *The Nine Billion Names of God*, Signet/New American Library, 1974 at a used bookstore. I also recommend reading "The Star", another short story by the same author, for no other reason than its wicked surprise ending.
::::

You can read the [scanned pages of the February 1958 issue of *If*](https://s3.us-west-1.wasabisys.com/luminist/SF/IF/IF_1958_02.pdf) and access [other issues of *If*](https://www.luminist.org/archives/SF/IF.htm) at [the Luminist Archive](https://www.luminist.org/archives/). That website is run by some kind of drug cult that calls itself "Church of Gnostic Luminism." They are not really respecting copyright but are claiming, somewhat dubiously, the right to distribute scanned copies of old science fiction magazines and comic books under the fair use doctrine. I'll accept that. I love the internet.

The February 1958 issue of *If* also contains Isaac Asimov's "The Feeling of Power", the greatest short story in the history of science fiction, in my opinion.

**Textbook Review**

In this chapter there were references to the following chapters or sections of textbooks that are recommended as resources for reviewing essential foundational topics.

- The nature of polar covalent bonds are presented in [Chapter 4 of Chemistry: Atoms First](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-introduction), available freely from OpenStax.

- Theories of bonding were presented from [Chapter 5 of Chemistry: Atoms First](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-introduction), available freely from OpenStax. 

**Web Resources**

- [Bent's rule](https://en.wikipedia.org/wiki/Bent%27s_rule) was mentioned in the discussion for the structure of water. I referenced a page in Wikipedia, which gives an excellent overview of that topic.

**Hydrogen bonds in Water**

In our discussion of the nature of water we reviewed the hydrogen bond between water molecules and the following reference was given.

- Herschlag, D., & Pinney, M. M. (2018). Hydrogen Bonds: Simple after All? *Biochemistry*, *57*(24), 3338–3352. [10.1021/acs.biochem.8b00217](https://hdl.handle.net/10.1021/acs.biochem.8b00217). Open access.

The story of our understanding, and current controversies, in the exact nature of hydrogen bonding could fill more than one book. If you are interested in reading further, below are a few places to start.

- Scheiner, S. (2019). Forty Years of Progress in the Study of the Hydrogen Bond. *Struct. Chem.*, *30*(4), 1119–1128. [10.1007/s11224-019-01357-2](https://hdl.handle.net/10.1007/s11224-019-01357-2). Subscription access.
- Huggins, M. L. (1971). 50 Years of Hydrogen Bond Theory. *Angew. Chemie Int. Ed. Eng.*, *10*(3), 147–152. [10.1002/anie.197101471](https://hdl.handle.net/10.1002/anie.197101471). Inter-library loan.

**Space chemistry**

Biochemistry will take your mind to amazing places. In a discussion of the distance between molecules in water and methane, I used data from a paper discussing the structures of solid methane and nitrogen and related this information to geological features observed on the dwarf planet Pluto and its moon Chiron. In the introduction of the paper, the authors note that solid water on Pluto is hard as rock and makes up maintain ranges, while solid methane and nitrogen, having weaker intramolecular forces, flows like glaciers do here on our warm planet Earth.

- Maynard-Casely, H. E., Hester, J. R., & Brand, H. E. A. (2020). Re-examining the crystal structure behaviour of nitrogen and methane. *IUCrJ*, *7*(Pt 5), 844–851. [10.1107/S2052252520007460](https://hdl.handle.net/10.1107/S2052252520007460). Open access.

[notebook](notebooks/thermochemistry.ipynb)