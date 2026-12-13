"""Write one short DIY perfume recipe to /output/entry.txt."""

import os

RECIPE = """Lychee Sparkle: a Coco Mademoiselle-inspired 10 ml spray (30 drops, about 15%)
Need: 10 ml glass spray, 8.5 ml perfumer's alcohol (or 95% vodka), pipette, oils.
1. Pour in alcohol. Base: patchouli 4 drops, vetiver 2, vanilla 3, white musk 2; swirl.
2. Heart: May rose 4, jasmine 3, lychee 3. Lychee is the bridge: it keeps the flowers juicy, not powdery.
3. Top, stage one: Sicilian orange 3, bergamot FCF (sun-safe) 2. Cap, shake 10 seconds, rest 1 hour in the dark.
4. Add orange 2 + bergamot 2. This second citrus hit is the trick: the opening stays bright, not sunk into the base. Made this afternoon, worn tonight.
Shake, patch-test, spray. Citrus first, rose-jasmine-lychee next, warm patchouli-vetiver-vanilla-musk last. Keep cool, away from flame; use within 6 months.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
