#!/usr/bin/env python3
"""Write a short DIY perfume recipe inspired by Coco Mademoiselle's public notes."""

import os

RECIPE = """Sicily at Dusk - Coco Mademoiselle-inspired spray (~30 ml)
Need: 30 ml dark spray bottle, glass, dropper, 25 ml perfumer's alcohol (or 190-proof grain alcohol), oils below (craft shop).
1. Base first, to anchor it: white musk fragrance oil 10 drops, vanilla 8, patchouli 6, vetiver 3. Swirl.
2. Heart: May rose (or rose oil) 8 drops, jasmine 6, lychee fragrance oil 5. Swirl - juicy floral signature.
3. Top last, to keep it bright: Sicilian (sweet) orange 10 drops, bergamot FCF 8.
4. Slowly add alcohol, funnel into bottle, cap, shake 30 seconds.
5. Rest dark 48h, shake daily; wear then, deeper after a week. Twist: 2 extra orange drops before a night out revives sparkle.
Safety: patch-test inner elbow, wait 24h; keep from flame/eyes. Bright citrus, rosy lychee, warm musky trail.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
