#!/usr/bin/env python3
"""Check the chapter .bib files (../bibliography/) against the book's conventions.

usage (from textbook/):   python3 tools/checkbib.py

Reports, per entry:
  ERROR  entry not closed, or unbalanced braces in a field (biber stops at these
         and the whole book loses its citations)
  WARN   text between entries (biber ignores it; often a field cut off by an extra "}")
  ERROR  duplicate key (keys must be unique across the whole book)
  ERROR  key cited in a chapter but not in any .bib file that chapter reads
         (suggests the entry with the same first author and year, e.g. a Zotero key)
  WARN   key in Zotero's default form (burnsModernAnalogues2009) instead of FirstauthorYEAR
  WARN   no `keywords`  -> not in a topical group (printed under "Other references");
         use `keywords = {unlisted}` to keep an entry out of the lists on purpose
  WARN   keyword that no \\bibtopic in the chapter prints -> also under "Other references"
  WARN   a .bib file missing from back/bibliography.tex (the book-wide list)
  WARN   no `addendum` access note (Open access / Subscription access / Inter-library loan)
  WARN   no year/date (urldate is enough for @online/@software), or an author written without given names ("McMurry", "A and B")
Exit status is 1 if there are errors, so it can run in CI or a pre-commit hook.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
# The .bib files are shared with the webbook, in the top-level bibliography/ folder.
# Paths are written as the chapters write them in \begin{refsection}[...].
BIBDIR = '../bibliography'

ENTRY = re.compile(r'^@(\w+)\s*\{\s*([^,\s]+)\s*,', re.M)
FIELD = re.compile(r'^\s*(\w+)\s*=\s*', re.M)
CITE = re.compile(r'\\(?:sidecite|citefull|fullcite|snlabel|citesn|snref|cite|textcite|parencite)'
                  r'(?:\[[^\]]*\])*\{([^}]*)\}')
ACCESS = ('Open access', 'Subscription access', 'Inter-library loan')


def strip_comments(text):
    return re.sub(r'(?<!\\)%.*', '', text)


def braced(text, i, stop=None):
    """text[i] is '{' or '"': return (value, end index), or (None, None) if it is not
    closed before index `stop` (default: end of text). Escaped \\{ \\} are ignored."""
    stop = len(text) if stop is None else stop
    if text[i] == '"':
        j = text.find('"', i + 1, stop)
        return (None, None) if j < 0 else (text[i + 1:j], j + 1)
    d, j = 0, i
    while j < stop:
        c = text[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            d += 1
        elif c == '}':
            d -= 1
            if d == 0:
                return text[i + 1:j], j + 1
        j += 1
    return None, None


def lineno(text, i):
    return text.count('\n', 0, i) + 1


def parse_bib(path):
    """return (entries, syntax errors). Each entry is parsed only up to the start of
    the next @entry, so a missing closing brace is reported, not swallowed."""
    text = open(path, encoding='utf-8').read()
    entries, errors, warns = [], [], []
    starts = [m for m in ENTRY.finditer(text)]
    for n, m in enumerate(starts):
        etype, key = m.group(1).lower(), m.group(2)
        if etype in ('comment', 'string', 'preamble'):
            continue
        line = lineno(text, m.start())
        nxt = starts[n + 1].start() if n + 1 < len(starts) else len(text)
        start = text.index('{', m.start())
        body, end = braced(text, start, nxt)
        if body is None:
            where = (f'before the next entry at line {lineno(text, nxt)}'
                     if nxt < len(text) else 'before the end of the file')
            errors.append(f'{path}:{line}: entry {key} is not closed: missing "}}" {where} '
                          f'(or an unbalanced brace inside a field). biber stops here and '
                          f'every citation in the book becomes undefined')
            continue
        rest = strip_comments(text[end:nxt]).strip()
        if rest == ',':
            warns.append(f'{path}:{lineno(text, end)}: stray "," after entry {key} '
                         f'(harmless: biber ignores text between entries)')
        elif rest:
            warns.append(f'{path}:{lineno(text, end)}: text after the end of entry {key}: '
                         f'"{rest[:40]}" -- biber ignores it, so if it is a field, an extra '
                         f'"}}" closed the entry early and the field is lost')
        fields = {}
        for f in FIELD.finditer(body):
            k, i = f.group(1).lower(), f.end()
            if i < len(body) and body[i] in '{"':
                v, _ = braced(body, i)
                if v is None:
                    errors.append(f'{path}:{lineno(text, start + 1 + i)}: field {k} of {key} '
                                  f'has an unbalanced brace')
                    v = ''
            else:
                v = re.match(r'[^,\n]*', body[i:]).group(0)
            fields[k] = v.strip()
        entries.append((key, etype, fields, f'{path}:{line}'))
    return entries, errors, warns


def book_key(fields):
    """the FirstauthorYEAR key for an entry, or None (no author or no year)."""
    names = fields.get('author') or fields.get('editor') or ''
    first = re.split(r'\s+and\s+', names)[0].strip()
    last = first.split(',')[0] if ',' in first else first.split(' ')[-1]
    last = re.sub(r'[^A-Za-z]', '', last)
    year = re.match(r'\d{4}', fields.get('year') or fields.get('date') or '')
    return last[:1].upper() + last[1:] + year.group(0) if last and year else None


ZOTERO_KEY = re.compile(r'^[a-z]+[A-Z][A-Za-z]*\d{4}[a-z]?$')  # Better BibTeX default formula


def chapters():
    """yield (tex file, [bib files], set of \\bibtopic keywords, set of cited keys)."""
    for tex in sorted(glob.glob('chapters/[!_]*.tex') + glob.glob('appendix/*/*.tex')):
        src = strip_comments(open(tex, encoding='utf-8').read())
        m = re.search(r'\\begin\{refsection\}\[([^\]]*)\]', src)
        if not m:
            continue
        bibs = [b.strip() for b in m.group(1).split(',')]
        topics = set(re.findall(r'\\bibtopic\{([^}]*)\}', src))
        cited = {k.strip() for g in CITE.findall(src) for k in g.split(',') if k.strip()}
        yield tex, bibs, topics, cited


def main():
    errors, warns = [], []
    allkeys = {}
    bibdata = {}
    read = {b for _, bibs, _, _ in chapters() for b in bibs}  # files the book actually uses
    for path in sorted(glob.glob(BIBDIR + '/[!_]*.bib')):
        bibdata[path], syntax, junk = parse_bib(path)
        errors.extend(syntax)
        warns.extend(junk)
        if path not in read:
            continue  # an old copy left beside a new export: reported below, not a duplicate
        for key, _, _, where in bibdata[path]:
            if key in allkeys:
                errors.append(f'{where}: duplicate key {key} (also {allkeys[key]})')
            allkeys.setdefault(key, where)

    used_bibs = set()
    for tex, bibs, topics, cited in chapters():
        used_bibs.update(bibs)
        keys = {}
        for b in bibs:
            if b not in bibdata:
                errors.append(f'{tex}: reads {b}, which does not exist')
                continue
            for key, etype, f, where in bibdata[b]:
                keys[key] = (etype, f, where)
        for k in sorted(cited - set(keys)):
            alt = [key for key, (_, f, _) in keys.items() if book_key(f) == k]
            hint = f' -- the entry is there as {alt[0]}' if alt else ''
            errors.append(f'{tex}: cites {k}, which is not in {", ".join(bibs)}{hint}')
        own = bibs[0]  # the chapter's own database; other files are only borrowed from
        for key, etype, f, where in bibdata.get(own, []):
            if ZOTERO_KEY.match(key):
                want = book_key(f)
                warns.append(f'{where}: key {key} is not FirstauthorYEAR'
                             + (f' (expected {want})' if want else '')
                             + ': set the Better BibTeX citation key formula to  auth + year')
            kw = [k.strip() for k in f.get('keywords', '').split(',') if k.strip()]
            if not kw:
                warns.append(f'{where}: {key} has no keywords (listed under "Other references")')
            elif 'unlisted' in kw:
                pass  # deliberately not in a topical list
            elif not set(kw) & topics:
                warns.append(f'{where}: {key} keywords {kw} match no \\bibtopic in {tex} '
                             f'(listed under "Other references")')
            if 'addendum' not in f:
                warns.append(f'{where}: {key} has no addendum ({" / ".join(ACCESS)})')
            if not ({'year', 'date'} & set(f)) and not (etype in ('online', 'software') and 'urldate' in f):
                warns.append(f'{where}: {key} has no year or date')
            names = f.get('author') or f.get('editor')
            if names is None:
                if etype not in ('online', 'misc', 'manual'):
                    warns.append(f'{where}: {key} has no author or editor')
            else:
                for n in re.split(r'\s+and\s+', names):
                    n = n.strip()
                    if n in ('others', '') or n.startswith('{'):
                        continue  # "and others", or a {Corporate Author}
                    if ',' not in n and ' ' not in n:
                        warns.append(f'{where}: {key} author "{n}" has no given name')

    book = strip_comments(open('back/bibliography.tex', encoding='utf-8').read()) \
        if os.path.exists('back/bibliography.tex') else None
    for path in bibdata:
        if path not in used_bibs:
            warns.append(f'{path}: not read by any chapter')
        if book is not None and path not in book:
            warns.append(f'{path}: missing from the book-wide list in back/bibliography.tex')

    for e in errors:
        print('ERROR', e)
    for w in warns:
        print('WARN ', w)
    n = sum(len(v) for v in bibdata.values())
    print(f'{n} entries in {len(bibdata)} files: {len(errors)} errors, {len(warns)} warnings')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
