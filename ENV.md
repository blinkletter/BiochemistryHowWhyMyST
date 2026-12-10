# Local Python environment

The repository has its own Python environment in `.venv/` (not committed). It gives you:

- **Python 3.13**, the version of the current Google Colab runtime (2026.10)
- **`myst`** (mystmd 1.15, the same version the GitHub deploy uses)
- the notebooks' libraries, with **numpy, pandas, matplotlib and plotly pinned to Colab's versions**, plus biopython and py3Dmol
- **Psi4 1.11** for quantum-chemistry calculations, installed with conda from conda-forge because it is not on PyPI
- Jupyter (`ipykernel`, `jupyter_server`) so notebooks can run locally and `myst` can execute them

The list is in `requirements.txt`. Node.js (18 or later) must be installed, because `myst` runs on it.

## Create or update it

```bash
tools/setup-env.sh
```

It uses conda to get Python 3.13 (first time only) and Psi4, then installs `requirements.txt` with pip. Run it again after you edit `requirements.txt`. To start over, delete `.venv/` and run it again.

When Colab moves to a new runtime, check https://research.google.com/colaboratory/runtime-version-faq.html and
https://github.com/googlecolab/backend-info/blob/main/pip-freeze.txt, then update the Python version in `tools/setup-env.sh` and the pins in `requirements.txt`.

## Use it yourself

Activate it in a terminal (it is a conda env stored at a path):

```bash
conda activate ./.venv
```

Then `python`, `pip` and `myst` all come from the env:

```bash
cd webbook-v2
python tools/check.py
myst build --html
myst start
```

Leave it with `conda deactivate`. You don't have to activate it: you can call `.venv/bin/python` and `.venv/bin/myst` directly.

In VS Code or Jupyter, pick the kernel **"Python 3 (BHW .venv)"** or the interpreter `.venv/bin/python`.

## Use it with Claude Code

`CLAUDE.md` tells Claude to use `.venv/bin/python` and `.venv/bin/myst`, so you don't need to do anything. If you start Claude from a terminal where the env is already active (`conda activate ./.venv` and then `claude`), plain `python` and `myst` will also point to it.
