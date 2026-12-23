# What the water dimer notebooks show about hydrogen bonds

23 December 2026. Written by Claude.

**Question.** Can plots from the water dimer notebooks be used in the main webbook to show the relative strength of hydrogen bonds, and the effect of the donor angle (O–H···O) and the acceptor angle (H···O–H)? What conclusions can be made?

**Short answer.** The donor angle is well covered. The acceptor angle is only half covered: one direction is missing. Relative strength is not covered yet, because every scan is water with water, and nothing compares hydrogen bonds with each other or with other forces.

Unless noted, energies are in kJ/mol at the MP2/aug-cc-pVDZ level of theory, relative to two separate water molecules. "Water" means the continuum solvent model (PCM), with its zero at two separate molecules that are each in the solvent. *RT* at room temperature is about 2.5 kJ/mol.

> **Update, later the same day.** The missing acceptor scan and the side-by-side figure (next steps 1 and 2) are now in `water-dimer-lonepairs.ipynb`, with the H···O distance optimized in water. Those results replace the quick test in the table under "The acceptor angle". Moving toward one of the acceptor's hydrogens costs *RT* at 23° and half of the attraction at 46°, almost the same as tilting the donor (20° and 43°). Between the hydrogens the same costs come at 76° and 103°. The figure to use is `water-dimer-compare-angles-plot`. It is not in `water.md` yet. The full plans, results and comments since then are at the end, under "Plans and comments since this report was written".

## What the calculations support

### 1. The donor angle (O–H···O) matters a lot

The best evidence is the tilt scan with the H···O distance optimized. The acceptor is held still, so it can't turn to make a new hydrogen bond.

| Tilt from straight | O–H···O | Gas phase | Water |
| --: | --: | --: | --: |
| 0° | 180° | −22.2 | −19.6 |
| 30° | 150° | −18.0 | −14.3 |
| 60° | 120° | −8.8 | −3.5 |
| 90° | 90° | −0.9 | −0.4 |

Half the attraction is lost at a tilt of about 53° in the gas phase and 43° in water.

### 2. The acceptor is forgiving across the lone pair side

In water, the donor can move about 75° either way from the C₂ axis of the acceptor for less than *RT*. The same energy allows only about 20° of donor tilt. The two lone pairs act as one broad region, not two separate targets.

This holds only in the plane that passes between the acceptor's two hydrogens. See "The acceptor angle" below.

### 3. Hydrogen bonds are short-range in water

At an H···O distance of 3 Å, 43% of the attraction remains in the gas phase, but only 23% in water.

## What is missing

### The acceptor angle

The lone pair, turning and map scans all move the donor in the plane *between* the acceptor's hydrogens. The H···O–H angle therefore only runs from 128° to 90°. The donor never moves toward one of the acceptor's hydrogens.

A quick test of that direction gave the results below. The hydrogen bond was kept straight, the H···O distance was optimized in the gas phase, and the donor's free hydrogen pointed out of the acceptor's plane.

| Angle from C₂ axis, toward an H | H···O–H (nearer H) | H···O (Å) | Gas phase | Water |
| --: | --: | --: | --: | --: |
| 0° | 128° | 1.96 | −20.5 | −18.6 |
| 10° | 118° | 1.96 | −20.1 | −18.2 |
| 20° | 108° | 1.97 | −19.0 | −16.9 |
| 30° | 98° | 2.00 | −17.0 | −14.7 |
| 40° | 88° | 2.04 | −14.4 | −11.7 |
| 50° | 78° | 2.12 | −11.2 | −8.0 |
| 60° | 68° | 2.25 | −7.5 | −3.9 |
| 70° | 58° | 2.46 | −3.7 | −0.1 |
| 80° | 48° | 2.88 | −0.5 | 1.9 |
| 90° | 38° | no bond | none | none |

At 90° the search ran out to its 5 Å limit, so there is no hydrogen bond there. The small positive value in water at 80° appears because the distance is the best one for the gas phase, not for water.

With the free hydrogen in the acceptor's plane instead, pointing away from the nearer hydrogen, the energies are within about 2 kJ/mol of these and lead to the same conclusion.

