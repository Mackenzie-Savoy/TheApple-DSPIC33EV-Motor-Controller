#!/usr/bin/env python3
"""Give KiBot's schematic SVGs stable, URL-friendly names for the README.

Usage: python3 .github/scripts/readme_images.py docs/img
Moves <dir>/sch/*<Sheet Name>.svg -> <dir>/sch-<sheet-name>.svg, and the top-level
sheet -> <dir>/sch-top.svg. Sheet names come from the root .kicad_sch.
"""
import glob, os, re, shutil, sys

out = sys.argv[1]
src = os.path.join(out, "sch")
root = glob.glob("*.kicad_sch")
root = [f for f in root if os.path.splitext(f)[0] + ".kicad_pro" in os.listdir(".")][0]
names = re.findall(r'\(property "Sheetname" "([^"]+)"', open(root, encoding="utf8").read())
svgs = glob.glob(os.path.join(src, "*.svg"))
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
for name in sorted(names, key=len, reverse=True):
    hit = [f for f in svgs if os.path.basename(f)[:-4].endswith(name)]
    if len(hit) != 1:
        sys.exit(f"sheet '{name}': expected 1 SVG, found {hit} in {svgs}")
    shutil.move(hit[0], os.path.join(out, f"sch-{slug(name)}.svg"))
    svgs.remove(hit[0])
if len(svgs) != 1:
    sys.exit(f"top-level sheet: expected 1 remaining SVG, found {svgs}")
shutil.move(svgs[0], os.path.join(out, "sch-top.svg"))
shutil.rmtree(src)
print("\n".join(sorted(os.listdir(out))))
