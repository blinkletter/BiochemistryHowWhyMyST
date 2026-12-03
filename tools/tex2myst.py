#!/usr/bin/env python3
"""Convert the Biochemistry: How & Why LaTeX (tufte-book) source to MyST Markdown.

Reads the LaTeX tree (never writes to it) and writes Markdown pages plus an
image job list into the webbook repo. Markup is translated; the author's prose
is carried over unchanged.

Usage: python3 tex2myst.py <latex-root> <webbook-root>
"""
import json
import re
import sys
from pathlib import Path

LATEX = Path(sys.argv[1])
OUT = Path(sys.argv[2])

# (source .tex, output folder in the webbook, output file name)
FILES = [
    ("chapters/01-Introduction.tex", "chapters/01-introduction", "introduction.md"),
    ("chapters/02-Foundations.tex", "chapters/02-foundations", "foundations.md"),
    ("chapters/03-AtomToMolecules.tex", "chapters/03-atoms-to-molecules", "atoms-to-molecules.md"),
    ("chapters/04-Water.tex", "chapters/04-water", "water.md"),
    ("appendix/tools/tools.tex", "appendix/tools", "tools.md"),
]

IMAGES_WEBBOOK = "https://blinkletter.github.io/BiochemistryHowWhyImages/"

report = {"unknown": {}, "unresolved_refs": [], "arrows_removed": 0, "images": [],
          "alt_drafts": [], "dropped_labels": [], "index_entries": 0, "notes": []}

# ----------------------------------------------------------------- helpers --

def strip_comments(s):
    """Remove LaTeX comments. A '%' also swallows the newline and the leading
    blanks of the next line, as TeX does."""
    return re.sub(r"(?<!\\)%[^\n]*\n[ \t]*", "", s)


def match_brace(s, i):
    """s[i] == '{'; return index just past the matching '}'."""
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    raise ValueError("unbalanced brace at %d: %r" % (i, s[i:i + 80]))


def match_bracket(s, i):
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            j = match_brace(s, j)
            continue
        if c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    raise ValueError("unbalanced bracket")


def skip_ws(s, i, newlines=True):
    while i < len(s) and s[i] in (" \t\n" if newlines else " \t"):
        i += 1
    return i


def read_opt(s, i):
    """Optional [..] argument after optional whitespace (no blank line)."""
    j = skip_ws(s, i)
    if j < len(s) and s[j] == "[":
        k = match_bracket(s, j)
        return s[j + 1:k - 1], k
    return None, i


def read_arg(s, i):
    """Mandatory {..} argument (or single token)."""
    j = skip_ws(s, i)
    if j >= len(s):
        return "", j
    if s[j] == "{":
        k = match_brace(s, j)
        return s[j + 1:k - 1], k
    if s[j] == "\\":
        m = re.match(r"\\([a-zA-Z]+|.)", s[j:])
        return m.group(0), j + len(m.group(0))
    return s[j], j + 1


def find_env_end(s, i, name):
    """i is just past \\begin{name}...; return (body_end, after_end)."""
    pat = re.compile(r"\\(begin|end)\{" + re.escape(name) + r"\}")
    depth = 1
    for m in pat.finditer(s, i):
        depth += 1 if m.group(1) == "begin" else -1
        if depth == 0:
            return m.start(), m.end()
    raise ValueError("no end for " + name)


def norm_label(lab):
    lab = lab.strip().lower()
    lab = re.sub(r"[^a-z0-9]+", "-", lab).strip("-")
    return lab


# --------------------------------------------------------------- units -----

PREFIX = {"kilo": "k", "milli": "m", "micro": "µ", "nano": "n", "centi": "c", "mega": "M", "pico": "p"}
UNIT = {"joule": "J", "mole": "mol", "volt": "V", "kelvin": "K", "litre": "L", "liter": "L",
        "gram": "g", "second": "s", "pascal": "Pa", "atm": "atm", "metre": "m", "meter": "m",
        "degreeCelsius": "°C", "celsius": "°C", "percent": "%", "degree": "°", "hour": "h",
        "minute": "min", "molar": "M", "calorie": "cal", "dalton": "Da", "angstrom": "Å",
        "electronvolt": "eV", "hertz": "Hz"}
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def parse_units(u):
    """Return list of (symbol, exponent) from siunitx unit macros or literal text."""
    toks = re.findall(r"\\([a-zA-Z]+)|([^\\\s]+)", u)
    out = []
    pre = ""
    per = False
    for macro, lit in toks:
        if lit:
            out.append((lit, -1 if per else 1))
            per = False
            continue
        if macro == "per":
            per = True
        elif macro in PREFIX:
            pre = PREFIX[macro]
        elif macro in ("squared", "cubed"):
            sym, e = out[-1]
            out[-1] = (sym, e * (2 if macro == "squared" else 3))
        elif macro in UNIT:
            out.append((pre + UNIT[macro], -1 if per else 1))
            pre = ""
            per = False
        else:
            out.append((macro, 1))
            report["unknown"]["unit:" + macro] = report["unknown"].get("unit:" + macro, 0) + 1
    return out