So the acceptor angle matters too. The bond is good while H···O–H stays above about 100°, weakens quickly below 90°, and is mostly gone by 70°.

**With only the present plots, students could wrongly conclude that the acceptor angle hardly matters.**

These test results are not in any notebook. They were a one-time check, and this table is the record of them.

### Relative strength

Comparing hydrogen bonds needs other pairs of molecules at the same level of theory:

- Methane–methane and methane–water would suit the water chapter, which already compares water with methane.
- Ammonia, or a charged group, would bring in biochemistry.

The only comparison available now is with the covalent O–H bond: about 22 kJ/mol against more than 450 kJ/mol.

## Which plots to use

| Plot | Notebook | Use it? |
| :-- | :-- | :-- |
| `water-dimer-solvent-stretch-plot` | angle | **Yes**, for the donor angle |
| `water-dimer-solvent-lonepair-plot` | lone pairs | **Yes**, for the acceptor angle, once the other direction is added |
| `water-dimer-solvent-distance-plot` | distance | **Yes**, for distance and screening |
| `water-dimer-angle-plot`, `water-dimer-sideways-plot` and their versions in water | angle | Not as evidence for the angle: the acceptor turns to compensate, so bending looks too cheap |
| `water-dimer-tilt-plot` and its version in water | angle | Not as evidence for the angle: it mostly shows two oxygens colliding |

**Match the energy axes.** The lone pair plot covers only about 10 kJ/mol, so its shallow dips look as deep as the donor's large changes.

If the lone pair plot is used before the other direction is added, its caption should say that the donor moves only in the plane between the acceptor's two hydrogens.

## Limits to state in the book

- **The depth is somewhat overestimated.** Correcting for basis-set error (the counterpoise correction) changes the best dimer from −22.5 to −18.6 kJ/mol. The accepted value is about −21 kJ/mol; that figure is from memory, so check it before citing it. The angle trends survive the correction:

  | Gas phase structure | Uncorrected | Corrected |
  | :-- | --: | --: |
  | Optimized dimer | −22.5 | −18.6 |
  | Tilt 0° | −22.3 | −18.4 |
  | Tilt 30° | −18.2 | −14.9 |
  | Tilt 60° | −8.9 | −6.7 |
  | Tilt 90° | −1.0 | −0.3 |

  At a tilt of 60°, 40% of the attraction remains without the correction and 36% with it. (The uncorrected values here differ from the notebooks by about 0.1 kJ/mol because the zero is slightly different: each molecule keeps the shape it has in the dimer.)

- **−19.6 kJ/mol is not the strength of a hydrogen bond in liquid water.** The model has no water molecules competing for the bond, and these are potential energies, not free energies. In real water, breaking one hydrogen bond usually means making another, so the net change is much smaller.

## Suggested next steps

1. Add the scan toward the acceptor's hydrogen to `water-dimer-lonepairs.ipynb`.
2. Make one figure for `water.md` with the donor and acceptor angles side by side on the same energy axis.
3. To show relative strength, calculate a small set of other pairs, starting with methane–methane and methane–water.

---

# Plans and comments since this report was written

Everything below was added later on 23 December 2026. Where it disagrees with the text above, the text below is newer.

## The plan: which calculations to add

Four sets, in order of priority. The first completes the angle story. The second and third supply the relative strengths. The fourth checks the accuracy.

| Set | Status |
| :-- | :-- |
| 1. Finish the acceptor angle | **Done** |
| 2. Compare different pairs of molecules | **Done** |
| 3. Show what a hydrogen bond is worth in water | **Done** |
| 4. Check the accuracy | **Done** |

### Set 1. Finish the acceptor angle

- Scan toward the acceptor's hydrogen, from the C₂ axis to 90°. The other side is its mirror image.
- Repeat the lone pair scan with the H···O distance optimized, and extend it past 90° to 120°.
- Optimize the distance in water for both, so that the donor and acceptor curves are made the same way and can share one figure and energy axis.

### Set 2. Compare different pairs

Optimize each pair in the gas phase, then calculate its energy in water. Correct the energies for basis-set error.

