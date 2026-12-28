"""Functions shared by the water dimer notebooks (chapters/water/notebooks/water-dimer-*.ipynb).

Usage:
    import water_dimer_helpers as wd
    wd.settings("MP2/aug-cc-pVDZ", "MP2-augccpVDZ")     # once, before anything else

Atom numbers, in every structure:
    1, 2, 3   the hydrogen-bond donor: O, the shared H, the free H
    4, 5, 6   the hydrogen-bond acceptor: O, H, H

Every scan saves its results in Psi4data/<theory_name>/Water_Dimer/. A notebook asks wd.saved(name)
before it calculates, so a scan that has already been done at this level of theory is not repeated.
"""

from contextlib import chdir, contextmanager
from pathlib import Path
from types import SimpleNamespace
import base64
import io
import json

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import psi4
import py3Dmol
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import map_coordinates
from scipy.optimize import minimize_scalar
from scipy.spatial.transform import Rotation
from IPython.display import display

import psi4_helpers as ph

HtoKJ = psi4.constants.hartree2kJmol        # value to convert Hartree to kJ/mole
SYMBOLS = ["O", "H", "H", "O", "H", "H"]    # the atoms of the dimer, in order

# Plot style for the points of a scan: open circles joined by a line
POINTS = dict(color="black", linewidth=0.7, marker="o", markerfacecolor="white",
              markeredgecolor="black", markeredgewidth=0.5, zorder=2)

# The solvent model: a polarizable continuum (PCM) with the properties of liquid water. Area is the size
# (in square ångströms) of the tiles that cover the surface of the cavity. Tiles of 0.3 are too large for
# this molecule: the calculation becomes unstable.
SOLVENT_MODEL = """
Units = Angstrom
Medium {
  SolverType = IEFPCM
  Solvent = Water
}
Cavity {
  Type = GePol
  RadiiSet = UFF
  Scaling = True
  Area = 0.2
  Mode = Implicit
}
"""

_now = SimpleNamespace(theory=None, output_dir=None, data_dir=None, recalculate=False)


# ------------------------------------------------------------------ settings and saved results

def settings(theory, theory_name, recalculate=False, exp_name="Water_Dimer"):
    """Set the level of theory and the folders for every calculation that follows.

    theory_name names the folders, so each level of theory keeps its own results.
    recalculate=True repeats every calculation, even if its results are already saved.
    """
    psi4.set_memory("4 GB")             # house limits: 4 GB, 4 threads
    psi4.set_num_threads(4)
    _now.theory, _now.recalculate = theory, recalculate
    _now.output_dir = Path(f"Psi4output/{theory_name}/{exp_name}").resolve()     # Psi4 output (.out, .log)
    _now.data_dir = Path(f"Psi4data/{theory_name}/{exp_name}").resolve()         # results to keep and plot
    _now.output_dir.mkdir(parents=True, exist_ok=True)
    _now.data_dir.mkdir(parents=True, exist_ok=True)
    print(f"Level of theory: {theory}")


def theory():
    """The level of theory, for psi4.energy and psi4.optimize."""
    return _now.theory


def output_dir():
    """The folder for Psi4 output files."""
    return _now.output_dir


def saved(filename):
    """True if these results are saved for this level of theory (and recalculate is not set)."""
    found = (_now.data_dir / filename).exists() and not _now.recalculate
    print(f"{filename}: " + ("using the saved results" if found else f"calculating at {_now.theory}"))
    return found


def exists(filename):
    """True if another notebook has saved these results for this level of theory. Nothing is recalculated here."""
    return (_now.data_dir / filename).exists()


def save(filename, **results):
    """Write results to a JSON file, with NumPy arrays turned into plain lists."""
    text = json.dumps(results, default=lambda obj: obj.tolist())
    (_now.data_dir / filename).write_text(text)


def load(filename):
    """Read results from a JSON file, with lists turned into NumPy arrays."""
    results = json.loads((_now.data_dir / filename).read_text())
    return SimpleNamespace(**{k: np.array(v) if isinstance(v, list) else v for k, v in results.items()})


def relative(results):
    """The energies in kJ/mol, relative to two separate water molecules."""
    return (results.energies - results.separate) * HtoKJ


# ------------------------------------------------------------------ structures

def unit(v):
    """The vector v scaled to a length of 1."""
    return v / np.linalg.norm(v)


