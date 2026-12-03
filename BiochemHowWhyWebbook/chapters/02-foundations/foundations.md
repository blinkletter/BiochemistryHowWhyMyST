---
title: Foundations
label: ch-foundations
---

::::{aside}
```{image} images/AtlasDrawing.png
:alt: AtlasDrawing
:align: center
:width: 200px
```

{sc}`With a proper foundation`, you can accomplish mighty things. The titan Atlas bears the celestial sphere on his shoulders. Atlas stood at the western edge of the World (the straights of Gibraltar) and held up the sky to keep it from crashing down onto the Earth. He eventually became the Atlas Mountains of Morocco. The Atlantic Ocean is named after him. Don’t read too much Greek mythology, though. It is totally nsfw.

“Crouching Figure of Atlas” by Baldassarre Tommaso Peruzzi (1481-1536). Image from the Met Museum, New York. <https://www.metmuseum.org/art/collection/search/340471>, accessed April 30, 2026. Public domain.
::::

> This chapter presents ideas and concepts that students should be reviewing. It is not possible to present general calculus, chemistry, biology, and physics, followed by organic chemistry, in just a few pages. Here, I will highlight ideas from your previous courses and provide free, open-access textbook sources you can turn to when you need to review. Each course you have taken previously has laid the foundation you are standing on right now. Your entire university career has been a prelude to biochemistry. This is the only course that matters.

This course presumes that students have completed a typical set of first-year university-level chemistry, biology, and math courses. In addition, students are expected to have completed an organic chemistry course. In this chapter, I will attempt a hasty, very incomplete review of essential prerequisite topics in biochemistry. You already have this knowledge; you just need to convince yourself of that.

In the following sections, I will list the topics that you need to review and show you free resources that you can use. I cannot review your previous knowledge for you, but I won’t leave you hanging. When topics from previous courses are needed, I will point them out so you can review them as you move through this course.

Biochemistry unites the fields of biology, chemistry, mathematics and physics to provide a platform for understanding how the living world is constructed and why it works the way it does. Everything that you have learned so far has been leading to this course; the most important course that you will ever take. Your previous learning and experience will be needed. You have already been there and you will remember your skills as we apply them in this course. When review is needed, the next section provides some guidance.

(sec-foundation-math)=
## A Review of Math

You will use math every day as a biochemist, but you will never need calculus again. The math of enzyme kinetics, thermodynamics and experimental design requires only algebra. Others have already done the integrations that you may need. If you are in a biochemistry field that requires calculus, you are very likely someone who enjoys that subject; good for you. We will see derivatives and integration in this course, but only as expressions of rates and changing concentrations. The integrated first-order rate equation is well understood and you have already accomplished that feat of calculus. We have that equation in our hands now and don’t need to derive it again. Integrating more complex rate laws is beyond even advanced second-year calculus courses. The calculus that you need in cutting-edge experimental biochemistry will be handled by your collaborators in the Department of Mathematics.

::::{aside}
{sc}`Free math textbook`

The OpenStax organization provides free open-access textbooks for university courses (sadly, not biochemistry). For a useful review textbook for algebra consider “College Algebra 2e with Corequisite Support” by Abramson and North. It presents important algebra skills along with prerequisite information from previous high-school courses. It’s a good book for strengthening your algebra skills. It can be found at <https://openstax.org/details/books/college-algebra-corequisite-support-2e> $\downarrow$

```{image} images/college_algebra_with_corequisite_support_2e.png
:alt: college algebra with corequisite support 2e
:align: center
```
::::

Later in this book, we will integrate the rate law for simple enzyme kinetics. We won’t actually integrate it ourselves, but we will use a computational tool to do it for us. Your knowledge of calculus will not be wasted; it will enable you to appreciate what the computer is doing for you and allow you to evaluate the results skeptically. That is why you suffered through your university calculus course. You won’t use it, but the mental muscle memory that you developed will be an essential foundation for the data analysis exercises in this course.

(subsec-foundation-math-topics)=
### Essential Topics from your Math Background

It is important to convince yourself that you can demonstrate the skills in the following categories.

::::{aside}
{sc}`LLM confession`

