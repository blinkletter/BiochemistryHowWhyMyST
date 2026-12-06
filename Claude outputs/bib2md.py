#!/usr/bin/env python3
"""
bib2md.py - Turn a BibTeX (.bib) file into a Markdown list of full references.

Output style (APA-like, matching the example below):

    Jensen, W. B. (2013). The Historical Origins of Stereochemical Line and
    Wedge Symbolism. *J. Chem. Educ.*, *90*(5), 676–677.
    [10.1021/ed200177u](https://doi.org/10.1021/ed200177u)

Usage:
    python bib2md.py references.bib                  # print to screen
    python bib2md.py references.bib -o refs.md       # write to a file
    python bib2md.py references.bib --numbered       # 1. 2. 3. instead of bullets
    python bib2md.py references.bib --keys jensen2013 smith2020   # only these entries
    python bib2md.py references.bib --order file     # keep .bib order (default: sort by author/year)
    python bib2md.py references.bib --heading "Further reading"

No third-party packages required (Python 3.8+).
"""

import argparse
import re
import sys
import unicodedata
from pathlib import Path

# ----------------------------------------------------------------------------
# BibTeX parsing
# ----------------------------------------------------------------------------

MONTHS = {m: m for m in ["jan", "feb", "mar", "apr", "may", "jun",
                         "jul", "aug", "sep", "oct", "nov", "dec"]}


def _read_braced(text, i):
    """text[i] == '{'. Return (content, index after closing brace)."""
    depth = 0
    start = i + 1
    while i < len(text):
        c = text[i]
        if c == "\\":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[start:i], i + 1
        i += 1
    raise ValueError("Unbalanced braces in .bib file")


def _read_quoted(text, i):
    """text[i] == '"'. Return (content, index after closing quote)."""
    depth = 0
    j = i + 1
    while j < len(text):
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif c == '"' and depth == 0:
            return text[i + 1:j], j + 1
        j += 1
    raise ValueError("Unterminated quoted value in .bib file")


def _parse_value(text, i, strings):
    """Parse a field value (possibly concatenated with #). Return (value, i)."""
    parts = []
    while True:
        while i < len(text) and text[i].isspace():
            i += 1
        c = text[i]
        if c == "{":
            val, i = _read_braced(text, i)
        elif c == '"':
            val, i = _read_quoted(text, i)
        else:
            m = re.match(r"[^\s,#}]+", text[i:])
            token = m.group(0)
            i += len(token)
            low = token.lower()
            val = strings.get(low, MONTHS.get(low, token))
        parts.append(val)
        while i < len(text) and text[i].isspace():
            i += 1
        if i < len(text) and text[i] == "#":
            i += 1
            continue
        return "".join(parts), i


def parse_bib(text):
    """Return a list of entries: dicts with 'ENTRYTYPE', 'ID' and lower-case field names."""
    entries = []
    strings = {}
    i = 0
    while True:
        at = text.find("@", i)
        if at == -1:
            break
        m = re.match(r"@\s*(\w+)\s*([{(])", text[at:])
        if not m:
            i = at + 1
            continue
        etype = m.group(1).lower()
        i = at + m.end()

        if etype in ("comment", "preamble"):
            # Skip the whole block
            _, i = _read_braced(text, at + m.end() - 1) if m.group(2) == "{" else (None, text.find(")", i) + 1)
            continue

        if etype == "string":
            name_m = re.match(r"\s*(\w+)\s*=\s*", text[i:])
            i += name_m.end()
            val, i = _parse_value(text, i, strings)
            strings[name_m.group(1).lower()] = val
            i = text.find("}", i) + 1
            continue

        # Regular entry: key, then fields
        key_m = re.match(r"\s*([^,\s]+)\s*,", text[i:])
        if not key_m:
            continue
        entry = {"ENTRYTYPE": etype, "ID": key_m.group(1)}
        i += key_m.end()
        while True:
            while i < len(text) and text[i] in " \t\r\n,":
                i += 1
            if i >= len(text) or text[i] in "})":
                i += 1
                break
            f_m = re.match(r"([\w\-:.]+)\s*=\s*", text[i:])
            if not f_m:
                # Malformed field; jump to the next entry
                break
            i += f_m.end()
            val, i = _parse_value(text, i, strings)
            entry[f_m.group(1).lower()] = val
        entries.append(entry)
    return entries


# ----------------------------------------------------------------------------
# LaTeX -> plain text / Markdown
# ----------------------------------------------------------------------------

