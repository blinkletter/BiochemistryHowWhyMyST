---
title: "Appendix: Computer Tools"
label: ch-tools
---

> This appendix presents the tools you will need for this course, along with many other options that you may wish to explore. To participate in the activities of this course, you will only need a web browser. For communicating the outputs of these activities, you will need only the productivity tools provided to you by the university. Computers are available in the library and elsewhere on campus. In the end, all you really need is your interest, integrity and ideas. Everything else is included in the price of tuition.

As you explore the topics of this course and move forward with your career, you will need tools to build knowledge. The tools discussed here are software tools for manipulating, analyzing and presenting information. Professional tools often cost thousands of dollars per year.[^enshitify]

Over the past 20 years a new and powerful force has invaded science—the idea of open source software. Many research groups have written tools for their own use and made them available. Others have then taken these open and free tools and improved them. Researchers and enthusiasts have built up a large ecosystem of tools that now power the modern world. The transformer architecture that underpins LLM systems, such as *ChatGPT* and *Gemini*, was made openly available. Many people began using and improving it, all sharing their work, and now we have tools that will read and write for us.

In this chapter, I will present tools that you will use or see demonstrated in this course. Some are open source, and some are commercial; but all are free (or made available to you for free by the university).

(sec-tools-needs)=
## What You Will Need

What do you need? The short answer is nothing. You will need access to a computer. There are computers available all over campus that have all the required tools already installed, most notably in the library.

If you want to install tools on your own computer, again you will not need to install anything beyond the office suite provided to students by the university.[^fn2] Everything that you need came with your computer when you purchased it or is included in the M365 subscription available to all students.

Below, I will describe many specialty tools that will be used, demonstrated or merely mentioned in this course. Honestly, this list is best described as a set of notes for myself so that I can find information quickly at the start of the term (I need to review also). All tools needed for demonstrations in class and assignments are available as web-based systems through your browser. You will click on a link and be taken to where you need to go with everything set up for you.

If you are inspired to do so, you can install most of these tools on your own computer. Below are the tools that we will use, along with free and open alternatives to any commercial tools that UPEI provides. Some of these may be useful to you in the future.

(sec-tools-computer)=
## Your Computer

::::{aside}
{sc}`Operating Systems`

The computer that you use is recommended to have a *Windows*, *MacOS* or *Linux* operating system.

