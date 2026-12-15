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

Water is different than the other molecules; it is the solvent of life. All living chemistry requires the presence of water. What makes water so different? In [](#fig-water-structure-interactive) is a representation of water in a "ball and stick" style. This show the connectivity fo the atoms.

::::{figure}
:label: fig-water-structure-interactive
:alt: Interactive ball-and-stick model of a water molecule, an oxygen atom bonded to two hydrogen atoms in a bent shape
:align: center
:width: 70%
:::{embed} #water-structure-show-molecule
:remove-input: true
:::
**The structure of water**. The bent structure of a water molecule. In this optimized structure, the O–H bonds are 0.969 Å long and the H–O–H angle is 103.6°, close to the experimental values of 0.958 Å and 104.5°. Drag to rotate the molecule. See the code that made this structure on [its notebook page](#sec-water-molecule-structure-notebook). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::



I will be comparing water with methane throughout this chapter. They have the same molecular weight, but very different properties. One burns spectacularly and the other extinquishes fires. One is a gas and the other a liquid.


:::{figure} images/spacX.webp
:label: sec-water-molecule-image-spacewater
:alt: Rocket liftoff
:width: 100%
**Methane as rocket fuel, water as fire suppressant.** There is no better example of the difference between methane and water than how they are used very differently in launching rockets. Here a spaceX booster is returning home blazing methane fire. Take note of the water deluge system in use at the landing pad and all the water that they chose to build near. If there is a disaster, the fire won't spread. ([Source](#sec-images-water-spacewater)) 
:::



(sec-water-molecule-structure)=
### Structure and Bonding

% O–H bonds and electronegativity; bent geometry, lone pairs, dipole moment.
% Possible notebook: electrostatic potential of water.

TODO


::::{figure}
:label: fig-water-esp-interactive
:alt: Interactive model of a water molecule inside its electron density surface, coloured by electrostatic potential: red over the oxygen atom and its lone pairs, blue over the two hydrogen atoms
:align: center
:width: 70%
:::{embed} #water-structure-show-esp
:remove-input: true
:::
**The electrostatic potential of water**. A surface of constant electron density (0.002 e/bohr³) around water, coloured by the electrostatic potential from the same B3LYP/6-31G* calculation as [](#fig-water-structure-interactive). Red regions are negative (electron-rich, over the oxygen lone pairs) and blue regions are positive (electron-poor, over the hydrogen atoms). Drag to rotate the molecule. See the code that made this surface on [its notebook page](#water-structure-show-esp). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

::::{figure}
:label: fig-water-methane-esp-interactive
:alt: Interactive model of a methane molecule inside its electron density surface, coloured by electrostatic potential: pale and nearly white all over, with only a faint blue tint
:align: center
:width: 70%
:::{embed} #water-structure-methane-show-esp
:remove-input: true
:::
**The electrostatic potential of methane**. The same kind of surface as [](#fig-water-esp-interactive), for methane, on the same colour scale. Methane is pale all over: carbon and hydrogen have similar electronegativities, and the small bond dipoles cancel in the symmetric tetrahedron. Drag to rotate the molecule. See the code that made this surface on [its notebook page](#water-structure-methane-show-esp). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

::::{figure}
:label: fig-water-methane-compare-structure
:alt: Two linked interactive ball-and-stick models side by side, water on the left and methane on the right; rotating one rotates the other
:align: center
:width: 100%
:::{embed} #water-structure-compare-molecules
:remove-input: true
:::
**Water and methane side by side**. The optimized structures of water (left) and methane (right), drawn at the same scale. The two panels are linked: drag either molecule and the other turns with it. See the code that made these models on [its notebook page](#water-structure-compare-molecules). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

::::{figure}
:label: fig-water-methane-compare-esp
:alt: Two linked interactive electrostatic potential surfaces side by side: water on the left, red over oxygen and blue over the hydrogens; methane on the right, pale all over; rotating one rotates the other
:align: center
:width: 100%
:::{embed} #water-structure-compare-esp
:remove-input: true
:::
**The electrostatic potentials of water and methane side by side**. Electron density surfaces of water (left) and methane (right), coloured by electrostatic potential on the same scale: red is negative and blue is positive. Water has a strongly negative face and positive hydrogens; methane has neither. The two panels are linked: drag either molecule and the other turns with it. See the code that made these surfaces on [its notebook page](#water-structure-compare-esp). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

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

**Topic group**

- @Pitzer1984 --- TODO: annotation.

% ---- PDF only: everything after this is lettered as an appendix (A, B, ...).
% Keep this block at the very end of the LAST main-matter chapter. Invisible on the web.
```{raw:latex}
\appendix
```
