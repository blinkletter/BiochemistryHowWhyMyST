---
title: "Oxidation and Reduction"
label: sec-molecules-redox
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

Living chemistry works by taking advantage of systems that are far from equilibrium and catalyzing the movement toward that equilibrium. Along the way, the machinery of life uses this downhill movement to a lower energy state to power the processes of life.

::::{aside}
:::{figure} images/AE-tube_worms.jpg
:label: fig-03-worms
:alt: Image of Hydrothermal Vent Worms
{sc}`Weird worms` living near hydrothermal vents in the deep ocean have a symbiotic relationship with bacteria that power their metabolism by transferring electrons from sulphur to oxygen.

Image from [oceaninfo.com](https://oceaninfo.com/animals/giant-tube-worm/). Open access CC BY-NC-SA 2.0.
:::
::::

I was not around four billion year ago, but you can imagine that the Earth was very different with lots of fresh chemical elements available and wanting to reach a lower energy state. Today, at deep ocean thermal vents, elements are being released from the Earth’s mantle and can react with other elements in seawater to reach that lower energy state. Microorganisms are there to help and capture that energy to grow.

Here is a bad example.[^fn6] Metallic sodium is high in energy and so is chlorine gas. Neither exists on Earth unless manufactured by industry using large amounts of electricity. Look at the periodic table; sodium has a single electron in its outer valence shell. Right beneath that shell is a shell with eight electrons. If that one electron could leave we would have $\ce{Na+}$, with a new outer valence shell of eight electrons. Chlorine has seven electrons in its outer valence shell. If it could gain one electron, it would have a filled shell of eight. Sound’s like these two should meet. Wear your safety goggles! After the explosion and fire, we will have $\ce{Na+}$ and $\ce{Cl-}$, a low-energy salt. We have started at a high-energy state and reached a low energy state. That is the goal of all of living chemistry. Along that road from high to low, we can make amazing things happen.

::::{aside}
{sc}`General Chemistry Review`

You can review [redox half reactions](https://openstax.org/books/chemistry-atoms-first-2e/pages/16-3-electrode-and-cell-potentials) and converting [electrical potential to free energy](https://openstax.org/books/chemistry-atoms-first-2e/pages/16-4-potential-free-energy-and-equilibrium) in chapter 16 of “[Chemistry: Atoms First](https://openstax.org/details/books/chemistry-atoms-first-2e)” by Flowers et al. at OpenStax.

We can express the exchange of electrons between $\ce{Na}$ and $\ce{Cl2}$ as half reactions.

```{math}
:enumerated: false
\begin{alignedat}{2}
\ce{Na} &\ce{-> Na+ + e-} \qquad & \Delta E^\circ &= +2.71\ \mathrm{V} \\
\ce{Cl2 + 2e-} &\ce{-> 2Cl-} \qquad & \Delta E^\circ &= +1.36\ \mathrm{V}
\end{alignedat}
```

Each half reaction produces energy, as expressed in volts. Add the voltages together and we get 4.07 V of electromotive energy per electron.

The balanced equation is…

```{math}
:enumerated: false
\begin{alignedat}{2}
\ce{2Na} &\ce{-> 2Na+ + 2e-} \qquad & \Delta E^\circ &= +2.71\ \mathrm{V} \\
\ce{Cl2 + 2e-} &\ce{-> 2Cl-} \qquad & \Delta E^\circ &= +1.36\ \mathrm{V} \\
\ce{2Na + Cl2} &\ce{-> 2Na+ +2Cl-} \qquad & \Delta E^\circ &= +4.07\ \mathrm{V}
\end{alignedat}
```

We can convert this electron transfer energy from volts to Joules.

```{math}
:enumerated: false
\begin{aligned}
\Delta G^\circ &= -nF\Delta E^\circ \\
\Delta G^\circ &= -2 \cdot 96500\ \mathrm{J\,mol^{-1}\,V^{-1}} \cdot 4.07\ \mathrm{V} \\
\Delta G^\circ &= -785\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
```

That’s a lot of energy. This is more like a bomb than a battery.
::::

When an element loses an electron, we say that it is {sc}`oxidized` ($\ce{Na+}$ is the oxidized form of $\ce{Na}$). When an element gains an electron, we say that it is {sc}`reduced` ($\ce{Cl-}$ is the reduced form of $\ce{Cl}$).

Oxidation and reduction are very important in biochemistry. Not the above example, though. It’s spectacular, but it does not occur in biochemistry. We will revisit the idea of oxidation and reduction later in the course.