def to_xyz(xyz):
    """Coordinates (Å) of a dimer, or of one water molecule, as XYZ text."""
    lines = [str(len(xyz)), ""]
    lines += [f"{s:2s} {x:12.6f} {y:12.6f} {z:12.6f}" for s, (x, y, z) in zip(SYMBOLS, xyz)]
    return "\n".join(lines)


def to_molecule(xyz, fixed=False):
    """Coordinates (Å) as a Psi4 molecule. fixed=True stops Psi4 from moving or turning it to its own axes."""
    ending = "\nsymmetry c1\n" + ("no_com\nno_reorient\n" if fixed else "")
    return psi4.geometry("0 1\n" + "\n".join(to_xyz(xyz).splitlines()[2:]) + ending)


def coordinates(mol):
    """The coordinates (Å) of a Psi4 molecule."""
    return mol.geometry().np * psi4.constants.bohr2angstroms        # Psi4 works in bohr


def lay_flat(xyz):
    """Turn a dimer so that the donor O is at the origin, the acceptor O is along +x and the donor is in the xy plane."""
    xyz = xyz - xyz[0]
    x = unit(xyz[3])                        # from the donor O to the acceptor O
    z = np.cross(xyz[1], xyz[2])            # perpendicular to the donor molecule
    z = unit(z - np.dot(z, x) * x)
    y = np.cross(z, x)
    return xyz @ np.column_stack([x, y, z])


def on_donor(xyz, mirror=False):
    """Turn a dimer so that the donor O is at the origin, its shared H is along +x and the donor is in the xy plane.

    The donor then stays still from frame to frame. mirror=True returns the mirror image in the plane of the donor."""
    xyz = xyz - xyz[0]
    x = unit(xyz[1])
    z = unit(np.cross(xyz[1], xyz[2]))
    new = xyz @ np.column_stack([x, np.cross(z, x), z])
    return new * [1, 1, -1] if mirror else new


def distance(xyz, i, j):
    """Distance (Å) between atoms i and j, counting from 1."""
    return np.linalg.norm(xyz[i - 1] - xyz[j - 1])


def angle(xyz, i, j, k):
    """Angle (degrees) between atoms i, j and k, with atom j in the middle."""
    cosine = np.dot(unit(xyz[i - 1] - xyz[j - 1]), unit(xyz[k - 1] - xyz[j - 1]))
    return np.degrees(np.arccos(np.clip(cosine, -1, 1)))


def make_dimer(distance=1.95, angle=175.0):
    """Starting guess for the dimer with this H···O distance (Å) and O–H···O angle (degrees)."""
    return psi4.geometry(f"""
0 1
O
H 1 0.97
H 1 0.96 2 104.5
O 2 {distance} 1 {angle} 3 180.0
H 4 0.96 1 110.0 3  122.0
H 4 0.96 1 110.0 3 -122.0
symmetry c1
""")


def lonepair_dimer(phi, dimer):
    """Coordinates (Å) of a dimer with a straight hydrogen bond, phi degrees from the C2 axis of the acceptor.

    dimer: coordinates of the optimized dimer, which supply the bond lengths, the bond angles and
    the H···O distance. The acceptor O is at the origin. Its C2 axis is y, with its hydrogens pointing
    down and its lone pairs up. The xy plane is the mirror plane that passes between its two hydrogens."""
    r_shared, r_free = distance(dimer, 1, 2), distance(dimer, 1, 3)      # the donor's O–H bonds
    donor_angle = np.radians(angle(dimer, 2, 1, 3))
    r_acc, half_angle = distance(dimer, 4, 5), np.radians(angle(dimer, 5, 4, 6)) / 2
    R_HO = distance(dimer, 2, 4)                                         # H···O distance

    phi = np.radians(phi)
    out = np.array([np.sin(phi), np.cos(phi), 0])        # from the acceptor O towards the donor
    ahead = np.array([np.cos(phi), -np.sin(phi), 0])     # direction of travel, as phi increases
    H_shared = R_HO * out
    O_donor = (R_HO + r_shared) * out                    # O, H and O in a straight line
    H_free = O_donor + r_free * (-np.cos(donor_angle) * out + np.sin(donor_angle) * ahead)
    down, side = -r_acc * np.cos(half_angle), r_acc * np.sin(half_angle)
    return np.array([O_donor, H_shared, H_free, [0, 0, 0], [0, down, side], [0, down, -side]])


