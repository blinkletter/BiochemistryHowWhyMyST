---
title: "Bonds and Lewis Structure"
label: sec-molecules-bonds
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
% Images : chapters/molecules/images/
% Labels : sec-molecules-*  fig-molecules-*  tab-molecules-*  eq-molecules-*
% A section page of chapter 3: the page title is the \section, `##` headings
% are its \subsections. Figure/table/equation numbers continue from the
% previous page; only the chapter landing page sets `start: 1`.

> In biochemistry, we construct bonds using the valence bond model and visualize the electrons around elements with Lewis structure diagrams. A simple set of rules explains most structures and reactions in biochemistry. 

First, we will consider a connection that is not a bond—the ionic bond (it’s not a bond).

(subsec-maw-bonds-ionic)=
### Ionic Bonding

One observation in the periodic table is the trend in electronegativity. This is a measure of the affinity of an element for electrons. In general, electronegativity increase left-to-right and bottom-to-top on the table.[^WikiElectronegativity] Chlorine is much more electronegative than sodium and the electron will stay with the chloride anion. Nevertheless, rock salt is called “rock” for a reason. The formation of $\ce{NaCl}$ in the redox reaction presented in Section [](#sec-molecules-redox) did not create any bonds. The chloride anion will not share any electrons with the sodium cation. The ions of $\ce{NaCl}$ can arrange in a crystal lattice of alternating charges. A separated ion is a very, very high-energy thing. There is a large preference for the oppositely charged ions to pair up in a crystal.

::::{figure}
:label: fig-03-electronegplot
:alt: Electronegativity Trends in the Periodic table
:align: center
:::{embed} #fig-molecules-bonds-electroneg-interactive
:remove-input: true
:::
**Electronegativity trends across the rows of the periodic table**. A plot of Pauling electronegativity values along the periodic table. The common elements found in biomolecules are highlighted in green; the essential trace elements in red; and important salt ions in blue. Hover over an element to see its name and its Pauling and Allen electronegativities. See the code that made this plot on [its notebook page](#sec-molecules-bonds-electronegativity), or [open it in Colab](https://colab.research.google.com/github/blinkletter/BiochemistryHowWhyMyST/blob/main/webbook-v2/chapters/molecules/bonds-electronegativity.ipynb) to change it.
::::

::::{admonition} {sc}`Review of general chemistry`
:class: bhw-deeper dropdown

The subjects of [ionic bonds](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-1-ionic-bonding) and [covalent bonds](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-2-covalent-bonding) are discussed in [chapter 4](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.
::::

The energy to break up the ions in a salt crystal, the {sc}`lattice energy`, is 788 kJ mol⁻¹. The energy to separate a $\ce{NaCl}$ pair in gas phase is 590 kJ mol⁻¹ (see [](#fig-03-sodiumchlorineboom)). This is a very strong connection and is sometimes called an {sc}`ionic bond`. It’s not a bond though; it is a favourable association that can be out-competed by a better offer. We will soon see that water can provide similar interaction energies for the ions and allow them to separate into aqueous solution. Water is highly polar and can provide similar electrostatic stabilization compared to the crystal lattice, and many ionic solids easily dissociate in water. Organic solvent is generally much less polar compared to water and separating the ions takes a large amount of energy. We will see that effect in the non-polar environment present in the centre of many proteins.

:::{figure} images/AG-Ionicbonds.png
:label: fig-03-sodiumchlorineboom
:alt: Ionic Bonding in NaCl
:width: 60%
**Ionic bonding in $\ce{NaCl}$**. Separating a pair of ions in gas phase take a large amount of energy. It takes even more energy to separate ions into gas phase from a crystal lattice.  &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and then edited with Affinity Publisher.`
:::



(subsec-maw-bonds-covalent)=
### Covalent Bonding

A bond can be imagined as a pair of electrons that is being shared between the atoms. Gilbert Lewis would depict methane as a carbon atom, with four electrons in its outer valence shell, interacting with four hydrogen atoms, each with one electron in their valence shell. Lewis would propose that this makes four {sc}`covalent bonds`, each composed of a shared pair of electrons. Carbon has a similar electronegativity to hydrogen. Carbon and hydrogen atoms can share electrons almost equally in a covalent bond. By sharing the electrons, the atoms are able to satisfy their valence shells: eight electrons for the carbon and two each for the hydrogens. Lewis structures use a line to represent each electron pair in a bond. The energy required to separate the four covalent $\ce{C-H}$ bonds in methane is 415 kJ mol⁻¹ per bond. This is the {sc}`dissociation energy` for the covalent bond. Although this takes slightly less energy than separating the ionic pair of $\ce{NaCl}$, there will be no better offers. Covalent bonds make molecules that will not separate. The molecule could rearrange or exchange covalent bonds and become something new, but it won’t just separate in solvent like salt can. Covalent bonds define separate discrete assemblies of atoms that we call {sc}`molecules`.

:::{figure} images/AH-methanecovalent2.png
:label: fig-03-covalentmethane
:alt: Covalent Bonds in Methane
:width: 85%
**Covalent bonds in methane**. The valence electrons of hydrogen and carbon pair up perfectly in $\ce{CH4}$. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and then edited with Affinity Publisher.`
:::

In Figure [{number}](#fig-03-covalentmethane), the structure of methane is shown in the classic Lewis dot structure as well as other versions of the Lewis structure. The Kekulé style is named after August Kekulé, who first drew atoms connected by lines long before electrons were discovered. Donald Cram popularized the “dash and wedge” style that denotes relative positions of atoms in 3D space. The tetrahedron reveals the tetrahedral structure of methane.

(subsec-maw-bonds-polar)=
### Polar Covalent Bonding

::::{admonition} {sc}`Review of general chemistry`
:class: bhw-deeper dropdown

The subject of [polar bonds](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-6-molecular-structure-and-polarity) and the net polarity of a molecule is discussed in [chapter 4](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax. [Intermolecular forces](https://openstax.org/books/chemistry-atoms-first-2e/pages/10-1-intermolecular-forces) in solution, such as van der Waals, dipole-dipole, ion interactions and hydrogen-bonding forces are discussed in [chapter 10](https://openstax.org/books/chemistry-atoms-first-2e/pages/10-introduction).
::::

Oxygen can share electrons with hydrogen or carbon and make a covalent bond. Oxygen is significantly more electronegative, and a bond to hydrogen or carbon will have electron sharing that is unequal. The electrons will favour the electronegative oxygen and it will have slightly higher electron density. This results in a small negative charge on the oxygen and a small positive on the carbon or hydrogen. This is a {sc}`polar covalent bond`.

:::{figure} images/AI-waterpolarbond2.png
:label: fig-03-polarcovalentbonds
:alt: Polar Covalent Bonds
:width: 85%
**Polar Covalent Bonds**. Oxygen is more electronegative than hydrogen and the $\ce{O-H}$ bonds of water are highly polar. Observe that in the Kekulé style we often do not show the lone pairs. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and then edited with Affinity Publisher.`
:::

The slight difference in charge means that the bond generates a weak electric field called a {sc}`dipole`. The dipoles of several polar bonds in a molecule will add up to a {sc}`net dipole` for a molecule. Assuming that the dipoles do not cancel out, the molecule will have a net electric field that will result in weak attractive forces between other dipoles, just like a bag of magnets might all stick together.[^fn8] The dissociation energies for the $\ce{C-O}$ and $\ce{O-H}$ polar bonds in methanol are 385 kJ mol⁻¹ and 440 kJ mol⁻¹, respectively. The $\ce{O-H}$ bond is slightly stronger than the $\ce{C-H}$ bond. This has been interpreted as the weak opposite charges adding some extra attractive force between the atoms, but the real answer is more complicated.

(subsec-maw-bonds-dipoles)=
### Dipoles and Hydrogen Bonds

:::{figure} images/AJ-waterHbonds.png
:label: fig-03-hydrogenbondswater
:alt: Hydrogen Bonding
:width: 175px
**Hydrogen bonding in water**. Each molecule has two lone pairs that can accept H-bonds and two $\ce{O-H}$ bonds that can donate H-bonds. An extensive network of H-bonds defines the physical properties of water. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle.`
:::

Polar bonds between hydrogen and oxygen or nitrogen can align dipoles to orient the weakly electropositive hydrogen toward the weakly electronegative heteroatom. This dipole-dipole interaction is weakly stabilizing. But these groups can have a further, stronger association—the {sc}`hydrogen bond`. A hydrogen bond results when the electron-dense oxygen or nitrogen of one group donates a small amount of electron density to the electron-poor hydrogen atom on the adjacent group. This relaxes the uneven electron density and results in lower energy because electrons hate each other. The energy required to separate the hydrogen bond is highly dependant on the situation, but can be ball-parked at about 20 kJ mol⁻¹.

:::{admonition} {sc}`So many bad analogies`
Stating that electrons hate each other was another bad analogy. Electrons are lower in energy if they can find a way to be farther apart. Spreading out along a hydrogen bond is one way to do this. Electrons do not feel love or hate. They are the uncaring automatons that power our AI overlords.

There are five other bad analogies in this chapter. Can you find them all? 
:::

In water, we will see that ionic bonds have almost no importance. Ask the rock salt what happened to it in water. Hydrogen bonds, although weak, have an important role in enabling and organizing the associations of molecules in water. We will return to this subject in [](#ch-water).

(subsec-maw-bonds-activity)=
### Activity: Making Molecules

This activity will review the rules of valence bond theory, Lewis structure diagrams, polar bonds and molecular dipole moments. The short discussion above cannot truly review this subject; I wrote it to remind you that you have seen it all of this before. By practicing, you will quickly remind yourself of this very important topic. In biochemistry, molecules are constantly changing in chemical reactions that manipulate the building blocks of life. To understand these reactions, you must first be able to interpret the structure of a molecule; especially where the electrons are.

You will recall that covalent bonds can be predicted using valence bond theory. Every atom needs four pairs of electrons around it (the octet rule) and hydrogen needs a single pair.

::::{admonition} {sc}`Review of organic chemistry`
:class: bhw-deeper dropdown

The subjects of [bonds in molecules](https://openstax.org/books/organic-chemistry/pages/1-4-development-of-chemical-bonding-theory), [polar covalent bonds](https://openstax.org/books/organic-chemistry/pages/2-1-polar-covalent-bonds-and-electronegativity), and [dipoles](https://openstax.org/books/organic-chemistry/pages/2-2-polar-covalent-bonds-and-dipole-moments) are discussed in [chapter 1](https://openstax.org/books/organic-chemistry/pages/1-why-this-chapter) and [chapter 2](https://openstax.org/books/organic-chemistry/pages/2-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

In this activity, we will consider ammonia ($\ce{NH3}$). Nitrogen has five valence electrons. We place them in four groups spaced around the nitrogen atom. We see that we have one pair and three single electrons. Hydrogen has a single valence electron. Let us match the three hydrogens, each with a single valence electron, to the three single electrons of nitrogen. We now have ammonia. It has three covalent bonds between nitrogen and hydrogen. There are four clouds of electrons around the nitrogen centre: three pairs of electrons in bonds, and the lone pair of electrons. VSEPR theory states that these electron clouds need to be as-far-apart-as-possible. The geometry that accomplishes that goal is the corners of a tetrahedron. The $\ce{N-H}$ bonds are polar. The three dipoles of these bonds add up to a net dipole moment aligned with the main axis of rotation (the symmetry axis where you could spin the ammonia molecule one third of a full turn and it would look the same). Figure [{number}](#fig-03-activitylewisstructure) shows the results.

::::{admonition} {sc}`Let's rename VSEPR`
:class: bhw-funfact dropdown
I want to rename VSEPR theory to be AFAAP (as-far-apart-as-possible). Are you on board? We’ll stick with VSEPR for now, until IUPAC gets back to me.
::::


:::{figure} images/AK-ammoniabonds.png
:label: fig-03-activitylewisstructure
:width: 70%
:alt: Activity: Lewis Structure
**Making molecules**. A nitrogen atom and three hydrogen atoms are combined to make ammonia. The Lewis structure and VSEPR theory reveal the electronic structure and shape of the molecule. By applying electronegativity, we can identify polar bonds and the dipole moment of the molecule. Hydrogen bonding acceptors and donors are identified. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and then edited with Affinity Publisher.`
:::


Important features have been revealed. Ammonia is polar. We know the relative positions of the atoms. Ammonia has a lone pair; you will recall that a lone pair could push toward the nucleus of another atom to make a new bond (we would say that it is a nucleophile). The lone pair could also participate in a hydrogen bond with a $\ce{N-H}$ or $\ce{O-H}$ hydrogen bond donor, and we would call it a hydrogen bond acceptor. Speaking of H-bonds, ammonia has three $\ce{N-H}$ bonds that can be H-bond donors.

::::{admonition} {sc}`Review of general chemistry`
:class: bhw-deeper dropdown

The subjects of [valence bond theory](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-1-valence-bond-theory), [hybrid atomic orbitals](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-2-hybrid-atomic-orbitals), [double & triple bonds](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-3-multiple-bonds), and [molecular orbitals](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-4-molecular-orbital-theory), are discussed in [chapter 5](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax. The treatment of these topics is a general one, suitable for both organic and inorganic chemistry. An organic chemistry textbook would have a view focussed more on the second row elements.
::::

Now repeat this activity with methane ($\ce{CH4}$) and water ($\ce{H2O}$). Are they polar, potential nucleophiles, H-bond acceptors or donors?
