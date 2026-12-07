---
title: "Reaction Mechanisms and Kinetics"
label: sec-molecules-mech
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

Chemical reactions usually involve structural change in a molecule. As new bonds are made and others are broken, the energy of the system changes. Molecules are most stable when the octet rule is obeyed and all atoms are at their preferred bond distances from each other. The process of making and breaking bonds requires energy to stretch a bond to the breaking point or to push the electrons of a nucleophile into a happy octet to start the formation of a new bond. While bonds are breaking and forming, we will be at much higher energies than the initial or final states.

(subsec-maw-mech-ts)=
### The Transition State

::::{admonition} {sc}`Organic chemistry review`
:class: bhw-deeper dropdown
The subject of [transition states and reaction coordinates](https://openstax.org/books/organic-chemistry/pages/6-9-describing-a-reaction-energy-diagrams-and-transition-states) is presented in [chapter 6](https://openstax.org/books/organic-chemistry/pages/6-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

Somewhere between the start and finish of a change will be the highest energy point. Before this point, the system would relax back to starting material; after this point it will fall forward to product; at this exact point, we don’t know which way it will go. This is the *transition state*.

Let us return to the concerted addition of an alcohol to an aldehyde that was presented in [](#subsec-maw-fungroups-reactmech) and Figure [{number}](#fig-03-nucadditioncarbonylmech02). I will present that reaction again using a reaction coordinate diagram in Figure [{number}](#fig-03-reaction-coord-concerted). The initial state and the final state are low in energy. The transition state is high in energy and has many partially formed and broken bonds. Observe that all the dotted lines in the transition state structure correspond to the curved arrows of the reaction mechanism. “Arrow pushing” in organic chemistry is just a way of showing what bonds are breaking or forming as the change occurs (and exactly where the electrons are coming from and going to).

:::{figure} images/FA-coordinatediagramCK.png
:label: fig-03-reaction-coord-concerted
:alt: Reaction Coordinate for a Concerted Reaction
:width: 80%
**Reaction coordinate for a concerted reaction**. This addition reaction occurs in a single step. The diagram is based on the reaction scheme presented in [](#fig-03-nucadditioncarbonylmech02), which imagines an enzyme catalyzing the addition. Observe that the structures of the initial and final states as well as the transition state are different. They are each located in distinct regions of the reaction coordinate. We will soon be discussing enzyme catalysis and will learn that enzymes are generally observed to interact most strongly with the transition state of a reaction. We can design inhibitors to interfere with enzyme activity by matching them to the structure of the transition state rather than the starting material. &#x2E3A; {span .bhw-small}`Image created in *ChemDoodle* and edited in *Affinity Publisher*.`
:::

(subsec-maw-mech-ts-b)=
### Reaction Rates

::::{admonition} {sc}`General chemistry review`
:class: bhw-deeper dropdown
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
:width: 80%
**Reaction coordinate for a two-step reaction**. This is an example of an $\rm S_N1$-like mechanism. The departure of the leaving group to form a high-energy intermediate is the first step. We see a similar mechanism in enzymes that cut sugar polymers, like starch or cellulose. There are a large variety of these enzymes and they all have subtle differences to their mechanisms. But, thanks to the Hammond postulate, we can propose that the transition state resembles the cationic intermediate. Later in this course, when we are examining a few examples of enzyme mechanism in more detail, we will return to this topic. &#x2E3A; {span .bhw-small}`Image created in *ChemDoodle* and edited in *Affinity Publisher*.`
:::

There are two transition states in the diagram, but which is the most important? the answer is that the highest energy point in the diagram controls the rate of the reaction. The transition state that represents this point is the TS for the *rate-determining step*. In the case of $\rm S_N1$ substitution involving a stabilized carbocation intermediate, the formation of the carbocation is the rate-determining step. The subsequent addition of a nucleophile is generally very rapid.

::::{admonition} {sc}`Organic chemistry review`
:class: bhw-deeper dropdown

A discussion of the [Hammond postulate](https://openstax.org/books/organic-chemistry/pages/7-10-the-hammond-postulate) is presented in [chapter 7](https://openstax.org/books/organic-chemistry/pages/7-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax. An [interpretation of the $\rm S_N1$ mechanism](https://openstax.org/books/organic-chemistry/pages/11-5-characteristics-of-the-sn1-reaction) using the Hammond Postulate is presented in [chapter 11](https://openstax.org/books/organic-chemistry/pages/11-why-this-chapter)
::::

In this case, we have a fairly good idea of what the TS looks like. It will closely resemble the carbocation intermediate. High-energy intermediates are similar in energy to the transition state. The structure of the transition state will therefore will be more closely related to the intermediate compared to the products (or reactants) that are greatly different in energy. Recall Hammond’s postulate and how it predicts that the transition state leading to and from the carbocation intermediate is very similar to the two nearby transition states. This means that anything that lowers the energy of the intermediate will lower the energy of the transition states by a similar amount.

Enzymes in biochemistry usually are designed to provide the greatest effect on the energy of high-energy intermediates or their related transition states. Lowering the energy of the intermediate and the transition states on either side will accelerate the reaction.