def hydrogen_dimer(psi, dimer):
    """Coordinates (Å) of a dimer with a straight hydrogen bond, psi degrees from the C2 axis of the acceptor, towards one of its H's.

    The same as lonepair_dimer, but the donor moves in the plane of the acceptor molecule (the yz plane)
    and not in the mirror plane between its hydrogens. The donor's free H points straight out of that plane.
    At psi = 0 the two functions give the same structure."""
    new = lonepair_dimer(0, dimer)
    t = np.radians(psi)
    turn = np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])     # about x, from +y to +z
    new[:3] = new[:3] @ turn.T
    return new


def acceptor_dimer(phi, psi, dimer):
    """Coordinates (Å) of a dimer with a straight hydrogen bond, moved phi degrees between the acceptor's H's and psi towards one.

    Combines lonepair_dimer (psi = 0) and hydrogen_dimer (phi = 0). The donor starts on the C2 axis and makes one
    turn around the acceptor O, in the direction set by the two angles. The size of the turn, sqrt(phi² + psi²),
    is the angle between the hydrogen bond and the C2 axis."""
    new = lonepair_dimer(0, dimer)
    turn = Rotation.from_rotvec([psi, 0, -phi], degrees=True)      # +y moves towards +x (phi) and +z (psi)
    new[:3] = turn.apply(new[:3])
    return new


def turn_donor(xyz, turn):
    """Turn the donor's free H about the line of the hydrogen bond by this many degrees."""
    turn = np.radians(turn)
    axis = unit(xyz[0] - xyz[3])                        # from the acceptor O to the donor O
    free = xyz[2] - xyz[0]                              # the donor's free O–H bond
    along = np.dot(free, axis) * axis                   # the part that the turn does not change
    across = free - along                               # the part that swings around the axis
    new = xyz.copy()
    new[2] = xyz[0] + along + np.cos(turn) * across + np.sin(turn) * np.cross(axis, across)
    return new


def straighten(xyz):
    """Move the acceptor, without turning it, so that the O–H···O angle is exactly 180°. The line is the x axis."""
    new = xyz.copy()
    new[3:] += xyz[1] + distance(xyz, 2, 4) * unit(xyz[1] - xyz[0]) - xyz[3]
    return lay_flat(new)


def bend_sideways(xyz, degrees):
    """Bend the hydrogen bond by this many degrees, out of the plane of the donor molecule.

    The acceptor swings around the shared H. The axis is in the plane of the donor, at 90° to its O–H bond."""
    along = unit(xyz[1] - xyz[0])                       # the donor's shared O–H bond
    normal = unit(np.cross(along, xyz[2] - xyz[0]))     # perpendicular to the donor molecule
    axis = np.cross(normal, along)
    t = np.radians(degrees)
    arms = xyz[3:] - xyz[1]                             # from the shared H to each atom of the acceptor
    new = xyz.copy()
    new[3:] = xyz[1] + (np.cos(t) * arms + np.sin(t) * np.cross(axis, arms)
                        + (1 - np.cos(t)) * np.outer(arms @ axis, axis))
    return new


def tilt_donor(xyz, tilt):
    """Tilt the donor by this many degrees, out of the plane that it lies in. Nothing in the donor changes shape.

    The donor swings around its shared H, so that H and the whole acceptor stay exactly where they are.
    The axis is in the plane of the donor, at 90° to its shared O–H bond."""
    along = unit(xyz[1] - xyz[0])                       # the donor's shared O–H bond
    normal = unit(np.cross(along, xyz[2] - xyz[0]))     # perpendicular to the donor molecule
    axis = np.cross(normal, along)
    t = np.radians(tilt)
    arms = xyz[:3] - xyz[1]                             # from the shared H to each atom of the donor
    new = xyz.copy()
    new[:3] = xyz[1] + (np.cos(t) * arms + np.sin(t) * np.cross(axis, arms)
                        + (1 - np.cos(t)) * np.outer(arms @ axis, axis))
    return new


def set_distance(xyz, R):
    """Slide the donor along the line of the hydrogen bond until the H···O distance is R (Å).

    The donor is not turned, and the acceptor does not move."""
    new = xyz.copy()
    new[:3] += (R - distance(xyz, 2, 4)) * unit(xyz[1] - xyz[3])
    return new


# ------------------------------------------------------------------ calculations

