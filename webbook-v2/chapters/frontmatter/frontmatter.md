---
title: Frontmatter
label: ch-frontmatter
numbering:
  title:
    offset: 0
  figure:
    start: 1
    enumerator: "1.%s"
  table:
    start: 1
    enumerator: "1.%s"
  equation:
    start: 1
    enumerator: "1.%s"
---

% Source : textbook/chapters/frontmatter.tex
% Refs   : bibliography/frontmatter.bib (listed in myst.yml)
% Images : chapters/frontmatter/images/
% Labels : sec-frontmatter-*  fig-frontmatter-*  tab-frontmatter-*  eq-frontmatter-*

> TODO: opening quote.

(sec-intro-why)=
## Why This Book?

I have not yet found an open-access textbook suitable for the Biochemistry course I teach at the University of Prince Edward Island. I won’t promise that this book will achieve any measure of quality, but it will be my point of view. I plan to use this in my course and make it available to others.

(subsec-intro-why-better)=
### There Are Better Books Available

This book will be given to students as a free and open educational resource. However, I must be humble and recognize that better textbooks are available. I will note two of the absolute classics below; there are many other offerings from commercial publishers. Note that these two books are never referred to by title; only by the author’s name. One says, “I read ‘Stryer’ and learned a lot about biochemistry.” That is just how famous they are.

:::{figure} images/textbook-covers.png
:label: fig-00-textbooks
:width: 50%
:alt: Biochemistry Textbook Covers
***Better and much more famous textbooks** for biochemistry. Here are the first editions of Lehninger (1970) and Stryer (1975). Keep your eye out in used bookstores for these classics.* {span .bhw-small}`Image of the covers of the first editions of Lehninger and Stryer are the [Open Library](https://openlibrary.org/books/OL58598508M/Biochemistry) and from [Abe Books](https://www.abebooks.com/9780716701743/Biochemistry-Stryer-Lubert-071670174X/plp). Both images were used without permission.`
:::

