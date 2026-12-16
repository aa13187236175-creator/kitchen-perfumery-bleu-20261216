"""Kitchen perfumery: an inspired-by Bleu de Chanel recipe in grams.

Writes the recipe (public notes only, weighable gram amounts, mixing,
maceration, patch-test note) to /output/entry.txt.
"""

import os

TEXT = """Blue Hour, a kitchen perfume inspired by Bleu de Chanel (about 84 g)

Weigh into a clean glass bottle on a 0.1 g scale:
- Lemon oil 3.0 g
- Grapefruit oil 2.5 g
- Mint oil 0.6 g
- Ginger oil 1.2 g
- Cedarwood oil 3.4 g
- Sandalwood oil 2.2 g
- Incense oil 1.1 g
Oils total 14.0 g. Add 70 g perfumer's alcohol (or 190-proof
grain alcohol), cap, and shake 30 seconds until clear.

Maceration: rest the bottle 14 days in a dark cupboard, shaking
gently once a day. The citrus sparkle settles into the cedar and
incense by week two; if it smells sharp, give it a third week.
Decant into a spray bottle, leaving sediment behind. Use within
12 months, stored away from heat and sunlight.

Patch test: spray once on the inner forearm and wait 24 hours
before wider use; citrus and mint oils can irritate sensitive
skin, and never spray on broken skin or near eyes."""


def main():
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as sink:
        sink.write(TEXT + "\n")
    print(target, len(TEXT))


if __name__ == "__main__":
    main()