def optimized_dimer():
    """The optimized dimer, and the energy of two separate water molecules, at this level of theory.

    Returns .dimer and .water (coordinates in Å), .energy and .separate (hartree). They are read from
    the file that water-dimer-optimize.ipynb saves. If there is no file for this level of theory yet,
    the same two optimizations are done here first.
    """
    if not (_now.data_dir / "dimer_optimized.json").exists():
        print(f"dimer_optimized.json: calculating at {_now.theory}")
        ph.reset_psi4() # start fresh
        ph.new_output(_now.output_dir / "water_monomer.out")
        water = psi4.geometry("0 1\nO\nH 1 0.96\nH 1 0.96 2 104.5\nsymmetry c1\n")
        E_water = psi4.optimize(_now.theory, molecule=water)
        ph.reset_psi4()
        ph.new_output(_now.output_dir / "dimer_opt.out")
        psi4.set_options({"frag_mode": "single"})
        dimer = make_dimer()
        E_dimer = psi4.optimize(_now.theory, molecule=dimer)
        steps = int(psi4.variable("OPTIMIZATION ITERATIONS"))
        save("dimer_optimized.json", water=coordinates(water), dimer=lay_flat(coordinates(dimer)),
             energy=E_dimer, separate=2 * E_water, steps=steps)
    return load("dimer_optimized.json")


def relaxed_scan(name, values, frozen):
    """Optimize the dimer at each value with one coordinate frozen. Returns energies and structures.

    name is "distance" or "angle"; frozen is the Psi4 option that holds that coordinate.
    When the molecules are far apart the energy is almost flat, and the optimizer may never settle.
    If that happens the point is repeated with looser limits (at HF/6-31G* this changes its energy by about 0.2 kJ/mol).
    """
    ways = [{}, {"g_convergence": "gau_loose"}]     # the second stops sooner: a little less exact
    energies, structures = [], []
    for value in values:
        for way in ways:
            ph.reset_psi4() # start fresh
            ph.new_output(_now.output_dir / f"{name}_{value:.2f}.out")
            psi4.set_options({"frag_mode": "single", "geom_maxiter": 100})
            psi4.set_options({**frozen, **way})
            mol = make_dimer(**{name: value})
            try:
                energies.append(psi4.optimize(_now.theory, molecule=mol))
                break
            except (psi4.OptimizationConvergenceError, psi4.SCFConvergenceError):
                if way is ways[-1]:
                    raise
                print(f"{name} {value:.2f}: the optimization did not settle, so it is repeated with looser limits.")
        structures.append(lay_flat(coordinates(mol)))
    return energies, structures


def sideways_scan(angles, dimer):
    """Bend the hydrogen bond out of the plane of the donor, and optimize the dimer at each O–H···O angle.

    angles must start at 180° and go down. Each optimization starts from the structure before it.
    Two things are frozen: the O–H···O angle, and the 90° twist between the bend and the donor's free H.
    Returns energies and structures.
    """
    energies, structures = [], []
    xyz, last = straighten(dimer), 180.0
    for value in angles:
        ph.reset_psi4() # start fresh
        ph.new_output(_now.output_dir / f"sideways_{value:.2f}.out")
        psi4.set_options({"frag_mode": "single", "geom_maxiter": 100})
        if value == 180:
            # An angle of 180° cannot be frozen, so hold O, H and O on the x axis instead
            psi4.set_options({"opt_coordinates": "cartesian", "frozen_cartesian": "1 yz 2 yz 4 yz"})
        else:
            psi4.set_options({"frozen_bend": "1 2 4", "frozen_dihedral": "3 1 2 4"})
        mol = to_molecule(bend_sideways(xyz, last - value), fixed=(value == 180))
        energies.append(psi4.optimize(_now.theory, molecule=mol))
        xyz, last = lay_flat(coordinates(mol)), value
        structures.append(xyz)
    return energies, structures


def potential_surfaces(structures, spacing=0.6):
    """The electron density and the electrostatic potential around each structure in the gas phase, packed small.

    They come from a Hartree-Fock calculation with the basis set of the current level of theory: a Psi4 energy
    calculation at the MP2 level also gives Hartree-Fock densities. spacing is the distance (bohr) between grid
    points. Returns a list to save, for show_dimers(surfaces=...).
    """
    cubes = _now.output_dir / "cubes"
    cubes.mkdir(exist_ok=True)
    basis = _now.theory.split("/")[1]
    ph.reset_psi4() # start fresh
    ph.new_output(_now.output_dir / "surfaces.out")
    psi4.set_options({
        "cubeprop_tasks": ["density", "esp"],   # total density (Dt.cube) and ESP (ESP.cube)
        "cubeprop_filepath": str(cubes),
        "cubic_grid_spacing": [spacing] * 3,    # bohr between grid points
        "cubic_grid_overage": [4.5] * 3,        # bohr of space around the molecules
    })
    surfaces = []
    for xyz in structures:
        _, wfn = psi4.energy(f"HF/{basis}", molecule=to_molecule(xyz, fixed=True), return_wfn=True)
        psi4.cubeprop(wfn)                      # these files are written over for the next structure
        surfaces.append(ph.pack_surface(cubes / "Dt.cube", cubes / "ESP.cube"))
    return surfaces


