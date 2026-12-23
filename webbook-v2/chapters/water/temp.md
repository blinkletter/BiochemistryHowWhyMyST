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
