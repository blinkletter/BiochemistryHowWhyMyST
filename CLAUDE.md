# Notes for Claude Code

## Python and MyST

Use the repository's environment in `.venv/` (Python 3.13, matching Google Colab). Don't use the system `python3` (3.9) or a global `myst`:

- Python: `.venv/bin/python` (for example `cd webbook-v2 && ../.venv/bin/python tools/check.py`)
- MyST: `.venv/bin/myst` (for example `cd webbook-v2 && ../.venv/bin/myst build --html`)
- To install packages, add them to `requirements.txt` and run `tools/setup-env.sh`. Don't run `pip install` on its own.

If `.venv/` is missing, run `tools/setup-env.sh`. See `ENV.md`.

## Psi4 calculations

Never use more than four processor cores for Psi4 calculations. This is the total for everything that is running at the same time: one calculation with 4 threads, or up to four calculations with 1 thread each (`psi4.set_num_threads(1)` and `OMP_NUM_THREADS=1`). It applies to notebooks, helper files and scratch scripts.

## Where notebooks and their files go

A chapter's Jupyter notebooks (`.ipynb`) go in a `notebooks/` folder inside the chapter folder, for example `webbook-v2/chapters/frontmatter/notebooks/frontmatter-trypsin.ipynb`. The chapter's `.md` pages stay in the chapter folder itself.

Files go with whatever uses them:

- **Used by a notebook** (data files, images in its markdown cells, images it saves, Psi4 output): in a folder inside `notebooks/`, for example `notebooks/data/elements/` and `notebooks/images/elements/`.
- **Used directly by the chapter's `.md` pages**: in a folder in the chapter folder, for example `chapters/molecules/images/`.
- **Used by both**: keep it with the `.md` pages, and have the notebook reach it with `../`.

When you add or move a notebook:

- Use the `notebooks/` path in the toc in `webbook-v2/myst.yml` and in the notebook's Colab link (`.../blob/main/webbook-v2/chapters/<chapter>/notebooks/<name>.ipynb`). A notebook that downloads its data from GitHub when run in Colab needs the `notebooks/` path in that address too.
- The notebook's own files are next to it (`data/...`, `images/...`). The book's styles are three levels up: `../../../styles/`.
- Link to a notebook's figures and sections by label (`{embed} #label`, `[](#label)`), not by file path, so the links keep working if the file moves.

`webbook-v2/STRUCTURE.md` (§11, item 9) gives the same rule.