def atomic_charges(structures, filename):
    """The charge on each atom (in units of e) of each structure in the gas phase, one row for each structure.

    An atom in a molecule has no exact charge: the electrons have to be shared out by some rule. This is the
    MBIS method (minimal basis iterative stockholder). The older Mulliken and Löwdin methods fail with the large,
    diffuse basis sets that are used here. The calculation is a gradient, and not just an energy, because
    that is how Psi4 finds the electron density at the MP2 level. Nothing is optimized.
    """
    ph.reset_psi4() # start fresh
    ph.new_output(_now.output_dir / filename)
    charges = []
    for xyz in structures:
        _, wfn = psi4.gradient(_now.theory, molecule=to_molecule(xyz, fixed=True), return_wfn=True)
        psi4.oeprop(wfn, "MBIS_CHARGES")
        charges.append(np.array(wfn.variable("MBIS CHARGES")).ravel())
    return charges


def surface_radii(water, theory, thetas, azimuths, isoval=0.002):
    """The distance (Å) from the O atom to the surface of one water molecule, in many directions.

    water: coordinates with the O atom first, at the origin, and the C2 axis along y. The surface is where the
    electron density is isoval (e/bohr³). theta is the angle from the C2 axis (+y), and azimuth is the direction of
    the turn, from +x towards +z, both in degrees. Returns one row for each theta."""
    cubes = _now.output_dir / "cubes"
    cubes.mkdir(exist_ok=True)
    ph.reset_psi4() # start fresh
    ph.new_output(_now.output_dir / "water_surface.out")
    psi4.set_options({"cubeprop_tasks": ["density"], "cubeprop_filepath": str(cubes),
                      "cubic_grid_spacing": [0.2] * 3, "cubic_grid_overage": [4.5] * 3})
    mol = psi4.geometry("0 1\n" + "\n".join(to_xyz(water).splitlines()[2:])
                        + "\nsymmetry c1\nno_com\nno_reorient\n")
    _, wfn = psi4.energy(theory, molecule=mol, return_wfn=True)
    psi4.cubeprop(wfn)
    cube = ph.read_cube(cubes / "Dt.cube")
    log_density = np.log(np.maximum(cube["data"], 1e-12))
    r = np.arange(0.8, 2.6, 0.005)                                  # points along each direction
    out = directions(*np.meshgrid(thetas, azimuths, indexing="ij"))
    places = (out[..., None, :] * r[:, None] - cube["origin"]) / np.diag(cube["axes"])
    along = map_coordinates(log_density, np.moveaxis(places, -1, 0), order=3, cval=-30)     # outside the grid: almost no density
    last = along.shape[-1] - 1 - np.argmax(along[..., ::-1] > np.log(isoval), axis=-1)     # the last point inside
    inside = np.take_along_axis(along, last[..., None], -1)[..., 0]
    outside = np.take_along_axis(along, last[..., None] + 1, -1)[..., 0]
    return r[last] + 0.005 * (inside - np.log(isoval)) / (inside - outside)


def directions(theta, azimuth):
    """Unit vectors theta degrees from the C2 axis (+y). azimuth is 0 towards +x and 90 towards +z."""
    t, a = np.radians(theta), np.radians(azimuth)
    return np.stack([np.sin(t) * np.cos(a), np.cos(t), np.sin(t) * np.sin(a)], axis=-1)


