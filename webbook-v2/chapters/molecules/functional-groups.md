---
title: "Functional groups"
label: sec-molecules-fungroups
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

(sec-maw-fungroups)=
## Two Functional groups

Simple alkenes are normally not reactants in biochemistry. When we see alkenes as reactants, we will find them always in combination with other functional groups that enhance their reactivity. Let us now consider two functional groups that are very common in biochemistry, They are both versions of a carbon-oxygen group: alcohol groups and carbonyl groups.

(subsec-maw-fungroups-alcohol)=
### Alcohol Group


:::{figure} images/CE-FunctionalGroups_01.png
:label: fig-03-fungroupexamples
:alt: Example Functional Groups
:width: 30%
**Functional groups**. After constructing the Lewis diagram, we observe that $sp^3$ HAOs are best used to describe the oxygen AOs in methanol and that $sp^2$ HAOs are best used to describe the oxygen AOs in formaldehyde. &#x2E3A; {span .bhw-small}`Image was made using *ChemDoodle*.`
:::


The {sc}`alcohol group` is a carbon atom connected to a hydroxide group by a $\sigma$ bond. Both the carbon atom and the oxygen atom are tetrahedral (four sets of electrons around each) and therefore $sp^3$ hybridized. The oxygen atom has two pairs of electrons that we can represent as being in $sp^3$ AOs. We often call these {sc}`lone pairs` of electrons. The bonding $\sigma$ MOs are low in energy and the corresponding anti-bonding MOs are high. But, the lone pairs were never combined with orbitals of another atom and so remain in the middle. These lone pairs are the highest energy electrons in the molecule, and are available for reactions. We will see the lone pairs of oxygens atoms are able to push into other atoms to make bonds. We often say that alcohol groups are {sc}`nucleophilic`.

:::{figure} images/CF-FunctionalGroups_alcoholMOs.png
:label: fig-03-alcohol
:alt: The Alcohol Functional Group
:width: 80%
**Example of an alcohol**. In methanol, the MOs that matter are again the ones at intermediate energies. The lone pairs are in $sp^3$ HAOs and do not change in energy because they do not interact to make bonds. The MOs that describe the lone pairs are called non-bonding MOs. In an alcohol group, these lone pairs are the most likely nucleophiles. The lowest-energy empty MO is the $\sigma^*$ anti-bonding orbital for the $\ce{O-H}$ bond. It has the largest value at the hydrogen atom because the orbital is close in energy to the original AO on the hydrogen atom. An incoming nucleophile (such as a strong base) could attack into the hydrogen end of the bond. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and Affinity Publisher.`
:::

::::{admonition} {sc}`Organic chemistry review`
:class: bhw-deeper dropdown

An introduction to the structure, naming and chemistry of alcohol groups is presented in [chapter 17](https://openstax.org/books/organic-chemistry/pages/17-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. The structure, naming and chemistry of carbonyl groups is discussed in [chapter 19](https://openstax.org/books/organic-chemistry/pages/19-why-this-chapter).
::::

(subsec-maw-fungroups-carbonyl)=
### Carbonyl Group

{sc}`Carbonyl groups` are oxygen atoms connected to triangular carbon atoms. The carbon atoms is $sp^2$ hybridized and the oxygen atom must be $sp^2$ hybridized as well. It is a high-energy situation to have a lone $p$-orbital that cannot participate in a bond. One of the $p$-orbitals of the oxygen will overlap with the spare $p$-orbital of the carbon to make that $\pi$ bond. This means that there are only three AOs left to participate in bonding and that means we will have $sp^2$ hybridization. The two lone pairs of the oxygen are in the same plane as the $\sigma$-bonds of the carbon. The energy split when the $p$-orbital on carbon and the $p$-orbital on oxygen combine is not as large as in the case of the alkene. The energies of the AOs of oxygen are lower than on carbon and the energy difference reduces the magnitude of the combination. The result is that the empty anti-bonding $\pi^*$ MO is low enough to be attacked by a nucleophilic lone pair of electrons, like those on an alcohol group.

:::{figure} images/CG-FunctionalGroups_carbonylMOs.png
:label: fig-03-carbonyl
:alt: The Carbonyl Functional Group
:width: 80%
**Example of a carbonyl group**. The important MOs in the carbonyl functional group are the $\pi$ system and the lone pairs. In this diagram we can model the system as a collection of local MOs representing each bond or lone pair of electrons. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and Affinity Publisher.`
:::

