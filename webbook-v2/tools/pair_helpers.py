"""Pairs of molecules held together by hydrogen bonds (chapters/water/notebooks/hydrogen-bond-pairs.ipynb).

Usage:
    import water_dimer_helpers as wd
    import pair_helpers as pairs
    wd.settings("MP2/aug-cc-pVDZ", "MP2-augccpVDZ", exp_name="Pairs")     # once, before anything else
    result = pairs.calculate("water-ammonia")

The settings, the saved results and the solvent model are the ones in water_dimer_helpers.
Every pair saves its results in Psi4data/<theory_name>/Pairs/<name>.json.
"""

from types import SimpleNamespace

import numpy as np
import psi4

import psi4_helpers as ph
import water_dimer_helpers as wd


def _way(degrees):
    """The direction at this many degrees from x, in the xy plane."""
    return np.array([np.cos(np.radians(degrees)), np.sin(np.radians(degrees)), 0])


# ------------------------------------------------------------------ rough structures to start from
# Each molecule: its charge, its atoms and their coordinates (Å). Psi4 optimizes them all.

_t = 0.629                                          # methane: H at the corners of a cube
MOLECULES = {
    "water": (0, "O H H", [[0, 0, 0], [0.757, -0.586, 0], [-0.757, -0.586, 0]]),
    "ammonia": (0, "N H H H", [[0, 0, 0], *[[0.94 * np.cos(a), 0.94 * np.sin(a), -0.38] for a in np.radians([0, 120, 240])]]),
    "methane": (0, "C H H H H", [[0, 0, 0], [_t, _t, _t], [_t, -_t, -_t], [-_t, _t, -_t], [-_t, -_t, _t]]),
    # Flat, with C at the center and C=O along x. The last two H's are on N: near the O, then away from it
    "formamide": (0, "C O N H H H", [[0, 0, 0], 1.22 * _way(0), 1.36 * _way(125), 1.10 * _way(-122),
                                     1.36 * _way(125) + 1.01 * _way(65), 1.36 * _way(125) + 1.01 * _way(185)]),
    "acetate": (-1, "C O O C H H H", [[0, 0, 0], 1.26 * _way(64), 1.26 * _way(-64), [-1.54, 0, 0],
                                      [-1.92, 1.03, 0], [-1.92, -0.51, 0.89], [-1.92, -0.51, -0.89]]),
    "methylammonium": (1, "N C H H H H H H", [[0, 0, 0], [0, 0, 1.50],
                                              *[[0.96 * np.cos(a), 0.96 * np.sin(a), -0.36] for a in np.radians([0, 120, 240])],
                                              *[[1.03 * np.cos(a), 1.03 * np.sin(a), 1.86] for a in np.radians([60, 180, 300])]]),
}

# How each molecule faces its partner: (molecule, atom that faces, direction it faces, a direction to line up with the partner's).
# Atoms are counted from 0. The donor comes first. The number is the distance (Å) between the two atoms that face each other.
_LONE = [0, 0.577, 0.816]                           # a lone pair of water
_WATER_DONOR = ("water", 0, [0.757, -0.586, 0], [-0.757, -0.586, 0])
PAIRS = {
    "methane-methane": (("methane", 0, [-1, -1, -1], [1, -1, 0]), ("methane", 0, [-1, -1, -1], [-1, 1, 0]), 3.7),
    "methane-water": (("methane", 0, [1, 1, 1], [1, -1, 0]), ("water", 0, _LONE, [0, 1, 0]), 3.5),
    "water-methane": (_WATER_DONOR, ("methane", 0, [-1, -1, -1], [1, -1, 0]), 3.5),
    "water-water": (_WATER_DONOR, ("water", 0, _LONE, [0, 1, 0]), 2.92),
    "water-ammonia": (_WATER_DONOR, ("ammonia", 0, [0, 0, 1], [-1, 0, 0]), 2.95),
    "ammonia-water": (("ammonia", 0, [0.94, 0, -0.38], [0, 0, 1]), ("water", 0, _LONE, [0, 1, 0]), 3.2),
    "water-formamide": (_WATER_DONOR, ("formamide", 1, _way(-60), _way(30)), 2.85),
    "formamide-water": (("formamide", 2, _way(185), [0, 0, 1]), ("water", 0, _LONE, [1, 0, 0]), 2.95),
    "formamide-formamide": (("formamide", 2, _way(185), [0, 0, 1]), ("formamide", 1, _way(-60), [0, 0, 1]), 2.9),
    "methylammonium-water": (("methylammonium", 0, [0.96, 0, -0.36], [0, 0, 1]), ("water", 0, [0, 1, 0], [1, 0, 0]), 2.75),
    "water-acetate": (("water", 0, [0, -1, 0], [1, 0, 0]), ("acetate", 0, [1, 0, 0], [0, 1, 0]), 3.2),
}

