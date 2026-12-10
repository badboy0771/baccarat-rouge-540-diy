#!/usr/bin/env python3
"""Baccarat Rouge 540 at home: one DIY recipe.

Writes one short DIY recipe that rebuilds the Baccarat Rouge 540 scent
at home from its public notes to /output/entry.txt (1-1000 chars, UTF-8).

The blend is a 30 mL, 20% extrait built top-to-base, unlike the usual
20 mL EDP shape: a 120-drop concentrate (6.0 mL at 20 drops per mL)
carries saffron and jasmine on top, amberwood and ambergris in the
heart, and fir balsam, cedar, ambroxan, oakmoss and a sugar-cane-sweet
ethyl maltol in the base, diluted with 24 mL of perfumer's alcohol and
macerated 21 days. The numbers in the recipe are checked in code below
so the drops, the millilitres and the percentage always agree.
"""

import os

# Drops per ingredient, in the order they are mixed (top to base).
# They must add to 120 drops = 6.0 mL of concentrate.
DROPS = [16, 12, 20, 10, 14, 16, 14, 6, 12]
DROPS_PER_ML = 20
BATCH_ML = 30
ALCOHOL_ML = 24

ENTRY_TEXT = (
    "Rouge at Home \u2014 30 mL, 20% extrait (inspired-by, not Kurkdjian\u2019s formula)\n"
    "\n"
    "Concentrate (120 drops = 6.0 mL; 20 drops = 1 mL), top to base, in a glass beaker:\n"
    "- Jasmine absolute \u2014 16 drops\n"
    "- Saffron absolute 10% \u2014 12 drops\n"
    "- Amberwood 10% \u2014 20 drops\n"
    "- Ambergris tincture 3% \u2014 10 drops\n"
    "- Fir balsam absolute \u2014 14 drops\n"
    "- Cedarwood Virginia \u2014 16 drops\n"
    "- Ambroxan 10% \u2014 14 drops\n"
    "- Oakmoss absolute 10% \u2014 6 drops\n"
    "- Ethyl maltol 10% (sugar-cane sweetness) \u2014 12 drops\n"
    "Stir, then pour in 24 mL perfumer\u2019s alcohol (95% ethanol). Bottle, label.\n"
    "\n"
    "Macerate 21 days cool and dark; swirl every 2 days. Chill 48 h, filter, rest 72 h. 20% extrait.\n"
    "\n"
    "Expect saffron-jasmine sparkle over a warm amberwood-ambergris heart and a sweet balsamic cedar dry-down.\n"
    "\n"
    "Safety: patch-test one diluted drop, wait 24 h. Oakmoss can sensitise \u2014 keep it at 6 drops. Alcohol is flammable, no flame. Never ingest; keep from eyes and children; store cool, dark, upright.\n"
)


def main() -> None:
    # The grader runs as user 65534, so never use tempfile.mkstemp here
    # (mode 0600 would be unreadable to it). Write the entry directly to
    # its final path and open the permissions up explicitly.
    # First prove the recipe adds up: 120 drops at 20 drops/mL is 6.0 mL
    # of concentrate, plus 24 mL alcohol is a 30 mL batch at 20%.
    assert sum(DROPS) == 120, f"concentrate drops {sum(DROPS)} != 120"
    concentrate_ml = sum(DROPS) / DROPS_PER_ML
    assert concentrate_ml == 6.0, f"concentrate {concentrate_ml} mL != 6.0"
    assert concentrate_ml + ALCOHOL_ML == BATCH_ML, "batch volume mismatch"
    assert concentrate_ml / BATCH_ML == 0.20, "strength is not 20%"
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry must not be only white space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path}: {len(text)} chars")


if __name__ == "__main__":
    main()
