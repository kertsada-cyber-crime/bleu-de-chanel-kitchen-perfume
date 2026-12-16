#!/usr/bin/env python3
"""Bleu at Home: a kitchen EDP recipe inspired by Bleu de Chanel.

Writes one short DIY perfume recipe in grams to /output/entry.txt.
Standard library only; deterministic output.
"""

import os

# Formula check: top 2.0 + 0.5 = 2.5 g; heart 2.0 + 1.0 = 3.0 g;
# base 1.5 + 2.0 + 1.0 = 4.5 g; concentrate total 10.0 g.
# Dilution: 10.0 g concentrate + 40 g perfumer's alcohol 96%
# = 50 g EDP at 20%.

ENTRY = (
    "Bleu at Home - kitchen EDP (inspired-by, not the Chanel scent)\n"
    "\n"
    "Blend, 10.0 g total. Top 2.5 g: lemon oil 2.0 g, mint oil 0.5 g. "
    "Heart 3.0 g: grapefruit oil 2.0 g, ginger oil 1.0 g. Base 4.5 g: "
    "cedarwood oil 1.5 g, sandalwood oil 2.0 g, incense (frankincense) "
    "oil 1.0 g.\n"
    "\n"
    "Mix: 1. Weigh the base oils into a small dark glass bottle and "
    "stir. 2. Stir in the heart oils, then the top oils last. 3. Add "
    "40 g perfumer's alcohol 96% and shake - 50 g of EDP at 20%. "
    "4. Macerate 2 weeks in a dark, cool cupboard, shaking once a day. "
    "5. Rest 48 hours, then use.\n"
    "\n"
    "Store in dark glass, cool, away from flame. Patch test: dab one "
    "drop of the diluted blend on your inner arm and wait 24 hours "
    "before wider use; stop if the skin reddens or itches."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