def units_text(u):
    parts = []
    for sym, e in parse_units(u):
        parts.append(sym if e == 1 else sym + str(e).translate(SUP))
    return " ".join(parts)


def units_math(u):
    parts = []
    for sym, e in parse_units(u):
        sym = sym.replace("µ", r"\mu ").replace("%", r"\%").replace("°", r"^{\circ}")
        parts.append(sym if e == 1 else "%s^{%d}" % (sym, e))
    return r"\mathrm{" + r"\,".join(parts) + "}"


def num_text(n):
    n = n.strip()
    m = re.fullmatch(r"([-+]?[\d.]*)\s*[eE]\s*([-+]?\d+)", n)
    if m:
        mant, exp = m.groups()
        return ("$%s10^{%s}$" % (mant + r"\times " if mant else "", exp.lstrip("+")))
    return n.replace("-", "−") if n.startswith("-") else n


def num_math(n):
    n = n.strip()
    m = re.fullmatch(r"([-+]?[\d.]*)\s*[eE]\s*([-+]?\d+)", n)
    if m:
        mant, exp = m.groups()
        return (mant + r"\times " if mant else "") + "10^{%s}" % exp.lstrip("+")
    return n


def clean_math(m):
    """Translate LaTeX math into something KaTeX (as used by mystmd) renders."""
    out = []
    i = 0
    while i < len(m):
        if m.startswith(r"\qty", i) and not m[i + 4:i + 5].isalpha():
            a, j = read_arg(m, i + 4)
            u, j = read_arg(m, j)
            out.append(num_math(a) + r"\ " + units_math(u))
            i = j
        elif m.startswith(r"\SI", i) and not m[i + 3:i + 4].isalpha():
            a, j = read_arg(m, i + 3)
            u, j = read_arg(m, j)
            out.append(num_math(a) + r"\ " + units_math(u))
            i = j
        elif m.startswith(r"\num", i) and not m[i + 4:i + 5].isalpha():
            a, j = read_arg(m, i + 4)
            out.append(num_math(a))
            i = j
        elif m.startswith(r"\unit", i) and not m[i + 5:i + 6].isalpha():
            u, j = read_arg(m, i + 5)
            out.append(units_math(u))
            i = j
        elif m.startswith(r"\ce", i) and not m[i + 3:i + 4].isalpha():
            a, j = read_arg(m, i + 3)
            a = " ".join(a.split())
            if "&" in a:  # mhchem in KaTeX cannot hold alignment points
                pieces = [p.strip() for p in a.split("&")]
                out.append(" &".join(r"\ce{%s}" % p if p else "" for p in pieces))
            else:
                out.append(r"\ce{%s}" % a)
            i = j
        elif m.startswith(r"\nicefrac", i):
            a, j = read_arg(m, i + 9)
            b, j = read_arg(m, j)
            out.append(r"{}^{%s}\!/_{%s}" % (a, b))
            i = j
        elif m.startswith(r"\noalign", i):
            _, j = read_arg(m, i + 8)
            i = j
            report["notes"].append("removed a \\noalign rule from an equation")
        elif m.startswith(r"\percent", i):
            out.append(r"\%")
            i += 8
        elif m.startswith(r"\degree", i) and not m[i + 7:i + 8].isalpha():
            out.append(r"^{\circ}")
            i += 7
        elif m.startswith(r"\tss", i) and not m[i + 4:i + 5].isalpha():
            a, j = read_arg(m, i + 4)
            out.append("^{%s}" % a)
            i = j
        else:
            out.append(m[i])
            i += 1
    return "".join(out)


# ------------------------------------------------------------- converter ---

ARROWS = re.compile(r"\$\s*\\(longleftarrow|leftarrow|downarrow|uparrow|longrightarrow|rightarrow)\s*\$")

DROP0 = {"vspace", "hspace", "vskip"}  # commands with one argument to drop
DROP_SWITCH = {"smallskip", "medskip", "bigskip", "raggedright", "raggedleft", "centering", "center",
               "tiny", "scriptsize", "footnotesize", "small", "normalsize", "large", "Large",
               "noindent", "clearpage", "newpage", "justify", "xspace", "par", "indent",
               "rm", "sffamily", "itshape", "bfseries", "protect", "relax", "hfill", "vfill",
               "checkparity", "pageparity", "zsavepos", "frenchspacing", "linebreak", "pagebreak",
               "nopagebreak", "nobreak", "allowbreak", "null"}