I used a large language model (LLM) to make this list (no intelligence is involved, so I do not use the term “AI”). I never use this tool to write my narrative text. It just does not capture the essence of “me”. But I find LLM models very useful for summarizing text, making lists, fixing the LaTeX used to typeset this book, finding errors in my *Python* code in data visualizations and many more “grunt work” applications. Here, I asked for a list of essential math skills for a university student. I used most of the list but deleted the calculus. You will never need calculus again (but you should appreciate it when you see others use it). I reordered some items and added the examples.
::::

- Numeracy & Arithmetic

  - Convert between magnitudes of units, e.g. mM, µM, nM, and M.
  - Use scientific notation, e.g., $10^{-3}$ is $10\times$ larger than $10^{-4}$.
  - Guesstimate whether a numerical answer is reasonable, e.g. $10 + 10$ is *not* $100$.
  - Calculate concentrations and dilutions, e.g. calculating the concentration of 10 g of $\ce{CaCl2}$ in a total volume of 500 mL of water and then determining the concentration when 10 µL of that solution is added to 1.0 mL of buffer solution in a well of a microtitre plate.
  - Converting between different units and tracking units through calculations, e.g. ${}^{g}\!/_{L}$ to ${}^{mol}\!/_{L}$
  - Communicating precision with significant figures
- Algebra & Logarithms

  - Rearrange, simplify and expand algebraic expressions, e.g. $\frac{1}{1+{}^{K_M}\!/_{[S]}}$ can be expressed as $\frac{[S]}{K_M + [S]}$.
  - Solve systems of linear equations, e.g. two equations, two unknowns.
  - Solve for the roots of a quadratic equation, e.g. the roots of $ax^2 + bx + c$ can be found by $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$.
  - Use and manipulate exponential and logarithmic functions, e.g. $K_{eq}=e^{-{}^{\Delta G^\circ}\!/_{RT}}$ and $p\textrm{H}=-\log{[\ce{H+}]}$
- Graphs & Statistics

  - Read the axes and units of a graph and estimate the $x$ and $y$ values of a data point.
  - Calculate the slope and intercept when given two points of a line.
  - Understand linear and logarithmic scales
  - Optimizing linear models to data, e.g. line fits
  - Interpreting experimental error, standard deviations and confidence intervals
- Calculus

  - Understand the concept of derivatives as applied to rate laws of chemical reactions, e.g. for $\ce{S -> P}$, rate is $-\tfrac{\textrm{d}[S]}{\textrm{d}t} = k[S]$.
  - Use integrated rate laws[^fn1] as mathematical models to test these laws against experimental data, e.g. the concentration at any time should be $[S]_t = [S]_t e^{-kt}$.
- Word Problems & Logic

  - Can take a description of a problem and determine what information is present and what is being asked for.
  - Can turn any challenge into a stepwise path to success.

::::{aside}
{sc}`Free calculus textbook`

For a useful review textbook for calculus consider “Calculus, Vol. 1” by Strang and Herman. It can be found at <https://openstax.org/details/books/calculus-volume-1> $\downarrow$

```{image} images/calculus-v1.png
:alt: calculus v1
:align: center
```
::::

(sec-foundation-chem)=
## A Review of Chemistry

You spent a full year learning the basics of chemistry. You explored the whole periodic table, but we will only use the top layer of it in this course. The periodic table reveals trends in reactivity and chemical properties of the elements. These fundamental building blocks reveal everything about the world of biochemistry.

For example, you learned that polar covalent bonds are a little stronger than non-polar bonds. Burning a hydrocarbon in oxygen will result in more of these polar covalent bonds. The reaction will be exothermic and if a living organism can capture that energy, it can grow and dominate the world. The energy released when oxygen burns methane is 820 kJ mol⁻¹. This chemical reaction has a powerful driving force[^fn2] and can be coupled with endothermic processes. SpaceX uses this chemistry to make rockets go up.[^fn3]$$\ce{CH4 + 2O2 -> CO2 + 2H2O}$$ The energy released for burning glucose in air is 2900 kJ mol⁻¹ or 480 kJ mol⁻¹ for each carbon atom. Birds use this chemistry to go up. $$\ce{C6H12O6 + 6O2 -> 6CO2 + 6H2O}$$

