#!/usr/bin/env python3
"""Check that every word of prose in the LaTeX source appears in the MyST page
the same number of times (order can differ: margin notes and footnotes move)."""
import re, sys, collections
from pathlib import Path
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2]]
import importlib.util
spec = importlib.util.spec_from_file_location("t", Path(__file__).with_name("tex2myst.py"))
LATEX, WEB = Path(sys.argv[1]), Path(sys.argv[2])
src = open(Path(__file__).with_name("tex2myst.py")).read()
ns = {}
exec(src.split("# ------------------------------------------------------------------ main ---")[0].replace("LATEX = Path(sys.argv[1])", "LATEX=None").replace("OUT = Path(sys.argv[2])", "OUT=None"), ns)

def words(t):
    return collections.Counter(w.lower() for w in re.findall(r"[A-Za-zÀ-ÿ]{3,}", t))

macros = {}
texts = {}
for tex, outdir, name in ns["FILES"]:
    t = ns["strip_comments"]((LATEX / tex).read_text())
    while True:
        m = re.search(r"\\newcommand\{?\\([a-zA-Z]+)\}?", t)
        if not m: break
        _, k = ns["read_opt"](t, m.end()); body, k = ns["read_arg"](t, k)
        macros[m.group(1)] = body; t = t[:m.start()] + t[k:]
    texts[tex] = (t, WEB / outdir / name)
for tex, (t, md) in texts.items():
    for _ in range(3):
        for k, v in macros.items():
            t = re.sub(r"\\%s(?![a-zA-Z])" % k, lambda m: v, t)
    t = re.sub(r"\\(label|ref|vref|autoref|index|includegraphics|vspace|hspace|url|begin|end|hypertarget|setlength|newcommand)\*?(\[[^\]]*\])*\{[^}]*\}", " ", t)
    t = re.sub(r"\\href\{[^}]*\}", " ", t)
    t = re.sub(r"\\(caption|sidenote|marginnote)(\[[^\]]*\])*", " ", t)
    t = re.sub(r"\$[^$]*\$", " ", t)   # math
    t = re.sub(r"\\(begin|end)\{[^}]*\}(\[[^\]]*\])?(\{[^}]*\})?", " ", t)
    t = re.sub(r"\\(ce|qty|num|unit)\{[^}]*\}(\{[^}]*\})?", " ", t)
    t = re.sub(r"\\[a-zA-Z]+", " ", t)
    m = md.read_text()
    m = re.sub(r"(?s)^---.*?---", " ", m)
    m = re.sub(r"(?m)^:[a-z_]+:.*$", " ", m)          # directive options
    m = re.sub(r"(?m)^[`:]{3,}\{?[a-z]*\}?.*$", " ", m)  # fences
    m = re.sub(r"\]\([^)]*\)", "] ", m)                 # link targets
    m = re.sub(r"\]\(<[^>]*>\)", "] ", m)
    m = re.sub(r"<https?://[^>]*>", " ", m)
    m = re.sub(r"\$[^$]*\$", " ", m)
    m = re.sub(r"\{(sc|sub|sup|chem)\}", " ", m)
    m = re.sub(r"\[\^[^\]]*\]:?", " ", m)
    m = re.sub(r"\((sec|subsec|ch|fig|eq)[^)]*\)=", " ", m)
    m = re.sub(r"\\[a-zA-Z]+", " ", m)
    wt, wm = words(t), words(m)
    missing = {w: c - wm[w] for w, c in wt.items() if c > wm[w]}
    extra = {w: c - wt[w] for w, c in wm.items() if c > wt[w]}
    print("==", tex, "words:", sum(wt.values()), "->", sum(wm.values()))
    print("   missing in MyST:", dict(sorted(missing.items(), key=lambda x: -x[1])[:40]))
    print("   extra in MyST:  ", dict(sorted(extra.items(), key=lambda x: -x[1])[:40]))