class Page:
    def __init__(self, src, outdir, outname, macros, labels, footlabels, imgdir):
        self.src = src
        self.outdir = outdir
        self.outname = outname
        self.macros = macros
        self.labels = labels  # global: latex label -> (page, id)
        self.footlabels = footlabels  # latex ref: labels that belong to sidenotes
        self.blocks = []
        self.footnotes = []
        self.fn_count = 0
        self.title = None
        self.page_label = None
        self.enum_last = 0
        self.imgdir = imgdir
        self.emitted = set()

    # -- block placeholders ------------------------------------------------
    def block(self, md):
        self.blocks.append(md)
        return "\x00B%d\x00" % (len(self.blocks) - 1)

    # -- references --------------------------------------------------------
    def resolve(self, lab):
        lab = lab.strip()
        key = (self.src, lab)
        if key in self.labels:
            return self.labels[key]
        for (src, l), v in self.labels.items():
            if l == lab:
                return v
        return None

    def ref(self, lab):
        """References are resolved after every page is converted, once we know
        which labels became anchors (see finalize_refs)."""
        return "\x01R%s\x01" % lab.strip()

    def anchor(self, lab):
        ANCHORED.add((self.src, lab))
        return self.labels[(self.src, lab)]

    # -- images ------------------------------------------------------------
    def image(self, path, overlay=None):
        path = path.strip()
        stem = Path(path).stem
        ext = Path(path).suffix.lower()
        out_ext = ".png" if ext == ".pdf" or overlay else ext
        dest = "%s/images/%s%s" % (self.outdir, re.sub(r"[^A-Za-z0-9._-]+", "_", stem), out_ext)
        report["images"].append({"src": "graphics/" + path,
                                 "overlay": "graphics/" + overlay.strip() if overlay else None,
                                 "dest": dest})
        return "images/" + Path(dest).name

    # -- main scanner ------------------------------------------------------
    def conv(self, s, mode="text"):
        out = []
        i = 0
        n = len(s)
        while i < n:
            c = s[i]
            if c == "\\":
                if i + 1 < n and s[i + 1] == "\\":
                    # forced line break; may carry [length] and/or a star
                    j = i + 2
                    if j < n and s[j] == "*":
                        j += 1
                    _, j = read_opt(s, j) if s[skip_ws(s, j):skip_ws(s, j) + 1] == "[" else (None, j)
                    out.append("\n\n")
                    i = skip_ws(s, j)
                    continue
                m = re.match(r"\\([a-zA-Z]+\*?|[\s\S])", s[i:])
                name = m.group(1)
                j = i + len(m.group(0))
                res, j = self.command(name, s, j, mode)
                out.append(res)
                i = j
                continue
            if c == "{":
                k = match_brace(s, i)
                out.append(self.conv(s[i + 1:k - 1], mode))
                i = k
                continue
            if c == "}":
                i += 1
                continue
            if c == "$":
                if s.startswith("$$", i):
                    k = s.index("$$", i + 2)
                    body = clean_math(s[i + 2:k]).strip()
                    out.append("$$%s$$" % body)
                    i = k + 2
                else:
                    k = i + 1
                    while s[k] != "$" or s[k - 1] == "\\":
                        k += 1
                    body = s[i:k + 1]
                    if ARROWS.fullmatch(body) and mode in ("caption",):
                        report["arrows_removed"] += 1
                        i = k + 1
                        continue
                    out.append("$" + clean_math(s[i + 1:k]).strip() + "$")
                    i = k + 1
                continue
            if c in " \t\n":
                j = i
                while j < n and s[j] in " \t\n":
                    j += 1
                ws = s[i:j]
                if ws.count("\n") >= 2:
                    out.append("\n\n")
                else:
                    tail = "".join(out[-3:])
                    if tail and not tail.endswith((" ", "\n")):
                        out.append(" ")
                i = j
                continue
            if c == "'" and mode != "url":
                if s.startswith("''", i):
                    out.append("”")
                    i += 2
                else:
                    out.append("’")
                    i += 1
                continue
            if c == "~":
                out.append("\u00a0")
                i += 1
                continue
            if s.startswith("``", i):
                out.append("“")
                i += 2
                continue
            if s.startswith("''", i):
                out.append("”")
                i += 2
                continue
            if c == "`":
                out.append("‘")
                i += 1
                continue
            if s.startswith("---", i):
                out.append("—")
                i += 3
                continue
            if s.startswith("--", i):
                out.append("–")
                i += 2
                continue
            if c == "&" and mode == "text":
                out.append("&")
                i += 1
                continue
            out.append(c)
            i += 1
        return "".join(out)

    # -- inline helpers ------------------------------------------------------
    def wrap(self, mark, inner):
        lead = len(inner) - len(inner.lstrip())
        trail = len(inner) - len(inner.rstrip())
        core = inner.strip()
        if not core:
            return inner
        return inner[:lead] + mark + core + mark + (inner[len(inner) - trail:] if trail else "")

    def smallcaps(self, inner):
        lead = inner[:len(inner) - len(inner.lstrip())]
        trail = inner[len(inner.rstrip()):]
        core = inner.strip()
        if not core:
            return inner
        if re.search(r"[*`$\[\]{}\x00]", core):
            return inner  # nested markup: keep it, drop the small caps
        return lead + "{sc}`%s`" % core + trail

    def link(self, url, text):
        url = url.strip().replace("\\%", "%").replace("\\#", "#").replace("\\_", "_").replace("\\&", "&")
        url = re.sub(r"\s+", "", url)
        if url.startswith("#"):
            target = self.resolve(url[1:])
            url = "#" + (target or norm_label(url[1:]))
        if re.search(r"[()<> ]", url):
            url = "<%s>" % url
        return "[%s](%s)" % (text, url)

    # -- commands ------------------------------------------------------------
    def command(self, name, s, j, mode):
        star = name.endswith("*")
        base = name.rstrip("*")

        # single-character escapes and spacing
        if base in ("&", "%", "_", "#", "{", "}"):
            return base, j
        if base == "$":
            return r"\$", j
        if base in (" ", ",", "\n", "\t"):
            return " ", j
        if base in ("@", "-", "/", "!", ";", ":"):
            return "", j
        if base in ("'", '"', "^", "~", "`"):
            report["unknown"]["accent " + base] = report["unknown"].get("accent " + base, 0) + 1
            a, j = read_arg(s, j)
            return a, j

        def after_word(j):
            return skip_ws(s, j, newlines=False) if s[j:j + 1] in " \t" else j

        if base in self.macros:
            return self.conv(self.macros[base], mode), after_word(j)
        if base == "imageswebbook":
            k = after_word(j)
            sep = " " if k < len(s) and (s[k].isalnum() or s[k] in "(") else ""
            return "[Images Web Book](%s)%s" % (IMAGES_WEBBOOK, sep), k
        if base == "LaTeX":
            return "LaTeX", after_word(j)
        if base == "xspace":
            k = after_word(j)
            return (" " if k < len(s) and (s[k].isalnum() or s[k] in "(") else ""), k
        if base in ("ldots", "dots"):
            return "…", after_word(j)
        if base == "degree":
            return "°", after_word(j)
        if base == "textdegree":
            return "°", after_word(j)
        if base in DROP_SWITCH:
            # \center etc. are switches; eat their trailing blanks like TeX
            return "", after_word(j)
        if base in DROP0:
            _, j = read_arg(s, j)
            return "", j
        if base == "setlength":
            _, j = read_arg(s, j)
            _, j = read_arg(s, j)
            return "", j
        if base == "index":
            _, j = read_arg(s, j)
            report["index_entries"] += 1
            return "", j
        if base == "hypertarget":
            _, j = read_arg(s, j)
            a, j = read_arg(s, j)
            return self.conv(a, mode), j
        if base in ("textit", "emph", "textsl"):
            a, j = read_arg(s, j)
            return self.wrap("*", self.conv(a, mode)), j
        if base == "textbf":
            a, j = read_arg(s, j)
            return self.wrap("**", self.conv(a, mode)), j
        if base in ("textrm", "textnormal", "mbox", "text", "textsf"):
            a, j = read_arg(s, j)
            return self.conv(a, mode), j
        if base == "textsc":
            a, j = read_arg(s, j)
            return self.smallcaps(self.conv(a, mode)), j
        if base in ("textsuperscript", "tss"):
            a, j = read_arg(s, j)
            refs = re.findall(r"\\ref\{([^}]*)\}", a)
            rest = re.sub(r"\\ref\{[^}]*\}|\\tiny|[\s,]", "", a)
            if refs and not rest:
                return "".join(self.ref(r) for r in refs), j
            inner = self.conv(a, mode).strip()
            if inner == ",":
                return "", j  # comma between adjacent footnote markers
            return "{sup}`%s`" % inner, j
        if base == "textsubscript":
            a, j = read_arg(s, j)
            return "{sub}`%s`" % self.conv(a, mode).strip(), j
        if base == "ce":
            a, j = read_arg(s, j)
            return "$\\ce{%s}$" % " ".join(a.split()), j
        if base in ("qty", "SI"):
            a, j = read_arg(s, j)
            u, j = read_arg(s, j)
            return num_text(a) + "\u00a0" + units_text(u), j
        if base == "num":
            a, j = read_arg(s, j)
            return num_text(a), j
        if base == "unit":
            u, j = read_arg(s, j)
            return units_text(u), j
        if base == "url":
            a, j = read_arg(s, j)
            u = re.sub(r"\s+", "", a).replace("\\%", "%").replace("\\#", "#").replace("\\_", "_")
            dot = ""
            if u.endswith("."):  # sentence full stop typed inside the URL
                u, dot = u[:-1], "."
            if not re.match(r"[a-z]+:", u):  # bare www.example.org: link it, show it as written
                return "[%s](https://%s)%s" % (u, u, dot), j
            return "<%s>%s" % (u, dot), j
        if base == "href":
            u, j = read_arg(s, j)
            t, j = read_arg(s, j)
            return self.link(u, self.conv(t, mode).strip()), j
        if base in ("ref", "vref", "autoref", "pageref", "cref", "Cref"):
            a, j = read_arg(s, j)
            return self.ref(a), j
        if base == "label":
            a, j = read_arg(s, j)
            report["dropped_labels"].append((self.src, a))
            return "", j
        if base == "paragraph":
            a, j = read_arg(s, j)
            return "\n\n**%s** " % self.conv(a, mode).strip(), skip_ws(s, j)
        if base in ("chapter", "section", "subsection", "subsubsection"):
            return self.heading(base, s, j, mode)
        if base == "part":
            _, j = read_arg(s, j)
            return "", j
        if base == "sidenote" or base == "footnote":
            if base == "sidenote":
                _, j = read_opt(s, j)
                _, j = read_opt(s, j)
            a, j = read_arg(s, j)
            return self.sidenote(a), j
        if base == "marginnote":
            _, j = read_opt(s, j)
            a, j = read_arg(s, j)
            return self.block(self.aside(a)), j
        if base == "includegraphics":
            opt, j = read_opt(s, j)
            a, j = read_arg(s, j)
            return self.block(self.image_directive(a)), j
        if base == "begin":
            return self.environment(s, j, mode)
        if base == "item":
            report["unknown"]["stray item"] = report["unknown"].get("stray item", 0) + 1
            return "", j
        if base == "caption":
            report["unknown"]["stray caption"] = report["unknown"].get("stray caption", 0) + 1
            _, j = read_opt(s, j)
            _, j = read_opt(s, j)
            a, j = read_arg(s, j)
            return self.conv(a, "caption"), j
        if base in ("newcommand", "renewcommand"):
            _, j = read_arg(s, j)
            _, j = read_opt(s, j)
            _, j = read_arg(s, j)
            return "", j
        if base in ("fbox", "framebox", "makebox"):
            a, j = read_arg(s, j)
            return self.conv(a, mode), j
        # unknown: keep visible so it gets fixed by hand
        report["unknown"][name] = report["unknown"].get(name, 0) + 1
        return "\\" + name, j

    def heading(self, base, s, j, mode):
        _, j = read_opt(s, j)
        title, j = read_arg(s, j)
        # attach a label (and hypertarget) that follow the heading
        k = skip_ws(s, j)
        lab = None
        while True:
            if s.startswith(r"\label", k):
                lab, k2 = read_arg(s, k + 6)
                k = skip_ws(s, k2)
                j = k
            elif s.startswith(r"\hypertarget", k):
                _, k2 = read_arg(s, k + 12)
                _, k2 = read_arg(s, k2)
                k = skip_ws(s, k2)
                j = k
            else:
                break
        t = " ".join(self.conv(title, mode).split())
        if base == "chapter":
            self.title = t
            self.page_label = self.anchor(lab) if lab else None
            return "", j
        level = {"section": "##", "subsection": "###", "subsubsection": "####"}[base]
        anchor = ""
        if lab:
            ident = self.anchor(lab)
            while ident in self.emitted:
                ident += "-b"
            self.emitted.add(ident)
            anchor = "(%s)=\n" % ident
        return "\n\n%s%s %s\n\n" % (anchor, level, t), j

    # -- sidenotes, asides, images -------------------------------------------
    def sidenote(self, a):
        labs = re.findall(r"\\label\{(ref:[^}]*)\}", a)
        if "\\includegraphics" in a:
            # A note that carries a picture goes in the margin as a block.
            return self.block(self.aside(a))
        self.fn_count += 1
        name = self.footlabels.get(self.src, {}).get(labs[0]) if labs else None
        name = name or "fn%d" % self.fn_count
        body = self.conv(a, "footnote").strip()
        body = re.sub(r"\n\s*\n", "\n\n", body)
        self.footnotes.append((name, body))
        return "[^%s]" % name

    def aside(self, a):
        body = self.conv(a, "aside").strip()
        body = self.expand_blocks(body)
        body = re.sub(r"\n{3,}", "\n\n", body)
        return "::::{aside}\n%s\n::::" % body

    def image_directive(self, path, alt=None):
        rel = self.image(path)
        if alt is None:
            alt = re.sub(r"[-_]+", " ", Path(path.strip()).stem).strip()
            report["alt_drafts"].append((self.src, rel, alt))
        return "```{image} %s\n:alt: %s\n:align: center\n```" % (rel, alt)

    # -- environments ----------------------------------------------------------
    def environment(self, s, j, mode):
        env, j = read_arg(s, j)
        env = env.strip()
        body_end, after = find_env_end(s, j, env)
        body = s[j:body_end]
        if env in ("itemize", "compactitem", "enumerate", "description", "compactenum"):
            return self.listenv(env, body), after
        if env in ("figure", "figure*", "marginfigure"):
            _, k = read_opt(body, 0)
            return self.block(self.figure(env, body[k:])), after
        if env in ("equation", "equation*", "align", "align*", "displaymath", "gather*", "gather"):
            return self.block(self.equation(env, body)), after
        if env == "quote":
            inner = self.expand_blocks(self.conv(body, mode).strip())
            lines = inner.split("\n")
            return "\n\n" + "\n".join(("> " + l) if l.strip() else ">" for l in lines) + "\n\n", after
        if env in ("center", "flushleft", "fullwidth"):
            return self.conv(body, mode), after
        if env in ("alignedat", "aligned"):
            return self.block(self.equation("equation*", "\\begin{%s}%s\\end{%s}" % (env, body, env))), after
        report["unknown"]["env " + env] = report["unknown"].get("env " + env, 0) + 1
        return "\n\n```\n\\begin{%s}%s\\end{%s}\n```\n\n" % (env, body, env), after

    def split_items(self, body):
        """Split at top-level \\item."""
        items = []
        i = 0
        depth = 0
        starts = []
        while i < len(body):
            if body.startswith("\\begin{", i):
                depth += 1
                i += 7
                continue
            if body.startswith("\\end{", i):
                depth -= 1
                i += 5
                continue
            if body[i] == "{":
                i = match_brace(body, i)
                continue
            if body[i] == "\\" and body.startswith("\\item", i) and not body[i + 5:i + 6].isalpha() and depth == 0:
                starts.append(i)
                i += 5
                continue
            if body[i] == "\\":
                i += 2
                continue
            i += 1
        pre = body[:starts[0]] if starts else body
        for a, b in zip(starts, starts[1:] + [len(body)]):
            items.append(body[a + 5:b])
        return pre, items

    def listenv(self, env, body):
        opt, k = read_opt(body, 0)
        if opt is not None and "resume" in opt:
            body = body[k:]
        pre, items = self.split_items(body)
        ordered = env in ("enumerate", "compactenum")
        start = self.enum_last + 1 if (ordered and opt and "resume" in opt) else 1
        lines = []
        pre_md = self.conv(pre, "text").strip()
        if pre_md:
            lines.append(pre_md + "\n")
        num = start
        for it in items:
            label, k = (None, 0)
            k0 = skip_ws(it, 0)
            if it[k0:k0 + 1] == "[":
                label, k = read_opt(it, 0)
            elif env == "description" and it[k0:k0 + 1] == "{":
                label, k = read_arg(it, 0)
            text = self.conv(it[k:], "text").strip()
            text = re.sub(r"\n{3,}", "\n\n", text)
            if env == "description" and label is not None:
                text = "**%s** %s" % (self.conv(label, "text").strip(), text)
            elif label is not None and label.strip():
                refs = re.findall(r"\\ref\{([^}]*)\}", label)
                if refs:
                    text = "".join(self.ref(r) for r in refs) + " " + text
                else:
                    text = "**%s** %s" % (self.conv(label, "text").strip(), text)
            marker = "%d. " % num if ordered else "- "
            num += 1
            pad = " " * len(marker)
            body_lines = text.split("\n")
            out = [marker + body_lines[0]] + [(pad + l) if l.strip() else "" for l in body_lines[1:]]
            lines.append("\n".join(out))
        if ordered:
            self.enum_last = num - 1
        return "\n\n" + "\n".join(lines) + "\n\n"

    def figure(self, env, body):
        # caption
        cap = ""
        short = None
        m = re.search(r"\\caption", body)
        rest = body
        if m:
            j = m.end()
            short, j = read_opt(body, j)
            _, j = read_opt(body, j)
            capsrc, j = read_arg(body, j)
            cap = capsrc
            rest = body[:m.start()] + "\n\n" + body[j:]
        # label
        label = None
        lm = re.search(r"\\label\{([^}]*)\}", rest)
        if lm:
            label = lm.group(1)
            rest = rest[:lm.start()] + rest[lm.end():]
        # image(s)
        img = None
        om = re.search(r"\\begin\{overpic\}", rest)
        if om:
            oend, oafter = find_env_end(rest, om.end(), "overpic")
            ob = rest[om.end():oend]
            _, k = read_opt(ob, 0)
            basepath, k = read_arg(ob, k)
            ov = re.search(r"\\includegraphics(\[[^\]]*\])?\{([^}]*)\}", ob)
            img = self.image(basepath, overlay=ov.group(2) if ov else None)
            rest = rest[:om.start()] + rest[oafter:]
        else:
            gm = re.search(r"\\includegraphics", rest)
            if gm:
                _, k = read_opt(rest, gm.end())
                p, k = read_arg(rest, k)
                img = self.image(p)
                rest = rest[:gm.start()] + rest[k:]
        caption = self.conv(cap, "caption").strip()
        extra = self.conv(rest, "caption").strip()
        text = caption + ("\n\n" + extra if extra else "")
        text = self.expand_blocks(text)
        text = re.sub(r"\n\s*\n(\s*\n)*", "\n\n", text).strip()
        alt = " ".join(self.conv(short, "caption").split()) if short else None
        if not alt:
            alt = re.sub(r"[-_]+", " ", Path(img or "figure").stem)
            report["alt_drafts"].append((self.src, img, alt))
        alt = re.sub(r"\\(rm|mathrm|ce)\b\s*", "", alt)
        alt = re.sub(r"[*`$_^{}]|\{sc\}|\{sub\}|\{sup\}", "", alt).strip()
        opts = []
        if label:
            opts.append(":label: %s" % self.anchor(label))
        opts.append(":alt: %s" % alt)
        fig = ":::{figure} %s\n%s\n%s\n:::" % (img, "\n".join(opts), text)
        if env == "marginfigure":
            return "::::{aside}\n%s\n::::" % fig
        return fig

    def equation(self, env, body):
        label = None
        lm = re.search(r"\\label\{([^}]*)\}", body)
        if lm:
            label = lm.group(1)
            body = body[:lm.start()] + body[lm.end():]
        body = body.strip()
        if env.startswith("align") or env.startswith("gather"):
            body = "\\begin{aligned}\n%s\n\\end{aligned}" % body
        body = clean_math(body)
        body = re.sub(r"\n\s*\n", "\n", body).strip()
        numbered = not env.endswith("*") and env != "displaymath"
        opts = []
        if label:
            opts.append(":label: %s" % self.anchor(label))
        if not numbered:
            opts.append(":enumerated: false")
        return "```{math}\n%s\n%s\n```" % ("\n".join(opts), body) if opts else "```{math}\n%s\n```" % body

    # -- hoisting block placeholders -------------------------------------------
    def expand_blocks(self, text):
        """Inside a directive body, put each block after the paragraph that holds it."""
        return hoist(text, self.blocks)

    def render(self, tex):
        body = self.conv(tex, "text")
        body = hoist(body, self.blocks)
        body = tidy(body)
        fm = ["---", "title: %s" % yaml_str(self.title or Path(self.outname).stem)]
        if self.page_label:
            fm.append("label: %s" % self.page_label)
        fm.append("---")
        out = "\n".join(fm) + "\n\n" + body + "\n"
        if self.footnotes:
            out += "\n"
            for name, fb in self.footnotes:
                fb = hoist(fb, self.blocks)
                lines = fb.split("\n")
                out += "[^%s]: %s\n" % (name, "\n".join([lines[0]] + [("    " + l) if l.strip() else "" for l in lines[1:]]))
        return out


