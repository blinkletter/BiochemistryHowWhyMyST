---
title: "Equilibrium"
label: sec-molecules-equil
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

Imagine a river that flows slowly down a gentle valley and kayakers can paddle downstream and upstream. There will likely be more paddlers downstream because that is the easier direction to go, but kayakers like room around themselves, so there will be lots upstream as well. When we have a large number of kayakers, we might observe that the ratio of downstream to upstream eventually stabilizes at 10 to 1. The two groups could be considered to be in equilibrium if the ratio is not changing over time. Chemical reactions that do not have large differences in energy between reactants and products can also reach a final state where concentrations are not changing but measurable amounts of both are observed. Reactions that reach equilibrium like this are reversible in biochemistry.

::::{admonition} {sc}`General chemistry review`
:class: bhw-deeper dropdown

You will recall these concepts of thermodynamics from your general chemistry courses. You can review [enthalpy](https://openstax.org/books/chemistry-atoms-first-2e/pages/9-3-enthalpy), [entropy](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-2-entropy), [free energy](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-4-free-energy), and [equilibrium constants](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-2-equilibrium-constants) in [chapter 9](https://openstax.org/books/chemistry-atoms-first-2e/pages/9-introduction), [chapter 12](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-introduction), and [chapter 13](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.
::::

Now imagine a waterfall. Kayakers love plunging down waterfalls. In this situation we might observe that all the kayakers end up at the bottom of the waterfall over time. Chemical reactions that have a large difference in energy are often considered to be unidirectional. If no reactant can be detected then we don’t have a measurable equilibrium, we have a one-way trip.

How is equilibrium even possible? Any energy difference at all should result in a process sliding completely downhill. If my pool table is not level, all the balls end up at one end. The answer lies in the laws of thermodynamics.

(subsec-maw-equil-thermo)=
## Thermodynamics

Taxes and statistics both enable the decisions of your government; enthalpy and entropy both decide the fate of a chemical change. Enthalpy is the energy difference between the initial state and the final state. As bonds change, the energy of the molecule is changing. If the system is to remain at room temperature then it will need to give off heat (an exothermic reaction) or absorb heat (an endothermic reaction). A negative enthalpy change from reactant to product is an exothermic change; the system contains less energy after the change and that energy was released as heat. We might say the reaction change was “downhill” in energy in that case. Entropy arises from the statistics of a system. A state that has more arrangements at the same energy level is more likely than a state that has fewer arrangements. A negative change in entropy means that there are fewer equivalent states available in the system and that it is statistically “less likely”. Both enthalpy and entropy must be considered to evaluate an equilibrium.

::::{admonition} {sc}`Organic chemistry review`
:class: bhw-deeper dropdown

An very brief introduction to the concepts of [thermodynamics and equilibrium](https://openstax.org/books/organic-chemistry/pages/6-7-describing-a-reaction-equilibria-rates-and-energy-changes) is presented in [chapter 6](https://openstax.org/books/organic-chemistry/pages/6-why-this-chapter) of “[Organic Chemistry](https://openstax.org/details/books/organic-chemistry)” by McMurry at OpenStax.
::::

Let us consider the analogy of kayakers on a slow river. We found that the equilibrium ratio was 10 to 1, favouring downstream. Why are all the kayakers not down the river. The answer is that kayakers like to spread out. If they were in a flat pond, they would likely be evenly distributed across the surface. On a river with a small energy difference between upstream and down, they are mostly downstream at equilibrium but some are upstream.

Every reaction will have a value for the change in standard enthalpy, $\Delta H^\circ$, and a change in standard entropy, $\Delta S^\circ$. The small circle above each symbol indicates that the value is for standard conditions. Standard conditions are standard temperature (25 °C or 298 K), standard air pressure (1 atm or 101 kPa) and setting all concentrations in the observed system to a value of 1 mol L⁻¹.

(subsec-maw-equil-keq)=
## Equilibrium Constants

You will recall the idea of equilibrium constants. When a reaction reaches a point where concentrations of reactants and products are no longer changing, we are at equilibrium. If were are able to measure all concentrations then we can calculate the equilibrium constant, $K_{eq}$. For a simple change between two different states, A and B, we can define an equilibrium as… Recall that the value of the equilibrium constant is the concentrations of the product divided by the concentrations of the reactants. For an example of how enthalpy and entropy combine to define chemical equilibrium, let us consider the energy profile for bond rotation of butane that was presented in [](#subsec-maw-conjugation-example1) and presented again in [](#fig-03-butane-equilibrium).

```{math}
K_{eq} = \frac{[A]}{[B]}
```

```{math}
\ce{A <=>[K_{eq}] B}
```

If we measure the ratio of the two conformations of butane at standard temperature, we would observe that the value of the equilibrium constant for the change from *gauche* to *anti* is $K_{eq} = 0.26\ \mathrm{}$. That corresponds to an energy difference of −3.4 kJ mol⁻¹. We have used quantum calculations to show that the enthalpy difference is −3.8 kJ mol⁻¹, as shown previously in [](#fig-03-butane-pes), and presented again for the full bond rotation in [](#fig-03-butane-equilibrium). The real, measurable heat energy for the difference between the *gauche* and *anti* conformations is that enthalpy value of $\Delta H^\circ = -3.8\ \mathrm{kJ\,mol^{-1}}$ and yet the equilibrium is behaving as if that energy difference was −3.4 kJ mol⁻¹. The reason for this discrepancy is entropy.

:::{figure} images/EA-butane_scan_hf-631G-previous3.png
:label: fig-03-butane-equilibrium
:alt: Full Rotation in Butane with Components
:width: 70%
**Complete rotational energy profile for butane**. This is a version of [](#fig-03-butane-pes) in which I have extended the $x$-axis to include the full turn of the central bond of butane. There is one state (*anti*) that is the energy minimum and two equivalent states that represent a second stable conformation (*gauche*). The enthalpy difference between the two options is 3.8 kJ mol⁻¹. See the code that made this plot on [its notebook page TBA](#notebook-molecules-butane-pes). {sc}`[cc by-nc-sa](#sec-images-molecules-byauthor)` 
:::

(subsec-maw-equil-freeenergy)=
## Entropy and Free Energy

The calculated enthalpy difference between the two stable conformers, *gauche* and *anti*, is about −3.8 kJ mol⁻¹ and the equilibrium constant disagrees with this value and indicates that the difference in energy is −3.4 kJ mol⁻¹.

:::{admonition} {sc}`Don't trust the machines`
:class: bhw-deeper dropdown
The computational methods that I used to determine the energy difference between the two stable conformers calculate only electronic energy, not the whole system. I am missing vibrational and rotational components to the total energy, although these are usually very small. Most importantly, a single molecule has no concept of entropy. The universe cannot perform statistics with a sample of one. Entropy arises from populations of molecules. There are ways to calculate the entropy within the molecule using vibrational analysis, but we will always be missing the effects of interactions with other molecules in a condensed phase. The value given here represents enthalpy only. 
:::


Remember that the equilibrium constant is not defined by enthalpy only. It is related to a combination of enthalpy (real energy of the change) and entropy (statistical likelihood for the change) and this combination is called free energy. The standard free energy, $\Delta G^\circ$, for a change is related to equilibrium constant, $K_{eq}$, by the following equation… 
```{math}
K_{eq} = e^{-\frac{\Delta G^\circ}{RT}}
```
…where R is the gas constant and T is the absolute temperature.

The energy that defines the equilibrium constant, $\Delta G^\circ$ for the change from *gauche* and *anti*, has been revealed to be −3.4 kJ mol⁻¹. We have calculated the change in standard enthalpy, $\Delta H^\circ$ to be −3.8 kJ mol⁻¹. We can now calculate the change in standard entropy, $\Delta S^\circ$, using the Gibbs equation. Let us do the math. We know the following values… 

```{math}
:enumerated: false
\begin{aligned}
\Delta G^\circ &= -3.4\ \mathrm{kJ\,mol^{-1}} \\
\Delta H^\circ &= -3.8\ \mathrm{kJ\,mol^{-1}} \\
T &= 298\ \mathrm{K} \\
\end{aligned}
```
Using [Eq. {number}](#eq-03-gibbs), we calculate that the value of $\Delta S^\circ$ is −1.3 J mol⁻¹ K⁻¹. Is this a reasonable value?
```{math}
:label: eq-03-gibbs
\begin{aligned}
\Delta G^\circ &= \Delta H^\circ - T\Delta S^\circ \\
-3,400 &= -3800 - 298\Delta S^\circ \\
\Delta S^\circ &= \frac{400}{-298} \\
\Delta S^\circ &= -1.34 \\
\end{aligned}

```

::::{admonition} {sc}`General chemistry review`
:class: bhw-deeper dropdown

The math of the [Gibbs equation](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-4-free-energy) is discussed in [chapter 12](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.
::::

The change in entropy of a system can be calculated by comparing the total number of states in the reactants to the products. In a simple case, like the bond rotation between the *gauche* and *anti* conformations, we may be able to estimate the entropy change using such a statistical treatment. The *gauche* state has two equivalent states and the most stable *anti* conformation is a single state. If a state can exist in more arrangements compared to another state, it is statistically more likely. Entropy can be calculated from the number of microstates (arrangements) using an equation derived from the third law of thermodynamics. where R is the gas constant, $W_R$ is the number of energy-equivalent states in the reactant and $W_P$ is the number of energy-equivalent states in the product. In our case we can say that $W_R$ represents the number of equivalent *gauche* states and $W_P$ represents the number of equivalent *anti* states. So $W_R = 2$ and $W_P = 1$.

```{math}
:label: eq-03-entropyeqn
\Delta S^\circ = R\ln{\frac{W_P}{W_R}}
```

::::{admonition} {sc}`Chemistry & physics review`
:class: bhw-deeper dropdown

Entropy was discussed in both your introductory chemistry and physics courses. Every course you have ever taken has prepared you for biochemistry. Biochemistry has always been your destiny; embrace it.

You can review how to [calculate entropy](https://openstax.org/books/college-physics-2e/pages/15-7-statistical-interpretation-of-entropy-and-the-second-law-of-thermodynamics-the-underlying-explanation) from populations of equivalent states in [Chapter 15](https://openstax.org/books/college-physics-2e/pages/15-introduction-to-thermodynamics) of “[College Physics, 2{sup}`nd` ed.](https://openstax.org/details/books/college-physics-2e)” by Dirk et al. at OpenStax. A shorter treatment of the [subject of entropy](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-3-the-second-and-third-laws-of-thermodynamics) is also presented in [chapter 12](https://openstax.org/books/chemistry-atoms-first-2e/pages/12-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.

Take note that in both of those textbooks, the authors use the Boltzmann constant, $k_B$, rather than the gas constant, $R$. They get entropy in units of J K⁻¹. If we want units of J mol⁻¹ K⁻¹, we will need to divide by Avogadro’s number, $N$. You might recall that ${}^{k_B}\!/_{N} = R$.
::::

Using those values we can calculate that $\Delta S^\circ = -5.8\ \mathrm{J\,mol^{-1}\,K^{-1}}$. This is more negative than the observed value, but it is in the ball park. The real world is more complicated than can be captured in our simple idea of two states vs one. Butane has many vibrating bonds. The *gauche* conformation experiences more steric strain and this constrains some of the bond vibrations compared to the *anti* conformation. We can say that the *gauche* conformation has more microstates than the *anti* (2 to 1), but this is counteracted by the fact that the bond vibrations in the *gauche* conformation have fewer options, and represent a lower entropy. We can conclude that the true entropy change will be more positive than $−5.8\ \rm{J\, mol^{-1}\, K^{-1}}$ and the value of $−1.3\ \rm{J\, mol^{-1}\, K^{-1}}$ is consistent with that.
<!-- than −5.8 J mol⁻¹ K⁻¹ and the value of −1.3 J mol⁻¹ K⁻¹ is consistent with that. -->
(subsec-maw-equil-freeenergyinbiochem)=
## Free Energy in Biochemistry

The standard free energy, $\Delta G^\circ$, is a combination of the enthalpy and entropy of the reaction. The standard value is only true if all concentrations are unity. What is the actual free energy difference between the initial and final state of a reaction in a real cell, where concentrations are never anywhere near 1 mol L⁻¹? There is another aspect of chemical energy—concentration.

You will recall the idea of the reaction quotient for a reaction, $Q$. It is the ratio of the products and reactants. When $Q$ has the same value as $K_{eq}$, we are at equilibrium. I like to refer to $Q$ as “chemical pressure.” If there is more product than reactant, there is a “pressure” pushing the reaction toward product. Pressure is energy and that energy component due to the reaction quotient is captured in the equation for nonstandard free energy… [Eq. {number}](#eq-03-nonstandardg) can be used to explain how reactions are reversible. The thermodynamic parameters for almost all of the biochemical reactions that you will see in this course are already known. If we know the concentrations of the reactants and products, then we can calculate the actual free energy difference at that moment in the cell. If the $\Delta G$ is negative, then the reaction is proceeding toward products; if the $\Delta G$ is positive, then the reaction is proceeding in the reverse (as written) and the concentration of reactants will be increasing.

::::{admonition} {sc}`General chemistry review`
:class: bhw-deeper dropdown

The concept of the [reaction quotient](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-2-equilibrium-constants) and how it can be used to [interpret whether a system is at equilibrium](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-3-shifting-equilibria-le-chateliers-principle) or [calculate the nonstandard free energy](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-4-equilibrium-calculations) of a reaction is discussed in [chapter 13](https://openstax.org/books/chemistry-atoms-first-2e/pages/13-introduction) of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.
::::

```{math}
:label: eq-03-nonstandardg
\Delta G = \Delta G^\circ + RT\ln{\frac{P}{R}}
```

[Eq. {number}](#eq-03-nonstandardg) will be used extensively as we interpret the reactions of metabolism and the driving forces that push them forward, or the lack thereof that permits them to be easily reversed. This is a central idea for understanding cellular chemistry and how it is driven by energy metabolism and regulated by several different systems. Thermodynamics will be back. We’ll review it again before we apply it.

