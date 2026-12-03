---
title: Introduction
label: ch-introduction
---

> Biochemistry is the most important subject that you will ever study. This chapter makes that argument with a story about how biochemistry created the atmosphere we breathe and fundamentally altered the chemistry of the crust of the Earth. Then I will briefly describe the philosophy and organization of this textbook. I hope that you find all of this useful.

(sec-intro-why)=
## Why This Book?

I have not yet found an open-access textbook suitable for the Biochemistry course I teach at the University of Prince Edward Island. I won’t promise that this book will achieve any measure of quality, but it will be my point of view. I plan to use this in my course and make it available to others.

(subsec-intro-why-better)=
### There Are Better Books Available

::::{aside}
:::{figure} images/textbook-covers.png
:label: fig-00-textbooks
:alt: Biochemistry Textbook Covers
{sc}`Better and much more famous` textbooks for biochemistry. Here are the first editions of Lehninger (1970) and Stryer (1975). Keep your eye out in used bookstores for these classics.

Image of the covers of the first editions of Lehninger and Stryer are the [Open Library](https://openlibrary.org/books/OL58598508M/Biochemistry) and from [Abe Books](https://www.abebooks.com/9780716701743/Biochemistry-Stryer-Lubert-071670174X/plp). Both images were used without permission.
:::
::::

This book will be given to students as a free and open educational resource. However, I must be humble and recognize that better textbooks are available. I will note two of the absolute classics below; there are many other offerings from commercial publishers. Note that these two books are never referred to by title; only by the author’s name. One says, “I read ‘Stryer’ and learned a lot about biochemistry.” That is just how famous they are.

**Lehninger** Albert Lehninger (1917-1986) was a giant in biochemistry.[^lehningerbook] He was a founding member of the Enzyme Commission that decided the names and classification of the enzymes in 1956. Fourteen years later, he published the first edition of what is perhaps the greatest biochemistry textbook ever written. It is available today in the $\rm 8^{th}$ edition as “Biochemistry” by Nelson and Cox[^fn2] (I note they no longer credit Lehninger—did they write a whole new book? I don’t think so). It is readily available on the used textbook market. Any version from the last ten years would be a good resource for this course. You can find the $\rm 7^{th}$ and the current $\rm 8^{th}$ on many used book platforms. I’m still looking for a mint condition first edition.

**Stryer** In 1975, Lubert Stryer[^stryerbook] produced a game-changing textbook for introductory biochemistry. It was aimed at medical students and is still popular with that crowd. The textbook is available today in a $\rm 10^{th}$ edition as “Biochemistry” by Berg, Gatto Jr., Hines, Tymoczko and Stryer. It can be obtained from the publisher[^fn4] or found used in many places. Any version from the last ten years would be a good resource for this course. You can find the $\rm 8^{th}$ and $\rm 9^{th}$ editions pretty cheap.

Someday, when I have time, I dream of reading the first edition of one of these and appreciating how far the field of biochemistry has come since the 1970s.

(subsec-intro-why-otherbooks)=
### There are Other Free Books Available

::::{aside}
:::{figure} images/LibreTextLogo.png
:label: fig-00-librebooks
:alt: LibreBooks options for textbooks
{sc}`The LibreBooks project` strives to provide open educational resources for university courses.

Image obtained from the LibreBooks website on April 30, 2026. Used without permission, but ‘libre’ is in their name so I’m guessing they’re OK with it.
:::
::::

The LibreTexts project has collected open educational resources from many contributors. In this collection, authors have used these resources and added their own to create biochemistry textbooks that reflect their perspectives. In the biochemistry section of the LibreTexts project, you can find many options.

One collection of LibreText modules titled “Principle of Biochemistry”[^fn5] is close to the scope I am aiming for with this book. I would have added a few select topics; to each his own.

There are many other biochemistry offerings in the LibreTexts project. Just navigate to the website[^fn6] and search for “biochemistry.”

### So, Why this Book, Really?

There are better, well established, peer reviewed and time-tested options available. Prices are quite reasonable on the used market. There are free options available via the LibreText project of varying scope and quality. So why am I writing my own offering in a crowded landscape?

The short, honest answer is vanity.

I believe that I can offer a better book than the free offerings available at the moment. The LibreText resources are available, but they come only as a website. The option to export the textbook as a PDF produces a procedurally generated printout of the website resources, formatted for paper. But it is not typeset; it has no style.

Typography and graphical design are important in textbooks. If you peruse a copy of Lehninger or Stryer, you will see the effort put into presenting the information. My effort will use the LaTeX system to provide the typesetting.

Information density is important to me. I prefer as much on a page as possible. I prefer to input and digest the information without having to flip back or ahead for supporting references or information. I have chosen the “Tufte book” style class available in LaTeX for this book. It provides for footnotes appearing in a generous side margin. The supporting information is right there where you need it, in context. You can follow a link to an external resource without having to find the reference at the end of the chapter. The style championed by Tufte[^fn7] and his disciples[^fn8] emphasizes clear, dense presentation of information. It is the complete antithesis of *PowerPoint*.

(subsec-intro-why-better-b)=
### My Approach to Biochemistry

Another reason for this book is that I have a particular point of view. I see biochemistry through the lens of organic chemistry. My background is in bio-organic chemistry, a field that seeks to understand the processes of life using organic chemistry and to apply this knowledge to model, mimic, and manipulate the chemistry of living things.

I also enjoy telling stories. This book will feature many digressions into stories of how individuals and teams created the knowledge we take for granted today, and how biochemistry has shaped the world. One such story is the idea that biochemistry has been a powerful force in shaping the Earth’s surface.

::::{aside}
No living thing has influenced the Earth’s geological history more than cyanobacteria. Below is a micrograph of *prochlorococcus*, perhaps the most significant contributor to oxygen production in the present day. It’s so small that it was not discovered until 1980. See Partensky F.; Hess W. R.; Vaulot D. “Prochlorococcus, a Marine Photosynthetic Prokaryote of Global Significance.” *Microbiol. Mol. Biol. Rev.*, **1999**, *63*, 106–127. <https://doi.org/10.1128/mmbr.63.1.106-127.1999>. Open access.

```{image} images/Prochlorococcus_marinus.jpg
:alt: Prochlorococcus marinus
:align: center
```

Image of *prochlorococcus* accessed on April 2, 2026 from <https://commons.wikimedia.org/wiki/File:Prochlorococcus_marinus.jpg>. Licence: [CC-0](https://creativecommons.org/public-domain/cc0/)
::::

(sec-intro-story)=
## A Story About the Power of Biochemistry

All living things rely on a surrounding environment that is far from equilibrium. I cannot extract energy from a still pond, but I can power a civilization with a waterfall. In the early moments of life on Earth, many chemical situations could be exploited for energy as they moved toward equilibrium. One such example is electron transfer between elements expelled from volcanic vents in the ocean depths. Living chemistry likely began in these conditions. If life is found elsewhere in our solar system, it will likely be similar to this primitive life on Earth.

What enabled the chemistry of life on Earth to progress past the single-cell stage and fundamentally altered the planet’s geology was the arrival of oxygenic photosynthesis. Three billion years ago, the ability to harness sunlight’s energy to rip electrons from water appeared. This process produced both the energy and the reducing power required to fix atmospheric carbon dioxide and nitrogen gas into the molecules and materials of life. The waste product is oxygen gas.[^refwest]

It took more than two billion years for the waste oxygen to rust the iron out of the oceans and oxidize everything else on the surface of the Earth, such as the oxidation of hydrogen sulphide to make sulphates. Along the way, the environment was greatly altered, and the older forms of living chemistry had to adapt or die out. This change is often called the “Great Oxygen Catastrophe.” The old world was destroyed by toxic oxygen and remade. Simultaneously, atmospheric greenhouse gases were converted to biomass, which was deposited on the ocean floor. The Earth cooled and entered a period of global ice ages that lasted a hundred million years. Living chemistry froze the whole planet solid (perhaps more than once).[^refFischer]

Early archaic life could only exist in places where the Earth served up chemical energy. Later, photosynthetic organisms, which could live anywhere the sun shines, spread across the surface of all the oceans and the world was covered in biological waste, including an oxygen atmosphere. The whole world wanted to burn, and aerobic life forms evolved to help make that happen. The power of oxidative metabolism produced enormous amounts of biological energy, enabling cells to combine into multicellular, mobile organisms. Life exploded and imploded several times along the way.

Oxygen should never have built up to the extent we see today. In photosynthesis, water is converted to oxygen and carbon dioxide is fixed to make biomolecules; aerobic organisms should quickly use that oxygen to consume the biomass and generate energy, returning the $\ce{CO2}$. We should see a closed loop where oxygen is produced and consumed at equal rates. Here we see the consequence of geology upon biochemistry. The biomass sank to the bottom of the oceans, where there was very little oxygen available. There it was eventually buried under continents as continental drift remade the surface of the Earth several times over between the start of photosynthesis and now. The carbon was permanently separated from the oxygen waste product of photosynthesis, and oxygen built up in the atmosphere.

::::{aside}
This statement was presented as a fact, when it is better described as a hypothesis. There is not much evidence available about the Earth in the Archean and Proterozoic eons and what hints can be found are chemical traces, not fossils in organized strata. For a more detailed exploration of this topic, see Canfield, D. E., “Oxygen: A Four Billion Year History.” *Princeton University Press*, **2014**. {sc}`isbn`: 978-0-691-14502-0.

```{image} images/CanfieldBookCover2.png
:alt: CanfieldBookCover2
:align: center
```

Image of book cover accessed on April 2, 2026 from <https://press.princeton.edu/books/hardcover/9780691145020/oxygen>. Used without permission.
::::

In turn, we see the effect of life on the geology of our planet. Oxygen chemically altered the surfaces of the igneous rocks that made up Earth’s crust. These weathered rocks crumbled more easily, and the rate of erosion increased enormously. The environment was fundamentally changed as essential minerals and nutrients became available where sediment flowed into the oceans. More food, more oxygen—more life.[^refWalton]

The carbon that was buried beneath the Earth’s crust has returned to the surface from time to time during epochs of volcanism and may have been responsible for many of the great extinction events. Life itself may have “gone too far” occasionally, and altered the world in ways that also produced mass extinctions (are we doing this now?). Sometimes, it was no one’s fault—asteroids happen.

(subsec-intro-story-visualize)=
### Visualizing the Story

Consider the information presented in figure [{number}](#fig-00-introearthrocks). I combined a presentation of the changing composition of the Earth’s crust over the eons with a graph of the fraction of the atmosphere composed of oxygen. We see that the rise in oxygen levels coincides with the acceleration of chemical changes in the crust. Did life change the surface and kick-start erosion? Did plate tectonics accelerate and increase carbon sequestration and allow oxygen to build up? I believe both occurred simultaneously and fed into each other. Add in three “snowball Earth” global ice ages as life changed the level of greenhouse gases, and you may start to see the power of living chemistry to change the world.

I’ll end the story here, but the idea of visualizing information leads us to the next topic — how this textbook will be organized and presented.

:::{figure} images/00_Intro_EarthRocks.png
:label: fig-00-introearthrocks
:alt: The history of the rocks and the atmosphere on Earth
{sc}`The history of the rocks and the atmosphere on Earth`.

The colored plot shows the composition of the Earth’s crust represented by four types of rock. The black line expresses the fraction of oxygen in the atmosphere.

The living chemistry of oxygenic photosynthesis likely arose around three billion years ago (bya). The Great Oxygen Catastrophe occurred between 2.4 and 2 bya as the chemistry of photosynthesis became more efficient and Earth’s conditions changed. The arrival of algae and changes in plate tectonics caused an explosion in oxygen levels around 700 mya. Observe the large change in the composition of the crust at that point. Many of the animals in the Cambrian explosion used shells. They laid down enormous amounts of limestone sediment—a product of living chemistry.

I created this figure by using a plot of crust composition extracted from reference [^refWalton] and a [plot of atmospheric oxygen](https://commons.wikimedia.org/wiki/File:Oxygenation-atm.svg) obtained from the Wikimedia Commons. For instructions creating this collage, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/) for more information
:::

(sec-intro-approach)=
## My Approach for Writing this Textbook

Math is abstract, and biology is more visual, and chemistry is somewhere in between. Biochemistry benefits from both a mathematical and a visual approach. The complex structures of the molecular machinery of life, such as enzymes, give rise to their function. Visualization of these systems will help you better understand how structure informs function. The functional aspects of biochemistry can be measured, and this data can be interpreted using mathematical models, such as chemical kinetics, and visualized using plots and other statistical tools.

(subsec-intro-approach-vis)=
### Visualization

::::{aside}
:::{figure} images/Fig1-sugars.png
:label: fig-intro-fig1sugars
:alt: Visual representations of glucose
{sc}`Visual representations of glucose`. Glucose is shown in a dash-and-wedge, chair and Haworth projection notation. These three representations provide structural and chemical information.

Scheme produced using *ChemDoodle*
:::
::::

As you progress through this course, you will notice that I use an approach that relies heavily on visualization. Visualization of information is an important way to convey ideas and enhance learning. Chemistry can be visualized using the classic periodic table to express trends in the chemical properties of the elements. We use Lewis diagrams to represent the electronic structure of molecules. Lewis diagrams are especially useful for interpreting biochemical reactions. Once we recall the basic organic chemistry of functional groups, we will be able to understand and predict changes in biomolecules.

Much of the organic chemistry in biology is stereospecific. We see only *cis* double bonds in natural fatty acids, never the *trans* stereoisomer. Using the dashes and wedges championed by Donald Cram, we can show the 3-dimensional arrangement of a molecule and interpret how these stereospecific results are achieved in biochemistry.

::::{aside}
:::{figure} images/geis.png
:label: fig-intro-geis
:alt: Trypsin by Irving Geis
{sc}`Trypsin by Irving Geis`. Irving Geis’ 1974 drawing of the structure of *trypsin*. Scientists and artists have been making visualizations of biomolecules for more than half a century.

Modified from the original obtained from [RCSB Irving Geis archives](https://pdb101.rcsb.org/sci-art/geis-archive/about). See the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/) for more information.
:::
::::

To express chemical structures as Lewis diagrams, we will need software that can conveniently draw them. There are many free options available to students. To visualize the 3-dimensional structure of larger molecules and investigate interactions between enzymes and their substrates, we will need to use molecular visualization tools designed for this purpose. Again, there are many free options available. See chapter [](#sec-tools-chemdraw) for more on free tools for representing molecules. Figures [{number}](#fig-intro-fig1sugars), [{number}](#fig-intro-geis), [{number}](#fig-intro-trypsin1) & [{number}](#fig-intro-trypsin2) show some examples of structural visualizations of sugars and proteins.

::::{aside}
:::{figure} images/2ptn_trace.png
:label: fig-intro-trypsin1
:alt: Trypsin using ChimeraX
A visualization of *trypsin* made with *UCSF ChimeraX* in the style of Irving Geis.

Image produced using *UCSF ChimeraX*. For instructions creating this visualization, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::
::::

(subsec-intro-approach-math)=
### Math and Modelling

Where concepts are more abstract, we will use math and data analysis. The driving forces of metabolic pathways can be expressed in terms of the laws of thermodynamics. The results of the calculations can often be visualized as plots and charts.

Many ideas in biochemistry can be explored by analyzing experimental data. The effect of a drug that inhibits an enzyme can be studied using the math of enzyme kinetics. By fitting the experimental data to the Michaelis-Menten model, we can identify characteristic features of the system, such as the equilibrium constants for substrate dissociation. By building mathematical models of biochemical systems, we can visualize how changing conditions alter outcomes. For example, we could demonstrate the cooperative substrate activation observed in many enzymes. We will learn more about these ideas later in the course.

::::{aside}
:::{figure} images/2ptn.png
:label: fig-intro-trypsin2
:alt: Trypsin using ChimeraX, again
A visualization of *trypsin* made with *UCSF ChimeraX* using a cartoon style.

Image produced using *UCSF ChimeraX*. For instructions creating this visualization, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::
::::

There are many tools that can be used for calculations, data analysis and modelling. The most obvious tool is a spreadsheet. There are many free spreadsheet software options available, but your university will often offer powerful commercial options. In this textbook, all data analysis, modelling and visualization will be done using interactive *Python* notebooks. These notebooks enable the user to combine text and code to document every step of analysis and visualization in a text-based format that can be used on any computer. I will make these notebooks available to students so they can repeat all exercises presented and reproduce any analyses or visualizations. Repeat my work, change something, and see what happens. Fool around and find out.

(subsec-intro-approach-data)=
### Data and Data Analysis

As described above, data analysis can help you to understand the nature of biochemical systems. Numbers and methods described in the primary literature will reveal how our knowledge of biochemistry was built. We often see a diagram or read a statement in a textbook, take it as fact and move on. Most university textbooks are heavily peer-reviewed (not this one, though—it might be garbage), and it is reasonable to give these works that level of trust. However, it is also instructive to examine the original experimental evidence and methods. We will learn more about experimental biochemistry that way and gain a healthy respect for the work done by researchers before the age of computers. We can then analyze the data using the power of modern computers and observe the results. Hopefully, we will always get the same answers. Figure [{number}](#fig-intro-ramachandran) demonstrates one type of data analysis for protein structure, the Ramachandran plot. We will explore this idea later in this textbook.

::::{aside}
:::{figure} images/trypsin_ramachandran.png
:label: fig-intro-ramachandran
:alt: Bond Torsion Angles in Trypsin
{sc}`Analysis of Bond Torsion Angles` in *trypsin*. We can see that the paired torsion angles associated with the central carbon atom of each amino acid gather in two distinct groupings: the $\alpha$-helix and the $\beta$-sheet. Data analysis can reveal interesting things about biomolecules.

Plot produced using *MatPlotLib*. For instructions for making this plot see the[Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::
::::

As I write, this may turn out to be a case-based textbook. There isn’t the time or space to analyze every experiment that revealed the facts of biochemistry, so we’ll have to take most of the statements in the book on faith. But I hope to present enough cases to make our class meetings fun.

Visualization of the structure of biomolecules and biomaterials also requires data describing the positions of atoms in these molecules. To use the software that allows you to present the three-dimensional structure of a biomolecule in different graphical paradigms, we need to access these data sets. We will mostly use freely accessible databases provided by the Protein Data Bank. Figure [{number}](#fig-intro-trypsin2) presents a modern way to express the structure of a protein.

(subsec-intro-approach-chem)=
### Chemical Instincts

Biochemistry is a subject in the field of chemistry. You won’t need to master all of the reactions of organic chemistry to explore biochemistry, but you must embrace some of the basics and be able to use the vocabulary of organic chemistry.

:::{figure} images/02-reaction1A.png
:label: fig-intro-sn1substition
:alt: SN1 Substitution of Alkyl Bromide
S{sub}`N`1 substitution of a tertiary alkyl bromide in cyclohexanol.

Scheme produced using *ChemDoodle* to draw the reaction. The image was transferred to *Affinity Designer* to add the curved arrows.
:::

In Figure [{number}](#fig-intro-sn1substition), I present a reaction that forms an ether link between two molecules to make a new, larger product. We start with 1-methyl-1-cyclohexanol and create an activated system by replacing the alcohol with bromine. We will then purify the new alkyl bromide and use it in the next step to make an ether link with another alcohol. Bromine is a good leaving group. When heated in cyclohexanol solvent, the 1-bromo-1-methylcyclohexane dissociates producing a tertiary carbocation intermediate. The high-energy carbocation intermediate is stabilized by the three alkyl substituents. This intermediate reacts quickly with the oxygen nucleophile of the cyclohexanol solvent. The immediate product is a strong acid that transfers the proton to the environment, represented in this scheme by the bromide ion side-product. This is an example of an $\rm S_N1$ reaction mechanism.

::::{aside}
{sc}`Review Opportunity`

You will need to review organic chemistry to succeed in biochemistry. Don’t review it all at once—it took months for you to learn it the first time. Review it when you need it. Here, I have presented nomenclature and reactions that you have seen before. If the words are now unfamiliar, this is the time to look them up and review. Just review enough to understand the topic discussed here. When necessary, you will review more. By the end you will have been reminded of much of the chemistry, biology and math that you have previously mastered.
::::

The vocabulary used above should enable you to follow the reaction diagram in Figure [{number}](#fig-intro-sn1substition). Being able to understand how chemical reactions are described is the essential skill. Many Canadians can understand French, they just can’t speak it. I hope you have, at the very least, achieved this relationship with organic chemistry. Let us use the vocabulary of organic chemistry to follow a reaction we will see in biochemistry: using ATP to create an ether between two molecules as shown in Figure [{number}](#fig-intro-atpsubstition).

:::{figure} images/02-reaction1B.png
:label: fig-intro-atpsubstition
:alt: ATP-Activated Synthesis of a Acetal
{sc}`ATP Activation of ether synthesis`. Here we see ATP used to enable the formation of an acetal linkage. This is the same group as the glycosidic bond between sugar units in starch. The phosphate is a good enough leaving group to depart in the active site of the enzyme that catalyzes this specific reaction.

Scheme produced using *ChemDoodle* to draw the reaction. The image was transferred to *Affinity Designer* to add the curved arrows.
:::

Much of the purpose of ATP in biochemistry is to transfer of a phosphate to an alcohol group to make a good leaving group (compare this to the activation of the alcohol group in Figure [{number}](#fig-intro-sn1substition)). In the example presented in Figure [{number}](#fig-intro-atpsubstition), tetrahydropyranol accepts a phosphate from ATP to give an activated tetrahydropyranol phosphate ester. Under the right conditions, the phosphate group can depart to produce a carbocation. It is stabilized by resonance donation of the electron-pair on the adjacent oxygen within the ring. The cation then rapidly reacts with the alcohol nucleophile to give the ether product. In this example, it is imagined that the acidic proton is captured by the phosphate ion.

In biochemistry, we don’t see reactions performed in organic solvent. The reaction presented in Figure [{number}](#fig-intro-atpsubstition) would most likely see the water solvent act as the nucleophile. However, in a cell, this reaction is catalyzed by an {sc}`enzyme` that holds the tetrahydropyranyl phosphate ester and the alcohol nucleophile in a site that excludes water and assists in the departure of the phosphate group. This enzyme-catalyzed reaction is so fast that other possible fates for the reactant are unimportant. We will see this chemistry used in the synthesis of glycogen, for example. We will be exploring enzymes and how they direct and control living chemistry later. Enzymes, and the reactions that they enable, are the major topic of this course.

Both of the reactions above (Figures [{number}](#fig-intro-sn1substition) and [{number}](#fig-intro-atpsubstition)) are the same, in spirit. I will always be trying to make connections between the organic chemistry reactions you have already mastered and the chemistry we see in living systems. The vocabulary of organic chemistry will be required; it will help you to understand biochemistry. You will see many reactions, details of mechanisms, arrow pushing, and transition-state structures. These are how organic chemistry is described. But, I want you to focus on the big picture. You don’t need to memorize the acid-catalyzed mechanism of acetal hydrolysis; you do need to understand that the sugar structure requires that the chemistry happens at the carbon that has two single bonds to oxygen. That carbon is an acetal, and acetal chemistry explains sugar chemistry.

Opera can be appreciated even if you only know enough Italian to get the gist of the story.[^fn12] Yes, the full details are available to me if I master the language, but I don’t need to speak Italian to cry at the end of Verdi’s *Rigoletto*.[^fn13] You will be a better biochemist if you are able to follow along with the chemistry. In this chapter, we will begin reviewing the organic chemistry that is involved in biochemistry and will always add more vocabulary when it becomes necessary.

As we explore the chemistry of life, the focus will be on the big questions: how and why? The carbon where a sugar ring closes is the key site in sugar chemistry for connecting and breaking down polymers of these sugar units. We will see how the chemistry of the acetal group at this location provides an opportunity for ATP activation in the biosynthesis of sugar polymers, and also an Achilles’ heel that enables the polymers to be rapidly chopped up.

Whenever you observe me dive deep into organic chemistry, I am just showing you the gears of a clock. You can appreciate the complex arrangement of gears as they are shown to you by a wise clockmaker, but you don’t have to memorize the exact mechanism. I will show you organic chemistry and we will use it as a language to explain the processes of biochemistry, but you don’t have to start memorizing it all now. You will review as we go along—and you will see that you know it already.

(subsec-intro-approach-computers)=
### Open Resources

In writing this open-access textbook, I will use free and open resources as much as possible. I am also dedicated to making this book freely accessible. All of the data, calculations, and images used to make the models and visualizations in this textbook will be made available so you can take anything that piques your interest and dig into it. Find my mistakes and correct them, or take my work as a starting point for something bigger and run with it.

In the main body of each chapter, I will try to cite only open-access resources and keep subscription access sources to a minimum. Open-access information will always be free, and your access will not change with library budget cycles. In the bibliography for each chapter, I may recommend resources that require a subscription. Usually, these will be available through your university library, but access may vary by location and over time. I will identify the access for each resource.

Please do not pirate others’ work. No matter how we might feel about the fairness of the current scientific publishing system, it is what we have, and most of us benefit from it. If you do not have the license to access a resource through your library, use the inter-library loan service. It takes a few days, but it is an ethical way to access resources.

::::{aside}
{sc}`Free and open is important`. Artists and writers deserve copyright protection, but it is also a complicated issue. Consider the image of the monkey shown below. This was a "selfie" taken by the monkey, which had been given a camera by the photographer. Then the lawyers showed up to ask the question, “does the monkey own the copyright?” A good summary of that story can be found at <https://en.wikipedia.org/wiki/Monkey_selfie_copyright_dispute>.

```{image} images/macaca-nigra-selfie-self-portrait-animals-ee78dd-1024.jpg
:alt: macaca nigra selfie self portrait animals ee78dd 1024
:align: center
```

Self-portrait of monkey obtained from the [Wikimedia Commons](<https://commons.wikimedia.org/wiki/File:Macaca_nigra_self-portrait_(rotated_and_cropped).jpg>). Used without permission; but I don’t need permission. The monkey won the lawsuit.
::::

When creating many of the visualizations in this book, I will likely grab images from the web that suit my needs. I will always try to use images with permissive licences, such as Creative Commons licences. However, sometimes I grab something that I like and run with it. Every image and visualization in this textbook will include information on the sources and the licensing. Occasionally, the licence will be "used without permission." I’ll have to sit down with the university library and obtain permissions or replace these images if I ever make this book publicly available. However, for non-commercial use in my own course, I will claim “fair use” for educational purposes.

The two paragraphs above seem to contradict each other. I do respect copyright, and so should you. Someday, you may be an author and I hope you’ll want to get paid for your work.[^fn14] For non-commercial educational purposes, there is the legal concept of “fair use.” While I occasionally use images without permission, I claim this exception and declare that my use falls within the common-law boundaries of acceptable use of copyright materials. Sue me (please don’t).

(subsec-intro-res-style)=
### A Note on Style

Everyone’s brain works a different way and we all have different learning styles. I have a learning style that works best for me and this textbook is written using my mind and learning style. If there is a mismatch, please let me know and I will do my best to point you to other resources. But I can’t change; I’m too old.

You will find that my writing style is casual and in active voice. I prefer to put myself into the text. You will see heavy use of “I” and “you.” I feel that this gives the text energy and a sense of immediacy. I hope that you agree. In a world where all text will soon have the same boring “AI” voice, we should all try to put our humanity into our own writing.

I use the Grammarly[^fn15] system to check grammar and organization in my writing. It certainly helps to place commas and semicolons properly. It complains to me about style issues, but I ain’t changing how I write to suit the machine. Don’t let these modern writing system replace your voice. Let you be you.

I like to make images and diagrams that have a crisp graphical appearance. I sometime add annotations in a font that resembles handwriting to give a feel of notes added by a person. I believe that this makes it clear what is part of the diagram and what is extra commentary.

(sec-intro-res)=
## Resources

Here, I will present resources to help you explore the topics in a chapter, should you be inspired to learn more.

(subsec-intro-res-bib)=
### Bibliography

In the bibliography for each chapter, I will repeat any literature references that were used. This will help you find any reading resources you have been inspired to investigate further more quickly. I will organize this section by topic.

**Biographies** The two great textbooks of biochemistry were written by Lehninger and Stryer. I hope that you will read about their careers and contributions.

- [^lehningerbook] Daniel Lane, M., Talalay, P., “Albert Lester Lehninger.” *J. Membrain Biol.*, **1986**, *91*, 193–197. <https://doi.org/10.1007/BF01868813>. Open access.
- [^stryerbook] Berg, J., “Lubert Stryer (1938—2024).” *Science*, **2024**, *384*, 744. <https://doi.org/10.1126/science.adp9584>. Subscription access.

::::{aside}
{sc}`A note on access`

I try to use sources that are open access when referencing literature. After each reference you will see a note on the access available.

- **Open access** — the source is freely available.
- **Subscription access** — the source is available through the library portfolio at the university where I wrote this book.
- **Inter-library loan** — the source was not available to me and was obtained through the inter-library loan system.
::::

**History of life on Earth** These literature contributions provided specific points that I was making in my story about the power of life to change the entire surface of the Earth.

- Partensky F.; Hess W. R.; Vaulot D. “Prochlorococcus, a Marine Photosynthetic Prokaryote of Global Significance.” *Microbiol. Mol. Biol. Rev.*, **1999**, *63*, 106–127. <https://doi.org/10.1128/mmbr.63.1.106-127.1999>. Open access.
- [^refwest] West, J. B., “The Strange History of Atmospheric Oxygen.” *Physiol. Rep.*, **2022**, *10*, e15214. <https://doi.org/10.14814/phy2.15214>. Open Access.
- [^refFischer] Fischer, W. W.; Hemp, J.; Johnson, J. E., “Evolution of Oxygenic Photosynthesis.” *Annu. Rev. Earth Planet. Sci.*, **2016**, *44*, 647–683. <https://doi.org/10.1146/annurev-earth-060313-054810>.. Open access
- [^refWalton] Walton, C. R.; et. al., “Evolution of the Crustal Phosphorus Reservoir.” *Sci. Adv.*, **2023**, *9*, eade6923. <https://doi.org/10.1126/sciadv.ade6923>. Open access.

  Below are some more sources that I was reading while writing the this section about the history of life on Earth. Perhaps they will serve as starting points for further exploration.
- Lyons, T. W.; et. al., “Co‐evolution of Early Earth Environments and Microbial Life.” *Nature Rev. Microbiol.*, **2024**, *22*, 572–586. <https://doi.org/10.1038/s41579-024-01044-y>. Subscription Access.
- Burns, B. P.; et al. “Modern Analogues and the Early History of Microbial Life.” *Precambrian Res.* **2009**, *173*, 10–18. <https://doi.org/10.1016/j.precamres.2009.05.006>. Subscription Access
- Catling, D. C.; Zahnle, K. J. “The Archean Atmosphere.” *Sci. Adv.*, **2020**, *6*, eaax1420. <https://doi.org/10.1126/sciadv.aax1420>. Subscription Access.
- Lenton, T. M. “The Coupled Evolution of Life and Atmospheric Oxygen.” In “Evolution on Planet Earth.” Rothschild, L. J.; Lister, A. M., Eds., *Academic Press: London*, **2003**, pp 35–53. <https://doi.org/10.1016/B978-012598655-7/50030-6>. Subscription Access.

  Below is a great book exploring the evidence for the oxygenation of the Earth’s atmosphere.
- Canfield, D. E., “Oxygen: A Four Billion Year History.” *Princeton University Press*, **2014**. {sc}`isbn`: 978-0-691-14502-0.

**Dissenting Viewpoint** Not everyone agrees with the timeline for the appearance of atmospheric oxygen that I presented. Here is a contribution from a scientist who is unconvinced that we have done all the math required.

- [^refDavankov] Davankov, V. A. “Critical Review on the Origin of Atmospheric Oxygen: Where Is Organic Matter?” *Planet. Space Sci.*, **2020**, *190*, 105023. <https://doi.org/10.1016/j.pss.2020.105023>. Subscription access.

**Donald J. Cram** I mentioned Donald Cram in this chapter. He popularized the “dash and wedge” style of drawing chemical structure for expressing 3D structure on 2D paper. He wrote a famous textbook for teaching organic chemistry. Below are some places to find out more about this giant in the field.

- Jensen, W.B., “The Historical Origins of Stereochemical Line and Wedge Symbolism.” *J. Chem. Ed.*, **2013**, *90*, 676-677. <https://doi.org/10.1021/ed200177u>. Subscription access.
- “Donald J. Cram – Biographical.” *Nobel Prize Outreach 2026*, Accessed June 11, 2026. <https://www.nobelprize.org/prizes/chemistry/1987/cram/biographical/>

**Suggested Reading** Here are some sources that looked interesting, but I have not had the time to read them yet. Perhaps you can tell me if they are worth reading?

- Falkowski, P. G., “Life’s Engines: How Microbes Made Earth Habitable.” *Princeton University Press*, **2015**. {sc}`isbn`: 978-0-691-15537-1.
- Pross, A., “What Is Life? How Chemistry Becomes Biology” *OUP Oxford*, **2012**, {sc}`isbn`: 978-0-199-64101-7. Subscription access as eBook at <https://research.ebsco.com/plink/bbbab673-7cc9-37ff-a2c5-4d226b92882c>.

::::{aside}
```{image} images/LifesEngine.png
:alt: LifesEngine
:align: center
```

Image of book cover accessed on April 2, 2026 from <https://press.princeton.edu/books/hardcover/9780691155371/lifes-engines>. Used without permission.
::::

### Notes on the Use of Images

This textbook is meant to explore biochemistry through visualization and data analysis. Attribution for any images that are used without alteration is presented in the text of this book. For images that are of my own creation in whole or in part, instructions for creating these images and detailed attributions for any components are available in the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/) that accompanies this print textbook.

### Notes on Hyperlinks

This is a connected document, like a website, and uses hyperlinks. The links appear in blue. When it is important, I provide the full link in the text. I do this for journal references and other essential items. I would like to believe the reader can access those links by cutting and pasting the text, if needed. For other links presented for informative purposes, such as links to copyright sources or side-quests to fascinating facts, I present the link as short text with the hyperlink imbedded in the text.

(sec-intro-ques)=
## Questions and Activities

Every chapter will end with a set of problems and activities. Comments, hints and the occasional answer are provided in the accompanying student guide.

**Sanity Check** A recent paper by Davankov throws some shade on several popular ideas for how oxygen came to dominate the chemistry of our planet.[^refDavankov] Let us explore the idea that the oxygen in the Earth’s atmosphere can be formed from the solar-powered transfer of electrons from water to $\ce{CO2}$, producing oxygen and biomass.

1. Report the mass of oxygen in the Earth’s atmosphere, the mass of water in the hydrosphere, and the mass of biomass in the Earth’s biosphere. Document your sources and any calculations. Compare your answers with your peers. Adjudicate any significant discrepancies and reach consensus on these three values.
2. Calculate the mass of water that had to be consumed to produce the oxygen in the atmosphere. Compare this value to the mass of the hydrosphere.
3. Reducing $\ce{CO2}$ to make biomass such as glucose is the equivalent to reducing $\ce{CO2}$ to make formaldehyde. The reaction scheme is shown below. $$\ce{H2O + CO2 -> O2 + H2CO}$$ Balance the chemical equation and write it with the correct stoichiometry.
4. Using the model above, calculate the mass of biomass that would have been produced to have the amount of oxygen that we observe today. Compare this to the value you reported for biomass in the biosphere.
5. Reflect on your conclusions, decide if you agree with my brief, incomplete and biased overview of the influence of living chemistry on the composition of the Earth’s atmosphere. Write a report that summarizes your data collection process, presents your analysis and calculations, and argues for your conclusions.

**Resource Check** In this book, I intend to use only resources for which we have legitimate access. I chose resources that are openly available or accessible to my students through the university library.

6. Attempt to access the literature references from the [bibliography](#subsec-intro-res-bib) for this chapter. Determine which resources you can access at your university and write a brief report for your instructor that identifies your access to these resources. Access to resources can change at any moment, and this is always a useful exercise. Keep an eye on your resources and take action if things change in a way you find unsatisfactory.

[^lehningerbook]: Daniel Lane, M., Talalay, P., “Albert Lester Lehninger.” *J. Membrain Biol.*, **1986**, *91*, 193–197. <https://doi.org/10.1007/BF01868813>. Open access.
[^fn2]: In North America, [“Biochemistry, $\rm 8^{th}$ ed” by Nelson & Cox](https://www.macmillanlearning.com/college/us/product/Lehninger-Principles-of-Biochemistry/p/1319228003) is published by MacMillan Co.
[^stryerbook]: Berg, J., “Lubert Stryer (1938—2024).” *Science*, **2024**, *384*, 744. <https://doi.org/10.1126/science.adp9584>. Subscription access.
[^fn4]: In North America, [“Biochemistry, $\rm 10^{th}$ ed.” by Berg, Gatto Jr., Hines, Tymoczko and Stryer](https://www.macmillanlearning.com/college/ca/product/Biochemistry/p/1319333621) is also published by MacMillan Co.
[^fn5]: “Principle of Biochemistry” is available from the LibreTexts project at <https://bio.libretexts.org/Courses/Wheaton_College_Massachusetts/Principles_of_Biochemistry>
[^fn6]: <https://commons.libretexts.org>
[^fn7]: Edward Tufte is professor emeritus at Yale and has had a lifelong interest in how books and printed matter convey information. <https://politicalscience.yale.edu/people/edward-tufte>
[^fn8]: For a description of the elements of Tufte’s style see this [blog post](https://www.geeksforgeeks.org/data-visualization/mastering-tuftes-data-visualization-principles/) (accessed April 30, 2026)
[^refwest]: West, J. B., “The Strange History of Atmospheric Oxygen.” *Physiol. Rep.*, **2022**, *10*, e15214. <https://doi.org/10.14814/phy2.15214>. Open Access.
[^refFischer]: Fischer, W. W.; Hemp, J.; Johnson, J. E., “Evolution of Oxygenic Photosynthesis.” *Annu. Rev. Earth Planet. Sci.*, **2016**, *44*, 647–683. <https://doi.org/10.1146/annurev-earth-060313-054810>.. Open access
[^refWalton]: Walton, C. R.; et. al., “Evolution of the Crustal Phosphorus Reservoir.” *Sci. Adv.*, **2023**, *9*, eade6923. <https://doi.org/10.1126/sciadv.ade6923>. Open access.
[^fn12]: This might be the first of many bad analogies in this textbook. Besides visualization, I am a great fan of teaching by using bad analogies.
[^fn13]: You’ll cry too. Rigoletto was a bigger idiot than Hamlet, Romeo and Jack Tripper combined.
[^fn14]: I am a professor at a university and I am paid to teach and expand knowledge in my field. Feel free to steal everything in this textbook; I have already been paid.
[^fn15]: <https://grammarly.com>
[^refDavankov]: Davankov, V. A. “Critical Review on the Origin of Atmospheric Oxygen: Where Is Organic Matter?” *Planet. Space Sci.*, **2020**, *190*, 105023. <https://doi.org/10.1016/j.pss.2020.105023>. Subscription access.