- [www.apple.ca](https://www.apple.ca)
- [www.microsoft.ca](https://www.microsoft.ca)
- [www.ubuntu.com](https://www.ubuntu.com)
::::

Almost all of the software listed here is capable of running on an Apple computer running *MacOS* and on computers running Microsoft *Windows* or *Linux*. I am not very familiar with the *Windows* operating system because I am a lifetime *Unix* snob, but I have chosen programs that advertise that they can work with *Windows*. Most of these programs will also work with the free *Linux* operating system. I suggest the Ubuntu version of *Linux*.

There are many free options for each class of software described below. My suggestions are by no means the best or most useful, they are just the ones that I know about. I welcome your suggestions. Let’s keep education as free as possible.

Some of the links listed below are probably broken by now but Google knows where they are. Google knows what you ate for breakfast.

(sec-tools-python)=
## Python & Jupyter Notebooks

::::{aside}
{sc}`Python Tools`

*Python* and all the tools needed to edit and run *Jupyter* notebooks on your computer are included in the freely available *Anaconda* package.

- <https://anaconda.org>

If you want to start experimenting with *Python* in a *Jupyter* notebook without installing anything, you can do so using Google *Colab*

- <https://colab.research.google.com>
::::

Many of the tools that I will demonstrate in the course are accessible via the *Python* scripting language. *Python* is a simple language that can be used to call and manipulate powerful modules created by others. The tools of data science and machine learning are most often manipulated via *Python*. You will see these tools used within an interactive *Python* notebook that combines text, images and code in a single document. Many of the images and plots presented in this book were made using these tools. Instructions and commentary on the images that I made for this book are available in the [Biochemistry: How & Why Images Web Book](https://blinkletter.github.io/BiochemistryHowWhyImages/). If you want to make similar images for your own purposes, please steal everything.[^fn3]

There is no need to install *Python* on your computer. All of these *Python* notebooks demonstrated in this course can be used via the Google *Colab* website. They are *Jupyter* notebooks running *Python*. If you wish to install these tools on your own computer, I recommend using the *Anaconda* package. It includes *Python*, *Jupyter*, and many related tools.

(sec-tools-prod)=
## Productivity Suites

In this course, you are expected to be able to produce professional quality documents. This means that you will be required to use software packages to produce illustrations, chemical drawings, graphs and more. Then you will need to use a word processor to combine these elements with your writing to make a finished professional product.

Making professional quality documents requires professional tools. These are provided to you by the university and there are several free alternatives. A productivity suite includes a word processor, a spreadsheet, a presentation program, and often other add-ons such as video conferencing tools or image editors. The following are common choices for students.

**M365** The university provides Microsoft *Office* as part of the subscription for *M365*. You can use this suite via the web browser or you can install the apps on your computer (I recommend that).

::::{aside}
{sc}`Productivity Software`

The university provides access to a *Microsoft 365* subscription for all students. You can access it via the student portal or login directly using your student credentials at

- <https://office.com>

If you prefer a free and open option then I suggest *LibreOffice*.

- <https://www.libreoffice.org>

Another “free” option is the commercial offering Google *Docs*. You pay with your personal data. Google already knows everything that you are doing, so it’s not like avoiding it makes any difference.

- <https://https://docs.google.com>

If you’re ready for professional typesetting then give LaTeXa try.

- <http://www.tug.org/>
- <http://www.latex-project.org/>
::::

**LibreOffice** This is a free and open-source full-featured productivity suite with a word processor, a spreadsheet program and a presentation program. In addition there is an illustration program, and a database program. It provides all the functionality of Microsoft *Office*.

**Google Docs** Google has a web based productivity suite with a word processor, a spreadsheet, and presentation software. There is also a illustration editor. It’s one-stop shopping if you don’t mind the internet overlords knowing everything that you are doing.

**LaTeX** This is a typesetting language and is very powerful. It is used to create professional documents and textbooks all over the world. It is not for word processing, it is for document creation. LaTeX makes most of the decisions about format and layout for you (or in spite of you) and frees the author to concentrate on content. This textbook was created using LaTeX.

(sec-tools-plot)=
## Plotting and Analyzing Data

::::{aside}
{sc}`Data Analysis Tools`

All of the tools that you will need are included with your productivity software or come with the *Anaconda* package of *Python* and associated tools.
::::

Data analysis is a very important job for a scientist. Making neat, clear graphs of data with quality data analysis is important in generating a professional report. Most spreadsheet programs can create basic plots of data and fit to simple line equations.

A spreadsheet program like *MS Excel*, *Google Sheets*, *LibreOffice Calc* will enable you to analyze data sets and fit that data to linear models. More complicated models can be fit to data using additional modules such a *Solver* with *MS Excel*.

In this course, I will demonstrate all data analysis and plotting using free and open tools provided by *Python* packages. I will be using the *Pandas* library for data handling, *NumPy* and *SciPy* for data analysis and statistics, *MatPlotLib* for plotting and several other tools as the occasion requires. All of these will be accessible in the notebooks that I provide for any demonstration. You will never need to do any programming; the notebooks will contain all the code needed. You can take these notebooks and change them to suit your own needs if you find them useful.

::::{aside}
{sc}`Why Python?`

In this textbook I will present all data analysis and visualization using links to *Jupyter* notebooks hosted using Google *Colab*. Spreadsheets are business tools and have limited use for professional data analysis. Beyond that, a printout of a spreadsheet reveals only numbers in cells, not the underlying logic or calculations. A *Jupyter* notebook will have all data operations presented as *Python* code that can be easily interpreted in a plain text printout.
::::

(sec-tools-math)=
## Mathematical Software

::::{aside}
{sc}`Free Math Tools`

The math tools that we need are included in the *Anaconda* package.

- <https://anaconda.org>

The free and open *Maxima* and *Octave* systems are available at…

- <https://wxmaxima-developers.github.io/wxmaxima/>
- <https://www.octave.org>

The tools needed to incorporate these systems into a *Jupyter* notebook are available below. This is expert-level. The notebook won’t be running *Python*, it will be running *Maxima* or *Octave* interactively.

- <https://github.com/robert-dodier/maxima-jupyter>
- <https://github.com/jupyter-xeus/xeus-octave>
- <https://pypi.org/project/octave-kernel/>

There is also the free and open *SciLab* system, Which has similar functionality to MatLab but uses a different command language.

- <https://www.scilab.org>
::::

::::{aside}
{sc}`Expensive Math Tools`

If you want to learn more about the powerful and costly commercial options available to you, consider these resources.…

- <https://www.maplesoft.com>
- <https://https://www.mathworks.com/products/matlab.html>
- <https://https://www.wolfram.com/mathematica/>
::::

In our course there will be at least one occasion where I will demonstrate the use of math tools to perform symbolic and numeric integration. I will use the *SymPy* and *SciPy* libraries in *Python* to demonstrate the power available to you in your future endeavours as a scientist. These libraries are included in the *Anaconda* package.

Programs like *Maple*, *Matlab* and *Mathematica* are very, very powerful tools for algebraic manipulation and visualization. They also cost a fortune (but can be inexpensive for students). Below are some free alternatives that I will briefly describe for the record; we will not be using them in this course. Perhaps you will find them useful in the future.

**Maple** The *Maple* mathematics system is available on all campus computers and so it is free for you to use. It is very expensive if you ever need to use it professionally.

**Maxima** The free and open *Maxima* algebraic package is similar to *Maple*. It comes with a graphical user environment called *wxMaxima*. *Maxima* can now be used within a *Jupyter* notebook.

**MatLab** The industry standard for computation and simulation is *MatLab*. It is very powerful and very expensive. Our university no longer provides access—it just got too costly. Fortunately there are free alternatives.

**Octave** *Octave* is a clone of *Matlab* and uses the same command language. It is a great free way to learn how to use *MatLab* and also an effective replacement. It is written for UNIX systems (Linux, MacOS) but a version is available for MS Windows computers as well. *Octave* is a command line program and can be challenging to learn. It can now be used within a *Jupyter* notebook

(sec-tools-eqed)=
## Math Equation Editors

You’ll want your math to look professional. Fortunately, most word processing programs contain mathematical equation editors. Look for the “equation editor” that is built in to *MS Word*, *LibreOffice*, and *Google Docs*.

LaTeX uses a built-in math typesetting language and can make very complicated and sophisticated presentations of math. The reason that I began using LaTeX was to allow for better incorporation of math in my writing.

(sec-tools-cite)=
## Citation Management & Research Tools

A reference manager is a database for your references and can be used to automatically format your references in a document. This is a powerful way to track and format references in large works, like a thesis or journal paper. Most journals allow you to download a database record that has all the information for the paper. You can build a database of references over time and search it later.

**Zotero**

::::{aside}
{sc}`Citation Managers`

More information about *Zotero* and *BibTex* can be found at…

- <https://www.zotero.org>
- <https://www.bibtex.org>
::::

The *Zotero* program is a free reference manager. It can be accessed via the web or used as an app on your computer. Reference databases on multiple computers can be kept in sync if you create an account on the website.

**BibTex** For a truly free citation manager, try *BibTex*. It is not as easy to set up, but it is powerful and full featured. It is designed to integrate with LaTeX.

(sec-tools-chemdraw)=
## Chemical Drawing

Professional chemical communication requires the use of a molecular drawing program. There are ridiculously priced options like *Chemdraw* and more affordable tools like *ChemDoodle*. Both cost lots of money, but there are also free options and some are even open-source. Below are some chemical drawing apps that cost nothing.

::::{aside}
{sc}`Expensive Chemical Drawing Tools`

*ChemDraw* changed chemistry when it was introduced in 1985. You can learn more about it at <https://en.wikipedia.org/wiki/ChemDraw>. *ChemDoodle* is another commercial option that is expensive, but an order of magnitude cheaper than *ChemDraw*.

- <https://revvitysignals.com/products/research/chemdraw>
- <https://www.chemdoodle.com>
::::

**Chemicalize.com and Marvin** The drawing package *Marvin* was an easy to use but very powerful chemical drawing program. It was a free software package that had been made available by ChemAxon Inc. It was written in *Java* and would run on any device. Chemicalize.com is a free website that provides a limited *JavaScript* version of *Marvin*. It makes great professional images. ChemAxon was bought out by Certera in 2024 and no longer provides free academic licenses to *Marvin*. The free Chemicalize.com service will shut down in 2027. Cory Doctrow can see the future.[^enshitify] Chemicalize.com is available for current users until summer 2027 and is no longer allowing new users.

**ChemSketch** ACD/Labs has made a good chemical drawing program available to the world for free called *ChemSketch*. *Chemsketch* runs on Windows computers only and is available on public campus computers. It can be made to run on Linux and MacOS using the *Wine* emulation package. But that’s for experts only.

Here’s a short, sad story: Perkin-Elmer bought the overpriced *ChemDraw* software from Cambridge Labs in 2011. Ten years later, it spun off its life science division as Revvity. Then Revvity purchased ACD/Labs in 2025. That means that Revvity provides both the free *ChemSketch* software and the pricy *ChemDraw* software. Cory Doctrow knows how this is going to end.[^enshitify] *Chemsketch* is available for free at the moment. Get it while it lasts.

::::{aside}
{sc}`Free Commercial Drawing Tools`

Chemicalize.com and ACD/Labs *ChemSketch* are powerful chemical drawing services. Both are available free, for now. *ChemSketch* is Windows-only but has been reported to work on *Linux* and *MacOS* using *Wine*.

- <https://chemicalize.com/>
- <https://www.certara.com/marvin/>
- <https://www.acdlabs.com/products/chemsketch/>
- <https://www.acdlabs.com/resources/free-chemistry-software-apps/chemsketch-freeware/>
- <https://discover.3ds.com/biovia-draw-academic>
- <https://www.winehq.org>
::::

**BIOVIA Draw** In the early years of the $\rm 21^{st}$ century, a company called Accelrys produced a free chemical drawing program for *Windows*. This was *Symyx Draw*. They were purchased by Dassault Systèmes in 2014 and folded into the BIOVIA division of that company. The software is now called *BIOVIA Draw* and has hardly changed. Dassault has been trying to squeeze revenue out of it, but does offer it free to students and academics. So this is another good option for *Windows* users.

(subsec-tools-chemdraw-web)=
### Web-based Chemical Drawing

Hassle-free *JavaScript* chemical drawing programs are available. When served from a website, they can be used on any device with a web browser. Some are available in a format that can be run in a browser and served up from your own computer. There is a demo website for *MarvinJS*, the *JavaScript* version of *Marvin*. It is directly accessible with no log-in required. Perhaps Certera doesn’t know about it—don’t tell them. IUPAC provides a similar drawing app on their website. There is an app served by the PubChem website that is very ancient (it mentions dial-up internet in its settings). Another simple option is the *JavaScript Molecular Editor* (JSME).

::::{aside}
{sc}`Free JavaScript Drawing Tools`

*JavaScript*-based applications are available in various places on the web.

- <https://marvinjs-demo.chemaxon.com/latest/demo.html>
- <https://pubchem.ncbi.nlm.nih.gov/edit3/index.html>
- <https://jsme-editor.github.io>
::::

::::{aside}
{sc}`My Recommended Drawing Tool`

Recommended *JavaScript* chemical editor: *Ketcher*

- <https://iupac-inchi.github.io/InChI-Web-Demo/>
- <https://github.com/epam/ketcher/>
- <https://lifescience.opensource.epam.com/download/ketcher.html>
::::

**Ketcher** I have a recommendation for a web-based molecular editor. EPAM Life Sciences has produced a free and open-source molecular editor that they call *Ketcher*. You can download a version of it that will run locally on your computer, or you can find a web-based version at the IUPAC github site for their molecular identifier project.

(sec-tools-molvis)=
## Molecular Visualization

This textbook contains many images of complex three dimensional structures of biomolecules and biomaterials. There are many options for free and open programs that will present and edit molecules for visualization.

**UCSF ChimeraX** I have used the *UCSF Chimera* program for years. Almost all of my protein visualizations were made with it. There is a newer version called *ChimeraX* that has suplanted the original. It has a different command language and so I was slow to adopt it. However, I am now using *ChimeraX* for most of the new protein visualization in this textbook.

**Mol*** The Protein Data Bank has backed the development of a powerful web-based molecular viewer called *Mol** (Mol Star). It is the default viewer for the Protein Data Bank.

**Protein Imager** This is a website that is a simpler interface to Mol*. I often use this when presenting molecules during class.

::::{aside}
{sc}`Molecular Visualization`

Molecular visualization tools

- <https://www.cgl.ucsf.edu/chimerax/>
- <https://molstar.org>
- <https://3dproteinimaging.com/protein-imager/>

Widgets for *Jupyter* notebooks

- <https://pypi.org/project/py3Dmol/>
- <https://pypi.org/project/nglview/>
- <https://pypi.org/project/ipymolstar/>
- <https://pypi.org/project/molviewspec/>
- <https://pypi.org/project/molview/>
- <https://pypi.org/project/cinemol/>
::::

**Jupyter Widgets** We can visualize molecules within a *Jupyter* notebook. There are several good options. I will be using the *py3Dmol* library to visualize proteins in notebooks associated with the protein images in this book. It is light-weight and simple to use. It provides access to the *JavaScript* *3Dmol* system and can display an interactive 3D molecule in websites generated from a *Jupyter* notebook.

There are more sophisticated libraries with richer command sets. The *nglview* library provides access to the *NGL Viewer* *JavaScript* plugin. It operates the same way as *3Dmol*, but has more options. The *Mol** system can be imbedded in a *Jupyter* notebook using the MolViewSpec library. I also note that a new widget for *Mol** is now being developed called *ipymolstar*. Another promising project is *molview*, which is a widget for *Mol** that uses the *py3Dmol* syntax. I also came across a tool for making images in the SVG format from *py3Dmol* scenes. It is called *cinemol*. This might be useful for making print images.

(sec-tools-illustrate)=
## Illustrations, Photos and Movies

::::{aside}
{sc}`Image Editing`

There are many free options available for image editing and video making.

- [www.inkscape.org](https://www.inkscape.org)
- [www.gimp.org](https://www.gimp.org)
- <https://www.affinity.studio>
- <https://www.blackmagicdesign.com/ca/products/davinciresolve>
- <https://obsproject.com>
::::

You may need to make a diagram or edit a photograph to communicate an idea. Your personal computer may already have a photo or video editor that came with the operating system.

There are many vector illustration programs and image editors available for free. The productivity suite that you are using may include a program that can be used for illustration. Most presentation programs can draw simple shapes and lines and adjust photographs. There are also free options.

**InkScape** You will have to make diagrams on occasion. *InkScape* is a vector drawing program similar to Adobe *Illustrator*, except that it is free and open.

**Gimp** This free and open program is similar to photoshop. It is large and powerful.

**Affinity Studio** This was a set of three production design applications produced by a little company called Affinity. They sold themselves to a big fish, Canva, which combined them into a single free application that can perform vector illustrations, photo editing and page layout. It’s an all-in-one solution. And it’s free, for now. We all know what’s going to happen, don’t we.[^enshitify] I highly recommend this package for making and editing images.

**Davinci Resolve** This is a free professional-grade video editor. It is produced by Blackmagicdesign and made free to everyone. They make their money supporting Hollywood studios in video production and make their tool free so everyone in the industry starts using it and then can’t stop.

**OBS Studio** This is an open-source video capture system that can record your screen and do much more. It is a favourite of many streamers. Perhaps you will become a science influencer. I use this program to record my computer screen when making videos for my classes.

(sec-tools-list)=
## A Set of Recommended Tools

Many options were described above and I encourage the curious to check out the links and see what tools are available. In my course each year I will set a list of the tools that students should choose, but feel free to go with the alternative that you prefer in each category. I can only support the tools on the list below.

(subsec-tools-list-list)=
### The List

Below is the recommended list of computer tools for this year. All of tghese will be accessible via a web browser and no software needs to be installed (unless you want to).

- **Document Creation** Use the M365 subscription provided by the university. This includes MS Word, Excel and Powerpoint. The suite features an equation editor.
- **Chemical Drawing** I recommend using *Ketcher*. I have also learned how to make it available on the course Moodle site.
- **Molecular Visualization** We will use *Protein Imager* to visualize proteins in class meetings and we will use *py3Dmol* in *Jupyter* notebooks for presenting interactive versions of textbook figures.
- **Citation Manager** If you want to use a citation manager, *Zotero* is the supported option at this university.
- **Everything Else** We will use *Jupyter* notebooks presented through Google *Colab* to present data analysis, plotting, mathematics and visualization using *Python* tools. Use any tools that you prefer for making and editing images and videos; you probably know more about that than me.

(subsec-tools-list-links)=
### The Links

All tools require for activities and exercises in this book are accessible via the web. Many can be installed on your computer but you can perform every exercise needed via web-based tools and never need to install anything. Below is a list of the websites that you will use on a regular basis. If one of these does not work for you, please use an on-campus computer as your first step in trouble-shooting.

- <https://office.com>
- <https://iupac-inchi.github.io/InChI-Web-Demo/>
- <https://3dproteinimaging.com/protein-imager/>
- <https://www.zotero.org>
- <https://colab.research.google.com>

Activities presented in this book will have a link to a *Jupyter* notebook that has been set up in Google *Colab*.

(sec-tools-res)=
## Resources

Here, I will present resources to help you explore the topics in a chapter, should you be inspired to learn more.

(subsec-tools-res-bib)=
### Bibiography

In the bibliography for each chapter, I will repeat any literature references that were used. This will help you find any reading resources you have been inspired to investigate further more quickly. I will organize this section by topic.

**Literature**

- None

**Books**

- None

**LLM Systems** At the beginning of this appendix, I mentioned how open source software is the foundation of modern LLM architecture. For your consideration, here is the seminal paper for transformer architecture and a recent review article. Open source works in science as well as software.

- Vaswani, A.; et. al., “Attention Is All You Need.” In *Adv. Neural Inf. Process. Syst.*, **2017**, *30*, 5999-6009. <https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html>
- Zhang, E. Y.; et. al., “From Turing to Transformers: A Comprehensive Review and Tutorial on the Evolution and Applications of Generative Transformer Models.” *Sci*, **2023**, *5*, 46. <https://doi.org/10.3390/sci5040046>

I find it odd that the Vaswani paper above is only published as a conference proceeding on a website. There is no DOI.[^fn4] This paper could disappear from the web at any time. It will someday be recognized as one of the most consequential contributions in history and will be cited when one of the eight authors shares in a Nobel Prize. I don’t know which prize, but one of the Nobel committees will make the stretch. They already made quite a reach to recognize the originators of neural networks with the 2024 Nobel prize.[^fn5] Computer science is not physics, it’s pure mathematics. I say the future, well-deserved prize for LLMs should be the Nobel memorial prize for economics.[^fn6] LLMs will reshape the economies of the world’s richest nations.

[^enshitify]: Everything is a subscription now. To better understand how its going to keep getting worse, refer to the second law of thermodynamics or read “Enshittification: Why Everything Suddenly Got Worse and What to Do About It" by Cory Doctrow, *Farrar, Straus & Giroux*, **2025**, {sc}`isbn`: 978-0-374-61932-9. <https://www.mcdbooks.com/books/enshittification>
[^fn2]: Your tuition dollars at work: see the information from IT Systems & Service available within your student portal at <https://my.upei.ca>.
[^fn3]: This means to use it in a free and open manner and give credit. Share and share alike, but always say thank you.
[^fn4]: A Document Object Identifier (DOI) is a permanent marker that can be resolved through the DOI system to locate the document. Publishing companies and university libraries use these to set immutable addresses for documents that will stay constant over time. If a document does not have a DOI, then it is just a blog. For more information on the DOI project see <https://www.doi.org>. This site is supposed to last forever so I won’t give an “access on” date. Hopefully, civilization will last.
[^fn5]: “The Nobel Prize in Physics 2024.” *Nobel Prize Outreach*, **2026**. <https://www.nobelprize.org/prizes/physics/2024>. Accessed April 30, 2026.
[^fn6]: Remember, the economics prize is not a real Nobel prize. It is a separate prize created by bankers because they thought they deserved one.