**Lehninger**: 
- Albert Lehninger (1917-1986) was a giant in biochemistry. {cite:p}`Lane1986` He was a founding member of the Enzyme Commission that decided the names and classification of the enzymes in 1956. Fourteen years later, he published the first edition of what is perhaps the greatest biochemistry textbook ever written. It is available today in the $\rm 8^{th}$ edition as “Biochemistry” by Nelson and Cox (I note they no longer credit Lehninger—did they write a whole new book? I don’t think so). It is readily available [from the publisher](https://store.macmillanlearning.com/ca/search?text=biochemistry) and on the used textbook market. Any version from the last ten years would be a good resource for this course. You can find the $\rm 7^{th}$ and the current $\rm 8^{th}$ on many used book platforms. I’m still looking for a mint condition first edition.

**Stryer**:
- In 1975, Lubert Stryer {cite:p}`Berg2024` produced a game-changing textbook for introductory biochemistry. It was aimed at medical students and is still popular with that crowd. The textbook is available today in a $\rm 10^{th}$ edition as “Biochemistry” by Berg, Gatto Jr., Hines, Tymoczko and Stryer. It can be obtained [from the publisher](https://store.macmillanlearning.com/ca/search?text=biochemistry) or found used in many places. Any version from the last ten years would be a good resource for this course. You can find the $\rm 8^{th}$ and $\rm 9^{th}$ editions pretty cheap.

Someday, when I have time, I dream of reading the first edition of one of these and appreciating how far the field of biochemistry has come since the 1970s.

(subsec-intro-why-otherbooks)=
### There are Other Free Books Available

The LibreTexts project has collected open educational resources from many contributors. In this collection, authors have used these resources and added their own to create biochemistry textbooks that reflect their perspectives. In the biochemistry section of the LibreTexts project, you can find many options.
:::{figure} images/LibreTextLogo.png
:label: fig-00-librebooks
:width: 50%
:alt: LibreBooks options for textbooks
***The LibreBooks project** strives to provide open educational resources for university courses.*  {span .bhw-small}`Image obtained from the LibreBooks website on April 30, 2026. Used without permission, but ‘libre’ is in their name so I’m guessing they’re OK with it.`
:::

One [collection of LibreText modules titled “Principle of Biochemistry”](https://bio.libretexts.org/Courses/Wheaton_College_Massachusetts/Principles_of_Biochemistry) is close to the scope I am aiming for with this book. I would have added a few select topics; to each his own.

There are many other biochemistry offerings in the LibreTexts project. Just navigate to the [LibreText website](https://commons.libretexts.org) and search for “biochemistry.”

### So, Why this Book, Really?

There are better, well established, peer reviewed and time-tested options available. Prices are quite reasonable on the used market. There are free options available via the LibreText project of varying scope and quality. So why am I writing my own offering in a crowded landscape?

The short, honest answer is vanity.

I believe that I can offer a different book than the free offerings available at the moment. The LibreText resources are available, but they come only as a website and are often assembles from disparate modules that lack a unified approach. Commercial offerings are excellent and superior to anything that I might produce, but they aren't free 

The Libretext option to export a textbook as a PDF produces a procedurally generated printout of the website resources, formatted for paper. But it is not typeset; it has no style. Typography and graphical design are important in textbooks. If you peruse a copy of Lehninger or Stryer, you will see the effort put into presenting the information. I began writing this book in *LaTex*, a typesetting system, to achieve by own goals in design. I quickly realized that this did not provide one important advantage to a web-based textbook – interactivity. So I have chosen to produce this book using the *MyST* document engine. It can produce both the web site and a PDF version. 

Information density is important to me. I prefer as much on a page as possible. I prefer to input and digest the information without having to flip back or ahead for supporting references or information. When I was starting in *LaTeX*, i used the “Tufte book” style class for this book. It provides for footnotes appearing in a generous side margin. The supporting information is right there where you need it, in context. You can follow a link to an external resource without having to find the reference at the end of the chapter. The style championed by Tufte and his disciples emphasizes clear, dense presentation of information. It is the complete antithesis of *PowerPoint*. 

:::{admonition} About Edward Tufte
:class: bhw-funfact dropdown
[Edward Tufte](https://politicalscience.yale.edu/people/edward-tufte) is professor emeritus at Yale and has had a lifelong interest in how books and printed matter convey information. For a description of the elements of Tufte's style see this [blog post](https://www.geeksforgeeks.org/data-visualization/mastering-tuftes-data-visualization-principles/)
:::

The *MyST* system is heavily inspired by Tufte's approach and enables many of his preferences, such a side-notes. That is one reason why I chose the *Myst* engine. I found that the side-notes were not compatible for viewing this book on small screens like a phone. I chose to keep all material in the main text and to express parenthetical asides and digressions using collapsible elements that you can expand if you wish. In the PDF version of the book, these asides will apear in text boxes.


(subsec-intro-why-better-b)=
### My Approach to Biochemistry

Another reason for this book is that I have a particular point of view. I see biochemistry through the lens of organic chemistry. My background is in bio-organic chemistry, a field that seeks to understand the processes of life using organic chemistry and to apply this knowledge to model, mimic, and manipulate the chemistry of living things. I also wanted to produce a work that used modern tools for data analysis and visualization to enable students to participate with the book interactively. 

(sec-intro-approach)=
## My Approach for Writing this Textbook

Math is abstract, and biology is more visual, and chemistry is somewhere in between. Biochemistry benefits from both a mathematical and a visual approach. The complex structures of the molecular machinery of life, such as enzymes, give rise to their function. Visualization of these systems will help you better understand how structure informs function. The functional aspects of biochemistry can be measured, and this data can be interpreted using mathematical models, such as chemical kinetics, and visualized using plots and other statistical tools.

(subsec-intro-approach-vis)=
### Visualization


:::{figure} images/Fig1-sugars.png
:label: fig-intro-fig1sugars
:width: 30%
:alt: Visual representations of glucose
***Visual representations of glucose**. Glucose is shown in a dash-and-wedge, chair and Haworth projection notation. These three representations provide structural and chemical information.*  {span .bhw-small}`Scheme produced using *ChemDoodle*`
:::


As you progress through this course, you will notice that I use an approach that relies heavily on visualization. Visualization of information is an important way to convey ideas and enhance learning. Chemistry can be visualized using the classic periodic table to express trends in the chemical properties of the elements. We use Lewis diagrams to represent the electronic structure of molecules. Lewis diagrams are especially useful for interpreting biochemical reactions. Once we recall the basic organic chemistry of functional groups, we will be able to understand and predict changes in biomolecules.

Much of the organic chemistry in biology is stereospecific. We see only *cis* double bonds in natural fatty acids, never the *trans* stereoisomer. Using the dashes and wedges championed by Donald Cram, we can show the 3-dimensional arrangement of a molecule and interpret how these stereospecific results are achieved in biochemistry.


:::{figure} images/geis.png
:label: fig-intro-geis
:width: 60%
:alt: Trypsin by Irving Geis
***Trypsin by Irving Geis**. Irving Geis’ 1974 drawing of the structure of trypsin. Scientists and artists have been making visualizations of biomolecules for more than half a century.* {span .bhw-small}`Modified from the original obtained from [RCSB Irving Geis archives](https://pdb101.rcsb.org/sci-art/geis-archive/about). See the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/) for more information.`
:::


To express chemical structures as Lewis diagrams, we will need software that can conveniently draw them. There are many free options available to students. To visualize the 3-dimensional structure of larger molecules and investigate interactions between enzymes and their substrates, we will need to use molecular visualization tools designed for this purpose. Again, there are many free options available. See chapter [](#sec-tools-chemdraw) for more on free tools for representing molecules. Figures [{number}](#fig-intro-fig1sugars), [{number}](#fig-intro-geis), [{number}](#fig-intro-trypsin1) & [{number}](#fig-intro-trypsin2) show some examples of structural visualizations of sugars and proteins.


:::{figure} images/2ptn_trace.png
:label: fig-intro-trypsin1
:width: 50%
:alt: Trypsin using ChimeraX
***A visualization of trypsin** made with UCSF ChimeraX in the style of Irving Geis.* {span .bhw-small}`Image produced using *UCSF ChimeraX*. For instructions creating this visualization, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).`
:::


(subsec-intro-approach-math)=
### Math and Modelling

Where concepts are more abstract, we will use math and data analysis. The driving forces of metabolic pathways can be expressed in terms of the laws of thermodynamics. The results of the calculations can often be visualized as plots and charts.

Many ideas in biochemistry can be explored by analyzing experimental data. The effect of a drug that inhibits an enzyme can be studied using the math of enzyme kinetics. By fitting the experimental data to the Michaelis-Menten model, we can identify characteristic features of the system, such as the equilibrium constants for substrate dissociation. By building mathematical models of biochemical systems, we can visualize how changing conditions alter outcomes. For example, we could demonstrate the cooperative substrate activation observed in many enzymes. We will learn more about these ideas later in the course.


:::{figure} images/2ptn.png
:label: fig-intro-trypsin2
:width: 50%
:alt: Trypsin using ChimeraX, again
A visualization of *trypsin* made with *UCSF ChimeraX* using a cartoon style.

Image produced using *UCSF ChimeraX*. For instructions creating this visualization, see the [Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::


There are many tools that can be used for calculations, data analysis and modelling. The most obvious tool is a spreadsheet. There are many free spreadsheet software options available, but your university will often offer powerful commercial options. In this textbook, all data analysis, modelling and visualization will be done using interactive *Python* notebooks. These notebooks enable the user to combine text and code to document every step of analysis and visualization in a text-based format that can be used on any computer. I will make these notebooks available to students so they can repeat all exercises presented and reproduce any analyses or visualizations. Repeat my work, change something, and see what happens. Fool around and find out.

(subsec-intro-approach-data)=
### Data and Data Analysis

As described above, data analysis can help you to understand the nature of biochemical systems. Numbers and methods described in the primary literature will reveal how our knowledge of biochemistry was built. We often see a diagram or read a statement in a textbook, take it as fact and move on. Most university textbooks are heavily peer-reviewed (not this one, though—it might be garbage), and it is reasonable to give these works that level of trust. However, it is also instructive to examine the original experimental evidence and methods. We will learn more about experimental biochemistry that way and gain a healthy respect for the work done by researchers before the age of computers. We can then analyze the data using the power of modern computers and observe the results. Hopefully, we will always get the same answers. Figure [{number}](#fig-intro-ramachandran) demonstrates one type of data analysis for protein structure, the Ramachandran plot. We will explore this idea later in this textbook.


:::{figure} images/trypsin_ramachandran.png
:label: fig-intro-ramachandran
:width: 60%
:alt: Bond Torsion Angles in Trypsin
{sc}`Analysis of Bond Torsion Angles` in *trypsin*. We can see that the paired torsion angles associated with the central carbon atom of each amino acid gather in two distinct groupings: the $\alpha$-helix and the $\beta$-sheet. Data analysis can reveal interesting things about biomolecules.

Plot produced using *MatPlotLib*. For instructions for making this plot see the[Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/).
:::


As I write, this may turn out to be a case-based textbook. There isn’t the time or space to analyze every experiment that revealed the facts of biochemistry, so we’ll have to take most of the statements in the book on faith. But I hope to present enough cases to make our class meetings fun.

Visualization of the structure of biomolecules and biomaterials also requires data describing the positions of atoms in these molecules. To use the software that allows you to present the three-dimensional structure of a biomolecule in different graphical paradigms, we need to access these data sets. We will mostly use freely accessible databases provided by the Protein Data Bank. Figure [{number}](#fig-intro-trypsin2) presents a modern way to express the structure of a protein.

(subsec-intro-approach-chem)=
### Chemical Instincts

Biochemistry is a subject in the field of chemistry. You won’t need to master all of the reactions of organic chemistry to explore biochemistry, but you must embrace some of the basics and be able to use the vocabulary of organic chemistry.

:::{figure} images/02-reaction1A.png
:label: fig-intro-sn1substition
:width: 100%
:alt: SN1 Substitution of Alkyl Bromide
S{sub}`N`1 substitution of a tertiary alkyl bromide in cyclohexanol.

Scheme produced using *ChemDoodle* to draw the reaction. The image was transferred to *Affinity Designer* to add the curved arrows.
:::

In Figure [{number}](#fig-intro-sn1substition), I present a reaction that forms an ether link between two molecules to make a new, larger product. We start with 1-methyl-1-cyclohexanol and create an activated system by replacing the alcohol with bromine. We will then purify the new alkyl bromide and use it in the next step to make an ether link with another alcohol. Bromine is a good leaving group. When heated in cyclohexanol solvent, the 1-bromo-1-methylcyclohexane dissociates producing a tertiary carbocation intermediate. The high-energy carbocation intermediate is stabilized by the three alkyl substituents. This intermediate reacts quickly with the oxygen nucleophile of the cyclohexanol solvent. The immediate product is a strong acid that transfers the proton to the environment, represented in this scheme by the bromide ion side-product. This is an example of an $\rm S_N1$ reaction mechanism.


{sc}`Review Opportunity`

You will need to review organic chemistry to succeed in biochemistry. Don’t review it all at once—it took months for you to learn it the first time. Review it when you need it. Here, I have presented nomenclature and reactions that you have seen before. If the words are now unfamiliar, this is the time to look them up and review. Just review enough to understand the topic discussed here. When necessary, you will review more. By the end you will have been reminded of much of the chemistry, biology and math that you have previously mastered.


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


{sc}`Free and open is important`. Artists and writers deserve copyright protection, but it is also a complicated issue. Consider the image of the monkey shown below. This was a "selfie" taken by the monkey, which had been given a camera by the photographer. Then the lawyers showed up to ask the question, “does the monkey own the copyright?” A good summary of that story can be found at <https://en.wikipedia.org/wiki/Monkey_selfie_copyright_dispute>.

```{image} images/macaca-nigra-selfie-self-portrait-animals-ee78dd-1024.jpg
:alt: macaca nigra selfie self portrait animals ee78dd 1024
:align: center
```

Self-portrait of monkey obtained from the [Wikimedia Commons](<https://commons.wikimedia.org/wiki/File:Macaca_nigra_self-portrait_(rotated_and_cropped).jpg>). Used without permission; but I don’t need permission. The monkey won the lawsuit.


When creating many of the visualizations in this book, I will likely grab images from the web that suit my needs. I will always try to use images with permissive licences, such as Creative Commons licences. However, sometimes I grab something that I like and run with it. Every image and visualization in this textbook will include information on the sources and the licensing. Occasionally, the licence will be "used without permission." I’ll have to sit down with the university library and obtain permissions or replace these images if I ever make this book publicly available. However, for non-commercial use in my own course, I will claim “fair use” for educational purposes.

The two paragraphs above seem to contradict each other. I do respect copyright, and so should you. Someday, you may be an author and I hope you’ll want to get paid for your work.[^fn14] For non-commercial educational purposes, there is the legal concept of “fair use.” While I occasionally use images without permission, I claim this exception and declare that my use falls within the common-law boundaries of acceptable use of copyright materials. Sue me (please don’t).

(subsec-intro-res-style)=
### A Note on Style

Everyone’s brain works a different way and we all have different learning styles. I have a learning style that works best for me and this textbook is written using my mind and learning style. If there is a mismatch, please let me know and I will do my best to point you to other resources. But I can’t change; I’m too old.

You will find that my writing style is casual and in active voice. I prefer to put myself into the text. You will see heavy use of “I” and “you.” I feel that this gives the text energy and a sense of immediacy. I hope that you agree. In a world where all text will soon have the same boring “AI” voice, we should all try to put our humanity into our own writing.

I use the Grammarly[^fn15] system to check grammar and organization in my writing. It certainly helps to place commas and semicolons properly. It complains to me about style issues, but I ain’t changing how I write to suit the machine. Don’t let these modern writing system replace your voice. Let you be you.

I like to make images and diagrams that have a crisp graphical appearance. I sometime add annotations in a font that resembles handwriting to give a feel of notes added by a person. I believe that this makes it clear what is part of the diagram and what is extra commentary.

(sec-frontmatter-res)=
## Resources

(sec-frontmatter-res-vis)=
### Notes on the Use of Images

TODO

(sec-frontmatter-res-link)=
### Notes on Hyperlinks

TODO

(sec-frontmatter-ques)=
## Questions and Activities

TODO

(sec-frontmatter-res-bib)=
### Bibliography

% The annotated reading list, grouped by topic (the `keywords` field in
% bibliography/frontmatter.bib). Write each annotation here, after the citation.

In the bibliography for each chapter, I will repeat any literature references that were used. This will help you find any reading resources you have been inspired to investigate further more quickly. I will organize this section by topic.

- **Biographies**
    - **Albert Lehninger**: An obituary published in the *Journal of Membrane Biology* celebrating the life and work of Albert Lehninger {cite:p}`Lane1986`.
    - **Lubert Stryer**: An obituary published in *Science* celebrating the life and work of Lubert Stryer {cite:p}`Berg2024`.

