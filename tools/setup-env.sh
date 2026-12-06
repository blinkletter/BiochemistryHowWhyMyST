#!/usr/bin/env bash
# Create (or refresh) the project's Python environment in ./.venv
# Python 3.13 to match Google Colab; packages from requirements.txt.
# Uses conda only to obtain Python 3.13; everything else is pip.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ ! -x .venv/bin/python ]; then
  conda create -y -p ./.venv -c conda-forge --override-channels "python=3.13" pip
fi
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
# Register the kernel so notebooks (kernelspec "python3") find this env
.venv/bin/python -m ipykernel install --sys-prefix --name python3 --display-name "Python 3 (BHW .venv)"
.venv/bin/python --version
.venv/bin/myst --version
