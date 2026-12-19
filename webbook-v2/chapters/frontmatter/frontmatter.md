---
title: Introduction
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

> Welcome. This first chapter briefly describes the philosophy and organization of this textbook. I hope that you will agree that it is worth reading. 

(sec-frontmatter-why)=
## Why This Book?

I have not yet found an open-access textbook suitable for the Biochemistry course I teach at the University of Prince Edward Island. I won’t promise that this book will achieve any measure of quality, but it will be my point of view. I plan to use this in my course and make it available to others.

(subsec-frontmatter-why-better)=
### There Are Better Books Available

This book will be given to students as a free and open educational resource. However, I must be humble and recognize that better textbooks are available. I will note two of the absolute classics below; there are many other offerings from commercial publishers. Note that these two books are never referred to by title; only by the author’s name. One says, “I read ‘Stryer’ and learned a lot about biochemistry.” That is just how famous they are.

:::{figure} images/textbook-covers.png
:label: fig-00-textbooks
:width: 50%
:alt: Biochemistry Textbook Covers
**Better and much more famous textbooks for biochemistry.** Here are the first editions of Lehninger (1970) and Stryer (1975). Keep your eye out in used bookstores for these classics. ([sources](#sec-images-frontmatter-books))
:::



**Lehninger**: 
- Albert Lehninger (1917-1986) was a giant in biochemistry {cite:p}`Lane1986`. He was a founding member of the Enzyme Commission that decided the names and classification of the enzymes in 1956. Fourteen years later, he published the first edition of what is perhaps the greatest biochemistry textbook ever written. It is available today in the $\rm 8^{th}$ edition as “Biochemistry” by Nelson and Cox (I note they no longer credit Lehninger—did they write a whole new book? I don’t think so). It is readily available [from the publisher](https://store.macmillanlearning.com/ca/search?text=biochemistry) and on the used textbook market. Any version from the last ten years would be a good resource for this course. You can find the $\rm 7^{th}$ and the current $\rm 8^{th}$ on many used book platforms. I’m still looking for a mint condition first edition.

**Stryer**:
- In 1975, Lubert Stryer {cite:p}`Berg2024` produced a game-changing textbook for introductory biochemistry. It was aimed at medical students and is still popular with that crowd. The textbook is available today in a $\rm 10^{th}$ edition as “Biochemistry” by Berg, Gatto Jr., Hines, Tymoczko and Stryer. It can be obtained [from the publisher](https://store.macmillanlearning.com/ca/search?text=biochemistry) or found used in many places. Any version from the last ten years would be a good resource for this course. You can find the $\rm 8^{th}$ and $\rm 9^{th}$ editions pretty cheap.

Someday, when I have time, I dream of reading the first edition of one of these and appreciating how far the field of biochemistry has come since the 1970s.

(subsec-frontmatter-why-otherbooks)=
### There are Other Free Books Available

The [LibreText project](https://commons.libretexts.org) has collected open educational resources from many contributors. In this collection, authors have used these resources and added their own to create biochemistry textbooks that reflect their perspectives. In the biochemistry section of the LibreTexts project, you can find many options.
:::{figure} images/LibreTextLogo.png
:label: fig-00-librebooks
:width: 50%
:alt: LibreBooks options for textbooks
**The LibreBooks project** strives to provide open educational resources for university courses. ([source](#sec-images-frontmatter-libretext))
:::

One [collection of LibreText modules titled “Principles of Biochemistry”](https://bio.libretexts.org/Courses/Wheaton_College_Massachusetts/Principles_of_Biochemistry) is close to the scope I am aiming for with this book. I would have added a few select topics; to each his own.

There are many other biochemistry offerings in the LibreTexts project. Just navigate to the [LibreText website](https://commons.libretexts.org) and search for “biochemistry.”

(subsec-frontmatter-why-really)=
### So, Why this Book, Really?

There are better, well established, peer reviewed and time-tested options available. Prices are quite reasonable on the used market. There are free options available via the LibreText project of varying scope and quality. So why am I writing my own offering in a crowded landscape?

The short, honest answer is vanity.

Another reason for this book is that I have a point of view. I see biochemistry through the lens of bio-organic chemistry, a field that seeks to understand the processes of life using organic chemistry and to apply this knowledge to model, mimic, and manipulate the chemistry of living things. I also want to make available modern tools for data analysis and visualization so that enable students can participate with this book interactively. 

(sec-frontmatter-approach)=
## My Approach for Writing this Textbook

I believe that I can offer a different book than the free offerings available at the moment. The LibreText resources are available, but they come only as a website and are often assembled from disparate modules that lack a unified approach. Commercial offerings are excellent and superior to anything that I might produce, but they aren't free 

The Libretext option to export a textbook as a PDF produces a procedurally generated printout of the website resources. But it is not typeset; it has no style. Typography and graphical design are important in textbooks. If you peruse a copy of Lehninger or Stryer, you will see the effort put into presenting the information. I began writing this book in *LaTex*, a typesetting system, to achieve by own goals in design. I quickly realized that this did not provide one important advantage to a web-based textbook – interactivity. So I have chosen to produce this book using the *MyST* document engine. It can produce both the web site and a PDF version. The PDF version will suffer the same procedural style issues as the LibreText versions, but the web is the future; I must adapt.

Information density is important to me. I prefer as much on a page as possible. I prefer to input and digest the information without having to flip back or ahead for supporting references or information. When I was starting in *LaTeX*, I used the “Tufte book” style class for this book. It provides for footnotes appearing in a generous side margin. The supporting information is right there where you need it, in context. You can follow a link to an external resource without having to find the reference at the end of the chapter. The style championed by Tufte and his disciples emphasizes clear, dense presentation of information. It is the complete antithesis of *PowerPoint*. 

:::{admonition} {sc}`About Edward Tufte`
:class: bhw-funfact dropdown
[Edward Tufte](https://politicalscience.yale.edu/people/edward-tufte) is professor emeritus at Yale and has had a lifelong interest in how books and printed matter convey information. For a description of the elements of Tufte's style see this [blog post](https://www.geeksforgeeks.org/data-visualization/mastering-tuftes-data-visualization-principles/)
:::

The *MyST* system is heavily inspired by Tufte's approach and enables many of his preferences, such a side-notes. That is one reason why I chose the *Myst* engine. I found that the side-notes were not compatible for viewing this book on small screens like a phone. I chose to keep all material in the main text and to express parenthetical asides and digressions using collapsible elements that you can expand if you wish. In the PDF version of the book, these asides will apear in text boxes.



(subsec-frontmatter-approach-vis)=
### Visualization

Math is abstract, and biology is more visual, and chemistry is somewhere in between. Biochemistry benefits from both an abstract and a visual approach. The complex structures of the molecular machinery of life, such as enzymes, give rise to their function. Visualization of these systems will help you better understand how structure informs function. The functional aspects of biochemistry can be measured, and this data can be interpreted using mathematical models, such as chemical kinetics, and visualized using plots and other statistical tools.

As you progress through this course, you will notice that I use an approach that relies heavily on visualization. Visualization of information is an important way to convey ideas and enhance learning. Chemistry can be visualized using the classic periodic table to express trends in the chemical properties of the elements. We use Lewis diagrams to represent the electronic structure of molecules. Lewis diagrams are especially useful for interpreting biochemical reactions. Once we recall the basic organic chemistry of functional groups, we will be able to understand and predict changes in biomolecules.

:::{figure} images/Fig1-sugars.png
:label: fig-frontmatter-fig1sugars
:width: 40%
:alt: Visual representations of glucose
**Visual representations of glucose**. Glucose is shown in a dash-and-wedge, chair and Haworth projection notation. These three representations provide structural and chemical information. {sc}`[cc by-nc-sa](#sec-images-foundations-byauthor)`
:::



To express chemical structures as Lewis diagrams, we will need software that can conveniently draw them. There are many free options available to students. The molecular diagrams in [](#fig-frontmatter-fig1sugars) were made using a program called [*Chemdoodle*](https://www.chemdoodle.com). It costs money. I suggest a free web tool called [*Ketcher*](https://lifescience.opensource.epam.com/ketcher/index.html) for students. You can try it out in [](#fig-frontmatter-ketcher). Now that's interactive!

:::{iframe} https://blinkletter.github.io/BiochemistryHowWhyMyST/ketcher/index.html
:width: 100%
:align: center
:label: fig-frontmatter-ketcher
:title: Ketcher chemical structure editor
**An interactive chemical drawing tool.** Draw a structure with [*Ketcher*](https://lifescience.opensource.epam.com/KetcherDemoSA/index.html). Click on the atom "C" and then start drawing an alkane. Try buttons and see what they do. 
:::

Almost all of the organic chemistry in biology is stereospecific. We see only *cis* double bonds in natural fatty acids, never the *trans* stereoisomer. Of the two possible identical mirror-image versions for an amino acid, we see only one used in proteins. Using the dashes and wedges championed by Donald Cram {cite:p}`NobelCram, Jensen2013`, we can show the 3-dimensional arrangement of a molecule and interpret how these stereospecific results are achieved in biochemistry. Flip one wedge in glucose above to a dash. You have not changed the molecular formula; you have not changed the bond connectivity; and yet you now have a different molecule with a different name. That is why stereochemistry matters and it is best interpretted with diagrams like [](#fig-frontmatter-fig1sugars)

How could be express the structure of enormously large molecules such a proteins? And beyond that into complexes like ribosomes and molecular motors? One way is art. Consider how Irvis Geis expressed the structure of *trypsin*, an important digestive enzyme, using pencil and chalk on paper in [](#fig-frontmatter-geis).

:::{figure} images/geis.png
:label: fig-frontmatter-geis
:width: 60%
:alt: Trypsin by Irving Geis
***Trypsin* by Irving Geis**. Irving Geis’ 1974 drawing of the structure of* trypsin. *Scientists and artists have been making visualizations of biomolecules for more than half a century. [source](#sec-images-frontmatter-geis)
:::

To visualize the 3-dimensional structure of larger molecules and investigate interactions between enzymes and their substrates, we will need to use molecular visualization tools designed for this purpose. Again, there are many free options available. See [Appendix A](#sec-tools-chemdraw) for more on free tools for representing molecules. The example image of *trypsin* in [](#fig-frontmatter-trypsin1) was made using a free tool called [UCSF Chimera](https://www.cgl.ucsf.edu/chimerax/).

:::{figure} images/2ptn_trace.png
:label: fig-frontmatter-trypsin1
:width: 50%
:alt: Trypsin using ChimeraX
**A visualization of *trypsin*** made with UCSF ChimeraX in the style of Irving Geis. {sc}`[cc by-nc-sa](#sec-images-frontmatter-proteinchimerax)`
:::


We can use computational tools to interpret these protein structures interactively. One tool that you could use is *Python*. The interactive image of *trypsin* in [](#fig-frontmatter-trypsin-example) was made using the *py3Dmol* tool set within a *python* script that is running inside this very page of the web book. Use the Google Colab link to get direct access to the code and change it as you like.

::::{figure}
:label: fig-frontmatter-trypsin-example
:alt: Interactive 3D view of the trypsin protein backbone with four active-site residues shown as balls and sticks
:::{embed} #frontmatter-trypsin-viewer
:remove-input: true
:::
**An interactive visualization of *trypsin***. Using data from the [Protein Data Bank](https://www.rcsb.org/), we can use *Python* tools to visualize datasets for protein structures. See the code that made this plot on [its notebook page](#sec-frontmatter-trypsin).
::::

This web book will use mostly *py3Dmol* to present basic visualizations. When more sophisticated imagery is needed I will use *Chimera* to make the image and will include detailed instructions for those who want to follow along.

We can imbed all kinds of interactive tools into the pages of this web book. You will see many more examples and have the chance to use these tools within this web book to investigate biochemical concepts for yourself. Touch it, break it and have fun learning. 

(subsec-frontmatter-approach-math)=
### Math and Modelling

Where concepts are more abstract, we will use math and data analysis. The driving forces of metabolic pathways can be expressed in terms of the laws of thermodynamics. The results of the calculations can often be visualized as plots and charts.

Many ideas in biochemistry can be explored by analyzing experimental data. The effect of a drug that inhibits an enzyme can be studied using the math of enzyme kinetics. By fitting the experimental data to the Michaelis-Menten model, we can identify characteristic features of the system, such as the equilibrium constants for substrate dissociation. By building mathematical models of biochemical systems, we can visualize how changing conditions alter outcomes. For example, we could demonstrate the cooperative substrate activation observed in many enzymes. We will learn more about these ideas later in the course.

There are many tools that can be used for calculations, data analysis and modelling. The most obvious tool is a spreadsheet. There are many free spreadsheet software options available, but your university will often offer powerful commercial options. In this textbook, all data analysis, modelling and visualization will be done using interactive *Python* notebooks. These notebooks enable the user to combine text and code to document every step of analysis and visualization in a text-based format that can be used on any computer. I will make these notebooks available to students so they can repeat all exercises presented and reproduce any analyses or visualizations. Repeat my work, change something, and see what happens. Fool around and find out.

In [](#fig-frontmatter-plotly-example) shows an interactive plot demonstrating enzyme kinetics. You can investigate the *Python* code that makes this plot by using the *Google Colab* link in the figure legend.


::::{figure}
:label: fig-frontmatter-plotly-example
:alt: Interactive plot of reaction rate against substrate concentration for an enzyme with a competitive inhibitor, with a slider for the inhibitor concentration
:align: center
:::{embed} #frontmatter-enzymekinetics-plot
:remove-input: true
:::
**An interactive visualization of enzyme chemistry.** This plot shows the effect of a competitive inhibitor on the Michaelis-Menten kinetics of an enzyme. Use the slider to change the inhibitor concentration and observe how the apparent $K_\mathrm{m}$ changes while $V_\mathrm{max}$ remains constant. See the code that made this plot on [its notebook page](#sec-frontmatter-enzymekinetics).
::::


(subsec-frontmatter-approach-data)=
### Data and Data Analysis

As described above, data analysis can help you to understand the nature of biochemical systems. Numbers and methods described in the primary literature will reveal how our knowledge of biochemistry was built. We often see a diagram or read a statement in a textbook, take it as fact and move on. Most university textbooks are heavily peer-reviewed (not this one, though—it might be garbage), and it is reasonable to give these works that level of trust. However, it is also instructive to examine the original experimental evidence and methods. We will learn more about experimental biochemistry that way and gain a healthy respect for the work done by researchers before the age of computers. We can then analyze the data using the power of modern computers and observe the results. Hopefully, we will always get the same answers. [](#fig-frontmatter-ramachandran) demonstrates one type of data analysis for protein structure, the Ramachandran plot. We will explore this idea later in this textbook.


::::{figure}
:label: fig-frontmatter-ramachandran
:class: bhw-plot-400
:alt: Ramachandran plot of trypsin: psi against phi torsion angles, clustered in the alpha-helix and beta-sheet regions
:align: center
:::{embed} #frontmatter-ramachandran-plotly
:remove-input: true
:::
**A Ramachandran plot** for analyzing protein structure. We can see that the paired torsion angles associated with the central carbon atom of each amino acid gather in two distinct groupings: the α-helix and the β-sheet. Data analysis can reveal interesting things about biomolecules. Hover you pointer over the data to see where each amino acid in *trypsin* appears in the plot. Do you notice a pattern in the outliers? The data of proteins structure will help us to understand how living chemistry really works. See the code that made this plot on [its notebook page](#sec-frontmatter-ramachandran).
::::

As I write, this may turn out to be a case-based textbook. There isn’t the time or space to analyze every experiment that revealed the facts of biochemistry, so we’ll have to take most of the statements in the book on faith. But I hope to present enough cases to make our class meetings fun.

Visualization of the structure of biomolecules and biomaterials also requires data describing the positions of atoms in these molecules. To use the software that allows you to present the three-dimensional structure of a biomolecule in different graphical paradigms, we need to access these data sets. We will mostly use freely accessible databases provided by the Protein Data Bank. [](#fig-frontmatter-trypsin-example) presents a modern way to express the structure of a protein.

(subsec-frontmatter-res-bioorganic)=
### Bio-organic Chemistry

Everything in biochemistry is actually merely organic chemistry in action. The field of bio-organic chemistry delves into the reaction of biochemistry and seeks to understand the underlying mechanisms and driving forces using simpler models. You will see tha language of organic chemistry being applied directly to living chemistry and will observe the consequences of chemical structure on the pathways available to living things for producing energy and making more molecules.  

Despite my focus on organic chemistry, this is not a course in that subject. You already know organic chemistry and here we will use it to better understand the processes of life. Whenever you observe me dive deep into organic chemistry, I am just showing you the gears of a clock. You can appreciate the complex arrangement of gears as they are shown to you by a wise clockmaker, but you don’t have to memorize the exact mechanism. I will show you organic chemistry and we will use it as a language to explain the processes of biochemistry, but you don’t have to start memorizing it all now. You will review as we go along—and you will see that you know it already.

I hope that by the end of this course you will have gained confidence in your knowledge of organic chemistry and how it applies to the world around you. Sometimes you have to apply knowledge to know its purpose. You will better appreciate you organic chemistry knowledge as you see it in every corner of biochemistry.

(sec-frontmatter-howwhy)=
## How and Why

As we explore the chemistry of life, the focus will be on the big questions: how and why? The carbon where a sugar ring closes is the key site in sugar chemistry for connecting and breaking down polymers of these sugar units. We will see how the chemistry of the acetal group at this location provides an opportunity for ATP activation in the biosynthesis of sugar polymers, and also an Achilles’ heel that enables the polymers to be rapidly chopped up. the chemical structure of glucose informs its function in biochemistry. Using the language of organic chemistry, we will be better able to answer the question of how and why living chemistry has come to dominate the surface of the Earth. 

The journey through the chemistry of life will find its truth in data analysis. As we explore examples like the one above, we can use data for free energy differences to better understand how living chemistry moves relentlessly toward order by exploiting the environment around itself. Consider the cell in [](#sec-frontmatter-fig-cell) as an example of exquisite organization, built by the chemistry of life.

(subsec-frontmatter-cell)=
### The Summary in a Cell

In the [next chapter](#sec-intro-story), I will argue that the sphere of living chemistry covering the Earth has radically changed the geology and destiny of our planet. I will use [data sets](#subsec-intro-story-visualize) for atmospheric composition over time to make my case. Let us here consider another sphere, that of the smallest functioning cell known (so far), *Mycoplasma genitalium*. Using structural data sets and computational methods, researchers have built a detailed model of the cell and are working toward a complete simulation that can reproduce the cells life cycle and responses to changing conditions, all within a computer.

Data will allow us to delve deeper into concepts of biochemistry. I hope that you will take advantage of the digressions into data that demonstrate the principles and power of biochemistry. For now, consider a recent report on these efforts {cite:p}`Maritan2022` that produced the most detailed 3-dimensional model of cellular structure that I have ever seen.

:::{figure} images/model-of-a-mycoplasma-cell.png
:width: 70%
:label: sec-frontmatter-fig-cell
:alt: Mycoplasma genitalium
**A visualization of *Mycoplasma genitalium*** based on a database of structures and interactions of biomolecules ([source](#sec-images-frontmatter-cell)). DNA, RNA and ribosomes are shown in the top, cyctosolic proteins are added in the middle and the bottom shows the cell membrane and its associated molecules.

Data, and its interpretation, can greatly enhance our intuitive understanding of biochemistry. More [images of this cell](https://ccsb.scripps.edu/gallery/mycoplasma_model/) are available at the Center for Computational Structural Biology. 
:::


 



(sec-frontmatter-open-computers)=
## Open Resources

In writing this open-access textbook, I will use free and open resources as much as possible. I am also dedicated to making this book freely accessible. All of the data, calculations, and images used to make the models and visualizations in this textbook will be made available so you can take anything that piques your interest and dig into it. Find my mistakes and correct them, or take my work as a starting point for something bigger and run with it.

In the main body of each chapter, I will try to cite only open-access resources and keep subscription access sources to a minimum. Open-access information will always be free, and your access will not change with library budget cycles. In the bibliography for each chapter, I may recommend resources that require a subscription. Usually, these will be available through your university library, but access may vary by location and over time. I will identify the access for each resource.

(subsec-frontmatter-open-copyright)=
### Copyleft and Copyright

Please do not pirate others’ work. No matter how we might feel about the fairness of the current scientific publishing system, it is what we have, and most of us benefit from it. If you do not have the license to access a resource through your library, use the inter-library loan service. It takes a few days, but it is an ethical way to access resources.

Free and open is important. Artists and writers deserve copyright protection, but it is also a complicated issue. Consider the image of the monkey shown in [](#fig-frontmatter-open-monkey). This was a "selfie" taken by the monkey, which had been given a camera by the photographer. Then the lawyers showed up to ask the question, “does the monkey own the copyright?” A good summary of that story can be found at [Wikipedia](https://en.wikipedia.org/wiki/Monkey_selfie_copyright_dispute).

:::{figure} images/macaca-nigra-selfie-self-portrait-animals-ee78dd-1024.jpg
:label: fig-frontmatter-open-monkey
:alt: macaca nigra selfie self portrait animals
:width: 40%
:align: center
**Self-portrait of a monkey** obtained from the [Wikimedia Commons](<https://commons.wikimedia.org/wiki/File:Macaca_nigra_self-portrait_(rotated_and_cropped).jpg>). Used without permission; but I don’t need permission. The monkey won the lawsuit.
:::

When creating many of the visualizations in this book, I will likely grab images from the web that suit my needs. I will always try to use images with permissive licences, such as [Creative Commons licences](https://creativecommons.org). However, sometimes I grab something that I like and run with it. Every image and visualization in this textbook will include information on the sources and the licensing. Occasionally, an image is used without permission. I’ll have to sit down with the university library and obtain permissions or replace these images if I ever make this book publicly available. 

I am contradicting myself, and we are all hypocrits in the end. I do respect copyright, and so should you. Someday, you may be an author and I hope you’ll want to get paid for your work. For non-commercial educational purposes, there is the legal concept of “[fair dealing](https://cmec.ca/297/Search-results/index.html?q=fair%20dealing).” While I occasionally use images without permission, I claim this exception and declare that my use falls within the common-law boundaries of acceptable use of copyright materials. Sue me (please don’t).


:::{admonition} {sc}`Why this book is free`
:class: bhw-funfact dropdown
I am a professor at a university and I am paid to teach and expand knowledge in my field. Feel free to steal all of my original work in this textbook; I have already been paid.
:::

(subsec-frontmatter-res-style)=
### A Note on Style

Everyone’s brain works a different way and we all have different learning styles. I have a learning style that works best for me and this textbook is written using my mind and learning style. If there is a mismatch, please let me know and I will do my best to point you to other resources. But I can’t change; I’m too old.

You will find that my writing style is casual and in active voice. I prefer to put myself into the text. You will see heavy use of “I” and “you.” I feel that this gives the text energy and a sense of immediacy. I hope that you agree. In a world where all text will soon have the same boring “AI” voice, we should all try to put our humanity into our own writing.

I use the [Grammarly](https://grammarly.com) system to check grammar and organization in my writing. It certainly helps to place commas and semicolons properly. Increasingly, I am using a LLM system (*Claude*, at the moment) and asking it to analyze my writing for clarity. Both complain to me about style issues (*Claude* is especially savage), but I ain’t changing how I write to suit the machine. Don’t let these modern writing system replace your voice. Let you be you. Please let me know if you find my writing unclear. I'd rather hear that from you than a mindless think-bot.

I like to make images and diagrams that have a crisp graphical appearance. I sometime add annotations in a font that resembles handwriting to give a feel of notes added by a person. I believe that this makes it clear what is part of the diagram and what is extra commentary.

### A Note on the Use of LLM Systems

I mentioned above that I have used LLM systems in making this book. All of the text in this book is written by me, the author. Modern spell checking and grammar tools use LLMs so the text has been touched by an artificial mind in a small way. I have used LLMs to analyze my writing and suggest improvements. Sometimes I agree and made a change, other times I did not. For example, the LLM told me that "some students may not appreciate my 'attempts' at humour." I disagreed with that statement and ignored the sugegsted changes. This book contains only 'successes' in humour. 

Where I have surrendered control to LLMs is in the technical systems used to produce this book. I have used LLMs to design and manage the *MyST* coding that underpins the book design itself. I have also leaned heavily on LLMs when making the *Python* code for interactive elements. It is easy to check the results of the LLM prompt with code; it works or it does not. Any error messages can be fed back to the LLM and the process can be repeated until the code does what is desired. The *Python* code for an interactive plot has nothing to do with biochemistry. 

Whether code is produced by yourself, written by a smarter collaborator, stolen from the web, or generated by an LLM, you should always acknowledge the source and provide the code. All the *Python* code used in this book will be available as interactive *Python* notebooks so that everyone can check my work and correct errors easily. None of my code is responsible for piloting an aircraft. LLMs are great for speeding things up when the stakes are low.

I have used LLMs as tools to build with other tools that present this book, not to guide the intellectual project itself. I find the writing produced by LLMs to be uniquely boring. I can't put my finger on why, but the words have no life. I can no longer tell for sure if text was written by an LLM, but I can say for sure when it is bland.

You could probably command an LLM to produce a book like my own (including appropriate interactive elements) and let it go until it declared itself finished. Copy the table of contents of any modern biochemistry textbook and use that as the guide. Give it a try. I bet you'll hate it. And it might wrong. Unlike code, statements of fact cannot be tested inside the machine.

We should all be using LLMs where we find them useful. I have been able to write *Python* code in minutes that would previously have taken me all day searching the web for stuff to copy and paste. I have found LLMs to be useless in writing prose. I get statements and then must check them against facts, and that can take a lot of time. For myself, it is faster to start with the facts, write my own words and then have the LLM criticise my work. 
(subsec-frontmatter-res-vis)=
### Notes on the Use of Images

This textbook is meant to explore biochemistry through visualization and data analysis. Attribution for any images that are used without alteration is presented in the text of this book. For images that are of my own creation in whole or in part, the tools used for creating these images and detailed attributions for any components are available in the text. For plots and interactive elements made with *Python* tools, you can access the code directly by sending the page to Google Colab using the available link. Some tools are external and appear as windows in this book (and may not render in the PDF version). There will be a link in the text to the service that is serving up the interactive object.


(subsec-frontmatter-res-link)=
### Notes on Hyperlinks

This is a connected document, like any website, and uses hyperlinks. The links appear in blue. For references, I will repeat each citation in the [bibliography section](#subsec-frontmatter-res-bib) of each chapter so that you can see my sources at a glance, obtain information on access restrictions, and decide where you want to read further.




(sec-frontmatter-res)=
## Resources

When appropriate, the last section in a chapter will be a set of resources. In this chapter I provide a set of questions to help you engage in the material that was presentes follwoed by a bibliography.

(subsec-frontmatter-ques)=
### Questions and Activities

Most chapters will end with a set of problems and activities. Comments, hints and the occasional answer are provided in the accompanying student guide. Here are some questions to start you on your journey with this book. How many textbooks have questions in the preface? Am I a trailblazer?


1. **Monkey business**: Read about the monkey and that photo in [](#fig-frontmatter-open-monkey) and then participate in the following activity. 
    - Discuss with your friends who owns the copyright of that photo. What are the implications for work that is generated by animals (i.e. elephants that paint) or LLM systems? Write a short report that summarizes where you agreed and disagreed.

1. **Resource Check**: In this book, I intend to use only resources for which we have legitimate access. I chose resources that are openly available or accessible to my students through the university library. Participate in the following activity and write a short report of your findings.
    - Attempt to access the literature references from the [bibliography](#subsec-frontmatter-res-bib) for this chapter. Determine which resources you can access at your university and write a brief report for your instructor that identifies your access to these resources. Access to resources can change at any moment, and this is always a useful exercise. Keep an eye on your resources and take action if things change in a way you find unsatisfactory.


(subsec-frontmatter-res-bib)=
### Bibliography

% The annotated reading list, grouped by topic (the `keywords` field in
% bibliography/frontmatter.bib). Write each annotation here, after the citation.

In the bibliography for each chapter, I will repeat any literature references that were used. This will help you find any reading resources you have been inspired to investigate further more quickly. I will organize this section by topic.

:::{admonition} {sc}`A note on access`
:class: bhw-deeper dropdown
I try to use sources that are open access when referencing literature. After each reference listed in the bibliography section, you will see a note on the access available. Access to subscription resources is a constantly moving target and the information may be out of date. Let me know if access has changed.

- **Open access** — the source is freely available.
- **Subscription access** — the source is available through the library portfolio at the university where I wrote this book.
- **Inter-library loan** — the source was not available to me as a subscription and was obtained through the inter-library loan system.
- **Available commercially** - the source is a book that I own. You can own one too someday, or ask me to lend you my copy.
:::

**The Authors**: The two great textbooks of biochemistry were written by Lehninger and Stryer. I hope that you will read about their careers and contributions.

- Lane, M. D., & Talalay, P. (1986). Albert Lester Lehninger. *J. Membr. Biol.*, *91*(3), 193–197. [10.1007/BF01868813](https://hdl.handle.net/10.1007/BF01868813). Open access
- Berg, J. (2024). Lubert Stryer (1938–2024). *Science*, *384*(6697), 744. [10.1126/science.adp9584](https://hdl.handle.net/10.1126/science.adp9584). Subscription access

**Donald J. Cram**: I mentioned Donald Cram in this chapter. He popularized the “dash and wedge” style of drawing chemical structure for expressing 3D structure on 2D paper. He wrote a famous textbook for teaching organic chemistry. Below are some places to find out more about this giant in the field and his efforts in teaching stereochemistry.

- Donald J. Cram – Biographical. (2026). Nobel Prize Outreach. <https://www.nobelprize.org/prizes/chemistry/1987/cram/biographical/>. Open access
- Jensen, W. B. (2013). The Historical Origins of Stereochemical Line and Wedge Symbolism. *J. Chem. Educ.*, *90*(5), 676–677. [10.1021/ed200177u](https://hdl.handle.net/10.1021/ed200177u). Subscription access
