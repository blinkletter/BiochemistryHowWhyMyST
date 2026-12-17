---
title: Water
subtitle: The Most Important Molecule
short_title: Water TBA
label: ch-water
numbering:
  title:
    offset: 0
  figure:
    start: 1
    enumerator: "4.%s"
  table:
    start: 1
    enumerator: "4.%s"
  equation:
    start: 1
    enumerator: "4.%s"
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
  - ${\Delta H_f^\circ\;\rm{ (kJ/mol)}}$
  - ${S^\circ\ \rm{ (J/mol\; K)}}$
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
 \Delta H_c^\circ &= -802.5 \rm{ kJ/mol}
 \end{align}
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

Both are hydrides of 2nd-row elements, both have eight electrons in their valence shells. Methane is tetrahedral, as predicted by VSEPR theory. Each C–H bond is 1.087 Å in length, and all H–C–H bond angles are a perfect 109.45° {cite:p}`RusselD.JohnsonIII2022`. Water appears to be a bent molecule. The O—H bonds are slightly shorter, 0.958 Å long. The oxygen atom is smaller than carbon due to its higher nuclear charge pulling the electron shells closer to the nucleus. The H—O—H bond angle is also smaller. It is 104.47°. 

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

The polar nature of water can be visualized by mapping the electrostatic potential (ESP) onto the van der Waals surface of the molecule. The VDW surface is approximated by creating a surface at a given value of electron density. Then an imaginary positive charge is traced over the surface and the energy calculated. Slightly positively-charged areas will have a higehr potential energy (like charges repel) and slightly negative areas will have a lower potential energy (opposites attract). In [](#fig-water-methane-compare-esp), I display water and methane with the ESP visualized. i am using the same colour scale in each. You can see thet water has a significant charge gradient along the O—H bonds, with the hydrogens being slightly positively charged and the oxygen, which is pulling the electrons in the bonds toward itself, is slightly negatively charged. Water is a polar molecule. Methane has very little charge difference along its bonds; it is a non-polar molecule.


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

We will discuss the importance of polarity and its role in defining the cehmical and physical properties of water later in this chapter.

### Electronic Structure

Methane has four electron pairs around the carbon atom; each pair is in one of the C—H bonds. VSEPR theory predicts that these donains of electrons will arrange themselves to be as far apart as possible. 

:::{admonition} {sc}`Are we still reviewing?`
:class: bhw-funfact dropdown
:label: bhw-funfact-water-arthurcclarke
You may recall [my little joke](#funfact-maw-bonds-AFAAP) about VSEPR in the previous chapter. Many of the subjecs discussed in this chapter are reviewed in that chapter as well: bonds and polar bonds, hybrid orbitals, hydrogen bonds, and the list goes on. Do you feel a sense of *deja vue*? Not only have you seen these topics before during your previous studies, you have seen them in the [previous chapter](#sec-molecules-contents) in which we reviewed many concepts from general chemistry and organic chemistry. 

 This chapter on water contains nothing new, except where I argue repeatedly that your existing knowledge about molecular structure and properties is going to serve you well in biochemistry. However, we can never review our foundational knowledge enough. So I hope that you will carry on and explore with me how everything that you already know about water explains why it is the medium for all living chemistry on Earth. I will go so far as to add anywhere else; that is just how unique and essential the properties of water are to the version of living chemistry on this planet and any other place in the universe that I can imagine. Read [Arthur C. Clarke's short story, "Out of the Sun"](https://www.quotev.com/story/13834974/Out-of-the-Sun-by-Arthur-C-Clarke) for a vision of life that might exist without water. That author imagined a very different kind of life; and it tragically did not last long.

:::


::::{figure}
:label: fig-water-methane-compare-boys
:alt: Two linked interactive models side by side, seen from the side: on the left, water with one localized lone-pair orbital bulging out from the oxygen away from the hydrogens; on the right, methane with the localized orbital of one C–H bond pointing the same way and enclosing that hydrogen. Positive lobes are blue and small negative lobes are red; rotating one model rotates the other
:align: center
:width: 100%
:::{embed} #water-structure-compare-boys
:remove-input: true
:::
**A lone pair of water and a C–H bond of methane**. Boys-localized orbitals from the same B3LYP/6-31G* calculations as [](#fig-water-methane-compare-esp): one of the two lone pairs of water (left) and one of the four C–H bonds of methane (right), with the molecules in the same orientation. The positive lobe of each orbital is blue and the small negative lobe is red. The lone pair occupies the same region of space as the C–H bond, but has no hydrogen nucleus at its end. The two panels are linked: drag either molecule and the other turns with it. See the code that made these orbitals on [its notebook page](#water-structure-compare-boys). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

::::{figure}
:label: fig-water-methane-compare-boys-bonds
:alt: Two linked interactive models side by side: on the left, water with the localized orbital of one O–H bond, a blue lobe surrounding the lower-left hydrogen and a small red lobe behind the oxygen; on the right, methane with the localized orbital of the matching C–H bond, drawn the same way; rotating one model rotates the other
:align: center
:width: 100%
:::{embed} #water-structure-compare-boys-bonds
:remove-input: true
:::
**An O–H bond of water and a C–H bond of methane**. Boys-localized bond orbitals from the same calculations as [](#fig-water-methane-compare-boys), for the bond to the same hydrogen in each molecule: an O–H bond of water (left) and a C–H bond of methane (right). The positive lobe of each orbital is blue and the small negative lobe is red. The centre of the C–H bond orbital is about two-thirds of the way from the carbon to the hydrogen; the centre of the O–H bond orbital is only a little past halfway from the oxygen, because the more electronegative oxygen pulls the bonding electrons towards itself. The two panels are linked: drag either molecule and the other turns with it. See the code that made these orbitals on [its notebook page](#water-structure-compare-boys-bonds). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

(sec-water-molecule-hbond)=
### The Hydrogen Bond

% Donor and acceptor roles (water is both, twice each); strength and
% directionality compared with covalent and van der Waals interactions.

TODO

(sec-water-molecule-amphoteric)=
### Acid and Base in One Molecule

% Amphoteric water: H2O/OH- and H3O+/H2O conjugate pairs. Water as a
% nucleophile (lone pairs) and as a proton donor.

TODO

(sec-water-plan-mechanism)=
### Our First Mechanism

% Autoionization of water: one water acts as a base, another as an acid.
% Sets up arrow-pushing for later chapters; revisited in sec-water-participant-autoion.

TODO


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

I pointed the reader to a classic science fiction story, "Out of the Sun", written by Arthur C. Clarke in 1953. In this story, reserachers observing the planet Mercury observe a doomed electricity-based life form travelling from the sun within a coronal mass ejection as it hurtles toward the planet. TLDR: it dies and the narrator is sad. [The link that I sent you](https://www.quotev.com/story/13834974/Out-of-the-Sun-by-Arthur-C-Clarke) to presents the whole short story. I don't think they have permission to use that copyright-protected work. Is it ethical to link to that site? I claim fair dealing for educational purposes.

- Clark, A.C. (1958), Out of the Sun, *If (magazine)*, *8(2)* Quinn, J.L. (Ed). 

The story was first published in If magazine and subsequently collected in *The Other Side of the Sky*, Harcourt, Brace & Co., 1958. I first read it when I picked up a later compilation, *The Nine Billion Names of God*, Signet/New American Library, 1974 at a used book store. 


% ---- PDF only: everything after this is lettered as an appendix (A, B, ...).
% Keep this block at the very end of the LAST main-matter chapter. Invisible on the web.
```{raw:latex}
\appendix
```

[notebook](notebooks/thermochemistry.ipynb)