# These two do not converge with the settings that work for the others, so they start with different ones (see _optimize)
LOOSE = [["formamide", "water"], ["formamide", "formamide"]]


# ------------------------------------------------------------------ building

def _axes(forward, up):
    """Three perpendicular directions: forward, the part of up that is perpendicular to it, and the third."""
    f = wd.unit(np.array(forward, float))
    u = np.array(up, float)
    u = wd.unit(u - np.dot(u, f) * f)
    return np.array([f, u, np.cross(f, u)])


def start(name):
    """Rough coordinates (Å) of a pair, with the donor first."""
    (donor, i, faces, lines_up), (acceptor, j, faces2, lines_up2), apart = PAIRS[name]
    xyz, xyz2 = np.array(MOLECULES[donor][2], float), np.array(MOLECULES[acceptor][2], float)
    # The acceptor faces +x. The donor faces -x, but 5° off: the optimizer cannot use an angle of exactly 180°
    xyz2 = (xyz2 - xyz2[j]) @ _axes(faces2, lines_up2).T
    t = np.radians(5)
    back = _axes([-np.cos(t), np.sin(t), 0], [0, 1, 0])
    xyz = (xyz - xyz[i]) @ _axes(faces, lines_up).T @ back + [apart, 0, 0]
    return np.vstack([xyz, xyz2])


def to_molecule(names, xyz):
    """A Psi4 molecule made of these molecules, one after another, at these coordinates (Å)."""
    parts, first = [], 0
    for name in names:
        charge, symbols, _ = MOLECULES[name]
        symbols = symbols.split()
        atoms = [f"{s} {x:.10f} {y:.10f} {z:.10f}" for s, (x, y, z) in zip(symbols, xyz[first:])]
        parts.append("\n".join([f"{charge} 1", *atoms]))
        first += len(symbols)
    return psi4.geometry("\n--\n".join(parts) + "\nsymmetry c1\n")


# ------------------------------------------------------------------ calculations

def _optimize(names, xyz, filename):
    """Optimize in the gas phase. Returns the energy (hartree) and the coordinates (Å).

    No single setting of the optimizer works for every pair, so if one fails, the next one is tried."""
    ways = [{"frag_mode": "single", "geom_maxiter": 200, "g_convergence": "gau"},
            {"frag_mode": "multi", "geom_maxiter": 100},                                    # two separate pieces
            {"frag_mode": "single", "geom_maxiter": 200, "opt_coordinates": "cartesian"}]
    if names in LOOSE:
        ways = [ways[1], ways[2], ways[0]]
    for way in ways:
        ph.reset_psi4() # start fresh
        ph.new_output(wd.output_dir() / filename)
        psi4.set_options(way)
        mol = to_molecule(names, xyz)
        try:
            return psi4.optimize(wd.theory(), molecule=mol), wd.coordinates(mol)
        except Exception as error:                  # the optimizer has several kinds of error
            problem = error
            print(f"{' + '.join(names)}: the optimization failed ({type(error).__name__}). Trying another way.")
    raise problem


def _in_solvent(names, xyz, filename, area=0.2):
    """The energy (hartree) in the solvent model, with nothing optimized."""
    with wd.in_solvent(filename, area):
        return psi4.energy(wd.theory(), molecule=to_molecule(names, xyz))


def molecule(name):
    """One molecule by itself: optimized in the gas phase, and then its energy in the solvent model."""
    filename = f"molecule_{name}.json"
    if not wd.exists(filename):
        energy, xyz = _optimize([name], np.array(MOLECULES[name][2], float), f"molecule_{name}.out")
        wet = _in_solvent([name], xyz, f"molecule_{name}_solvent.out")
        wd.save(filename, structure=xyz, energy=energy, energy_solvent=wet)
    return wd.load(filename)


