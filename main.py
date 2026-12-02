#!/usr/bin/env python3
"""A complete five-pound banana cake recipe (1 lb each of flour, butter, sugar, eggs, very ripe bananas), 1 to 1000 characters.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "Five-Pound Banana Cake\n\n1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 8), very ripe bananas (4–5, black-spotted).\n\nHeat the oven to 180°C (160°C fan). Butter and line a 23 cm round tin. Cream butter and sugar until pale, beat in the eggs one at a time, then fold in the mashed bananas and flour.\n\nBake 55–65 minutes until a skewer comes out clean and the top springs back. Cool 10 minutes in the tin, then turn out.\n\nVariations: fold in 100 g dark chocolate chips; or brown the butter first and add a pinch of cinnamon.\n\nTips: bananas must be black-spotted or the flavour won't come through; don't overmix once the flour is in, or the crumb turns tough; bake low and slow — a hot oven browns the top before the middle sets."


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
