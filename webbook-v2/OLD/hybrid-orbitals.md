---
title: "Hybrid Atomic Orbitals"
label: sec-molecules-hao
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

Although the diagram in Figure [{number}](#fig-03-methanemos) is the truth, there is a simpler way to describe bonding in the molecules of biochemistry. Rather than use the AOs of carbon as nature presents them, let us use mathematical derivatives of them that align with the four bonds of methane. We will take the four AOs of carbon and recalculate them to produce four hybrid AOs (HAOs) that we can use with the same simple math demonstrated above with the hydrogen atom.

::::{aside}
{sc}`General Chemistry Review`

The subject of [molecular orbitals in methane](https://sites.science.oregonstate.edu/~gablek/CH334/Chapter1/methane_MOs.htm) is discussed in a set of resources for an organic chemistry course taught by Kevin Gable at [Oregon State University](https://sites.science.oregonstate.edu/~gablek/CH334/default.htm). As noted previously, the topic of hybrid orbitals is presented in [chapter 1](https://openstax.org/books/organic-chemistry/pages/1-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

(subsec-maw-mo-hybridtetrahedral)=
### Hybrid Atomic Orbitals for Tetrahedral Systems

You will recall that methane is considered to be an $sp^3$ hybridized system. All this means is that the bonds are arranged in a tetrahedral, 3-dimensional setup that requires the use of all four AOs on the carbon. We need an AO on a carbon to overlap with an AO on the other atom (in this case, hydrogen and its $s$-orbital). There are four AOs on carbon in the outer valence shell: the $s$-orbital and the three $p$-orbitals. None of them align with the bonds observed in methane. To keep things simple, we will use pre-calculated AOs that align with the bonds.

Now we must add the idea of {sc}`hybrid AOs` to our set of tools. Linus Pauling did the math for us in 1930 {cite:p}`Glendening2021` and so I’ll present this subject in a simple graphical manner; a much better presentation can be found in textbooks for general and organic chemistry. We will start with the cases of methane and ethane.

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

