#!/usr/bin/env python3
"""Entry for make.fun bounty u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.

One Pound, One Perfect Banana Cake.

A complete classic banana cake built on one pound each of flour,
butter, sugar, eggs and very ripe bananas, every amount repeated in
grams, with mixing and baking steps, times and temperatures, two
variation ideas and three fail-proof tips for a moist crumb, an even
rise and a banana flavour that comes through.

The hook is the five-pound balance itself: equal weights of flour,
butter, sugar, eggs and banana give a rich, tender crumb that stays
moist for days, and bananas mashed with a few lumps left in keep the
flavour bold instead of faint.

This program writes that recipe to entry.txt. No network, no
randomness, no timestamps: running it twice writes identical bytes.
"""

import os
from pathlib import Path

RECIPE = (
    "THE ONE-POUND BANANA CAKE: moist golden crumb, caramel edges, banana in every bite.\n"
    "1 lb (454 g) EACH: flour, soft butter, caster sugar, eggs (about 8), very ripe bananas (about 4). "
    "PLUS: 2 tsp baking powder, 1 tsp bicarb, 1 tsp vanilla, pinch salt.\n"
    "\n"
    "1. Heat oven to 170C (325F). Butter and line a 23 cm tin.\n"
    "2. Mash bananas; a few lumps are fine.\n"
    "3. Beat butter and sugar 3 min till pale. Beat in eggs one at a time, then vanilla.\n"
    "4. Fold in flour, baking powder, bicarb, salt, then banana, until just combined.\n"
    "5. Pour into tin. Bake 55-60 min until deep gold; skewer comes out clean.\n"
    "6. Cool in tin 10 min, then turn out.\n"
    "\n"
    "VARIATIONS: Chocolate swirl: fold 100 g chocolate chips through half the batter and marble. "
    "Spiced crunch: add 1 tsp cinnamon, 1/2 tsp nutmeg, top with demerara.\n"
    "\n"
    "TIPS: 1) Bananas must be black-spotted or the cake tastes dry and bland. "
    "2) Stop at the last streak of flour or the crumb turns tough. "
    "3) Top browning fast? Foil it loosely at 50 min so it rises evenly."
)


def output_dir() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    # The gate requires 1 to 1000 characters of non-blank UTF-8 text.
    # Fail loudly here rather than ever submitting an invalid entry.
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
