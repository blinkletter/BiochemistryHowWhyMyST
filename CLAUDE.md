# Notes for Claude Code

## Python and MyST

Use the repository's environment in `.venv/` (Python 3.13, matching Google Colab). Don't use the system `python3` (3.9) or a global `myst`:

- Python: `.venv/bin/python` (for example `cd webbook-v2 && ../.venv/bin/python tools/check.py`)
- MyST: `.venv/bin/myst` (for example `cd webbook-v2 && ../.venv/bin/myst build --html`)
- To install packages, add them to `requirements.txt` and run `tools/setup-env.sh`. Don't run `pip install` on its own.

If `.venv/` is missing, run `tools/setup-env.sh`. See `ENV.md`.