| Pair | What it shows |
| :-- | :-- |
| Methane–methane | Dispersion only: the baseline |
| Methane–water, each as donor | A polar molecule next to a nonpolar one |
| Water–water | The reference hydrogen bond |
| Water–ammonia, each as donor | O–H···N against N–H···O: which is the better donor and acceptor |
| Water–formamide, at its C=O and at its N–H | A model of the peptide bond |
| Formamide–formamide, one N–H···O=C bond | The hydrogen bond of protein backbones |
| Water–acetate and water–methylammonium | Charged side chains |

Comments:

- The charged pairs should be much the strongest in the gas phase and lose most of that in water. That is a good lesson about screening. The solvent model is least reliable for ions, so treat those as trends.
- Avoid a full acetate–methylammonium salt bridge in the gas phase. The proton is likely to jump across, leaving two neutral molecules.

### Set 3. What a hydrogen bond is worth in water

This matters most for biochemistry, and it reuses the energies from set 2:

> formamide···water + water···formamide → formamide···formamide + water···water

One side has the peptide groups bonded to water, and the other has them bonded to each other. The number of hydrogen bonds is the same, so the energy change should be small. That would show why a hydrogen bond worth about 20 kJ/mol in isolation adds far less to the stability of a protein.

### Set 4. Accuracy

- Recalculate the best dimer and a few points from each angle scan with a larger basis set, with the basis-set correction.
- Do one CCSD(T) calculation on the best water dimer as an anchor.
- Compare set 2 with published benchmark values, such as S22, S66 and A24.

### Optional

- Chains of three and four waters, to show that hydrogen bonds strengthen each other.
- Energy decomposition (SAPT) for methane–methane and water–water. It separates electrostatics, dispersion and orbital effects, which would support the explanation of the hydrogen bond in `water.md`.

### What to skip

More bending scans, larger energy maps, and finer work on the path between the lone pairs. Those barriers are already well below thermal energy, so more precision would not change what students learn.

## Set 1 results: the two angles compared

The new sections are in `water-dimer-lonepairs.ipynb`: "Move Towards the Acceptor's Hydrogens" and "Compare the Two Angles of a Hydrogen Bond".

| How far the donor can move, in water | Costs *RT* (2.5 kJ/mol) | Costs half the attraction |
| :-- | --: | --: |
| Tilting the donor (O–H···O) | 20° | 43° |
| Around the acceptor, toward one of its hydrogens | 23° | 46° |
| Around the acceptor, between its hydrogens | 76° | 103° |

Energies toward a hydrogen, with the H···O distance optimized separately in the gas phase and in water. **These replace the quick test above.**

| Angle from C₂ axis | H···O–H (nearer H) | Gas phase | Water | H···O in water (Å) |
| --: | --: | --: | --: | --: |
| 0° | 128° | −20.5 | −18.9 | 1.87 |
| 10° | 118° | −20.1 | −18.5 | 1.88 |
| 20° | 108° | −19.0 | −17.2 | 1.90 |
| 30° | 98° | −17.0 | −14.9 | 1.93 |
| 40° | 88° | −14.4 | −11.8 | 1.99 |
| 50° | 78° | −11.2 | −8.0 | 2.08 |
| 60° | 68° | −7.5 | −3.9 | 2.25 |
| 70° | 58° | −3.7 | −0.7 | 3.81 |
| 80° | 48° | −0.5 | −0.5 | 4.04 |
| 90° | 38° | 0.8 | −0.7 | 4.10 |

**Conclusion.** The donor angle is strict in the directions tested. The acceptor angle is strict only toward its hydrogens. A good hydrogen bond has the donor's O–H pointing straight at the acceptor's oxygen, and the donor comes in on the lone pair side, anywhere in a broad band across both lone pairs.

The angle H···O–H tells most of the story in both directions around the acceptor. Above about 100°, at least three quarters of the attraction is there. At about 70°, only a fifth is left, whichever way the donor went.

**How far to trust it**

