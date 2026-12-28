---
title: Temporary Page for Figures
short_title: "TEMP: figures"
label: sec-water-temp
numbering:
  title:
    offset: 1
  figure:
    enumerator: "5.%s"
  table:
    enumerator: "5.%s"
  equation:
    enumerator: "5.%s"
---

% Holding page for figures that may be used in water.md. Not part of the finished book:
% remove it, and its line in the toc in myst.yml, when the figures have been placed.
% The ending -outputs embeds only the plot, without the code of its notebook cell.
% To use a figure, copy its whole ::::{figure} block to water.md and give it a new label.

These figures and models come from the notebooks for the [hydrogen bond](#sec-water-molecule-hbond) section. They are collected here until I decide which ones to use.

## The two angles of a hydrogen bond

*Note:* Shows that the donor angle is strict, and the acceptor angle is strict only towards its hydrogens. This is the one plot to use if there is room for only one.

::::{figure}
:label: fig-water-temp-angles
:alt: Two plots side by side of energy against angle: a narrow well for tilting the donor; for moving around the acceptor, a narrow well towards a hydrogen and a wide flat one between the hydrogens
:align: center
:width: 100%
:::{embed} #water-dimer-compare-angles-plot-outputs
:remove-input: true
:::
**The two angles of a hydrogen bond.** Energy of two water molecules in a model of liquid water. Left: the donor tilts away from a straight hydrogen bond. Right: the donor moves around the acceptor's oxygen, between its hydrogens (circles) or towards one of them (squares). The shaded band is *RT*, the thermal energy at room temperature. See the code on [its notebook page](#water-dimer-compare-angles-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### Watch the donor tilt

*Note:* Goes with the left side of the plot above. The label shows gas phase energies, not the energies in water that are in the plot.

::::{figure}
:label: fig-water-temp-tilt
:alt: Interactive model with a slider: the donor water tilts and moves away from the acceptor
:align: center
:width: 100%
:::{embed} #water-dimer-tilt-stretch-viewer
:remove-input: true
:::
**Tilting the donor.** Use the slider to tilt the donor. The hydrogen bond stretches as it bends. The energies are for the gas phase. See the code on [its notebook page](#water-dimer-tilt-stretch-viewer). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### Watch the donor move towards a hydrogen

*Note:* Goes with the squares on the right side of the plot above.

::::{figure}
:label: fig-water-temp-acceptor
:alt: Interactive model with a slider: the donor water moves around the acceptor's oxygen towards one of its hydrogens
:align: center
:width: 100%
:::{embed} #water-dimer-acceptor-viewer
:remove-input: true
:::
**Moving towards the acceptor's hydrogen.** Use the slider to push the donor from the top of the oxygen towards one of the acceptor's hydrogens. The donor lets go between 60° and 70°. See the code on [its notebook page](#water-dimer-acceptor-viewer). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### Watch the donor move between the lone pairs

*Note:* Goes with the circles on the right side of the plot above.

::::{figure}
:label: fig-water-temp-lonepairs
:alt: Interactive model with a slider: the donor water moves around the acceptor's oxygen from one lone pair to the other
:align: center
:width: 100%
:::{embed} #water-dimer-lonepair-viewer
:remove-input: true
:::
**Moving from one lone pair to the other.** Use the slider to move the donor across the top of the oxygen. The energies are for the gas phase, with the H···O distance fixed. See the code on [its notebook page](#water-dimer-lonepair-viewer). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

## Distance

*Note:* Shows that a hydrogen bond in water is a short-range attraction: at 3 Å, 43% of it is left in the gas phase and 23% in water.

::::{figure}
:label: fig-water-temp-distance
:alt: Plot of energy against hydrogen bond distance in the gas phase and in water; the attraction fades sooner in water
:align: center
:width: 100%
:::{embed} #water-dimer-solvent-distance-plot-outputs
:remove-input: true
:::
**Stretching a hydrogen bond.** Energy of two water molecules against the H···O distance, in the gas phase (gray line) and in a model of liquid water (circles). See the code on [its notebook page](#water-dimer-solvent-distance-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### Watch the hydrogen bond stretch

*Note:* Goes with the distance plot.

::::{figure}
:label: fig-water-temp-distance-viewer
:alt: Interactive model with a slider: two water molecules move apart
:align: center
:width: 100%
:::{embed} #water-dimer-distance-viewer
:remove-input: true
:::
**Stretching a hydrogen bond.** Use the slider to pull the two molecules apart. The energies are for the gas phase. See the code on [its notebook page](#water-dimer-distance-viewer). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### The electrostatic potential as the hydrogen bond stretches

*Note:* Goes with the distance plot. Compare it with the same kind of model for the covalent bond, below. The surface is close to the van der Waals surface, but a little larger around oxygen, so it splits at a little over 3 Å and not at the end of van der Waals contact (about 2.7 Å).

::::{figure}
:label: fig-water-temp-distance-surfaces
:alt: Interactive model with a slider: two water molecules move apart inside a surface coloured red where the electrostatic potential is negative and blue where it is positive; the shared surface splits in two
:align: center
:width: 100%
:::{embed} #water-dimer-distance-surfaces-viewer
:remove-input: true
:::
**The electrostatic potential as a hydrogen bond breaks.** Use the slider to pull the two molecules apart. Red is negative and blue is positive. When the surface splits, it uncovers a blue tip on the donor's hydrogen and a red face on the acceptor's oxygen. Everything here is for the gas phase. See the code on [its notebook page](#water-dimer-distance-surfaces-viewer). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### The charges on the atoms as the hydrogen bond stretches

*Note:* Shows that each water makes the other slightly more polar, but hardly any charge passes between them (about 0.02 of an electron). Most useful beside the same plot for the covalent bond, below. The charges depend on the method, so use the trends and not the exact values.

::::{figure}
:label: fig-water-temp-distance-charges
:alt: Two plots of the charges on the atoms against the hydrogen bond distance, for the donor and the acceptor: all of the lines are nearly flat
:align: center
:width: 100%
:::{embed} #water-dimer-distance-charges-plot-outputs
:remove-input: true
:::
**Charges as a hydrogen bond is stretched.** Charges on the atoms of the donor (left) and the acceptor (right), in the gas phase. The two hydrogen atoms of the acceptor have the same charge. The dotted line marks the best distance. See the code on [its notebook page](#water-dimer-distance-charges-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

## The covalent bond and the hydrogen bond

*Note:* Shows how much weaker a hydrogen bond is than the covalent bond on the other side of the same hydrogen atom. In the gas phase, stretching by 0.5 Å costs 6 kJ/mol for the hydrogen bond and 193 for the covalent bond. The solvent model makes the ions much too costly (360 kJ/mol to separate them, where the real free energy is about 80), so use the curve in water only to show the direction of the change.

::::{figure}
:label: fig-water-temp-bonds
:alt: Two plots of energy against bond length, in the gas phase and in water: the curve for the covalent bond climbs steeply to hundreds of kJ/mol, and the curve for the hydrogen bond is almost flat
:align: center
:width: 100%
:::{embed} #water-dimer-bond-comparison-plot-outputs
:remove-input: true
:::
**Two bonds to one hydrogen atom.** Energy of two water molecules as the covalent bond (filled circles) or the hydrogen bond (open circles) is stretched, in the gas phase (left) and in a model of liquid water (right). Breaking the covalent bond moves the proton to the other molecule and leaves two ions. See the code on [its notebook page](#water-dimer-bond-comparison-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

*Note:* The water half of the plot above, with a different zero: each bond is measured from its own energy at 6 Å, so the depth of each well is the energy needed to break that bond. The covalent bond is nearly twenty times stronger. Use the comparison and not the exact value for the covalent bond (357 kJ/mol), because the solvent model makes ions in water too expensive.

::::{figure}
:label: fig-water-temp-bond-energies
:alt: Plot of energy against bond length in water, with a deep, narrow well for the covalent bond and a shallow dip for the hydrogen bond
:align: center
:width: 100%
:::{embed} #water-dimer-bond-energies-plot-outputs
:remove-input: true
:::
**The strength of a covalent bond and a hydrogen bond in water.** Energy of the O–H bond (filled circles) and the H···O hydrogen bond (open circles) of one hydrogen atom, in a model of liquid water. For each bond, zero is its energy at a length of 6 Å. Breaking the covalent bond leaves a hydroxide ion and a hydronium ion. See the code on [its notebook page](#water-dimer-bond-energies-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

*Note:* The gas phase curve for the covalent bond by itself. There is no second well, so the ions cannot rest there.

::::{figure}
:label: fig-water-temp-proton
:alt: Plot of energy against the O–H distance in the donor: a well near 1 Å, and then a steady climb to about 500 kJ/mol at 3 Å
:align: center
:width: 100%
:::{embed} #water-dimer-proton-plot-outputs
:remove-input: true
:::
**Moving a proton from one water to the other.** Energy of two water molecules in the gas phase as the donor's O–H bond is stretched towards the acceptor. The dotted line marks where the proton is halfway between the two oxygen atoms. See the code on [its notebook page](#water-dimer-proton-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### Watch the proton move

*Note:* Goes with the plots above.

::::{figure}
:label: fig-water-temp-proton-viewer
:alt: Interactive model with a slider: a proton moves from one water molecule to the other, leaving a hydroxide ion and a hydronium ion
:align: center
:width: 100%
:::{embed} #water-dimer-proton-viewer
:remove-input: true
:::
**Moving a proton.** Use the slider to move the proton from the donor to the acceptor. It leaves a hydroxide ion and makes a hydronium ion. The energies are for the gas phase. See the code on [its notebook page](#water-dimer-proton-viewer). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### The electrostatic potential as the proton moves

*Note:* Same colour scale as the model for the hydrogen bond, above, so the two can be compared. Shows that breaking the covalent bond separates charge, and breaking the hydrogen bond does not.

::::{figure}
:label: fig-water-temp-proton-surfaces
:alt: Interactive model with a slider: as a proton moves from one water molecule to the other, the surface around the donor turns red and the surface around the acceptor turns blue
:align: center
:width: 100%
:::{embed} #water-dimer-proton-surfaces-viewer
:remove-input: true
:::
**The electrostatic potential as a covalent bond breaks.** Use the slider to move the proton. The hydroxide ion that is left behind turns red (negative) and the hydronium ion turns blue (positive). Everything here is for the gas phase. See the code on [its notebook page](#water-dimer-proton-surfaces-viewer). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### The charges on the atoms as the proton moves

*Note:* Same scale as the plot for the hydrogen bond, above. Shows that the 'proton' never has a charge near +1: it falls from about +0.5 to +0.3, and the positive charge is spread over the whole hydronium ion.

::::{figure}
:label: fig-water-temp-proton-charges
:alt: Two plots of the charges on the atoms against the O–H distance in the donor: the donor's oxygen ends more negative, the acceptor's oxygen becomes much less negative, and the charge on the moving hydrogen falls
:align: center
:width: 100%
:::{embed} #water-dimer-proton-charges-plot-outputs
:remove-input: true
:::
**Charges as a covalent bond is broken.** Charges on the atoms of the donor (left) and the acceptor (right), in the gas phase, as the proton moves from one to the other. The moving hydrogen (filled circles) is drawn with the donor, where it started. The dotted line marks the best distance. See the code on [its notebook page](#water-dimer-proton-charges-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

## More detail on the angles

*Note:* The left side of the first plot, with the distances. The hydrogen bond lets go at a tilt of about 70°.

::::{figure}
:label: fig-water-temp-tilt-detail
:alt: Two plots against the tilt of the donor: the energy, and the hydrogen bond distance
:align: center
:width: 100%
:::{embed} #water-dimer-solvent-stretch-plot-outputs
:remove-input: true
:::
**Tilting the donor, in detail.** Top: the energy in a model of liquid water (circles) and in the gas phase (gray line). Bottom: the best H···O distance at each tilt. See the code on [its notebook page](#water-dimer-solvent-stretch-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

*Note:* The right side of the first plot, with the distances.

::::{figure}
:label: fig-water-temp-acceptor-detail
:alt: Two plots against the position of the donor around the acceptor: the energy, and the hydrogen bond distance
:align: center
:width: 100%
:::{embed} #water-dimer-solvent-acceptor-plot-outputs
:remove-input: true
:::
**Moving around the acceptor, in detail.** Top: the energy in a model of liquid water, between the acceptor's hydrogens (circles) and towards one of them (squares). Bottom: the best H···O distance at each position. See the code on [its notebook page](#water-dimer-solvent-acceptor-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

*Note:* Both directions from the plot above in one map. Shows that the acceptor has one long, flat valley across both lone pairs, and not a separate well for each of them. The costs of the two angles nearly add up, to within about 1 kJ/mol, until the donor lets go.

::::{figure}
:label: fig-water-temp-acceptor-map
:alt: Contour map of the energy for pairs of angles around the acceptor, with a wide, flat valley between the hydrogens and steep sides towards them
:align: center
:width: 100%
:::{embed} #water-dimer-solvent-acceptor-map-plot-outputs
:remove-input: true
:::
**Moving around the acceptor in both directions.** Energy (kJ/mol) in a model of liquid water. The center is the $C_2$ axis of the acceptor, and the dashed lines are the two curves in [](#fig-water-temp-acceptor-detail). Darker is more stable, and the contour lines are 2 kJ/mol apart. Inside the thick line, the energy is within *RT* (2.5 kJ/mol) of the lowest point (circle). The bottom half is the mirror image of the top half. See the code on [its notebook page](#water-dimer-solvent-acceptor-map-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

*Note:* The same map, wrapped around the acceptor. It uses the same surface as the picture of water's electrostatic potential, so the two could go side by side: the best place for a donor is the side of the oxygen that has a negative potential.

::::{figure}
:label: fig-water-temp-surface-map
:alt: A water molecule inside its surface, coloured by the energy of a hydrogen bond from each direction, with a dark valley over the top of the oxygen from front to back
:align: center
:width: 100%
:::{embed} #water-dimer-surface-map-outputs
:remove-input: true
:::
**The energy map on the surface of a water molecule.** Turn the molecule with your pointer. The colour of each point is the energy of a hydrogen bond that comes in from that direction, in a model of liquid water. The colours and lines are the same as in [](#fig-water-temp-acceptor-map), and the white ball marks the lowest energy. The gray part was not calculated. See the code on [its notebook page](#water-dimer-surface-map). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

*Note:* Useful beside the rabbit ears picture. The energy axis covers only about 10 kJ/mol, so the dips look deeper than they are: the hill between them is less than 1 kJ/mol in water. The donor moves only between the acceptor's hydrogens here.

::::{figure}
:label: fig-water-temp-lonepair-detail
:alt: Plot of energy against the position of the donor between the two lone pairs, in the gas phase and in water
:align: center
:width: 100%
:::{embed} #water-dimer-solvent-lonepair-plot-outputs
:remove-input: true
:::
**From one lone pair to the other.** Energy in the gas phase (gray line) and in a model of liquid water (circles). Dotted lines mark the 'rabbit ears'. See the code on [its notebook page](#water-dimer-solvent-lonepair-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

## The strength of hydrogen bonds

*Note:* Shows the relative strength of hydrogen bonds: against dispersion (methane), between donors and acceptors (water and ammonia), in a model of the peptide bond (formamide), and with charged groups. These energies have a correction that the water dimer figures do not, so water + water is 18.5 here and 22.4 there.

::::{figure}
:label: fig-water-temp-pairs
:alt: Bar chart of the energy needed to pull apart eleven pairs of molecules, in the gas phase and in water: methane pairs are the weakest, neutral hydrogen bonds are about ten times stronger, and pairs with an ion are the strongest
:align: center
:width: 100%
:::{embed} #hydrogen-bond-pairs-plot-outputs
:remove-input: true
:::
**Comparing hydrogen bonds.** The energy needed to pull apart eleven pairs of molecules, in the gas phase (gray) and in a model of liquid water (white). The donor is named first. The dotted line is *RT*, the thermal energy at room temperature. (\*) With ammonia as the donor, the pair is not stable: it turns around so that water is the donor. See the code on [its notebook page](#hydrogen-bond-pairs-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### The pairs

*Note:* The structures behind the bar chart.

::::{figure}
:label: fig-water-temp-pairs-viewer
:alt: Grid of eleven interactive models of pairs of molecules, with dashed lines for the hydrogen bonds
:align: center
:width: 100%
:::{embed} #hydrogen-bond-pairs-viewer
:remove-input: true
:::
**The pairs of molecules.** Dashed lines are hydrogen bonds, or the closest contacts for methane and water. Rotate each pair with your pointer. See the code on [its notebook page](#hydrogen-bond-pairs-viewer). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### What holds the pairs together

*Note:* Shows the difference in kind between a hydrogen bond (mostly electrostatics) and dispersion. The bars are shares, so they say nothing about strength. Use it with the bar chart above.

::::{figure}
:label: fig-water-temp-parts
:alt: Bar chart that divides the attraction in eleven pairs of molecules into electrostatics, induction and dispersion: dispersion is largest for two methanes, and electrostatics for every hydrogen bond
:align: center
:width: 100%
:::{embed} #hydrogen-bond-pairs-parts-plot-outputs
:remove-input: true
:::
**What holds the pairs together.** The attraction in each pair, divided into its three parts. The repulsion that works against them is not shown. See the code on [its notebook page](#hydrogen-bond-pairs-parts-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

## Hydrogen bonds strengthen each other

*Note:* Shows cooperativity. The ring of three is low because its hydrogen bonds are bent, so it is also an example of the donor angle.

::::{figure}
:label: fig-water-temp-chains
:alt: Plot of the average energy of each hydrogen bond in chains of two to five waters and rings of three to five waters, which rises with the number of waters
:align: center
:width: 100%
:::{embed} #water-chains-plot-outputs
:remove-input: true
:::
**Hydrogen bonds strengthen each other.** The average energy of each hydrogen bond in chains (circles) and rings (squares) of water, in the gas phase. The dotted line is the energy of the dimer. See the code on [its notebook page](#water-chains-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

### Chains and rings

*Note:* The structures behind the plot.

::::{figure}
:label: fig-water-temp-chains-viewer
:alt: Interactive models of a chain of five waters and rings of three, four and five waters, with dashed lines for the hydrogen bonds
:align: center
:width: 100%
:::{embed} #water-chains-viewer
:remove-input: true
:::
**A chain and three rings of water.** Dashed lines are hydrogen bonds. Rotate each model with your pointer. See the code on [its notebook page](#water-chains-viewer). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::

## Hydrogen bonds in real crystals

*Note:* The only figure here that is measured, not calculated. It backs up the donor angle: real hydrogen bonds are nearly straight, and the longest ones are bent. The trend is loose (r = −0.51), so don't use it to claim that angle sets the length.

::::{figure}
:label: fig-water-temp-crystals
:alt: Scatter plot of H···O distance against O–H···O angle for 35 hydrogen bonds in sugar crystals. Most are between 1.7 and 1.95 Å long with angles above 155°, and the longest ones have angles below 160°
:align: center
:width: 100%
:::{embed} #hydrogen-bond-crystals-plot-outputs
:remove-input: true
:::
**Hydrogen bonds in crystals of sugars.** The H···O distance and the O–H···O angle of 35 hydrogen bonds between O–H groups. A perfectly straight hydrogen bond has an angle of 180°. Data from {cite:t}`Jeffrey1992`. See the code on [its notebook page](#hydrogen-bond-crystals-plot). {sc}`[cc by-nc-sa](#sec-images-water-byauthor)`
::::
