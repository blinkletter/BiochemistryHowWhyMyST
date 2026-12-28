#!/usr/bin/env python3
"""Check the webbook-v2 sources for the house rules in STRUCTURE.md.

    python3 tools/check.py          (from webbook-v2/)

Errors (exit status 1) break the book or its conventions; warnings are
reminders. Needs only the Python standard library.
"""
import functools
import json
import re
import sys
from pathlib import Path

# Cell outputs that count as a figure: static images and interactive Plotly plots.
FIGURE_MIMETYPES = ("image/png", "image/svg+xml", "application/vnd.plotly.v1+json")

ROOT = Path(__file__).resolve().parent.parent
errors, warnings = [], []


def err(where, msg):
    errors.append(f"{where}: {msg}")


def warn(where, msg):
    warnings.append(f"{where}: {msg}")


# ---- myst.yml: toc files and bibliography files (simple line parsing) -----
cfg = (ROOT / "myst.yml").read_text()
toc_files = re.findall(r"^\s*-?\s*file:\s*(\S+)", cfg, re.M)
bib_files = re.findall(r"^\s*-\s*(\S+\.bib)\b", cfg, re.M)

for f in toc_files:
    if not (ROOT / f).is_file():
        err("myst.yml", f"toc entry {f} does not exist")

# ---- bibliography: keys, duplicates ---------------------------------------
bib_keys = {}
for b in bib_files:
    path = (ROOT / b).resolve()
    if not path.is_file():
        err("myst.yml", f"bibliography file {b} does not exist")
        continue
    for key in re.findall(r"^@\w+\s*\{\s*([^,\s]+)\s*,", path.read_text(), re.M):
        if key in bib_keys:
            err(b, f"key {key} is also in {bib_keys[key]}")
        bib_keys[key] = b

# ---- pages ----------------------------------------------------------------
# Cached, so a page read twice (here and in the numbering check below) reports
# its notebook problems once.
@functools.cache
def page_source(path):
    """The MyST text of a page. For a notebook: its markdown cells in order, with
    each code cell's `#| label:` turned into a label line (line numbers then
    count lines of that text, not of the .ipynb file)."""
    if path.suffix != ".ipynb":
        return path.read_text()
    parts = []
    for cell in json.loads(path.read_text())["cells"]:
        src = "".join(cell["source"])
        if cell["cell_type"] == "markdown":
            parts.append(src)
        elif cell["cell_type"] == "code":
            m = re.search(r"^#\|\s*label:\s*(\S+)", src, re.M)
            if m:
                parts.append(f"({m.group(1)})=")
            if re.search(r"^#\|\s*(fig-cap|caption):", src, re.M):
                alts = [o.get("data", {}).get("text/plain") for o in cell.get("outputs", [])
                        if any(k in o.get("data", {}) for k in FIGURE_MIMETYPES)]
                if not alts:
                    warn(path.relative_to(ROOT), f"figure cell {m and m.group(1)} has no stored image output (run the notebook)")
                elif any("".join(a or "").startswith("<Figure") for a in alts):
                    err(path.relative_to(ROOT), f"figure cell {m and m.group(1)}: no alt text (display the plot with a text/plain ALT, see the figure cells in chapters/molecules/notebooks/bonds-electronegativity.ipynb)")
    return "\n\n".join(parts) + "\n"


pages = sorted(p for d in ("chapters", "appendix", "authoring") for ext in ("*.md", "*.ipynb")
               for p in (ROOT / d).rglob(ext) if ".ipynb_checkpoints" not in p.parts)
toc_set = {str((ROOT / f).resolve()) for f in toc_files}
labels = {}

FORBIDDEN = [
    (r"\[\^[^\]]+\]", "footnote: put the note in an aside admonition instead"),
    (r"\{(margin|aside|sidebar)\}", "margin material: use an admonition (bhw-aside, bhw-right) instead"),
    (r"\{epigraph\}", "epigraph is exported to the PDF as a floating figure: use a > blockquote"),
    (r"\{bibliography\}", "no reference list on the page: citations stay inline"),
]

def blank(s):
    """s with every character but newlines turned into a space, so the text
    around it keeps its positions and line numbers."""
    return re.sub(r"[^\n]", " ", s)


def blank_code(text):
    """text with plain code blocks blanked out. A fence opens with ``` or ~~~
    and closes with a line of the same character, at least as long. A fence
    followed by {name} is a directive (```{math}), whose content is MyST, so
    only the fence lines of a directive are kept, not blanked."""
    out, fence, is_code = [], None, False
    for line in text.split("\n"):
        m = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if fence is None:
            if m:
                fence, is_code = m.group(1), not m.group(2).lstrip().startswith("{")
                out.append(blank(line) if is_code else line)
                continue
            out.append(line)
        else:
            closes = m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip()
            out.append(blank(line) if is_code else line)
            if closes:
                fence = None
    return "\n".join(out)


