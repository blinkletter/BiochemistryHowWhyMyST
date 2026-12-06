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

TODO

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