def calculate(name):
    """Optimize a pair in the gas phase, and find how strongly it is held together there and in the solvent model.

    Returns .structure (Å) and energies in hartree: .energy and .energy_solvent for the pair, .separate and
    .separate_solvent for the two molecules on their own, and .borrowed, the basis set superposition error.
    That error comes from the calculation: in a pair, each molecule borrows the functions that describe its
    partner's electrons, and its energy goes down a little for no physical reason. It is found by giving each
    molecule its partner's functions without the partner (the counterpoise method).
    """
    filename = f"{name}.json"
    names = [PAIRS[name][0][0], PAIRS[name][1][0]]
    if not wd.saved(filename):
        energy, xyz = _optimize(names, start(name), f"{name}.out")
        mol = to_molecule(names, xyz)
        ph.reset_psi4()
        ph.new_output(wd.output_dir() / f"{name}_borrowed.out")
        borrowed = 0
        for one, other in ((1, 2), (2, 1)):
            alone = psi4.energy(wd.theory(), molecule=mol.extract_subsets(one))
            helped = psi4.energy(wd.theory(), molecule=mol.extract_subsets(one, other))
            borrowed += alone - helped
        wet = _in_solvent(names, xyz, f"{name}_solvent.out")
        single = [molecule(n) for n in names]
        wd.save(filename, structure=xyz, energy=energy, energy_solvent=wet, borrowed=borrowed,
                separate=sum(m.energy for m in single), separate_solvent=sum(m.energy_solvent for m in single))
    result = wd.load(filename)
    result.name, result.molecules = name, names
    result.symbols = " ".join(MOLECULES[n][1] for n in names).split()
    result.size = len(MOLECULES[names[0]][1].split())           # number of atoms in the donor
    contacts = hydrogen_bonds(result)
    if contacts and all(h > result.size for _, h, _ in contacts):
        print(f"Warning: {name} turned around, so that the {names[1]} is now the donor.")
    # Energies in kJ/mol, relative to the two separate molecules and corrected for what was borrowed
    fix = result.borrowed * wd.HtoKJ
    result.uncorrected = (result.energy - result.separate) * wd.HtoKJ
    result.gas = result.uncorrected + fix
    result.water = (result.energy_solvent - result.separate_solvent) * wd.HtoKJ + fix
    return result


def hydrogen_bonds(result, longest=2.6):
    """The short contacts (H to O, N or C) between the two molecules, as (X, H, acceptor) atom numbers from 1.

    H is bonded to X. For each H, only the nearest O or N of the other molecule counts, or C if there is neither."""
    xyz, symbols, size = result.structure, np.array(result.symbols), result.size
    side = np.arange(len(symbols)) >= size
    found = []
    for h in np.flatnonzero(symbols == "H"):
        own = [i for i in np.flatnonzero((side == side[h]) & (symbols != "H"))]
        x = min(own, key=lambda i: np.linalg.norm(xyz[i] - xyz[h]))
        partners = np.flatnonzero((side != side[h]) & np.isin(symbols, ["O", "N"]))
        if len(partners) == 0:
            partners = np.flatnonzero((side != side[h]) & (symbols == "C"))
        a = min(partners, key=lambda i: np.linalg.norm(xyz[i] - xyz[h]))
        if np.linalg.norm(xyz[a] - xyz[h]) < longest:
            found.append((int(x) + 1, int(h) + 1, int(a) + 1))
    return found


# ------------------------------------------------------------------ pictures

def lay_flat(result):
    """The structure turned so that the donor is on the left, the acceptor is on the right, and both are as flat as possible."""
    donor, acceptor, _ = PAIRS[result.name]
    first, second = donor[1], result.size + acceptor[1]         # the two atoms that face each other
    xyz = result.structure - (result.structure[first] + result.structure[second]) / 2
    x = wd.unit(xyz[second] - xyz[first])
    rest = xyz - np.outer(xyz @ x, x)                           # what is left after removing the x direction
    normal = np.linalg.svd(rest)[2][1]                          # the thinner of the two directions that are left
    normal = wd.unit(normal - np.dot(normal, x) * x)
    return xyz @ np.column_stack([x, np.cross(normal, x), normal])


def show_pairs(results, titles, columns=3, size=200, height=170):
    """A grid of models, one for each pair, with every hydrogen bond (or closest contact) as a dashed line."""
    import py3Dmol
    rows = -(-len(results) // columns)
    view = py3Dmol.view(width=columns * size, height=rows * height, viewergrid=(rows, columns), linked=False)
    for k, (result, title) in enumerate(zip(results, titles)):
        panel, xyz = divmod(k, columns), lay_flat(result)
        lines = [f"{s} {x:.5f} {y:.5f} {z:.5f}" for s, (x, y, z) in zip(result.symbols, xyz)]
        view.addModel("\n".join([str(len(lines)), "", *lines]), "xyz", viewer=panel)
        view.setStyle({"stick": {"radius": 0.05}, "sphere": {"scale": 0.15}}, viewer=panel)
        for _, h, a in hydrogen_bonds(result):
            start_at, end_at = (dict(zip("xyz", map(float, xyz[i - 1]))) for i in (h, a))
            view.addCylinder({"start": start_at, "end": end_at, "radius": 0.02, "color": "gray", "dashed": True}, viewer=panel)
        view.addLabel(title, {"position": {"x": size / 2, "y": 4, "z": 0}, "useScreen": True, "alignment": "topCenter", "fontSize": 12,
                              "fontColor": "black", "showBackground": False}, viewer=panel)
        view.zoomTo(viewer=panel)
        view.zoom(1.1, viewer=panel)
    view.setBackgroundColor("#ffffff")
    ph.rotate_only(view)