for page in pages:
    rel = page.relative_to(ROOT)
    if str(page.resolve()) not in toc_set:
        # not built, so its problems don't matter (old copies, drafts)
        warn(rel, "not in the toc in myst.yml (it will not be built)")
        continue
    raw = page_source(page)
    # HTML comments are not shown, so labels, figures and footnotes in them don't count
    text = re.sub(r"<!--.*?-->", lambda m: blank(m.group(0)), raw, flags=re.S)

    fm = re.match(r"^---\n.*?\n---\n", text, re.S)
    body = text[fm.end():] if fm else text
    code_free = blank(fm.group(0)) + blank_code(body) if fm else blank_code(text)  # skip frontmatter and code blocks
    # and inline code (not roles); keep the backticks, which a {role}`...` may need
    code_free = re.sub(r"(?<![}`])`([^`\n]+)`", lambda m: "`" + blank(m.group(1)) + "`", code_free)
    for pat, msg in FORBIDDEN:
        for m in re.finditer(pat, code_free):
            line = code_free.count("\n", 0, m.start()) + 1
            err(f"{rel}:{line}", msg)

    # labels: (label)= targets and :label: options, unique across the book
    for m in re.finditer(r"^\((?P<a>[^)\s]+)\)=$|^:label:\s*(?P<b>\S+)|^label:\s*(?P<c>\S+)", text, re.M):
        lab = m.group("a") or m.group("b") or m.group("c")
        line = text[: m.start()].count("\n") + 1
        if lab in labels:
            err(f"{rel}:{line}", f"label {lab} already used at {labels[lab]}")
        labels[lab] = f"{rel}:{line}"
        if ":" in lab or lab != lab.lower():
            warn(f"{rel}:{line}", f"label {lab}: use lowercase and hyphens (type-chapter-name)")

    # figures need a label and alt text
    for m in re.finditer(r"^(:{3,})\{figure\}[^\n]*\n((?::[^\n]*\n)*)", text, re.M):
        opts = m.group(2)
        line = text[: m.start()].count("\n") + 1
        if ":alt:" not in opts and m.group(1) == ":::":
            err(f"{rel}:{line}", "figure without :alt:")
        if ":label:" not in opts:
            err(f"{rel}:{line}", "figure without :label: (it cannot be referred to)")
    # a figure inside a figure (sub-figures); a figure around an {embed} is fine
    for m in re.finditer(r"^(:{4,})\{figure\}(.*?)^\1[ \t]*$", text, re.M | re.S):
        if "{figure}" in m.group(2):
            warn(rel, "nested sub-figures break the PDF export: make one image with panels")
            break

    # right-half boxes must sit inside a bhw-wrap div
    for m in re.finditer(r"^:class:[^\n]*\bbhw-right\b", text, re.M):
        before = text[: m.start()]
        div = before.rfind("{div}")
        if div == -1 or "bhw-wrap" not in before[div:] or before[div:].count("\n::::\n") > 0:
            line = before.count("\n") + 1
            warn(f"{rel}:{line}", "bhw-right box not inside a {div} with class bhw-wrap: text will not flow around it")

    # citations must resolve
    for m in re.finditer(r"(?<![\w`])@([A-Za-z][\w:-]*[A-Za-z0-9])", code_free):
        key = m.group(1)
        if key in bib_keys or re.match(r"(fig|tab|eq|sec|ch)-", key):
            continue
        line = code_free.count("\n", 0, m.start()) + 1
        err(f"{rel}:{line}", f"citation key {key} is in none of the .bib files in myst.yml")
    for m in re.finditer(r"\{cite(?::\w+)?\}`([^`]+)`", code_free):
        for k in re.split(r"[,;]\s*", m.group(1)):
            if k not in bib_keys:
                line = code_free.count("\n", 0, m.start()) + 1
                err(f"{rel}:{line}", f"citation key {k} is in none of the .bib files in myst.yml")

    # TODOs are counted in the raw text: notes in HTML comments are often TODOs
    raw_body = raw[fm.end():] if fm else raw
    if "TODO" in raw_body:
        warn(rel, f"{raw_body.count('TODO')} TODO(s)")

# ---- numbering: one chapter prefix per folder, reset once per chapter ------
# The toc order decides which page is the landing page: the first page of a
# folder must reset the counters (start: 1), later pages must not.
# A chapter's notebooks/ folder, and any folder inside it, belongs to the chapter,
# not a chapter of its own.
toc_pages = [ROOT / f for f in toc_files if f.startswith(("chapters/", "appendix/"))]
folders = {}
for p in toc_pages:
    chapter = next((f.parent for f in p.parents if f.name == "notebooks"), p.parent)
    folders.setdefault(chapter, []).append(p)
for folder, plist in folders.items():
    prefixes = {}
    for i, p in enumerate(plist):
        if not p.is_file():
            continue
        fm = re.match(r"^---\n(.*?)\n---\n", page_source(p), re.S)
        fm = fm.group(1) if fm else ""
        rel = p.relative_to(ROOT)
        for kind in ("figure", "table", "equation"):
            m = re.search(rf"^  {kind}:\n((?:    .*\n)+)", fm + "\n", re.M)
            if not m:
                err(rel, f"no numbering.{kind} in the frontmatter (see _templates/)")
                continue
            enum = re.search(r'enumerator:\s*"?([^"\n]+)"?', m.group(1))
            prefixes.setdefault(enum.group(1) if enum else None, []).append(str(rel))
            has_start = "start: 1" in m.group(1)
            if i == 0 and not has_start:
                err(rel, f"first page of the chapter: numbering.{kind} needs start: 1")
            if i > 0 and has_start:
                err(rel, f"not the first page of the chapter: remove start: 1 from numbering.{kind}")
    if len(prefixes) > 1:
        err(folder.relative_to(ROOT), f"pages use different enumerators {sorted(map(str, prefixes))}")

# ---- report ---------------------------------------------------------------
for w in warnings:
    print("warning:", w)
for e in errors:
    print("ERROR:  ", e)
print(f"\n{len(pages)} pages, {len(labels)} labels, {len(bib_keys)} bib entries: "
      f"{len(errors)} error(s), {len(warnings)} warning(s)")
sys.exit(1 if errors else 0)