def tidy(body):
    """Whitespace clean-up outside fenced blocks: no trailing blanks, no
    single-space paragraph indents, no doubled spaces inside a line."""
    out = []
    fence = None
    for line in body.split("\n"):
        st = line.lstrip()
        if fence is None and re.match(r"(`{3,}|:{3,})\{?(math|image)", st):
            fence = re.match(r"`{3,}|:{3,}", st).group(0)
            out.append(line.rstrip())
            continue
        if fence is not None:
            if st.startswith(fence) and st.strip() == fence:
                fence = None
            out.append(line.rstrip())
            continue
        line = line.rstrip()
        if re.match(r" \S", line):
            line = line[1:]
        line = re.sub(r"(?<=\S) {2,}", " ", line)
        out.append(line)
    body = "\n".join(out)
    return re.sub(r"\n{3,}", "\n\n", body).strip()


ANCHORED = set()


def finalize_refs(text, page, footnote_names):
    """Turn reference placeholders into MyST links now that all anchors are known."""
    def sub(m):
        lab = m.group(1)
        if lab in page.footlabels.get(page.src, {}) and page.footlabels[page.src][lab] in footnote_names:
            return "[^%s]" % page.footlabels[page.src][lab]
        hit = None
        if (page.src, lab) in ANCHORED:
            hit = page.labels[(page.src, lab)]
        else:
            for (src, l) in ANCHORED:
                if l == lab:
                    hit = page.labels[(src, l)]
                    break
        if hit is None:
            report["unresolved_refs"].append((page.src, lab))
            return ""
        if lab.startswith(("fig:", "eq:", "tab:")):
            return "[{number}](#%s)" % hit
        return "[](#%s)" % hit
    text = re.sub("\x01R([^\x01]*)\x01", sub, text)
    # a list item whose number label vanished starts with two spaces
    return re.sub(r"(?m)^(\s*- ) +", r"\1", text)