ACCENTS = {
    "'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303",
    "=": "\u0304", ".": "\u0307", "u": "\u0306", "v": "\u030C", "H": "\u030B",
    "c": "\u0327", "k": "\u0328", "r": "\u030A",
}
SYMBOLS = {
    r"\ss": "ß", r"\o": "ø", r"\O": "Ø", r"\ae": "æ", r"\AE": "Æ",
    r"\oe": "œ", r"\OE": "Œ", r"\aa": "å", r"\AA": "Å", r"\l": "ł",
    r"\L": "Ł", r"\i": "ı", r"\j": "ȷ", r"\&": "&", r"\%": "%",
    r"\$": "$", r"\#": "#", r"\_": "_", r"\textendash": "–",
    r"\textemdash": "—", r"\textregistered": "®", r"\texttrademark": "™",
    r"\copyright": "©", r"\textdegree": "°",
}
GREEK = {
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε",
    "zeta": "ζ", "eta": "η", "theta": "θ", "kappa": "κ", "lambda": "λ",
    "mu": "μ", "nu": "ν", "xi": "ξ", "pi": "π", "rho": "ρ", "sigma": "σ",
    "tau": "τ", "phi": "φ", "chi": "χ", "psi": "ψ", "omega": "ω",
    "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ", "Lambda": "Λ", "Pi": "Π",
    "Sigma": "Σ", "Phi": "Φ", "Psi": "Ψ", "Omega": "Ω",
}