def proton_transfer_scan(distances, dimer):
    """Stretch the donor's shared O–H bond, and optimize the rest of the dimer at each O–H distance (Å).

    The shared H is pushed towards the acceptor, which moves out of its way and finally keeps it.
    O, H and O stay on a line (the x axis). Without this, a hydroxide ion can swing around and take
    a different H from the hydronium ion, and the scan ends in an ordinary water dimer again.
    distances can be in any order: the scan works outward from the optimized dimer, and then inward,
    and each optimization starts from the structure before it. Returns energies and structures.
    """
    start = straighten(dimer)
    r_opt = distance(dimer, 1, 2)
    outward = sorted(r for r in distances if r >= r_opt)
    inward = sorted((r for r in distances if r < r_opt), reverse=True)
    found = {}
    for values in (outward, inward):
        xyz = start
        for r in values:
            ph.reset_psi4() # start fresh
            ph.new_output(_now.output_dir / f"proton_{r:.2f}.out")
            guess = xyz.copy()
            guess[1] = [r, 0, 0]                                    # the donor O is at the origin
            guess[3:, 0] += max(0, r + 0.98 - guess[3, 0])          # keep the acceptor O at least 0.98 Å from H
            psi4.set_options({"frag_mode": "single", "geom_maxiter": 100, "opt_coordinates": "cartesian",
                              "frozen_cartesian": "1 xyz 2 xyz 4 yz"})
            mol = to_molecule(guess, fixed=True)
            energy = psi4.optimize(_now.theory, molecule=mol)
            xyz = coordinates(mol)
            found[r] = energy, xyz
    return [found[r][0] for r in distances], [found[r][1] for r in distances]


def gas_energies(structures, filename):
    """The energy (hartree) of each structure in the gas phase, with nothing optimized."""
    ph.reset_psi4() # start fresh
    ph.new_output(_now.output_dir / filename)
    return [psi4.energy(_now.theory, molecule=to_molecule(xyz)) for xyz in structures]


def optimize_distance(structures, filename, shortest=1.6, longest=4.5):
    """Find the H···O distance with the lowest energy for each structure, in the gas phase.

    Only the distance changes (see set_distance). The search stays between shortest and longest (Å),
    and stops when the distance is known to about 0.002 Å. Returns energies and structures.
    """
    ph.reset_psi4() # start fresh
    ph.new_output(_now.output_dir / filename)
    energies, best = [], []
    for xyz in structures:
        def energy(R):
            return psi4.energy(_now.theory, molecule=to_molecule(set_distance(xyz, R)))
        found = minimize_scalar(energy, bounds=(shortest, longest), method="bounded", options={"xatol": 0.002})
        energies.append(found.fun)
        best.append(set_distance(xyz, found.x))
    return energies, best


@contextmanager
def in_solvent(filename, area=0.2):
    """Turn the solvent model on for the calculations inside a with block, and off again afterwards.

    area is the size of the tiles on the surface of the cavity (see SOLVENT_MODEL)."""
    ph.reset_psi4() # start fresh
    ph.new_output(_now.output_dir / filename)
    with chdir(_now.output_dir):         # the solvent model leaves files behind: keep them with the output
        psi4.set_options({"pcm": True, "pcm_scf_type": "total"})
        psi4.pcm_helper(SOLVENT_MODEL.replace("Area = 0.2", f"Area = {area}"))
        yield
    ph.reset_psi4() # turn the solvent off again


def solvent_energies(structures, filename):
    """The energy (hartree) of each structure in the solvent model, with nothing optimized."""
    with in_solvent(filename):
        return [psi4.energy(_now.theory, molecule=to_molecule(xyz)) for xyz in structures]


def optimize_distance_in_solvent(structures, filename, step=0.2, longest=4.6):
    """Find the H···O distance with the lowest energy for each structure, in the solvent model.

    Only the distance changes (see set_distance). When the molecules hardly attract each other the energy
    is almost flat and can have more than one shallow dip. So the donor first moves outward in steps (Å),
    from just inside its starting distance, and then the search closes in on the lowest point.
    The tiles on the cavity are smaller than usual (0.1 instead of 0.2). With larger tiles the energy can
    jump by 1 kJ/mol at a single unlucky distance, and a search for the lowest energy finds those jumps.
    Returns energies and structures.
    """
    energies, best = [], []
    with in_solvent(filename, area=0.1):
        for xyz in structures:
            tried = {}                                      # every distance so far, and its energy

            def energy(R):
                tried[R] = psi4.energy(_now.theory, molecule=to_molecule(set_distance(xyz, R)))
                return tried[R]

            for R in np.arange(distance(xyz, 2, 4) - step / 2, longest, step):
                # stop when the energy is 3 kJ/mol above the lowest: there is no dip that deep farther out
                if (energy(R) - min(tried.values())) * HtoKJ > 3:
                    break
            R = min(tried, key=tried.get)
            minimize_scalar(energy, bounds=(R - step, R + step), method="bounded", options={"xatol": 0.01})
            R = min(tried, key=tried.get)
            # Even with small tiles the energy can still jump at one distance. A real energy cannot fall by
            # 0.5 kJ/mol within 0.02 Å on both sides, so leave out a distance that does, and take the next lowest.
            while (min(energy(R - 0.02), energy(R + 0.02)) - tried[R]) * HtoKJ > 0.5:
                del tried[R]
                R = min(tried, key=tried.get)
            energies.append(tried[R])
            best.append(set_distance(xyz, R))
    return energies, best