- Nine of the optimized distances in water were checked by calculating the energy on either side. All the ones with a real hydrogen bond held up.
- Past 70° toward a hydrogen, the energies are only good to about 0.3 kJ/mol. The solvent model gave numerical warnings there, and the 90° point is about 0.3 kJ/mol too low. No hydrogen bond is left at those angles, so the conclusion does not change.
- In the gas phase, the 90° point is slightly above zero because the search stops at 4.5 Å.
- The comparison figure uses the tilt scan from `water-dimer-angle.ipynb`. At a new level of theory, run that notebook first.
- Recalculating these scans takes about half an hour. The notebook reads the saved results unless the level is changed or `recalculate = True`.

## The temporary page of figures

`webbook-v2/chapters/water/temp.md` holds the suggested figures until you decide how to use them. It is in the table of contents, last under Water. `water.md` has not been changed.

| Order on the page | What it is | Good for |
| :-- | :-- | :-- |
| 1 | The two angles side by side | The one plot to use if there is room for only one |
| 2 | Slider: the donor tilts | Left side of figure 1 (labels are gas phase energies) |
| 3 | Slider: the donor moves toward a hydrogen | Squares in figure 1 |
| 4 | Slider: the donor moves between the lone pairs | Circles in figure 1 (gas phase, fixed distance) |
| 5 | Energy against distance, gas phase and water | A hydrogen bond in water is a short-range attraction |
| 6 | Slider: the hydrogen bond stretches | Goes with figure 5 |
| 7 | Tilting the donor, with distances | More detail on the left side of figure 1 |
| 8 | Moving around the acceptor, with distances | More detail on the right side of figure 1 |
| 9 | From one lone pair to the other | Beside the "rabbit ears" picture; the energy axis makes the dips look deeper than they are |
| 10 | Bar chart of eleven pairs | The relative strength of hydrogen bonds |
| 11 | Models of the eleven pairs | Goes with figure 10 |
| 12 | Bar chart of what attracts each pair | A hydrogen bond is mostly electrostatics; two methanes are mostly dispersion |
| 13 | Energy of each hydrogen bond in chains and rings of water | Hydrogen bonds strengthen each other |
| 14 | Models of a chain and three rings | Goes with figure 13 |

- To use a figure, copy its whole `::::{figure}` block to `water.md` and give it a new label.
- When the figures have been placed, remove `temp.md` and its line in `myst.yml`.
- For the plots, the ending `-outputs` in the embed line shows the plot without its code. To make that work, the printed tables were moved to its own cell just below the plot in the angle, distance and lone pairs notebooks. The numbers are the same.

## Set 2 results: the pairs compared

The new notebook is `hydrogen-bond-pairs.ipynb`, "Comparing Hydrogen Bonds". The code is in `webbook-v2/tools/pair_helpers.py`.

Energies are in kJ/mol. The donor is named first. "Uncorrected" is comparable with the numbers in the water dimer notebooks. The last two columns are corrected for basis-set error, and the water column uses the structure and the correction from the gas phase.

| Pair | Gas phase, uncorrected | Gas phase | Water |
| :-- | --: | --: | --: |
| Methane–methane | −3.9 | −1.3 | −1.3 |
| Methane–water | −4.0 | −2.0 | −0.6 |
| Water–methane | −5.8 | −2.7 | −1.1 |
| Ammonia–water (not stable) | −11.5 | −8.7 | −4.8 |
| Water–water | −22.4 | −18.5 | −15.4 |
| Formamide–water (N–H) | −24.3 | −20.0 | −15.0 |
| Water–ammonia | −29.5 | −24.3 | −22.7 |
| Water–formamide (C=O) | −30.5 | −25.3 | −16.8 |
| Formamide–formamide (one N–H···O=C) | −32.1 | −26.2 | −18.4 |
| Methylammonium–water | −78.9 | −72.3 | −28.0 |
| Water–acetate (two hydrogen bonds) | −82.7 | −76.4 | −35.2 |

**Conclusions**

- A hydrogen bond between two waters is about 14 times as strong as the dispersion between two methanes, molecules of about the same size.
- Water is a better donor than ammonia, and ammonia is a better acceptor than water.
- The hydrogen bonds of peptide groups are a little stronger than the one between two waters in the gas phase.
- The charged pairs are about four times as strong as water–water in the gas phase, and lose more than half of that in water.

**Comments**

