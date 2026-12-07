---
title: "Molecular Orbitals"
label: sec-molecules-mo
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

> You likely have fond memories of VSEPR theory from your previous chemistry courses. VSEPR theory is very important because it explains the shapes of molecules (most of the time). There is one more layer of sophistication—molecular orbital theory. I’m sure you loved it last time around; again, in this course, you will see how it provides real answers.

For most cases, simple Lewis structures and arrow pushing to show electron movement in changing bonds [is all we will ever need](#sec-molecules-skiptoend) in this course. But, an understanding of molecular orbital theory will explain some important and consequential observations. The idea of conjugation, resonance structures and aromatic rings are best expressed using MO theory. That is why you learned it in preparation for biochemistry. You did not study organic chemistry for its own sake; you studied it for biochemistry. This is the [only subject that matters](#sec-molecules-allthatmatters).

::::{admonition} {sc}`Is biochemistry really the only course that matters?`
:class: bhw-funfact dropdown
:label: sec-molecules-allthatmatters
Is biochemistry the sole reason for coming to university? I like to think so. It is the bedrock for all of biology and medicine. Unless you are planning a career in astronomy, this course is the most important brick in your academic foundation. Prepare a speech on this subject and deliver it to all your friends; get a soapbox and preach it to the masses. The world must know about biochemistry and you are part of that project now.
::::

::::{admonition} {sc}`Skip to the end?`
:class: bhw-aside dropdown
:label: sec-molecules-skiptoend
I wrote sections [](#sec-maw-mo-math) and [](#sec-molecules-hao) to express my belief that MO theory needs to be appreciated to better use the shortcuts of Lewis structures and arrow pushing. You could skip to [](#subsec-maw-mo-tldr) and just read the conclusion, but I hope that you are curious as to why I put some effort into these sections. You will be a better biochemist when you are curious about the chemistry as well as the biology. In the end, Lewis structures and arrow pushing are all we need for this course—except when we need more. The following two chapter sections are all about that “more.”
::::

(sec-maw-mo-math)=
## Molecular Orbital Mathematics

Lewis structure is almost all we will need, but to understand the nuances of biochemistry we need an appreciation of {sc}`molecular orbital theory`. Let us use a simple set of rules for combining $s$ and $p$-atomic orbitals into molecular orbitals. The rules are simple.

1. Two atomic orbitals (AOs) can combine to make two molecular orbitals (MOs).

   - Add the two AOs together to produce a lower-energy MO
   - Subtract the two AOs from each other to produce a higher-energy MO
2. The effectiveness of the combination is dependant on…

   - Matching symmetry—the two AOs must align along the same kind of axis of symmetry
   - Matching size—the interaction is more significant when there is a close match in size
   - Matching energy—the interaction is better when the energy levels are similar
   - more of the lower energy AO will contribute to the lower energy MO and vice-versa. MOs have more resemblance to the AO contributors that are closer in energy.

3. Its rarely just a pair of orbitals. All atomic orbitals must be used to describe the molecular orbital system. Combining a number of AOs will give you the same number of MOs. The math gets complicated quickly. It is much better to always be combining pairs of atomic orbitals. That is why we will quickly be turning to hybrid atomic orbitals to keep the math easy.

:::{figure} images/BA-hydrogenMOs.png
:label: fig-03-h2mo
:alt: Molecular Orbital Diagram for H2
:width: 60%
**Molecular orbital diagram for $\ce{H2}$**. Two $1s$ atomic orbitals (AOs) from a pair of hydrogen atoms combine to make the molecular orbital (MO) system that describes the hydrogen molecule. &#x2E3A; {span .bhw-small}`Image was made using Affinity Publisher.`
:::

Let us consider the example of the hydrogen molecule, $\ce{H2}$, as presented in [](#fig-03-h2mo). If we take two hydrogen atoms and place them at a bond-distance from each other, the $s$-orbitals will overlap. In [](#fig-03-h2mo), the simple math of creating MOs is shown. We start with an $s$ AO on each of the two hydrogen atoms. The orbitals have the same symmetry along the bond axis: they are both circular along that axis. They are the same size and have the same energy. We expect a significant interaction energy.

We will now combine the two AOs to make two new MOs. We just add the two shapes together or subtract the two shapes from each other. In the diagram, I showed a positive combination as two circle of the same colour being added together. We can express that as just drawing two overlapping circles or we can imagine that they add up to an oval shape. This is the {sc}`bonding orbital`. It is larger than the two circles combined and so the two electrons in the bond have slightly more room to avoid one another. As a result, positive combinations of atomic orbitals lower the energy of the resulting bonding molecular orbital.

The negative combination is depicted as one circle having an opposite sign. Negative is the opposite of positive and you get to decide which colour is which. The two AOs will cancel out at the midpoint of the bond. This is the {sc}`anti-bonding orbital`. You can see that we have lost volume in the orbital and any electrons here would be forced to spend more time closer to each other. If this orbital were occupied, it would have a higher energy than the AOs that combined to form it.

::::{admonition} {sc}`Review of general chemistry`
:class: bhw-deeper dropdown

The subject of [bond-dissociation energy](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-2-covalent-bonding) in diatomic molecules is discussed in [chapter 4](https://openstax.org/books/chemistry-atoms-first-2e/pages/4-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax. [Molecular orbital theory](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-4-molecular-orbital-theory) is presented in [chapter 5](https://openstax.org/books/chemistry-atoms-first-2e/pages/5-introduction).
::::

Both MOs have circular symmetry along the bond axis. Designating them as $\sigma$-MOs is how we describe this circular symmetry. A circle can rotate a little or a lot and the result is the same circle. We observe that $\sigma$-bonds may rotate freely.

The two electrons that come with two hydrogen atoms will occupy the lowest energy MO. Overall, the energy of electrons in molecular $\ce{H2}$ is much lower than the energy of two separated hydrogen atoms. The bond-dissociation energy (BDE) for $\ce{H2}$ is 430 J mol⁻¹ K⁻¹. The lower energy of the bonding MO is the reason that covalent bonds exist.

(subsec-maw-mo-methane1)=
### Molecular Orbitals of Methane

::::{admonition} {sc}`Review of general chemistry`
:class: bhw-deeper dropdown

The structure, naming and properties of alkanes are presented in [chapter 3](https://openstax.org/books/organic-chemistry/pages/3-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

If we were to follow the same simple math outlined above for methane, we quickly see that the world gets complicated fast. The bonds of methane are at 109 ° from each other in a tetrahedral arrangement. The AOs on the central carbon do not align to that symmetry. The three $p$-AOs of carbon are at 90 ° w.r.t. each other.

Let us ignore this more complicated math and shapes of these orbitals for now, and state that eight AOs that combine together will result in eight MOs. There will be four bonding orbitals and four anti-bonding orbitals. Experiments with powerful X-ray equipment and theoretical calculations with super computers have established the relative energies of the orbitals. [](#fig-03-methanemos) shows a MO diagram for methane. There is a single bonding MO at the lowest energy and three bonding MOs of identical energy slightly higher. All of the eight electrons that are in the valence shell of methane are in lower energy orbitals than the original atomic orbitals. This is why the universe is made of molecules.

:::{figure} images/BB-MethaneMOs.png
:label: fig-03-methanemos
:width: 85%
:alt: The Molecular Orbital Diagram for Methane
**Molecular orbital diagram for methane**. The four AOs of carbon do not align with the observed positions of the hydrogen atoms. We can combine the four AOs from carbon with the four separate AOs of the four hydrogens and, using real math, produce a set of molecular orbitals that describe the system. We won’t be doing that math. We will use a less accurate, but more instructive approximation: hybrid atomic orbitals that follow the bond angles. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and then edited the image with Affinity Publisher.`
:::

 

(sec-molecules-hao)=
## Hybrid Atomic Orbitals

% Source : textbook/chapters/molecules.tex
% Refs   : bibliography/molecules.bib (listed in myst.yml)
% Images : chapters/molecules/images/
% Labels : sec-molecules-*  fig-molecules-*  tab-molecules-*  eq-molecules-*
% A section page of chapter 3: the page title is the \section, `##` headings
% are its \subsections. Figure/table/equation numbers continue from the
% previous page; only the chapter landing page sets `start: 1`.

Although the diagram in [](#fig-03-methanemos) is the truth, there is a simpler way to describe bonding in the molecules of biochemistry. Rather than use the AOs of carbon as nature presents them, let us use mathematical derivatives of them that align with the four bonds of methane. We will take the four AOs of carbon and recalculate them to produce four hybrid AOs (HAOs) that we can use with the same simple math demonstrated above with the hydrogen atom.

::::{admonition} {sc}`Review of general chemistry`
:class: bhw-deeper dropdown

The subject of [molecular orbitals in methane](https://sites.science.oregonstate.edu/~gablek/CH334/Chapter1/methane_MOs.htm) is discussed in a set of resources for an organic chemistry course taught by Kevin Gable at [Oregon State University](https://sites.science.oregonstate.edu/~gablek/CH334/default.htm). As noted previously, the topic of hybrid orbitals is presented in [chapter 1](https://openstax.org/books/organic-chemistry/pages/1-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

(subsec-maw-mo-hybridtetrahedral)=
### Hybrid Atomic Orbitals for Tetrahedral Systems

You will recall that methane is considered to be an $sp^3$ hybridized system. All this means is that the bonds are arranged in a tetrahedral, 3-dimensional setup that requires the use of all four AOs on the carbon. We need an AO on a carbon to overlap with an AO on the other atom (in this case, hydrogen and its $s$-orbital). There are four AOs on carbon in the outer valence shell: the $s$-orbital and the three $p$-orbitals. None of them align with the bonds observed in methane. To keep things simple, we will use pre-calculated AOs that align with the bonds.

Now we must add the idea of **hybrid AOs* to our set of tools. Linus Pauling did the math for us in 1930 {cite:p}`Glendening2021` and so I’ll present this subject in a simple graphical manner; a much better presentation can be found in textbooks for general and organic chemistry. We will start with the cases of methane and ethane.

Hybrid orbitals are a set of imaginary orbitals calculated from the contributions of each $p$-orbital (plus a share of the $s$-orbital) along the four tetrahedral bonds. It’s just trigonometry (and quantum mechanics). In then end, four different carbon AOs that are at the wrong angles can be pre-combined into four identical $sp^3$ hybrid orbitals that are aligned with the bonds and are much simpler to imagine connecting with each of their corresponding hydrogen atoms in the $\ce{C-H}$ bonds of methane.

To construct a set of four $sp^3$ hybrid orbitals, we will consider how the set of AOs on carbon align with each bond. Let us make a simple case by aligning one of the $\ce{C-H}$ bonds along the $x$-axis of our system. Two of the $p$-orbitals, $p_y$ and $p_z$, are at 90 ° to the $x$-axis and will not contribute. The circular axis of the $p_x$ orbital is aligned with the bond and it will contribute fully, as will the $s$-orbital (which, being a sphere, will align with the circular hydrogen orbital not matter what the angle). [](#fig-03-carbon-aos) shows how we have set up our system of orbitals for this calculation.

:::{figure} images/BC-MethaneHAO_1.png
:label: fig-03-carbon-aos
:alt: Atomic Orbitals on a Carbon Atom
:width: 70%
**Atomic orbitals available for constructing molecular orbitals**. a) I have chosen to align one of the bonds along the $x$-axis; b) All of the AOs in placed. The H 1s AOs do not align with the C 2p orbitals; c) We can consider the MO for each bond separately using hybrid atomic orbitals for carbon and here we will consider the bond aligned with the $x$-axis. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and Affinity Publisher.`
:::

[](#fig-03-carbon-haos) shows only the atomic orbitals on carbon that align with the $\ce{C-H}$ bond along the $x$-axis. Two of the $p$-orbitals are at 90 ° to the axis of the bond so only the $p_x$ and $s$-orbital on the carbon can contribute to the bond. If we add them together we get an $sp^3$ hybrid atomic orbital (HAO). It resembles a $p$-orbital mixed with an $s$-orbital, and that is exactly what it is. The proportion of s and p is 25 % s and 75 % p for the case of $sp^3$ HAO. All four will be identical in shape and aligned with each of the fours $\ce{C-H}$ in tetrahedral methane.

:::{figure} images/BD-MethaneHAO_2.png
:label: fig-03-carbon-haos
:alt: sp3 Hybrid Orbital on a Carbon Atom
:width: 85%
**A single sp{sup}`3` hybrid orbital**. SP{sup}`3` Hybrid atomic orbital available for constructing molecular orbitals. in methane. We will have four of these HAOs. The set of four $sp^3$ HAOs required using all four AOs (s, p{sup}`x`, p{sup}`y`, and p{sup}`z`). We can use this set of HAOs to construct MOs in a tetrahedral system. &#x2E3A; {span .bhw-small}`Image was made using Affinity Publisher.`
:::

In the end, $sp^3$ means a tetrahedral atom. [](#fig-03-carbon-haos-all) shows how we combined four AOs into four HAO for tetrahedral carbon.

:::{figure} images/BE-MethaneHAO_3.png
:label: fig-03-carbon-haos-all
:alt: sp3 Hybrid Orbital basis Set a Carbon Atom
:width: 70%
**sp{sup}`3` hybrid orbitals**. All sp{sup}`3` hybrid atomic orbitals available for constructing molecular orbitals in tetrahedral carbon systems. We started with four AOs that each had a different relationship with each bonded atom: the 2s and the 3p orbitals. We mathematically combined them into imaginary hybrid orbitals that align with each bond. Each of these four new $sp^3$ HAOs is identical in energy and aligned with each of the four bonds. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and Affinity Publisher.`
:::

(subsec-maw-mo-methanemos)=
### Molecular Orbitals for Methane Using HAO Theory

The MOs that describe the bonds are imagined to be each one of the four hybrid $sp^3$ AOs interacting with the $s$-orbital of the corresponding hydrogen atom in the bond. HAOs keep things simple when constructing MOs. We make a separate MO for each bond from a pair of AOs (in this case, one HOA and the AO of hydrogen). We did not do the complicated math to make a holistic combination of all the AOs to make global MOs (the truth). Instead, we made local MOs describing each bond separately (a lie, but a very useful lie).

:::{figure} images/BF-MethaneHAO_4.png
:label: fig-03-methanemosfromhoas
:alt: MOs for Methane
:width: 75%
**MOs for methane**. If we use $sp^3$ HOAs for carbon and combine them with the corresponding $s$-orbital in each $\ce{C-H}$ bond, we can quickly create a set of MOs that approximate the bonding and antibonding MOs of methane. Compare this with the true MO system described in [](#fig-03-methanemos). &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and Affinity Publisher.`
:::

All of these bonding MOs constructed from $sp^3$ hybrid orbitals have circular symmetry along the bond axis. If we rotate one atom in the bond, it’s still a circle; no difference. Bonds that have circular symmetry along their axis are called $\sigma$-bonds and can rotate freely.

(subsec-maw-mo-ethanemos)=
### Molecular Orbitals for Ethane—$\sigma$ bonds

Let us now interpret the structure of ethane using Lewis structure as shown in [](#fig-03-ethane). Ethane is very straightforward; we just plug the bonds together. Each carbon has four electron groups (all bonds; no lone pairs in this case) around it and so we can say that each is tetrahedral. The carbon-carbon bond rotates freely, not because it is drawn as a single line, but because it is described by a $\sigma$-bonding molecular orbital.


:::{figure} images/BG-EthaneMolecule.png
:label: fig-03-ethane
:alt: Lewis Structure of Ethane
:width: 20%
**Lewis structure of ethane**. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle.`
:::

In ethane, each of the two carbons bond with three hydrogens, as discussed above. The difference is the $\ce{C-C}$ bond. Here, we imagine the fourth $sp^3$ AO on each carbon interacting with a matching $sp^3$ AO from the other carbon to make the $\sigma$-orbital that describes the $\ce{C-C}$ bond. [](#fig-03-ethanehaos) depicts constructing molecular orbitals for ethane using a set of $sp^3$ HAOs.

:::{figure} images/BH-EthaneHAO_01.png
:label: fig-03-ethanehaos
:alt: Electronic Structure of Ethane
:width: 80%
**Electronic structure of ethane**. Each carbon is tetrahedral, so we are using $sp^3$ HAOs to construct the molecular orbitals. There are eight $sp^3$ HAOs in total (four from each carbon). Six will be used in constructing $\ce{C-H}$ bonds and two (one from each carbon) will be combined to construct the $\ce{C-C}$ bond. We will have six $sigma$-bonding MOs and six $\sigma^*$-antibonding MOs describing the six $\ce{C-H}$ bonds. There will be one $\sigma$-bonding MO and one $\sigma^*$-antibonding MO describing the $\ce{C-C}$ bond. Because the $\ce{C-C}$ $\sigma$-bonding MO has circular symmetry along the axis of the bond, the central bond in ethane can rotate. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and Affinity Publisher.`
:::

::::{admonition} {sc}`Review of general chemistry`
:class: bhw-deeper dropdown

The subjects of [hybrid atomic orbitals](https://openstax.org/books/organic-chemistry/pages/1-5-describing-chemical-bonds-valence-bond-theory) in the cases of [methane](https://openstax.org/books/organic-chemistry/pages/1-6-sp3-hybrid-orbitals-and-the-structure-of-methane), [ethane](https://openstax.org/books/organic-chemistry/pages/1-7-sp3-hybrid-orbitals-and-the-structure-of-ethane), & [ethene](https://openstax.org/books/organic-chemistry/pages/1-8-sp2-hybrid-orbitals-and-the-structure-of-ethylene), and how these hydrid orbital combine to make the [molecular orbitals](https://openstax.org/books/organic-chemistry/pages/1-11-describing-chemical-bonds-molecular-orbital-theory), are discussed in [chapter 1](https://openstax.org/books/organic-chemistry/pages/1-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. The nature of the $\ce{C-C}$ bond rotation in ethane and [Newman projection](https://openstax.org/books/organic-chemistry/pages/3-6-conformations-of-ethane) is presented in [chapter 3](https://openstax.org/books/organic-chemistry/pages/3-why-this-chapter)
::::

(subsec-maw-mo-ethanemos-b)=
### Molecular Orbitals for Ethene—$\pi$ Bonds

In the case of ethene, the molecular formula has two fewer hydrogen atoms. If we take $\ce{C2H4}$ and just plug the atoms together we end up with two single electrons, one on each carbon. The rules of Lewis structure say to avoid single electrons if possible and to fill the valence shells. We can accomplish both goals by placing two electron pairs between the carbon atoms. This is the famous double bond. You will recall the idea of double and triple bonds from your previous chemistry courses. The Lewis diagram is presented in [](#fig-03-ethene)

:::{figure} images/CA-EtheneBonds.png
:label: fig-03-ethene
:alt: Lewis Structure of Ethene
:width: 75%
**Lewis structure of ethene**. To satisfy the octet rule and other rules of Lewis structure, proposing the two pairs of electrons between the carbon atoms, the classic double bond, is the only option. &#x2E3A; {span .bhw-small}``Image was made using ChemDoodle and edited with Affinity Publisher.`
:::

There are three groups of electrons around each carbon atom: the two $\ce{C-H}$ bonds and the grouping of two electron pairs in the double bond. VSEPR theory states that the shape around each carbon will place these groups as-far-apart-as-possible and the location of the groups around the carbon will be described by a flat triangle. We were able to predict the electron arrangement and structure of ethene using only Lewis structure and VSEPR theory, but we cannot explain why the double bond between the carbon atoms will not rotate.

We know from VSEPR theory that the carbons in ethene are triangular. But VSEPR theory does not explain why all atoms of ethene are in the same plane and why the central carbon-to-carbon bond cannot rotate.

::::{admonition} {sc}`Review of general chemistry`
:class: bhw-deeper dropdown

The structure, naming and properties of alkenes are presented in [chapter 7](https://openstax.org/books/organic-chemistry/pages/7-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

We model planar triangular carbon atoms as being $sp^2$-hybridized. If the three groups around a carbon are in a 2-dimensional plane, we only need the atomic orbitals aligned with the $x$ and $y$ axes, not $z$. So we need only three of the four available AOs of the carbon: the $s$-orbital and the two $p$-orbitals in the $xy$ plane. These three AOs can be mathematically combined along each of the three bonds to create the three $sp^2$ hybrid AOs. Three orbitals gave us three orbitals. What about the unused $p$-orbital?

:::{figure} images/CB-EtheneHAO_01.png
:label: fig-03-haosethene
:alt: sp2 HAOs of Ethene
:width: 85%
**Hybrid Atomic Orbitals for planar carbon systems**. $sp^2$ HAOs are constructed by useing all the AOs that can interact with other atoms in the planar triangular system. Only orbitals aligned with the $xy$ plane are used in this system. The unused $p$-orbital aligned with the $z$-axis is unchanged. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and Affinity Publisher.`
:::

The extra $p$-orbital will be the one perpendicular to the $xy$ plane and it is unchanged. The other triangular carbon in ethene will also have a spare $p$-orbital perpendicular to the plane. If the planes of each triangle line up, then the two $p$-orbitals will be parallel along their two-fold axes of symmetry. Orbitals can combine if they have the same symmetry along a bond. Circles match with circles and dumbbells can match with dumbbells. This combination of two $p$-orbitals will create the famous $\pi$-orbital. This molecular orbital is lower in energy than the two original $p$-orbitals. If I were to rotate the triangular planes by spinning the bond, I would be moving the $p$-orbitals out of alignment and breaking the $\pi$-bond. This is why double bonds cannot rotate; we must break the bond and reform it as the rotation completes. That is a very high energy barrier,

:::{figure} images/CC-EtheneHAO_02.png
:label: fig-03-mosethene
:alt: Molecular Orbitals of Ethene
:width: 80%
**Molecular orbitals of ethene**. VSEPR theory shows us that the carbon atoms are planar triangular. We will use the three AOs in the $xy$ plane to make $sp^2$ HAOs. Combining these HAOs along their corresponding bonds gives us the $\sigma$-AOs that describe the connectivity of the molecule. Two $p$-AOs remain; one on each carbon. If the two planar carbons are coplanar, the two $p$-AOs can combine along their two-fold axis of symmetry to make the famous $\pi$ molecular orbital system.

The interaction energy for the $\pi$ MO system is less than for the $\sigma$ MO system, so the energies of the $\pi$ bonding and $\pi^*$ antibonding MOs can be estimated to be placed between the low energy $\sigma$ bonding MOs and the high-energy $\sigma^*$ antibonding MOs. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and Affinity Publisher.`
:::

In the end, all $sp^2$-hybridized means is a planar atom with a triangular set of three $\sigma$ bonds and a $\pi$-bond.

Observe that in the orbital energy diagram, the electrons in the bonding $\pi$-MO are higher in energy than the bonding $\sigma$-orbitals. Electrons in $\sigma$ bonding MOs tend to be low in energy and the corresponding anti-bonding orbitals are high in energy. Both are far away in energy from where orbitals of other molecules might interact with them. $\sigma$ bonds in alkanes are very nonreactive. The $\pi$-bonds have higher-energy electrons in the bonding orbitals and corresponding lower anti-bonding orbitals. They can react, given the right partner. Recall the bromination of alkenes from organic chemistry.

Groups of atoms that feature electronic arrangements that are more prone to changing than the $\sigma$ bonds of alkanes are called {sc}`functional groups`. They put the function into biochemistry; I also like to say that they bring the fun.

(subsec-maw-mo-tldr)=
## TLDR

I wrote a lot about molecular orbitals and the simplified method of constructing them using hybrid atomic orbitals for the geometry of the system ($sp^3$ for tetrahedral and $sp^2$ for for trigonal planar). When I began, I suggested that you might just skip to the end of this section and read this last part. While we will use Lewis diagrams almost exclusively in this book, the idea of the electronic structure of a molecule will be essential to understanding molecular structures that involve resonance and the chemistry of enzyme catalysis.

:::{admonition} {sc}`Did you skip to the end?`
:class: bhw-aside dropdown
You might recall [my offer to skip to the end](#sec-molecules-skiptoend). I hope this paragraph will inspire you to embrace the truth of the universe and retrace your steps in this textbook to review MO theory. 

Linus Pauling didn't skip. Because of his intuitive understanding of MO theory, He knew the truth about amide bonds and that enabled him to scoop the entire field of protein chemistry in the 1950’s, when he proposed the structures for the famous $\alpha$-helix and $\beta$-sheet.
:::

To summarize the previous two sections, let us take [](#fig-03-mosethene) and simplify it using a set of rules that will directly translate Lewis structure to the local molecular orbitals (MOs that describe individual bonds) constructed using hybrid atomic orbitals (atomic orbitals pre-calculated to align with the bonds).

The rules are…

- All single bonds are the same—combine two AOs or HAOs with circular symmetry along the bond.

  - The resulting bonding and anti-bonding $\sigma$-MOs will be at the top and bottom of the energy diagram for the MO system.
- All double bonds are the same—combine two $p$ AOs with two-fold symmetry along the bond.

  - The resulting bonding and anti-bonding $\pi$-MOs will lower and higher than the initial $p$-AO and will be above and below the centre of the MO energy diagram.
  - Conjugated systems occur when three or more $p$-AOs can line up on adjacent atoms. Three $p$-AOs produce three $\pi$-MOs. The math is simple: The lowest MO is simple addition. The next one has a node in the middle with opposite signs at each end and the next has two nodes (switches in sign), etc.
- All lone pairs are the same—leave them in the HAO they started in and don’t change them.

  - The resulting lone pair non-bonding MOs will be at the centre of the MO energy diagram.
- Electronegative elements like oxygen lower the energy of MOs that they are involved with. Just move these MOs downward in the diagram.

Observe how these rules are applied in the case of ethylene as presented in [](#fig-03-mosethenesimple). We will see these rules applied further as we discuss functional groups in section [](#sec-maw-fungroups).

:::{figure} images/CD-EtheneHAOSimple_01.png
:label: fig-03-mosethenesimple
:alt: Molecular Orbitals of Ethene
:width: 85%
**Molecular orbitals of ethene**. This is a simplified version of [](#fig-03-mosethene). The $\sigma$ bonds are described by bonding and anti-bonding MOs that are usually very high or low in energy. MOs from a reactant that is approaching are usually too far away in energy to significantly interact. The MOs available for interaction are in the middle of most MO energy diagrams; here it is the $\pi$ MOs that are most likely to be involved in reactions. MOs at intermediate energy levels can interact better with incoming MOs of nucleophiles. The MOs in the middle of our diagram are usually the ones associated with functional groups. &#x2E3A; {span .bhw-small}`Image was made using ChemDoodle and Affinity Publisher.`
:::

The $\pi$ MO system of the double bond defines the reactivity of ethylene. The $\sigma$ bonds are too far removed from energy levels that match up with likely reactants and we do not see them involved in reactions that occur in biochemistry. The alkene group was likely the first functional group that you explored in your previous organic chemistry education and it is also the first functional group that I chose to review in this course.

::::{admonition} {sc}`Bio-inorganic chemistry might be your thing`
:class: bhw-funfact dropdown

There is a whole field in chemistry dedicated to accessing these $\sigma$ bonds in chemical transformations using heavy metals and their freaky atomic orbitals to do amazing things. Some of these metals are used in biochemistry for similar purposes. I hope you are looking forward to our discussion vitamin B{sub}`12` and the role of cobalt later in the course.

Many biochemists investigate these amazing reactions and the metal cofactors that enable them. Bio-inorganic chemists investigate nature and take inspiration from nature to develope new metal based chemistries to improve our world.
::::