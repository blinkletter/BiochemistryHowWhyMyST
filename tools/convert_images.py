#!/usr/bin/env python3
"""Copy or render the images listed by tex2myst.py into the webbook.
PDFs (and overpic base+overlay pairs) are rendered to PNG; others are copied.
Reads from the LaTeX tree only; writes only inside the webbook."""
import json, shutil, subprocess, sys
from pathlib import Path
latex, web, report = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
tool = Path(__file__).with_name("pdf2png")
jobs = json.loads(report.read_text())["images"]
missing = []
for j in jobs:
    src = latex / j["src"]
    dest = web / j["dest"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not src.exists():
        missing.append(j["src"]); continue
    if src.suffix.lower() == ".pdf" or j["overlay"]:
        cmd = [str(tool), str(src), str(dest)]
        if j["overlay"]:
            cmd.append(str(latex / j["overlay"]))
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            missing.append(j["src"] + ": " + r.stderr.strip())
    else:
        shutil.copyfile(src, dest)
print("done", len(jobs) - len(missing), "of", len(jobs))
for m in missing:
    print("MISSING", m)