- **Ammonia–water is a balancing point, not a stable structure.** A vibration calculation found one motion (108i cm⁻¹) that lowers the energy, and in one run the molecules turned around until water was the donor. It is marked in the notebook.
- **Methane–water (methane as the donor)** also has a very soft motion of this kind (41i cm⁻¹, plus one of 17i that is close to zero). The energy is so flat that it makes no difference to the comparison. Water–methane is a true minimum.
- **The other pairs were not tested with vibrations.**
- **The formamide pairs needed a different optimizer setting**, which moves the two molecules as separate pieces. With it they converged in 17 and 25 steps, each with a single hydrogen bond (2.00 and 1.94 Å).
- **Water–formamide** has a bent O–H···O angle (154°) and a weak second contact: the water's oxygen is 2.65 Å from the hydrogen on carbon.
- **Water–acetate** has two hydrogen bonds, because the water bridges both oxygens. It should not be compared directly with pairs that have one.
- Finer tiles in the solvent model changed the energies in water by 0.05 kJ/mol or less.
- The notebook also runs from scratch at the low level of theory (Hartree–Fock, about six minutes). If one optimizer setting fails for a pair, it tries another and says so. Ammonia–water is the hard one there, because it is not a stable structure. If nothing converges, the notebook keeps the last structure and prints a warning.

## Set 3 results: trading one hydrogen bond for another

> N–H···water + water···O=C → N–H···O=C + water···water

| | Before | After | Change |
| :-- | --: | --: | --: |
| Gas phase | −45.2 | −44.7 | +0.5 |
| Water | −31.7 | −33.7 | −2.0 |

The change is close to zero, and no larger than the errors of the method. A hydrogen bond is strong compared with no hydrogen bond, but in water there is almost always another one to be had. This leaves out entropy. The calculation is near the end of the same notebook.

## Benchmarks

