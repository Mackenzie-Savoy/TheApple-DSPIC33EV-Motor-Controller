#!/usr/bin/env python3
"""Set the RELEASE_TAG project text variable and bake it into PCB barcodes.

Usage:  python3 .github/scripts/set_release_tag.py [TAG]

* RELEASE_TAG lives in the KiCad project (*.kicad_pro -> text_variables), default "N/A".
* With TAG (a release build), RELEASE_TAG becomes TAG truncated to MAX_LEN characters;
  without it, the project's current value is kept.
* KiCad 10.0.5 builds a barcode's code when the board is parsed, before the project's
  text variables are loaded, so kicad-cli / KiBot would encode the literal
  "${RELEASE_TAG}". This script therefore also substitutes the project's text
  variables into every (barcode ... (text "...")) in the *.kicad_pcb files.

Only meant for CI checkouts: it edits the project and board files in place.
"""
import glob
import json
import os
import re
import sys

VAR = "RELEASE_TAG"
DEFAULT = "N/A"
MAX_LEN = 10  # keeps the QR at version 1 (21x21) with ECC level M


def gh(level, msg):
    print(f"::{level}::{msg}" if os.environ.get("GITHUB_ACTIONS") else f"{level}: {msg}")


def main():
    tag = sys.argv[1].strip() if len(sys.argv) > 1 and sys.argv[1].strip() else None

    pros = glob.glob("*.kicad_pro")
    if len(pros) != 1:
        sys.exit(f"expected exactly one .kicad_pro in {os.getcwd()}, found {pros}")
    pro_path = pros[0]
    pro = json.load(open(pro_path, encoding="utf8"))
    tvars = pro.setdefault("text_variables", {})

    if tag:
        value = tag[:MAX_LEN]
        if len(tag) > MAX_LEN:
            gh("warning", f"tag '{tag}' is longer than {MAX_LEN} characters; QR will encode '{value}'")
    else:
        value = tvars.get(VAR) or DEFAULT
    tvars[VAR] = value
    json.dump(pro, open(pro_path, "w", encoding="utf8", newline="\n"), indent=2)
    print(f"{pro_path}: {VAR} = {value!r}")

    def resolve(text):
        return re.sub(r"\$\{([^}]+)\}", lambda m: tvars.get(m.group(1), m.group(0)), text)

    def esc(s):
        return s.replace("\\", "\\\\").replace('"', '\\"')

    for pcb_path in glob.glob("*.kicad_pcb"):
        src = open(pcb_path, encoding="utf8", newline="").read()
        count = 0

        def fix(m):
            nonlocal count
            raw = m.group(2).replace('\\"', '"').replace("\\\\", "\\")
            new = resolve(raw)
            if new != raw:
                count += 1
                print(f"{pcb_path}: barcode text {raw!r} -> {new!r}")
            return m.group(1) + esc(new) + m.group(3)

        out = re.sub(r'(\(barcode\b.*?\(text ")((?:[^"\\]|\\.)*)(")', fix, src, flags=re.S)
        if count:
            open(pcb_path, "w", encoding="utf8", newline="").write(out)


if __name__ == "__main__":
    main()