def yaml_str(t):
    return '"%s"' % t.replace('"', '\\"') if re.search(r"[:#&*!|>'\"%@`]", t) else t


BLOCK = re.compile(r"\x00B(\d+)\x00")


def hoist(text, blocks):
    """Move each block placeholder to just after the paragraph (or list/quote)
    that contains it. A placeholder alone in its paragraph stays put."""
    while True:
        m = BLOCK.search(text)
        if not m:
            break
        k = int(m.group(1))
        content = hoist(blocks[k], blocks)
        before = text[:m.start()]
        after = text[m.end():]
        para_start = before.rfind("\n\n") + 2 if "\n\n" in before else 0
        line_start = before.rfind("\n") + 1
        cur_line = before[line_start:]
        struct = r"\s+\S|- |\d+\. |>"
        in_struct = bool(re.match(struct, text[para_start:para_start + 4])) or bool(re.match(struct, cur_line))
        lead = before[para_start:].strip()
        trail_end = after.find("\n\n")
        trail = after if trail_end < 0 else after[:trail_end]
        if not lead and not trail.strip() and not cur_line.strip() and not re.match(r"\s+\S|- |\d+\. |>", after[trail_end + 2:trail_end + 8] if trail_end >= 0 else ""):
            # alone in its own paragraph at top level: leave it where it is
            text = before.rstrip(" ") + content + after
            continue
        if not lead and not trail.strip() and not in_struct:
            text = before.rstrip(" ") + content + after
            continue
        # find the end of the enclosing paragraph / list
        pos = 0
        while True:
            e = after.find("\n\n", pos)
            if e < 0:
                e = len(after)
                break
            nxt = after[e + 2:e + 2 + 6]
            if in_struct and re.match(r"(\s+\S|- |\d+\. |>)", nxt):
                pos = e + 2
                continue
            if nxt.startswith("\x00B"):
                pos = e + 2
                continue
            break
        # Indentation of the placeholder's line, so blocks inside list items stay there
        indent = ""
        if in_struct and not text[para_start:para_start + 1] == ">":
            indent = ""
        text = before.rstrip(" ") + after[:e] + "\n\n" + content + "\n\n" + after[e:].lstrip("\n")
    return text