def separate_in_solvent():
    """The energy (hartree) of two separate water molecules that are each in the solvent model."""
    if not (_now.data_dir / "water_solvent.json").exists():
        E_water, = solvent_energies([optimized_dimer().water], "water_solvent.out")
        save("water_solvent.json", separate=2 * E_water)
    return load("water_solvent.json").separate


def separate_ions():
    """The energy (hartree) of a hydroxide ion and a hydronium ion that are far apart, at this level of theory.

    Returns .gas, and .solvent with each ion in the solvent model. The shapes are optimized in the gas phase."""
    if not (_now.data_dir / "ions.json").exists():
        gas, ions = 0, []
        for name, atoms in [("hydroxide", "-1 1\nO\nH 1 0.97"),
                            ("hydronium", "1 1\nO\nH 1 0.98\nH 1 0.98 2 112\nH 1 0.98 2 112 3 130")]:
            ph.reset_psi4() # start fresh
            ph.new_output(_now.output_dir / f"{name}.out")
            ion = psi4.geometry(atoms + "\nsymmetry c1\n")
            gas += psi4.optimize(_now.theory, molecule=ion)
            ions.append(ion)
        with in_solvent("ions_solvent.out", area=0.1):
            solvent = sum(psi4.energy(_now.theory, molecule=ion) for ion in ions)
        save("ions.json", gas=gas, solvent=solvent)
    return load("ions.json")


# ------------------------------------------------------------------ pictures

def show_figure(fig, alt):
    """Show a plot with alt as its text: the webbook uses it as the image's alt text."""
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    display({"image/png": base64.b64encode(buf.getvalue()).decode(), "text/plain": alt}, raw=True)


def show_dimers(structures, labels, **options):
    """A viewer with a slider that steps through the structures, with the hydrogen bond as a dashed line.

    options are passed on to ph.show_scan (interval, start, zoom, turn, surfaces ...).
    """
    frames = ph.scan_to_xyz([to_xyz(xyz) for xyz in structures], labels, align=False)
    ph.show_scan(frames, **{"interval": 150, "width": 550, "rotate_only": True, "dashed": (2, 4), **options})