Another example is electrochemistry. The energy released when electrons are transferred from zinc to copper ions is 480 kJ mol⁻¹. This can also be expressed as the production of 1.1 V of electrical potential energy and is a famous example of the galvanic cell. We use energy like this to power computers in our phones. $$\ce{Zn(s) + Cu^{2+}(aq) -> Zn^{2+}(aq) + Cu(s)}$$ The energy difference for transferring electrons from the biological electron carrier NADH to oxygen is also about 1.1 V. We use this reaction to power the brain in our heads.[^fn4] $$\ce{NADH + H+ + \tfrac{1}{2}O2 -> NAD+ + H2O}$$

These examples involve concepts of stoichiometry and thermodynamics. The last example, where we need the $p$H to be 7, also requires consideration of the nature of buffer solutions. Biochemistry will require us to revisit those topics and more.

(subsec-foundation-chem-topics)=
### Essential Topics from your General Chemistry Background

Below are some topics from your general chemistry courses that are important in biochemistry.

::::{aside}
{sc}`LLM systems are useful`

This list was also mostly generated by an LLM system. It offered to make review material and learning checklists. Maybe you can use an LLM to help you review. Beware, there were some strange choices in the list. I had to do some editing.
::::

- Atoms & Molecules

  - Atoms, ions, and electrons
  - Covalent vs ionic bonding
  - Electronegativity & Bond polarity
- Interactions between Molecules

  - Hydrogen bonds
  - Ionic (electrostatic) interactions
  - van der Waals forces
  - Hydrophobic interactions

- Chemical Thermodynamics & Kinetics

  - The concepts of energy, enthalpy and entropy
  - Free energy ($\Delta$G)
  - The concept of equilibrium and Le Châtelier’s principle
  - What reaction rate means
  - Rate laws and the basic idea of activation energy
  - Factors affecting rate (concentration, temperature, catalysts)
- Molecular Structure & Shape

  - Lewis structures
  - Molecular geometry (VSEPR‑level)
  - Polar vs nonpolar structures
- Aqueous Chemistry & Acid/base Equilibria

  - Why water is a unique solvent
  - Solvation and hydration
  - Hydrophilic vs hydrophobic behavior
  - Acids and bases (Brønsted–Lowry model)
  - $p$H, $p{K_a}$ and weak vs strong acids
  - Titration curves, buffers and buffering
- Quantitative Skills

  - Interpret reaction schemes and balance reactions (stoichiometry)
  - Interpret concentration units (M, mM, µM) and calculate concentrations and dilutions.
  - Graph experimental data and perform line fits to determine slope and intercept.
  - Able to calculate free energy changes in reactions using data tables.
  - Determine rate constants and equilibrium constants from experimental observations.
  - Able to determine the voltage output of a galvanic cell and similar redox systems.

::::{aside}
{sc}`Free chemistry textbook`

OpenStax provides a good free university-level textbook for general organic chemistry. You might have used it in your chemistry course last year. If you need to review, check out “Chemistry: Atoms First” by Flowers et al. It can be found at <https://openstax.org/details/books/chemistry-atoms-first-2e> $\downarrow$

```{image} images/chemistry_atoms_first_2e_book_card.png
:alt: chemistry atoms first 2e book card
:align: center
```
::::

(sec-foundation-ochem)=
## A Review of Organic Chemistry

Biochemistry is the true organic chemistry. The study of the molecules of life was once called “organic chemistry.” In the 1890s, organic chemistry took a turn toward the lucrative world of coal tar products and some chemists made more money than Queen Victoria. The impoverished chemists that were left behind studying living chemistry became biochemists. Don’t worry, once the massive brewing and wine industries realized what biochemistry could do, the money flowed.[^fn5]

(subsec-foundation-ochem-topics)=
### Essential Topics from Your Organic Chemistry Background

It follows that any exploration of biochemistry will require the foundation of organic chemistry. The following ideas are important to review as you prepare for biochemistry. I have organized them into themes. I know it looks like a lot, but you learned a lot in organic chemistry and most of it will be needed again. As you read each chapter of this book, you should review your organic chemistry as needed.

::::{aside}
{sc}`LLM systems can be trouble`

Again, I turned to an LLM to make the list. This time it produced a very incomplete list. I couldn’t believe how many important topics were left out. Perhaps the system was aware of what a list looks like when it gets too long? I wrote most of the list myself. Be aware that, when using an LLM for review, it may not give a complete package.
::::

