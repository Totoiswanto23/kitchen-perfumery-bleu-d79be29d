"""Emit an original inspired-by perfume recipe as entry.txt.

The 717-character recipe builds a 50 g batch from the public notes only:
a citrus-mint top, a grapefruit-ginger heart and a woody-incense base,
weighed in grams a home perfumer can measure on a 0.01 g scale.
"""

import os

ENTRY = """Blue Kitchen (original, inspired by Bleu de Chanel) - makes 50 g
Top: lemon oil 1.20 g, mint oil 0.40 g.
Heart: grapefruit oil 1.40 g, ginger oil 0.80 g.
Base: cedarwood oil 3.00 g, sandalwood oil 2.20 g, incense oil 1.00 g.
Plus 40.00 g 96% perfumer's alcohol (fragrance 10.00 g; total 50.00 g).
1. On a 0.01 g scale, weigh the base oils into a clean glass bottle, then the heart, then the top; swirl after each layer.
2. Pour in the alcohol slowly, cap, and shake gently for 30 seconds.
3. Macerate 14 days in a dark, cool cupboard, shaking once a day for the first week; keep it capped there between uses.
Safety: patch-test one dab on your inner forearm and wait 24 hours; do not use it if skin reddens or itches."""


def emit() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    emit()