def latex_to_text(s):
    """Convert common LaTeX in a field to Unicode/Markdown."""
    if not s:
        return ""
    s = s.replace("\n", " ")

    # Accents like \'{e}, \'e, {\'e}, \c{c}
    def acc(m):
        mark, letter = m.group(1), m.group(2) or m.group(3)
        if letter in (r"\i", r"\j"):
            letter = letter[1]
        return unicodedata.normalize("NFC", letter + ACCENTS[mark])
    s = re.sub(r"""\\(['`^"~=.])\s*(?:\{(\\?[a-zA-Z])\}|(\\?[a-zA-Z]))""", acc, s)
    s = re.sub(r"\\([uvHckr])(?:\{(\\?[a-zA-Z])\}|\s+(\\?[a-zA-Z]))", acc, s)

    # Font commands -> Markdown
    s = re.sub(r"\\(?:textit|emph|textsl)\{([^{}]*)\}", r"*\1*", s)
    s = re.sub(r"\\textbf\{([^{}]*)\}", r"**\1**", s)
    s = re.sub(r"\\textsubscript\{([^{}]*)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"\\textsuperscript\{([^{}]*)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"\\(?:textrm|textsc|textup|textnormal|mbox|text)\{([^{}]*)\}", r"\1", s)
    # mhchem: \ce{H2O} -> {math}`\ce{H2O}` is unsupported in plain lists; keep as text
    s = re.sub(r"\\ce\{([^{}]*)\}", r"\1", s)

    # Inline math: $\alpha$ -> α, $_2$ -> subscript, otherwise keep as MyST math
    def math(m):
        body = m.group(1).strip()
        g = re.fullmatch(r"\\(\w+)", body)
        if g and g.group(1) in GREEK:
            return GREEK[g.group(1)]
        sub = re.fullmatch(r"_\{?([^{}]+)\}?", body)
        if sub:
            return f"<sub>{sub.group(1)}</sub>"
        sup = re.fullmatch(r"\^\{?([^{}]+)\}?", body)
        if sup:
            return f"<sup>{sup.group(1)}</sup>"
        return f"${body}$"
    s = re.sub(r"\$([^$]+)\$", math, s)

    for k in sorted(SYMBOLS, key=len, reverse=True):
        s = re.sub(re.escape(k) + r"(?![a-zA-Z])\s*(\{\})?", SYMBOLS[k], s)

    s = s.replace("---", "—").replace("--", "–").replace("~", "\u00a0")
    s = s.replace("``", "“").replace("''", "”")
    # Remove remaining braces (used for capitalisation protection)
    s = re.sub(r"(?<!\\)[{}]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


# ----------------------------------------------------------------------------
# Names
# ----------------------------------------------------------------------------

def split_names(field):
    """Split an author/editor field on top-level ' and '."""
    names, depth, cur, i = [], 0, "", 0
    while i < len(field):
        c = field[i]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        if depth == 0 and re.match(r"\s+and\s+", field[i:], re.I):
            names.append(cur.strip())
            cur = ""
            i += len(re.match(r"\s+and\s+", field[i:], re.I).group(0))
            continue
        cur += c
        i += 1
    if cur.strip():
        names.append(cur.strip())
    return names


def _initials(first):
    """'William Bryan' -> 'W. B.', 'Jean-Paul' -> 'J.-P.'"""
    out = []
    for part in first.split():
        if part.endswith(".") and len(part) <= 3:
            out.append(part)
            continue
        hyph = [p for p in part.split("-") if p]
        out.append("-".join(p[0] + "." for p in hyph))
    return " ".join(out)


def format_name(raw):
    """Return 'Last, F. M.' (or the name as-is for corporate {Braced} authors)."""
    raw = raw.strip()
    if raw.startswith("{") and raw.endswith("}") and raw.count("{") == 1:
        return latex_to_text(raw)  # corporate author
    if raw.lower() == "others":
        return "et al."
    name = latex_to_text(raw)
    if "," in name:
        parts = [p.strip() for p in name.split(",")]
        last = parts[0]
        first = parts[-1] if len(parts) > 1 else ""
        jr = parts[1] if len(parts) == 3 else ""
    else:
        words = name.split()
        if len(words) == 1:
            return words[0]
        # Keep lower-case particles (van, de, von) with the surname
        idx = len(words) - 1
        while idx > 0 and words[idx - 1][0].islower():
            idx -= 1
        last = " ".join(words[idx:])
        first = " ".join(words[:idx])
        jr = ""
    result = last
    if first:
        result += ", " + _initials(first)
    if jr:
        result += ", " + jr
    return result


def format_names(field, max_names=20):
    names = [format_name(n) for n in split_names(field)]
    names = [n for n in names if n]
    if not names:
        return ""
    if names[-1] == "et al.":
        return ", ".join(names[:-1]) + ", et al."
    if len(names) > max_names:  # APA 7: first 19, …, last
        names = names[:19] + ["…", names[-1]]
        return ", ".join(names)
    if len(names) == 1:
        return names[0]
    if len(names) == 2:
        return f"{names[0]}, & {names[1]}"
    return ", ".join(names[:-1]) + ", & " + names[-1]


# ----------------------------------------------------------------------------
# Reference formatting
# ----------------------------------------------------------------------------

def _end(s):
    """Add a full stop unless the text already ends in punctuation."""
    s = s.strip()
    if not s:
        return s
    return s if s[-1] in ".?!" else s + "."


def _doi_link(entry):
    doi = entry.get("doi", "").strip()
    if doi:
        doi = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", doi)
        doi = latex_to_text(doi).replace("\\", "")
        return f"[{doi}](https://doi.org/{doi})"
    url = entry.get("url", "").strip()
    if url:
        return f"<{url}>"
    return ""


def _pages(entry):
    p = latex_to_text(entry.get("pages", ""))
    return re.sub(r"\s*[-–—]+\s*", "–", p)


def _year(entry):
    y = entry.get("year") or entry.get("date", "")[:4]
    return latex_to_text(y) or "n.d."


def format_entry(e):
    t = e["ENTRYTYPE"]
    authors = format_names(e.get("author", ""))
    editors = format_names(e.get("editor", ""))
    title = latex_to_text(e.get("title", ""))
    year = _year(e)
    link = _doi_link(e)

    who = authors or (f"{editors} (Ed{'s' if ' & ' in editors else ''}.)" if editors else "")
    head = f"{_end(who) if who and not who.endswith('.') else who} ({year})." if who else f"{_end(title)} ({year})."
    # Avoid repeating title if there was no author
    title_part = "" if not who else title

    parts = [head]

    if t == "article":
        journal = latex_to_text(e.get("journal") or e.get("journaltitle", ""))
        if title_part:
            parts.append(_end(title_part))
        src = f"*{journal}*" if journal else ""
        vol = latex_to_text(e.get("volume", ""))
        num = latex_to_text(e.get("number") or e.get("issue", ""))
        if vol:
            src += f", *{vol}*"
            if num:
                src += f"({num})"
        pages = _pages(e)
        if pages:
            src += f", {pages}"
        elif e.get("eid"):
            src += f", {latex_to_text(e['eid'])}"
        if src:
            parts.append(_end(src))

    elif t in ("book", "booklet", "manual", "proceedings", "phdthesis", "mastersthesis", "techreport"):
        if title_part:
            it = f"*{title_part}*"
            extras = []
            if e.get("edition"):
                ed = latex_to_text(e["edition"])
                extras.append(ed if "ed" in ed.lower() else f"{ed} ed.")
            if e.get("volume"):
                extras.append(f"Vol. {latex_to_text(e['volume'])}")
            if extras:
                it += f" ({', '.join(extras)})"
            parts.append(_end(it))
        if t == "phdthesis":
            parts.append(_end(f"[Doctoral dissertation, {latex_to_text(e.get('school', ''))}]".replace(", ]", "]")))
        elif t == "mastersthesis":
            parts.append(_end(f"[Master's thesis, {latex_to_text(e.get('school', ''))}]".replace(", ]", "]")))
        elif t == "techreport":
            num = latex_to_text(e.get("number", ""))
            if num:
                parts.append(f"(Report No. {num}).")
            inst = latex_to_text(e.get("institution", ""))
            if inst:
                parts.append(_end(inst))
        pub = latex_to_text(e.get("publisher") or e.get("organization", ""))
        if pub:
            parts.append(_end(pub))

    elif t in ("incollection", "inbook", "inproceedings", "conference"):
        if title_part:
            parts.append(_end(title_part))
        book = latex_to_text(e.get("booktitle", ""))
        ins = "In "
        if editors and authors:
            ins += f"{editors} (Ed{'s' if ' & ' in editors else ''}.), "
        ins += f"*{book}*" if book else ""
        pages = _pages(e)
        if pages:
            ins += f" (pp. {pages})"
        if ins.strip() != "In":
            parts.append(_end(ins))
        pub = latex_to_text(e.get("publisher") or e.get("organization", ""))
        if pub:
            parts.append(_end(pub))

    else:  # misc, online, unpublished, etc.
        if title_part:
            parts.append(_end(f"*{title_part}*"))
        for f in ("howpublished", "publisher", "organization", "institution", "note"):
            v = e.get(f, "")
            if v and not v.strip().startswith("\\url"):
                parts.append(_end(latex_to_text(v)))
                break

    if link:
        parts.append(link)
    return " ".join(p for p in parts if p).replace("..", ".")


def sort_key(e):
    first = split_names(e.get("author") or e.get("editor") or e.get("title", ""))
    raw = first[0].strip() if first else ""
    name = latex_to_text(raw)
    if raw.startswith("{") and raw.endswith("}"):
        last = name  # corporate author: sort by the full name
    else:
        last = name.split(",")[0] if "," in name else (name.split()[-1] if name.split() else "")
    last = unicodedata.normalize("NFKD", last).encode("ascii", "ignore").decode().lower()
    return (last, _year(e), latex_to_text(e.get("title", "")).lower())


# ----------------------------------------------------------------------------
# Command line
# ----------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description="Convert a .bib file into a Markdown list of full references.")
    ap.add_argument("bibfile", help="path to the .bib file")
    ap.add_argument("-o", "--output", help="write Markdown to this file (default: print to screen)")
    ap.add_argument("--keys", nargs="+", help="only include these citation keys (kept in the order given)")
    ap.add_argument("--order", choices=["author", "file"], default="author",
                    help="sort by author/year (default) or keep the order of the .bib file")
    ap.add_argument("--numbered", action="store_true", help="numbered list instead of bullets")
    ap.add_argument("--heading", help="add a Markdown heading above the list, e.g. 'References'")
    args = ap.parse_args()

    text = Path(args.bibfile).read_text(encoding="utf-8")
    entries = parse_bib(text)

    if args.keys:
        by_key = {e["ID"]: e for e in entries}
        missing = [k for k in args.keys if k not in by_key]
        if missing:
            print(f"Warning: keys not found: {', '.join(missing)}", file=sys.stderr)
        entries = [by_key[k] for k in args.keys if k in by_key]
    elif args.order == "author":
        entries.sort(key=sort_key)

    lines = []
    if args.heading:
        lines += [f"## {args.heading}", ""]
    for n, e in enumerate(entries, 1):
        bullet = f"{n}." if args.numbered else "-"
        lines.append(f"{bullet} {format_entry(e)}")
    out = "\n".join(lines) + "\n"

    if args.output:
        Path(args.output).write_text(out, encoding="utf-8")
        print(f"Wrote {len(entries)} references to {args.output}", file=sys.stderr)
    else:
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