- Functional groups.

  - These is very important! Be able to recognize and understand the properties of the major functional groups.
  - Alkanes, alkenes & alkynes
  - Amines, alcohols & phenols
  - Aldehydes, ketones, carboxylic acids, esters & amides
  - Imines
  - Thiols and disulfides
  - Phosphates and phosphoesters
  - Acid–base behavior of functional groups

- Molecular Structure

  - VSEPR theory and hybrid molecular orbitals, e.g. $sp$, $sp^2$, $sp^3$
  - Molecular orbital energy diagrams
  - Visualizing molecules in 3D space, e.g. imagining and describing the rotation around a bond.
  - Conformational flexibility and rigidity, e.g. chair and boat conformations of cyclohexane.
  - Lewis, Fischer and wedge‑dash representations
  - Chirality and stereocenters
  - Enantiomers vs diastereomers
  - Nomenclature
- Structure–Reactivity Relationships

  - How electronegativity, resonance, and inductive effects influence reactivity
  - Why certain bonds are polarized
  - How local environment alters chemical behaviour
- Acid/Base Chemistry, the Next Level

  - Brønsted-Lowry acid–base theory
  - $p\mathrm{K_a}$ as an equilibrium property
  - Conjugate acids and bases
  - How environment affects acidity/basicity
  - Using the Henderson-Hasselbalch equation

- Intermolecular Interactions, Again

  - Hydrogen bonding directionality
  - Electrostatic interactions
  - van der Waals interactions
  - Hydrophobic effects
  - How these interactions affect the properties of materials, e.g. liquid water, solid paraffin, etc.
- Mechanisms of Reactions in Organic Chemistry

  - Nucleophiles and electrophiles & leaving groups
  - Transition states and intermediates
  - $S_N1$, $S_N2$, $E_1$, $E_2$ mechanisms
  - Electron flow (curved arrows)
- Functional Group Transformations

  - Nucleophiles and electrophiles
  - Addition, elimination and substitution reactions
  - Reactivity of aldehydes and ketones
  - Oxidation and reduction reactions

    - Electron transfer vs hydrogen transfer
  - Important transformations[^fn6]

    - Hydrohalogenation of alkenes to make alkyl halides
    - Hydration of alkenes to make alcohols
    - Eliminations reactions of alkyl halides or alcohols to make alkenes
    - Substitutions of alkyl halides to make amines
    - Oxidation of alcohols to make ketones or aldehydes
    - Reduction of ketones or aldehydes to make alcohols
    - Oxidation of aldehydes to make carboxylic acids
    - Formation of imines from aldehydes and ketones with amines
    - Reactions that form ethers
    - Reactions that form esters and amides
    - Acyl substitution reactions of esters
- Carbon-carbon Bond-Forming Reactions[^fn7]

  - Carbon nucleophiles and electrophiles
  - Aldol reaction
  - Claisen reaction

::::{aside}
{sc}`Free organic chemistry textbook`

