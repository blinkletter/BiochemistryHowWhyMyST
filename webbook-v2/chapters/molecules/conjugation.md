---
title: "Conjugation"
label: sec-molecules-conjugation
numbering:
  title:
    offset: 1
  heading_3: false
  heading_4: false
  figure:
    enumerator: "4.%s"
  table:
    enumerator: "4.%s"
  equation:
    enumerator: "4.%s"
---

% Source : textbook/chapters/molecules.tex
% Refs   : bibliography/molecules.bib (listed in myst.yml)
% Images : chapters/molecules/images/
% Labels : sec-molecules-*  fig-molecules-*  tab-molecules-*  eq-molecules-*
% A section page of chapter 3: the page title is the \section, `##` headings
% are its \subsections. Figure/table/equation numbers continue from the
% previous page; only the chapter landing page sets `start: 1`.


Functional groups with $\pi$ molecular orbital systems can combine their $\pi$ MOs if they are connected to each other. Groups with lone pairs that are adjacent to $\pi$ MOs have the option to adopt an electronic structure that makes a $p$ AO available to conjugate.

:::{figure} images/DA-Conjugation-01.png
:label: fig-03-conjugation-01
:alt: Examples of Conjugation
:width: 80%
**Examples of conjugation**. The left two molecules do not have conjugation. Conjugation requires two or more adjacent $\pi$ MO systems. {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
:::

(subsec-maw-conjugation-example1)=
## An Example of Conjugation

First let us consider the observation that butane rotates around the central bond to adopt conformers with minimal steric clash and butadiene prefers a planar structure that maximizes steric clash. There is clearly more going on in that central bond than just a $\sigma$ bond.

::::{admonition} {sc}`Organic chemistry review`
:class: bhw-deeper dropdown
The subject of [conjugation of $\pi$-bonds](https://openstax.org/books/organic-chemistry/pages/14-1-stability-of-conjugated-dienes-molecular-orbital-theory) is presented in [chapter 14](https://openstax.org/books/organic-chemistry/pages/14-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. The biologically relevant reaction of [nucleophilic addition to an alkene conjugated with a carbonyl group](https://openstax.org/books/organic-chemistry/pages/19-13-conjugate-nucleophilic-addition-to-a-b-unsaturated-aldehydes-and-ketones) is presented in [chapter 19](https://openstax.org/books/organic-chemistry/pages/19-why-this-chapter) .
::::

Here we will need MO theory to fully explain the observations. Lewis structure is often invoked to explain the preference for overall planar structure in butadiene through the use of resonance structures. I don’t like this approach because it sometimes requires us to propose ridiculously high-energy resonance contributors and then hand-wave how they are “minor” contributors (because they are ridiculous) but still important enough to cause the observed effect. Let us start with some observations that highlight the effect of conjugation on molecular structure.

The central $\ce{C-C}$ bond of butane can rotate freely at room temperature. It is a $\sigma$-bond with circular symmetry along the bond axis and the bond remains the same no matter how it spins. The maximum energy barrier to rotation is about 20 kJ mol⁻¹ and is due to steric clash of the methyl groups. This value is widely agreed and easily determined by experimental or computational methods {cite:p}`Murcko1996`. The central $\ce{C-C}$ bond of butadiene can also rotate freely, but the most stable conformations are when there is maximum steric interactions between the groups on either end of that bond. The energy maximum occurs at a torsion angle where steric clash is minimal. The energy required for bond rotation in butadiene is dominated by the electronic effect of conjugation and not steric interactions. 

Conjugation will be as important as steric clash in interpretting conformations of biomolecules, especially protein.

::::{admonition} {sc}`Activity`
:class: bhw-funfact dropdown

Go to the [notebook TBA](XXX) and use the *Python* notebooks there to repeat the calculation for the rotational energy profile of butane and butadiene. Try alternate molecules like ethane and propane for non-conjugated cases, and acrolein or an amide for the effect of conjugation on the energy of rotation. All the information you need will be in the notebooks.
::::

## Visualizing the Effect of Conjugation
We can visualize this by comparing the energy profile for bond rotation in the cases of butane and butadiene. We can calculate the energies with the central bond rotation set to any value using a computational chemistry tool. In this activity, I used the *Psi4* package to perform quantum calculations to obtain the energies at a set of torsional angle between zero and 180 °. In butane, this will take us from a *syn* conformation, where the bulky carbon groups are clashing, to the *anti* conformation, where the bulky groups are as far apart as possible.

::::{admonition} {sc}`Organic chemistry review`
:class: bhw-deeper dropdown
The subjects of [alkane conformations](https://openstax.org/books/organic-chemistry/pages/3-6-conformations-of-ethane) and the [conformational energy profile of butane](https://openstax.org/books/organic-chemistry/pages/3-7-conformations-of-other-alkanes) is presented in [chapter 3](https://openstax.org/books/organic-chemistry/pages/3-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. Conformations in cycloalkanes are explored in [chapter 4](https://openstax.org/books/organic-chemistry/pages/4-why-this-chapter).
::::

[](#fig-03-butane-pes) shows the result of the calculations for butane. We already know how this should appear and we see the expected result. Butane was a major example in conformational analysis in your previous organic chemistry studies. It’s all coming back and it’s all going to actually be useful this time around. Understanding preferred conformations of flexible molecules will help us to interpret sugar chemistry and protein structure. Every course that you have ever taken has been to prepare you for biochemistry.

<!-- Not using this image. replaced by interactive figure below.
:::{figure} images/DB-butane_scan_hf-631G.png
:label: fig-03-butane-pes
:alt: Rotation in Butane
:width: 70%
**Rotational energy profile for butane**. Results of a potential energy scan for torsional rotation at the central bond of butane. The results are close to experimental values. See the code that made this plot on [its notebook page](#sec-molecules-conjugation-butane-pes). {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
::: 
-->

<!--  The interactive version of the figure in the notebook -->
::::{figure}
:label: fig-03-butane-pes
:alt: Rotation in Butane
:align: center
:width: 70%
:::{embed} #molecules-conjugation-scan-butane-plotting-energy-plotly
:remove-input: true
:::
**Rotational energy profile for butane**. Results of a potential energy scan for torsional rotation at the central bond of butane. The results are close to experimental values. Hover over a point to see its angle and relative energy. See the code that made this plot on [its notebook page](#molecules-conjugation-scan-butane-plotting-energy-plotly). {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
::::

The interactive view in [](#fig-03-butane-interactive) shows the optimized structure of butadiene at each point of the scan. It uses the saved results, so the scan does not need to be run again. Drag the slider or press `Play` to watch the molecule turn about the central C–C bond.

<!--  The interactive version of the figure in the notebook -->
::::{figure}
:label: fig-03-butane-interactive
:alt: Rotation in Butane - interactive structures
:align: center
:width: 70%
:::{embed} #molecules-conjugation-scan-viewer-butane
:remove-input: true
:::
**Rotational of the Central Bond in butane**. Structure of butadiene at each point of the rotational scan. Drag the slider or press Play. Do you agree with the energy plot in [](#fig-03-butane-pes)? See the code that made this plot on [its notebook page](#molecules-conjugation-scan-butane-plotting-energy-plotly). {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
::::


<!-- :::{figure} images/DC-butadiene_scan_hf-6-31G.png
:label: fig-03-butadiene-pes
:alt: Rotation in Butadiene
:width: 70%
**Rotational energy profile for butadiene**. Results of a potential energy scan for torsional rotation at the central bond of butane. The conformations that have steric clash are lower in energy than the conformation with the least steric clash. Calculations were performed using a computational chemistry program. See the code that made this plot on [its notebook page TBA](XXX). {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)` 
:::
-->


Let us now consider the potential energy profile for bond rotation of butadiene shown in [](#fig-03-butadiene-pes).

<!--  The interactive version of the figure in the notebook -->
::::{figure}
:label: fig-03-butadiene-pes
:alt: Rotation in Butadiene
:align: center
:width: 70%
:::{embed} #molecules-conjugation-scan-butadiene-plotting-energy-plotly
:remove-input: true
:::
**Rotational energy profile for butadiene**. Results of a potential energy scan for torsional rotation at the central bond of butane. The conformations that have steric clash are lower in energy than the conformation with the least steric clash. Calculations were performed using a computational chemistry program. Hover over a point to see its angle and relative energy. See the code that made this plot on [its notebook page](#molecules-conjugation-scan-butadiene-plotting-energy-plotly). {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
::::

The interactive view in [](#fig-03-butadiene-interactive) shows the optimized structure of butadiene at each point of the scan. It uses the saved results, so the scan does not need to be run again. Drag the slider or press `Play` to watch the molecule turn about the central C–C bond.

::::{figure}
:label: fig-03-butadiene-interactive
:alt: Rotation in Butadiene - interactive structures
:align: center
:width: 70%
:::{embed} #molecules-conjugation-scan-viewer-butadiene
:remove-input: true
:::
**Rotational of the Central Bond in butadiene**. Structure of butadiene at each point of the rotational scan. Drag the slider or press Play. Do you agree with the energy plot in [](#fig-03-butadiene-pes)? See the code that made this plot on [its notebook page](#molecules-conjugation-scan-butadiene-plotting-energy-plotly). {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
::::


Compare the plot in [](#fig-03-butane-pes) to the rotational energy scan for butadiene presented in [](#fig-03-butadiene-pes). We observe that the *syn* and *anti* conformers, both of which have significant steric clash, are the lowest in energy. To be conjugated, all of the atoms of the alkene groups must be in the same plane. The *syn* conformation shows the most steric clash and this pushes the stable conformation away from perfectly planar. Yet, we still see the demands of conjugation here; the system is trying to be planar and a dihedral angle of about 40 ° is a close as it can get. When the torsion angle approaches 90 °, we see an energy maximum. We are as far away from the planar ideal as possible here, and the two double bonds no longer have an electronic connection. They are now truly two separate $pi$-systems.

Conjugation of the two double bonds can create a larger, lower-energy $\pi$ system if the two double bonds are in the same plane. When the torsional angle is at 90 °, the $\pi$ systems of the double bonds cannot interact and we lose the stabilization of conjugation. In butadiene, conjugation has a greater effect on conformation than steric clash. Now that we have a greater faith that conjugation is a real observable phenomenon, let us propose some models to explain it. We can then hypothesize observations based on these models and test our hypotheses from the comfort of our chairs using computational chemistry.

(subsec-maw-conjugation-visualize)=
## Visualizing Steric and Electronic Contribution to the Energy

We can visualize the effect of conjugation in the case of bond rotation in butane compared to butadiene. In [Figures {number}](#fig-03-butane-gaussian) and [{number}](#fig-03-butadiene-gaussian), I am attempting to show the contribution of steric and electronic effects that define the shape of the potential energy curves for bond rotation. In butane, we have the two steric effects of the two types of steric clash in the molecule: the $\ce{CH3}$ vs $\ce{CH3}$ clash and the lesser $\ce{H}$ vs $\ce{CH3}$ clash. In butadiene we have similar clashes when the terminal methylene ($\ce{CH2}$) groups are in a *syn* conformation, and when they are in an *anti* conformation where the steric clash is between the methylene group and a hydrogen atom.

In butane, the maximum steric clash costs about 25 kJ mol⁻¹ (according to the quantum calculation using a low level of theory). The steric clashes account for all the features of the potential energy profile for the bond rotation. In butadiene, the steric clashes cost less energy. The larger bond angles in the $sp^2$ carbon systems results in the groups being farther apart when they come toward each other. The maximum steric clash seems to cost about 15 kJ mol⁻¹. However, steric clash alone does not explain the energy profile. There is an increase in energy of the system as the stabilizing benefits of conjugation are lost when the bond torsion approaches 90 °. The cost of breaking conjugation seems to be about 25 kJ mol⁻¹, making it the largest effect in determining the stable conformations of butadiene.

<!-- :::{figure} images/DD-butane_scan_gaussian2.png
:label: fig-03-butane-gaussian
:alt: Rotation in Butane with Components
:width: 70%
**Rotational energy profile for butane**. This is a version of [](#fig-03-butane-pes) in which I have added the individual contributions to the energy of rotation. Here we see that there are two kinds of steric clash that combine to create the energy profile: The $\ce{CH3-CH3}$ clash of the terminal methyl groups is the major energy barrier and the $\ce{H-CH3}$ clash of a terminal methyl group with one of the two hydrogen atoms is the other energy barrier. When combined, they account for the shape of the energy profile. See the code that made this plot on [its notebook page TBA](XXX). {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
:::
 -->

::::{figure}
:label: fig-03-butane-gaussian
:alt: Rotation in Butane energy contributors
:align: center
:width: 70%
:::{embed} #molecules-conjugation-scan-butane-gaussian-contribution-plotly
:remove-input: true
:::
**Rotational energy profile for butane**. This is a version of [](#fig-03-butane-pes) in which I have added the individual contributions to the energy of rotation. Here we see that there are two kinds of steric clash that combine to create the energy profile: The $\ce{CH3-CH3}$ clash of the terminal methyl groups is the major energy barrier and the $\ce{H-CH3}$ clash of a terminal methyl group with one of the two hydrogen atoms is the other energy barrier. When combined, they account for the shape of the energy profile. See the code that made this plot on [its notebook page](#molecules-conjugation-scan-butane-gaussian-contribution-plotly). {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
::::


<!-- :::{figure} images/DE-butadiene_scan_Gaussian2.png
:label: fig-03-butadiene-gaussian
:alt: Rotation in Butadiene with Components
:width: 70%
**Rotational energy profile for butadiene**. This is a version of [](#fig-03-butadiene-pes) in which I have added the individual contributions to the energy of rotation. Here we see that there are two kinds of steric clash that combine to create the energy profile: The $\ce{CH2-CH2}$ clash of the terminal methylene groups is the major energy barrier and the $\ce{H-CH2}$ clash of a terminal methylene group with one of the two hydrogen atoms is the other energy barrier. When combined, they do not account for the shape of the energy profile. There is a third contribution. A destabilization of the molecule occurs around 90 °. This is the electronic cost of breaking conjugation as the bond is twisted out of the planar ideal. See the code that made this plot on [its notebook page](#molecules-conjugation-scan-butadiene-gaussian-contribution-plotly). {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
:::
 -->

::::{figure}
:label: fig-03-butadiene-gaussian
:alt: Rotation in Butadiene energy contributors
:align: center
:width: 70%
:::{embed} #molecules-conjugation-scan-butadiene-gaussian-contribution-plotly
:remove-input: true
:::
**Rotational energy profile for butadiene**. This is a version of [](#fig-03-butadiene-pes) in which I have added the individual contributions to the energy of rotation. Here we see that there are two kinds of steric clash that combine to create the energy profile: The $\ce{CH2-CH2}$ clash of the terminal methylene groups is the major energy barrier and the $\ce{H-CH2}$ clash of a terminal methylene group with one of the two hydrogen atoms is the other energy barrier. When combined, they do not account for the shape of the energy profile. There is a third contribution. A destabilization of the molecule occurs around 90 °. This is the electronic cost of breaking conjugation as the bond is twisted out of the planar ideal. See the code that made this plot on [its notebook page](#molecules-conjugation-scan-butadiene-gaussian-contribution-plotly). {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
::::


Conjugation can trump VSEPR considerations when proposing structures. The most stable conformations in butane prefer groups on the two central carbons to be staggered to minimize steric clash. This follows the “as far apart as possible” goals defined in VSEPR theory. In the case of butadiene, the terminal groups prefer to be in the same plane and will be eclipsed. This is because the energy stabilization due to combining the two $\pi$ systems into a single, larger system is greater than the costs incurred by adopting the required planar conformation.

This idea of conjugation enforcing a planar arrangement in a system that might otherwise prefer another conformation due to steric clash or VSEPR theory will be important when we explore the structure of amide groups in proteins and nucleotide bases in DNA and RNA. The idea of conjugation that you learned in your organic chemistry studies and have explored again in this chapter will return several times throughout this course.

In kindergarten, you learned the alphabet so that you could eventually read this book. Now, you are benefitting from the organic chemistry that you learned as a foundation for biochemistry. We will keep building on our previous knowledge throughout this course. From the English alphabet to the basic reactions of organic chemistry and into the world of living chemistry, there is only forward. Knowledge has no reverse gear.

(subsec-maw-conjugation-lewis)=
## Interpreting Conjugation Using Lewis Diagrams

I told you above that I disapprove of using Lewis structures to express conjugation. However, this is probably how it was taught to you, so I’ll hold my tongue and present it for you again.

::::{admonition} {sc}`Organic chemistry review`
:class: bhw-deeper dropdown
The subjects of [resonance](https://openstax.org/books/organic-chemistry/pages/2-4-resonance), [resonance structures](https://openstax.org/books/organic-chemistry/pages/2-5-rules-for-resonance-forms) and [expressing resonance structures](https://openstax.org/books/organic-chemistry/pages/2-6-drawing-resonance-forms) is presented in [chapter 2](https://openstax.org/books/organic-chemistry/pages/2-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::


The Lewis structure for butadiene can be expressed in the standard manner and can also be presented as alternate “resonance structures.” [](#fig-03-butadiene-resonance) presents some options for different electronic structures that can interconvert by resonance. The major contributor is the canonical Lewis structure in the middle of the diagram. The two other resonance contributors imagine splitting charges and are much less likely electronic arrangements. Both of those resonance contributors feature a double bond in the centre of the butadiene. We observe that butadiene prefers to be planar across all four carbon atoms. That fact supports the idea that, at least to a minor extent, the two alternative contributors allow electron delocalization and lower the energy of the system. Remember, electrons prefer to be as far apart as possible, and delocalization gives them more room.

:::{figure} images/DF-resonance_structure1.png
:label: fig-03-butadiene-resonance
:alt: Resonance in Butadiene
:width: 70%
**Resonance contributors for butadiene**. The two resonance contributors with split charges violate the rules of Lewis structure by splitting charges in the molecule. Still, they contribute enough to the system that we observe the effect of resonance in the preference for a planar system across the molecule. {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
:::

The key realization of these Lewis structure resonance contributors is that if an atom is drawn as $sp^2$ hybridized in any one contributor, it must be $sp^2$ in every other contributor. Resonance is movement of electrons, not movement of atoms; the atoms must already be where they need to be. To enjoy the benefits of conjugation the structure of butadiene must be planar at every carbon, and the central carbons are coplanar with the terminal carbons. If this is true, we can then draw the three resonance contributors presented in [](#fig-03-butadiene-resonance)

(subsec-maw-conjugation-mo)=
## Interpreting Conjugation Using MO Diagrams

::::{admonition} {sc}`Organic chemistry review`
:class: bhw-deeper dropdown
The subject of conjugation and the [MO theory of resonance](https://openstax.org/books/organic-chemistry/pages/14-1-stability-of-conjugated-dienes-molecular-orbital-theory) is presented in [chapter 14](https://openstax.org/books/organic-chemistry/pages/14-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

The alternate resonance structures expressing conjugation within butadiene that were presented in [](#fig-03-butadiene-resonance) are patently ridiculous. Splitting charges for no reason makes no sense. However, we do observe the effects of conjugation as demonstrated by our bond rotation experiments presented in [Figures {number}](#fig-03-butane-pes) and [{number}](#fig-03-butadiene-pes) and in [Figures {number}](#fig-03-butane-gaussian) and [{number}](#fig-03-butadiene-gaussian). Proposing resonance contributors is a fine “hand waving” argument to explain the observation associated with conjugation, however molecular orbital theory will get us closer to the truth.

Let us reconsider the $\pi$-MO system for ethylene, as presented in [](#fig-03-mosethene) and [](#fig-03-mosethenesimple), we took two adjacent $p$-atomic orbitals (AOs) and combined them to make two $\pi$-MOs. Recall how, when combining two AOs, the two new MOs are higher and lower in energy than the original AOs. Adding two $p$-orbitals together creates the bonding MO and subtracting them creates the anti-bonding MO. Observe that the positive combination yielded an MO with a continuous lobe of electron density and the negative combination split the lobe with a node, where the sign changes. How much is the energy split? We can estimate it using a mathematical trick called Hückel molecular orbital theory (HMOT). I won’t describe it here, but the result is that, if we say the splitting for a two-carbon $\pi$-system has a value of 1.0, we can calculate the relative splitting of more extended $\pi$-systems.

Let us now compare a molecule with two separated alkene functional groups, 1,4-pentadiene, with a similar molecule in which there are two conjugate alkene groups, butadiene. The MO energy diagrams for the $\pi$ MO systems of these two cases are presented in [Figures {number}](#fig-03-conjugationmos1) and [{number}](#fig-03-conjugationmos2).

:::{figure} images/DG-ConjugationMOs1.png
:label: fig-03-conjugationmos1
:width: 90%
:alt: Molecular Orbitals in Non-conjugated System
**Molecular orbitals in a non-conjugated system**. The two alkene groups each have a pair of $\pi$ MOs from the combination of the two $p$ AOs that combine to make each separated $\pi$ system. {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
:::

:::{figure} images/DH-ConjugationMOs2.png
:label: fig-03-conjugationmos2
:alt: Molecular Orbitals in a Conjugated System
:width: 90%
**Molecular orbitals in a conjugated system**. The two alkene groups are adjacent and, if coplanar, conjugated. The four $p$ AOs combine into four $\pi$ MOs. This is a different electronic arrangement than in the non-conjugated case. This system is lower in energy than two separate alkene groups. {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)`
:::

In the non-conjugated case of 1,4-pentadiene, we observe that the two separate alkene groups have MO systems nearly identical to the case of ethylene. In the conjugated case of butadiene, we observe that the $\pi$ MO system of four MOs requires a more complicated set of combinations. However, it can be simply modelled by starting with the lowest energy MO as the result of a total positive combination and placing a node in the next MO and adding nodes as we move up the diagram. Take note that the signs of the lobes for the highest-occupied molecular orbital are opposite. This is important in interpreting electrocyclic reactions like the Diels-Alder reaction. which is important in the biosynthesis of natural products from terpenes (a type of lipid). 

::::{admonition} {sc}`Organic chemistry review`
:class: bhw-deeper dropdown
The [Diels-Alder reaction](https://openstax.org/books/organic-chemistry/pages/14-4-the-diels-alder-cycloaddition-reaction) and the ideas of highest occupied and lowest unoccupied MOs (HOMOs and LUMOs) is presented in [chapter 14](https://openstax.org/books/organic-chemistry/pages/14-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

The point of the two energy diagrams that I presented in [Figures {number}](#fig-03-conjugationmos1) and [{number}](#fig-03-conjugationmos2) is to demonstrate the effect of conjugation on the energy of the system. The energy of the $\pi$ system will be set by the energy of the electrons involved. In the non-conjugated case, the electrons are in two identical $\pi$ MOs representative of the two separate alkene groups. If we say that these are at $-1.0$ energy units (relative to the initial $p$-AOs) we can then observe from the HMOT calculations that the relative energies of the two occupied MOs in the butadiene system are at $-0.62$ and $-1.62$ energy units. If we add up the energies of all the electrons in each case we get a bonding energy of $-4.0$ energy units for the non-conjugated pentadiene and $-4.48$ energy units for the conjugated butadiene. We could thus say that conjugating the two double bonds provided an extra $0.48$ energy units of stabilization energy compared to when they are not conjugated. Breaking up the conjugation by rotating the central bond of butadiene raised the energy of the system. This extra stabilization due to conjugation is why butadiene prefers a planar conformation.

::::{admonition} {sc}`There's an app for that`
:class: bhw-aside dropdown
If you want to see results for HMOT these calculations yourself you can use the [free HULIS app](https://ctom-ism2.github.io/hulis/index.shtml) from Aix Marseilees Université. The screenshot below shows the result for the lowest-energy $\pi$-MO in butadiene. Compare this to the lowest MO in [](#fig-03-conjugationmos2). See the [notebook page TBA](XXX) for instructions on using the HULIS app.

```{image} images/DI-Hulis.png
:alt: DI Hulis
:align: center
:width: 60%
```
::::

(subsec-maw-conjugation-conjugation)=
## A Conclusion for Conjugation

In [](#subsec-maw-conjugation-example1) we demonstrated the effect of conjugation in the case of butadiene using a computational chemistry experiment. We calculated the energy of butadiene as the central bond was rotated. It is drawn as a single bond in Lewis structure and should rotate easily. We observed a large energy cost for moving the two alkene groups out-of-plane with each other. The explanation is the electronic effect of conjugation. In [](#subsec-maw-conjugation-visualize) we analyzed the data from the experiment and showed that the energy barrier for rotation of butadiene was not due to steric effects and must be due to an electronic preference for a planar structure. Again, the reason was interpreted to be conjugation. To explain these observations, we invoked the idea of resonance contributors to show that the central bond had partial double-bond character in [](#subsec-maw-conjugation-lewis). In [](#subsec-maw-conjugation-mo), I used a “back-of-the-envelope” numerical method to estimate the relative energies of the $\pi$-MO systems in conjugated and non-conjugated molecules and showed that conjugation provides an extra stabilization.

As we move forward in this course, we will observe that amine groups in DNA and RNA bases are planar, due to conjugation. We will soon be exploring why the amide group, which connects amino acids together in protein chains, is planar and highly polar. We will never leave organic chemistry behind in this course; it will be our trusty sidekick throughout our biochemistry adventure.