# ------------------------------------------------------------------ main ---

def main():
    sources = {}
    macros = {}
    for src, _, _ in FILES:
        t = strip_comments((LATEX / src).read_text(encoding="utf-8"))
        # collect \newcommand{\refX}{...}
        while True:
            m = re.search(r"\\newcommand\{?\\([a-zA-Z]+)\}?", t)
            if not m:
                break
            _, k = read_opt(t, m.end())
            body, k = read_arg(t, k)
            body = re.sub(r"\\label\{[^}]*\}", "", body)
            macros[m.group(1)] = body.strip()
            t = t[:m.start()] + t[k:]
        sources[src] = t

    # labels: global map with per-page uniqueness for ids
    labels = {}
    used = set()
    footlabels = {}
    for src, outdir, _ in FILES:
        t = sources[src]
        # sidenote labels become footnote names
        fl = {}
        for m in re.finditer(r"\\sidenote", t):
            j = m.end()
            _, j = read_opt(t, j)
            _, j = read_opt(t, j)
            a, j = read_arg(t, j)
            if "\\includegraphics" in a:
                continue
            for lab in re.findall(r"\\label\{(ref:[^}]*)\}", a):
                fl[lab] = re.sub(r"[^A-Za-z0-9-]", "", lab.split(":", 1)[1])
        footlabels[src] = fl
        for lab in re.findall(r"\\label\{([^}]*)\}", t):
            if (src, lab) in labels:
                continue
            ident = norm_label(lab)
            if lab.startswith("ch:"):
                ident = "ch-" + norm_label(lab[3:])
            base = ident
            n = 2
            while ident in used:
                ident = "%s-%d" % (base, n)
                n += 1
            used.add(ident)
            labels[(src, lab)] = ident

    pages = []
    rendered = []
    for src, outdir, outname in FILES:
        p = Page(src, outdir, outname, macros, labels, footlabels, outdir + "/images")
        rendered.append((p, p.render(sources[src])))
    for p, md in rendered:
        src, outdir, outname = p.src, p.outdir, p.outname
        md = finalize_refs(md, p, {name for name, _ in p.footnotes})
        dest = OUT / outdir / outname
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(md, encoding="utf-8")
        pages.append({"file": "%s/%s" % (outdir, outname), "title": p.title})
        print("wrote", dest, "(%d footnotes, %d blocks)" % (len(p.footnotes), len(p.blocks)))

    report["pages"] = pages
    # de-duplicate image jobs
    seen = {}
    for job in report["images"]:
        seen[job["dest"]] = job
    report["images"] = list(seen.values())
    rep = Path(sys.argv[3]) if len(sys.argv) > 3 else Path("conversion-report.json")
    rep.write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    print("unknown:", report["unknown"])
    print("unresolved refs:", report["unresolved_refs"])
    print("arrows removed:", report["arrows_removed"], "images:", len(report["images"]),
          "index entries dropped:", report["index_entries"])


if __name__ == "__main__":
    main()