def show_map_on_surface(water, thetas, azimuths, radii, energy, reach, levels, special=None, spot=None,
                        cmap="Blues_r", label="", opacity=0.9, turn=(), zoom=1.3, width=600, height=350):
    """One water molecule inside its surface, which is coloured by a map of energies around its O atom.

    water, thetas, azimuths, radii: the molecule and its surface (see surface_radii).
    energy: a function of two arrays of angles, energy(between, towards). It is used only for angles up to
            reach = (between, towards) on either side of the C2 axis. The rest of the surface is gray.
    levels: energies for the thin contour lines; the first and last are also the ends of the colour scale.
    special: one more energy, drawn as a thick line. spot: a pair of angles to mark with a white ball.
    """
    radius = RectBivariateSpline(thetas, azimuths, radii)
    colours = plt.get_cmap(cmap)

    def point(theta, azimuth, lift=0.0):
        """Points on the surface, turned so that the molecule stands in the plane of the screen with its H's down."""
        azimuth = np.mod(azimuth, 360)
        xyz = directions(theta, azimuth) * (radius(theta, azimuth, grid=False) + lift)[..., None]
        return xyz[..., [2, 1, 0]] * [1, 1, -1]

    def on_map(between, towards, lift=0.0):
        """Points on the surface for pairs of angles on the map."""
        return point(np.hypot(between, towards), np.degrees(np.arctan2(towards, between)), lift)

    def dicts(points):
        return [dict(zip("xyz", p)) for p in np.round(points, 3).tolist()]

    def add_mesh(view, theta, azimuth, colour):
        """Add a sheet of triangles through a table of points on the surface."""
        rows, cols = theta.shape
        i = (np.arange(rows - 1)[:, None] * cols + np.arange(cols - 1)).ravel()
        faces = np.concatenate([np.stack([i, i + 1, i + cols], 1), np.stack([i + 1, i + cols + 1, i + cols], 1)])
        points = point(theta, azimuth)
        # the direction that the surface faces at each point, from the slope along the rows and the columns
        d = 0.5
        a = point(np.clip(theta + d, 0, 180), azimuth) - point(np.clip(theta - d, 0, 180), azimuth)
        t = np.clip(theta, 1, 179)
        b = point(t, azimuth + d) - point(t, azimuth - d)
        normal = np.cross(b, a)
        normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
        normal *= np.sign(np.sum(normal * points, axis=-1, keepdims=True))      # outwards
        view.addCustom({"vertexArr": dicts(points.reshape(-1, 3)), "normalArr": dicts(normal.reshape(-1, 3)),
                        "faceArr": faces.ravel().tolist(), "color": colour, "opacity": opacity})

    view = py3Dmol.view(width=width, height=height)
    view.addModel(to_xyz(water[:, [2, 1, 0]] * [1, 1, -1]), "xyz")
    view.setStyle({"stick": {"radius": 0.05}, "sphere": {"scale": 0.15}})

    # The part of the surface that is on the map, coloured, and the rest of it, gray
    corner = np.degrees(np.arctan2(reach[1], reach[0]))
    azimuth = np.unique(np.concatenate([np.arange(0, 361, 5.0), [corner, 180 - corner, 180 + corner, 360 - corner]]))
    cosine, sine = np.abs(np.cos(np.radians(azimuth))), np.abs(np.sin(np.radians(azimuth)))
    edge = 1 / np.maximum(cosine / reach[0], sine / reach[1])       # the last angle on the map in each direction
    part = np.linspace(0, 1, 31)[:, None]
    theta, a = part * edge, np.broadcast_to(azimuth, (31, len(azimuth)))
    E = energy(theta * np.cos(np.radians(a)), theta * np.sin(np.radians(a)))
    rgb = np.round(255 * colours((E - levels[0]) / (levels[-1] - levels[0]))[..., :3]).astype(int)
    add_mesh(view, theta, a, (rgb @ [65536, 256, 1]).ravel().tolist())
    part = np.linspace(0, 1, 13)[:, None]
    add_mesh(view, edge + part * (180 - edge), np.broadcast_to(azimuth, (13, len(azimuth))), "#b8b8b8")

    # Contour lines, from a flat contour plot that is not shown
    b, t = np.linspace(-reach[0], reach[0], 121), np.linspace(-reach[1], reach[1], 91)
    grid = energy(*np.meshgrid(b, t))
    fig, ax = plt.subplots()
    for level, thick in [(x, 0.006) for x in levels[1:-1]] + ([(special, 0.018)] if special is not None else []):
        for line in ax.contour(b, t, grid, levels=[level]).allsegs[0]:
            line = line[np.unique(np.r_[0:len(line):3, len(line) - 1])]
            view.addCurve({"points": dicts(on_map(*line.T, lift=0.004)), "radius": thick, "color": "black",
                           "smooth": 1})
    plt.close(fig)
    if spot is not None:
        view.addSphere({"center": dicts(on_map(*np.array([spot], float).T, lift=0.03))[0], "radius": 0.07, "color": "white"})

    view.setBackgroundColor("#ffffff")
    view.zoomTo()
    for degrees, axis in turn:
        view.rotate(degrees, axis)
    view.zoom(zoom)
    html = view.write_html()                    # this also sets view.uniqueid
    stops = ", ".join(matplotlib.colors.to_hex(colours(x)) for x in np.linspace(0, 1, 9))
    html += f"""
<div style="width:{width}px; font-family:sans-serif; font-size:13px; display:flex; align-items:center;
     justify-content:center; gap:8px; margin-top:4px;">
  <span>{levels[0]:.0f}</span>
  <span style="width:180px; height:12px; background:linear-gradient(to right, {stops}); border:1px solid #888;"></span>
  <span>{levels[-1]:.0f} {label}</span>
  <span style="width:12px; height:12px; background:#b8b8b8; border:1px solid #888; margin-left:16px;"></span>
  <span>not on the map</span>
</div>""".replace("−", "-") + ph._lock_script(view.uniqueid)         # readers can rotate but not zoom or pan
    display({"text/html": html}, raw=True)