*Psi4* includes published reference energies. The A24 set (Řezáč and Hobza, [doi.org/10.1021/ct400057w](https://doi.org/10.1021/ct400057w)) gives these:

| Pair | Benchmark | This work, corrected | This work, uncorrected |
| :-- | --: | --: | --: |
| Water–water | −21.0 | −18.5 | −22.4 |
| Water–ammonia | −27.3 | −24.3 | −29.5 |
| Methane–methane | −2.3 | −1.3 | −3.9 |
| Methane–water (methane as the donor) | −2.8 | −2.0 | −4.0 |

- **The value of about −21 kJ/mol for the water dimer, given from memory above, is confirmed:** −5.014 kcal/mol, or −21.0 kJ/mol.
- The benchmarks lie between the uncorrected and corrected values. The corrected energies are 10 to 45% too weak, and the error is largest, as a fraction, for the weakest pairs. The order of the pairs is the same.
- The benchmark energies keep each molecule in the shape it has in the pair, so they are not defined in exactly the same way as the energies here. For these small neutral molecules the difference should be small.

## Set 4 results: larger basis sets and CCSD(T)

**The energy of the water dimer.** All values are in kJ/mol, in the gas phase, corrected, for the structure from MP2/aug-cc-pVDZ. Each molecule keeps the shape it has in the pair.

| Method | Energy |
| :-- | --: |
| MP2/aug-cc-pVDZ | −18.6 |
| MP2/aug-cc-pVTZ | −20.0 |
| MP2/aug-cc-pVQZ | −20.7 |
| MP2, complete basis set (extrapolated) | −21.1 |
| With the step from MP2 to CCSD(T) | **−21.2** |

- This is close to the published value of −21.0. The small basis set is the main source of error. The step to CCSD(T) is only −0.1.

**Four pairs with a larger basis set**

| Pair | aug-cc-pVDZ | aug-cc-pVTZ | Benchmark |
| :-- | --: | --: | --: |
| Methane–methane | −1.3 | −1.7 | −2.3 |
| Methane–water (methane as the donor) | −2.0 | −2.4 | −2.8 |
| Water–water | −18.6 | −20.1 | −21.0 |
| Water–ammonia | −24.8 | −27.0 | −27.3 |

**The cost of an angle** (the energy above the best point; gas phase, corrected, at the distances from the scans)

| Angle | aug-cc-pVDZ | aug-cc-pVTZ |
| :-- | --: | --: |
| Tilt of the donor, 20° | 1.6 | 1.7 |
| Tilt of the donor, 40° | 5.9 | 6.4 |
| Tilt of the donor, 60° | 11.7 | 12.4 |
| Tilt of the donor, 90° | 18.1 | 19.4 |
| Between the acceptor's hydrogens, 80° | 2.0 | 2.2 |
| Between the acceptor's hydrogens, 120° | 12.5 | 13.0 |
| Towards an acceptor's hydrogen, 20° | 1.4 | 1.5 |
| Towards an acceptor's hydrogen, 40° | 5.6 | 5.8 |
| Towards an acceptor's hydrogen, 60° | 12.1 | 12.7 |

- **The conclusions about the angles do not depend on the basis set.** The cost changes by less than 0.5 kJ/mol up to 40°, and by less than 1.5 further out, where the cost is above 10.
- This check is for the gas phase. The solvent model itself was not checked against anything more accurate.

## Extra: what holds each pair together

SAPT0/jun-cc-pVDZ, gas phase, kJ/mol, in the same structures. It is a separate method, so the totals differ a little from the energies above.

| Pair | Electrostatics | Induction | Dispersion | Repulsion | Total |
| :-- | --: | --: | --: | --: | --: |
| Methane–methane | −0.8 | −0.2 | −2.8 | 3.4 | −0.3 |
| Methane–water | −3.8 | −1.5 | −2.1 | 5.6 | −1.7 |
| Water–methane | −2.8 | −1.5 | −3.0 | 5.7 | −1.6 |
| Ammonia–water | −17.1 | −3.1 | −3.3 | 13.6 | −9.9 |
| Water–water | −37.4 | −9.2 | −5.4 | 30.1 | −21.9 |
| Formamide–water (N–H) | −35.0 | −8.0 | −5.7 | 24.6 | −24.1 |
| Water–ammonia | −51.5 | −15.6 | −7.9 | 46.9 | −28.2 |
| Water–formamide (C=O) | −49.2 | −13.2 | −9.0 | 39.3 | −32.1 |
| Formamide–formamide | −46.5 | −13.1 | −10.0 | 38.2 | −31.3 |
| Methylammonium–water | −98.0 | −35.7 | −10.7 | 64.3 | −80.0 |
| Water–acetate | −130.0 | −29.9 | −15.2 | 80.4 | −94.6 |

- Dispersion is about three quarters of the attraction between two methanes. Electrostatics is about three quarters of the attraction between two waters.
- The dispersion between two waters is not smaller than between two methanes. It is about twice as large, but it is a small part of a larger total.

## Extra: chains and rings of water

The new notebook is `water-chains.ipynb`, "Chains and Rings of Water". Energies are in kJ/mol, in the gas phase and corrected.

| Chain | Energy | Sum of pairs | Extra | Per hydrogen bond |
| :-- | --: | --: | --: | --: |
| 2 waters | −18.4 | −18.4 | 0.0 | −18.4 |
| 3 waters | −43.1 | −39.7 | −3.4 | −21.5 |
| 4 waters | −68.1 | −60.9 | −7.2 | −22.7 |
| 5 waters | −93.8 | −82.5 | −11.3 | −23.5 |

| Ring | Energy | Per hydrogen bond | H···O (Å) | O–H···O (°) |
| :-- | --: | --: | --: | --: |
| 3 waters | −58.0 | −19.3 | 1.91 | 150 |
| 4 waters | −101.8 | −25.4 | 1.77 | 168 |
| 5 waters | −133.6 | −26.7 | 1.74 | 176 |

- **Hydrogen bonds strengthen each other.** Every hydrogen bond in the chains has the same shape, so the extra energy comes from the waters changing each other.
- **The ring of three has bent hydrogen bonds,** and that cancels most of the gain. It is a second example of why the donor angle matters.
- The chains are not optimized, and the rings are. The rings were not tested with vibrations.

## What is left to do

Decide which figures go in `water.md`. Everything else in the plan is done.

The work up to the pair comparison was committed to `main` on 23 December 2026 (`bcc0287`). Set 4 and the two extras came after that commit. `main` has not been pushed.