The LibreText project has many organic chemistry textbooks available. Many of these are reformatted versions of open resources, such as McMurry from OpenStax or Reusch’s famous [Virtual Textbook of Organic Chemistry](https://www2.chemistry.msu.edu/faculty/reusch/virttxtjml/intro1.htm). A LibreText collection titled “[Organic Chemistry with a Biological Emphasis](https://commons.libretexts.org/book/chem-106286)” by Tim Soderberg looks interesting. $\downarrow$

```{image} images/LibreText-OChemBiolEmphCover.png
:alt: LibreText OChemBiolEmphCover
:align: center
```
::::

::::{aside}
{sc}`Free organic chemistry textbook`

OpenStax provides a well-regarded commercial textbook in organic chemistry that was donated by the author to the open textbook initiative. “Organic Chemistry” by McMurry is a classic in the field. It can be found at <https://openstax.org/details/books/organic-chemistry> $\downarrow$

```{image} images/organic_chemistry_web_card.png
:alt: organic chemistry web card
:align: center
```
::::

(sec-foundation-bio)=
## A Review of Biology

Biology is the setting for biochemistry. The efforts of scientists to understand biology required an understanding of chemistry. What began as a project to investigate how sugar turned to alcohol in the lucrative beverage industry soon revealed that all life was linked by a shared chemical heritage. Biochemistry will reveal the deep truth of biology like no other course you have ever taken, This is why you took biology—so you could take biochemistry. Welcome home.

(subsec-foundation-bio-topics)=
### Essential Topics from your Biology Background

The following topics from biology will be needed as we embark on our exploration of biochemistry. As you consider your knowledge of biology, be sure to think about the following topics.

::::{aside}
{sc}`LLM again`

Another experiment with an LLM system produced this list. Actually, it produced a huge list of topics. Most of the list was already mentioned in the topics from math and chemistry above and I did not repeat them here. There is a lot of overlap between biology and chemistry and comparing the lists really showed that to me. We’re not so different in the end, us chemists and biologists. After all, we share joint custody of biochemistry.
::::

- Basics of Biomolecules

  - Have an understanding of the simple biomolecules

    - Simple sugars, e.g. glucose
    - Amino acids
    - Lipids, e.g. fatty acids, triglycerides and membrane lipids.
    - Nucleotides, e.g. adenosine and guanosine.
  - Be able to describe the structure and roles of the major biomaterials

    - Polysaccharides, e.g. starch and cellulose
    - Proteins
    - Membrane bilayers
    - DNA and RNA

- Organization of Life, Big & Small

  - The taxonomic classification system for life on Earth
  - How environment affects life, e.g. role of water, need for food, effect of temperature, etc.
  - The structure and organization of prokaryotic and eukaryotic cells.
- Central Dogma & Information Flow

  - Transcription vs translation
  - Codons and amino acids
  - Gene expression concepts
- Basics of Metabolism

  - The concept of a biochemical pathway
  - Understanding of the major biochemical pathways, e.g. glycolysis, the Krebs cycle, the urea cycle.
  - The inputs, outputs and interconnections between the major biochemical pathways.

::::{aside}
{sc}`Free biology textbook`

OpenStax provides a textbook in introductory biology. If you need some review, consider“Biology” by Clark, Douglas and Choi. It can be found at <https://openstax.org/details/books/biology-2e> $\downarrow$

```{image} images/biology_book_card_2e.png
:alt: biology book card 2e
:align: center
```
::::

(sec-foundation-rev)=
## A Review of Reviewing

No matter what you do in life, you will have to review your previous knowledge. That is why I have notes on my fridge telling me about appointments and bills that need paying. Each morning, I need to review decisions and obligations that I have set for myself on previous mornings. I review the math of acid/base chemistry before I walk into class to present the subject; I don’t want to make a small mistake and be judged. You will often need to review what you have previously learned when you need to apply that knowledge in a new setting. This course is an excellent opportunity to practice reviewing and applying what you have learned in previous courses that you paid for.

[^fn1]: You already know these formulas because you did this calculus last year, and you will never need to do it again. In fact, all math formulas that you use in this course will be made available to you on any tests or exams. This is a biochemistry course, not a memorizing-math-formulas course.
[^fn2]: All of these energy differences are expressed as the difference standard free energy, $\Delta G^\circ$. This means that the value is determined for standard conditions where all concentrations of products and reactants are 1 M, standard pressure, temperature, yada, yada, yada…
[^fn3]: For more information about the future of space travel see <https://www.spacex.com/vehicles/starship/>. Website accessed on April 30, 2026.
[^fn4]: This value is reported for standard conditions in biochemistry, $\Delta G^{\circ\prime}$. This means that all components are at the standard concentration of 1 M, except for hydronium ion, which is at $\ce{[H+]}=10^{-7}$M. Biochemistry does not happen at $p$H zero.
[^fn5]: Chemistry is how the world’s money is made. Consider reading this polemic written in 1971 that decries the power of chemistry and how it will enable humanity to consume the Earth in pursuit of wealth. Chemistry kept on going and we are wealthier than ever. Was it worth it?

    Deevey, E.S. “The Chemistry of Wealth.” *Bull. Ecological Soc. Am.*, **1971,***52*, 3–8. <http://www.jstor.org/stable/20165881>. Subscription access.
[^fn6]: Does that seem like a long list? Don’t worry, we will review relevant reactions from organic chemistry when we encounter their biochemical versions in this course.
[^fn7]: These are the core of reactions for biosynthesis in biochemistry. You were probably introduced to these reaction in the final week of your organic chemistry course. We will review them again when we get to them in this course.
