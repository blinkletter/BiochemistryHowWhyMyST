# Biochemistry: How & Why — MyST webbook v2

Template webbook for the textbook in `../textbook/`: every chapter as an empty page with the
textbook's headings and labels, ready for manual migration.

```bash
../tools/node_modules/.bin/myst start          # preview
../tools/node_modules/.bin/myst build --html   # site  → _build/html
../tools/node_modules/.bin/myst build --pdf    # book  → exports/biochemistry-how-why.pdf
python3 tools/check.py                         # house-rule checks
```

- **STRUCTURE.md**: layout, the reasons for it, and how to add chapters, references and figures
- **authoring/style-guide.md**: every admonition, figure, table, equation and citation form, rendered
- **_templates/**: `chapter.md` and `section-page.md` to copy from