Consider the MO diagram in [](#fig-03-carbonyl). The $\sigma$ bonds are not reactive. The chemistry of the carbonyl group comes from the intermediate energy MOs. The electrons in the $\pi$ bonding MO are not nucleophilic. The lone pairs are in higher-energy non-bonding MOs and are in the plane of the bonds. When a carbonyl group donates electrons (accepting an acid proton or hydrogen bonding to an $\ce{N-H}$ group, the electrons come from these in-plane lone pairs.


When accepting electrons from a nucleophile, the electrons will enter at the $\pi^*$ MO. Here, the MO has a larger value at the carbon atom and the asymmetry of the $pi^*$ MO results in the angle of approach being tilted away from the oxygen atom.


::::{admonition} {sc}`Organic chemistry review`
:class: bhw-deeper dropdown
A [list of functional groups](https://openstax.org/books/organic-chemistry/pages/3-1-functional-groups) is presented in [chapter 3](https://openstax.org/books/organic-chemistry/pages/3-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. The [addition of bromine](https://openstax.org/books/organic-chemistry/pages/3-1-functional-groups) or [hydrogen bromide](https://openstax.org/books/organic-chemistry/pages/7-7-electrophilic-addition-reactions-of-alkenes) to an alkene and other reactions with alkenes are discussed in [chapter 7](https://openstax.org/books/organic-chemistry/pages/7-why-this-chapter) and [chapter 8](https://openstax.org/books/organic-chemistry/pages/8-why-this-chapter) of McMurry.
::::

(subsec-maw-fungroups-reactalcoholtocarbonyladdition)=
### Our First Reaction: Nucleophilic Addition to a Carbonyl Group

An alcohol group can push a lone pair of electrons into the empty $\pi^*$ orbital of a carbonyl group. This is an example of a {sc}`nucleophilic addition` reaction. We added the oxygen of the alcohol to the carbon of the carbonyl and made a new bond. Functional groups are where the action is in biochemistry and the reactions that you learned in organic chemistry are all going to come back and show how they matter in the real world of living chemistry. Who cares about synthesizing medicines or making plastics? We’re talking about real life here! That is why biochemistry is the most important course that you will ever take.

Neutral alcohol groups are poor nucleophiles, but carbonyl groups are generally good electrophiles. The addition reaction is slow unless the carbonyl group is activated by protonation. Acid helps these addition reactions and we will revisit the idea of acid (and base) catalysis many times in this course. For now, I will present the acid-catalyzed addition reaction. First, a proton is transferred from an acid, perhaps hydronium ion, to the oxygen of the carbonyl group. It is one of the lone pairs that accepts the proton, not the $\pi$-bond. The lone pairs are the highest occupied molecular orbitals and the most likely source of electrons to make a bond. This means that the proton approaches along the axis of the non-bonding MO in the plane of the carbonyl group. Simple Lewis structure predicts the reactivity but not the directionality.

:::{figure} images/CH-FunctionalGroups_carbonyl_addition.png
:label: fig-03-nucadditioncarbonyl01
:alt: Protonation of a Carbonyl Group
:width: 80%
**Protonation of a carbonyl group** by a strong acid. Observe how the molecular orbitals of the starting materials that are involved—the highest occupied MO of the nucleophile and the Lowest unoccupied MO of the electrophile—define the initial path of the reaction. We can predict which bonds are made or broken using Lewis diagrams. Applying MO theory allows us to predict the physical arrangement within the reaction. Helping create this physical positioning is one strategy observed in enzyme catalysis. &#x2E3A; {span .bhw-small}`Image was made using *ChemDoodle* and *Affinity Publisher*.`
:::

The activated, protonated carbonyl now has much lower-energy MOs (the positive charge lowers the energy levels of all MOs and makes the anti-bonding $\pi^*$ MO more reachable). The lone pair on the alcohol oxygen can begin to associate with the $\pi^*$ anti-bonding MO of the carbonyl group. Obviously, the reaction will involve a transition at the carbon and oxygen of the carbonyl group from $sp^2$ hybridization (planar) to $sp^3$ hybridization. Modelling the initial approach based on the MOs of the starting materials is called Frontier Molecular Orbital Theory (FMOT). FMOT is based on the idea that, if things start well, they tend to end well. We see that the larger lobe of the $\pi^*$ MO has circular symmetry along its axis, and that the axis is slightly tilted away from the oxygen atom. The filled non-bonding lone-pair MO of the alcohol group can align to interact with this lobe, and that is the best way to start forming the bond. That means the reaction will be fastest if the oxygen nucleophile of the alcohol approaches the carbon atom from above the plane, slightly to the back of the carbonyl double bond.

:::{figure} images/CI-FunctionalGroups_carbonyl_addition2.png
:label: fig-03-nucadditioncarbonyl02
:alt: Addition to a Carbonyl Group
:width: 75%
**Addition to a carbonyl group** by an alcohol nucleophile. As in [](#fig-03-nucadditioncarbonyl01), we observe how MO theory predicts the physical arrangement of the starting materials as they begin the reaction. &#x2E3A; {span .bhw-small}`Image was made using *ChemDoodle* and *Affinity Publisher*.`
:::

These positional issues are unimportant in a bulk solvent, where everything is random collisions. Eventually, something will align with the best route to reaction as molecules bang around. We could accelerate the reaction if everything were aligned in advance, and that is one way enzymes can speed up reactions in biochemistry. One could easily imagine that an enzyme might have a pocket that holds the alcohol with the oxygen group positioned above and slightly to the back of the carbonyl group {cite:p}`bruiceViewMillenniumEfficiency03`.

:::{admonition} {sc}`The near attack conformation`
:class: bhw-deeper dropdown
The angle of approach to a carbonyl carbon was an active area of investigation for many years. Do enzymes take advantage of this by creating a physical arrangement that leads directly into the transition state? This was posited as a "near-attack-conformation" by Thomas Bruice in the 1990s. His group used computational chemistry to show that enzyme catalysis benefitted from enforcing the best angle of attack between a nucleophile and a carbonyl group.
:::

An acidic group could also be present in this enzyme pocket and aligned with the carbonyl group’s lone pair. In addition to all of that, a group that can accept an acidic proton (a base) could be positioned so that it can accept the proton from the alcohol group. These positions matter because of the molecular orbital arrangements of the reactants. We will see later that the real thing that we need to think about is the nature of the transition state for the reaction, but using FMOT and considering only the starting materials is a fine way to appreciate how an enzyme can use precise positioning of reactants and other functional groups to catalyze the reactions of living chemistry.

(subsec-maw-fungroups-reactmech)=
### Our First Mechanism

The reaction of an alcohol group pushing electrons into a $\pi$ bond of a carbonyl group to give the addition product proceeds by a path that provides the lowest energy barrier to the change. This path is called the reaction mechanism. A mechanism describes the steps and the electron movement as bonds change in a reaction.

For the addition of an alcohol to carbonyl group, let us consider the addition of methanol to acetone (propanone). The reaction, as it occurs in the presence of acid, is shown in Figure [{number}](#fig-03-nucadditioncarbonylmech01). Add the acetone to methanol solvent and put in a dash of sulphuric acid. The mechanism can be interpreted as protonation of the carbonyl group followed by addition of a methanol nucleophile to the activated carbonyl electrophile. In a final step, the proton on the oxygen in the product is donated back to the solvent system. I will imagine it returns to the sulphate ion to regenerate the sulphuric acid, but the acid proton likely is accepted by a methanol solvent molecule where it will bounce around from methanol to methanol until it ends up on a another carbonyl group. The amount of acid proton ion the system remains constant, a hallmark of a catalytic system.

:::{figure} images/CJ-FunctionalGroups_mechanism1.png
:label: fig-03-nucadditioncarbonylmech01
:alt: Mechanism for Addition to a Carbonyl Group in Acid
:width: 75%
**Mechanism for acid-catalyzed addition to a carbonyl group** by an alcohol nucleophile. This reaction in proposed to occur in three steps: 1) protonation of the carbonyl group by the acid; 2) Nucleophilic addition of the alcohol nucleophile to the carbonyl group; and 3) Transfer of the proton on the product back to the acidic medium. The acid is returned, making this a reaction that was catalyzed by the acid. &#x2E3A; {span .bhw-small}`Image was made using *ChemDoodle* and edited with *Affinity Publisher*.`
:::

Now compare that stepwise mechanism from Figure [{number}](#fig-03-nucadditioncarbonylmech01) with an imaginary enzyme mechanism that uses careful positioning of the reactants and acidic and basic groups from the enzyme to achieve this in a single concerted step as presented in Figure [{number}](#fig-03-nucadditioncarbonylmech02). Here we need to keep in mind the molecular orbital requirements that enforce the three-dimensional plan for catalysis. If we position all groups to follow the frontier molecular orbitals, we will be able to smoothly approach the transition state of the reaction without creating any high-energy acidic or basic groups. We are, in fact, optimizing the binding pocket of the enzyme to best interact with the transition state. A major strategy for accelerating biological reactions to have an enzyme that enables the transition state for a reaction to be reached more easily.

:::{figure} images/CK-FunctionalGroups_mechanism2.png
:label: fig-03-nucadditioncarbonylmech02
:alt: Addition to a Carbonyl Group in a Hypothetical Enzyme
:width: 90%
**Enzyme catalysis of addition to a carbonyl group** by an alcohol nucleophile. &#x2E3A; {span .bhw-small}`Image was made using *ChemDoodle* and edited with *Affinity Publisher*.`
:::

In the mechanism presented in [](#fig-03-nucadditioncarbonylmech02), we imagine a pocket in an enzyme that holds the two reactants positioned on the reaction coordinate. We could say that the reactants in an enzyme are on a railroad track that leads directly to the transition state. In additions, two carboxylic acid groups that are part of the enzyme can act as an acid or a base to transfer protons as the reaction proceeds. Compare this to the stepwise mechanism presented in [](#fig-03-nucadditioncarbonylmech01). Here, we do not need a very strong acid to enable equilibrium protonation of the carbonyl group ahead of nucleophilic addition. We have put this reaction "on rails" by aligning the reactants so that they are already positioned at the entry point of the reaction coordinate for the reaction.

As the electrons of the alcohol oxygen push into the carbonyl group of the aldehyde, the alcohol group will become more acidic and the carbonyl oxygen will become more basic. During the reaction, the acidity and basicity change of the groups are changing and protons will transfer when they are acidic or basic enough to do so. It can all happen in a single step, without needing high-energy strongly acidic/basic intermediates.

By physically aligning everything with the electronic structure of the eventual transition state for the reaction, the reaction can proceed via a smooth, concerted process that would be highly unlikely (I say impossible) in bulk solvent. This whole book is about that very idea. There will be more on this subject…much more.

As we move forward in biochemistry, we will see many more reactions that you have seen already, and none that you have not. We will always pause to recall an example from your organic chemistry experience when we encounter a similar reaction in biochemistry. We will see the example that we just explored again when we discuss the chemistry of sugars.


 
% Source : textbook/chapters/molecules.tex
% Refs   : bibliography/molecules.bib (listed in myst.yml)
% Images : chapters/molecules/images/
% Labels : sec-molecules-*  fig-molecules-*  tab-molecules-*  eq-molecules-*
% A section page of chapter 3: the page title is the \section, `##` headings
% are its \subsections. Figure/table/equation numbers continue from the
% previous page; only the chapter landing page sets `start: 1`.

(sec-molecules-morefungroups)=
## More Functional Groups

In [](#sec-molecules-hao), we examined simple alkanes, which some would say have no functional groups. We drew the conclusion that the electrons in alkanes are in very low-energy $\sigma$-bonding molecular orbitals (MOs) and the anti-bonding MOs are very high in energy. They are out of the range of room temperature reactivity. Alkanes are considered to be nonreactive and make great solvents for chemistry.

:::{admonition} {sc}`Are alkanes really unreactive?`
:class: bhw-deeper dropdown
Nothing is truly nonreactive. Alkanes mixed with liquid oxygen are used for rocket fuel. In biochemistry, alkanes can be reactants when high-energy free radicals are present. These are reactions that are so wild, they cannot be controlled (that is why they clear the area around a rocket launch for miles in every direction). In biochemistry, we will see such reactions tamed by metal cofactors safely held apart from other molecules in the reactive sites of enzymes. Vitamin B{sub}`12` is one such system. Never to be outdone, chemists have also made many amazing metal-based catalysts for doing chemistry with these nonreactive alkanes. Talk to an inorganic chemist and they will have tales to tell.
:::

We also explored the electronic structure to alkenes, our first functional group. They have a $\pi$-molecular orbital system. The bonding and anti-bonding MOs are at intermediate energies. Simple alkenes are at the limits of accessible reactivity, but can donate electrons into strong electrophiles such as activated molecular bromine or very strong acids. The structure of alkenes and alkanes could be predicted using VSEPR theory but the reason for their relative reactivity is best interpreted using MO theory.

We then considered two more functional groups, alcohol groups and carbonyl groups, in [](#sec-molecules-fungroups). The presence of the electronegative oxygen atoms lowers the energy level of the molecular orbitals and brings the $\pi$ anti-bonding MOs of the carbonyl group into the range of reactivity. Carbonyl groups are an electrophile that can accept electrons in bond-forming reactions. Oxygen atoms in molecules will have two lone pairs of electrons in non-bonding MOs that are near the midpoint in energy of the system and can be nucleophiles.

We will discuss other functional groups as we move forward. Rather than explore each in this chapter, we will discuss each as we need them. To whet your appetite, here is an incomplete list of functional groups that you will encounter in biochemistry.


:::{figure} images/CL-FunctionalGroupsList1.png
:label: fig-03-fungroupslist1
:width: 40%
:alt: Examples of Functional Groups
**Examples of functional groups**. &#x2E3A; {span .bhw-small}`Image produced using *Chemdoodle* and edited with *Affinity Publisher*.`
:::


- **Alkane** The base case of a hydrocarbon (a molecule made of carbon and hydrogen) with all single bonds. I consider this to be a molecule with no functional groups.
- **Alkene** A double bond in a hydrocarbon. The $\pi$ molecular orbitals are accessible for chemistry and require a planar structure.
- **Hydroxyl** An oxygen atom bonded to a hydrogen atom and one other atom. Hydroxyl groups can donate a proton to a base or a lone pair could donate a pair of electrons acting as a nucleophile.
- **Alcohol** An alkane atom carbon bonded to a hydroxyl group. Alcohol groups include the carbon in their definition.
- **Carbonyl** A carbonyl group is a carbon atom connected to an oxygen atom with a double bond and to two other atoms. The $\pi$ molecular orbitals are lower in energy and the empty anti-bonding $\pi$ MO is able to accept electrons from nucleophiles, such as alcohol groups. See [](#subsec-maw-fungroups-reactalcoholtocarbonyladdition) for an example.
- **Aldehyde** A carbonyl group with the carbon atom bonded to a carbon atom and a hydrogen atom. Aldehydes are common electrophiles in biochemistry and easily accept electrons from nucleophiles like alcohols.
- **Ketone** A carbonyl group with carbon atom bonded to two other carbon atoms. Alkyl groups are slightly electron-donating toward $\pi$ systems and ketones will be weaker electrophiles than aldehydes.
- **Carboxylic Acid** A carbonyl group bonded to a hydroxyl group and another carbon group. The hydroxyl group is a much stronger acid in carboxylic acids compared to alcohols. In neutral water, carboxylic acids will have given up their proton to a base and will be negatively charged.
- **Amine** A nitrogen atom connected to three other carbon or hydrogen atoms. The lone pair of the nitrogen atom is a stronger nucleophile than an alcohol group. It is also a base and can accept a proton from an acid. In neutral water, most amines will have accepted a proton from an acid and will be positively charged.

There are many more functional groups to come. We will list more functional groups after discussing some reactions in [](#sec-molecules-react). We can combine the functional groups above to make new groups like esters and amides, which we’ll see soon.


