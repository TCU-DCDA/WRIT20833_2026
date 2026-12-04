"""Mirror the creative-exercises slide deck (materials/creative/) onto the site, at docs/creative/.

The deck is a hand-made, self-contained HTML file (six slides stacked, two sample images), not one of
the mlN.md lectures that build_lectures.py renders, so it is copied rather than generated. Like the
other decks it is kept out of site search (data-pagefind-ignore on <body>). It loads its two typefaces
from Google Fonts.
materials/creative/ stays the source of truth; docs/creative/ is rebuilt from it.

    python3 build/build_creative.py
"""
import os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "materials", "creative")
OUT = os.path.join(ROOT, "docs", "creative")

shutil.rmtree(OUT, ignore_errors=True)
for folder, _, filenames in os.walk(SOURCE):
    for name in sorted(filenames):
        if name.startswith(".") or name.endswith(".md"):
            continue
        relative = os.path.relpath(os.path.join(folder, name), SOURCE)
        target = os.path.join(OUT, relative)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        if name.endswith(".html"):
            page = open(os.path.join(SOURCE, relative), encoding="utf-8").read()
            if "data-pagefind-ignore" not in page:
                page = page.replace("<body>", '<body data-pagefind-ignore="all">', 1)
            with open(target, "w", encoding="utf-8") as f:
                f.write(page)
        else:
            shutil.copyfile(os.path.join(SOURCE, relative), target)
        print("wrote", os.path.relpath(target, ROOT))
