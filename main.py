"""Luxury Vanilla Coffee Room Scent Recipe.

Writes the recipe text to /output/entry.txt.
"""

import os

RECIPE = """Velvet Cafe - Vanilla Coffee Room Scent

You need: 1 cup water, 2 tbsp finely ground coffee, 1 tsp vanilla extract, 1 tsp brown sugar, 1 cinnamon stick, 2 strips orange peel.

1. Simmer the water, coffee, cinnamon and orange peel in a small pan for 5 minutes; do not boil.
2. Take off the heat, stir in the vanilla and brown sugar, and steep 10 minutes.
3. Strain into a small open jar and set it in the room.

The scent is warm cafe creme brulee: soft roasted coffee folded into velvety vanilla, lifted by cinnamon and a bright hint of orange. Room scent only - never apply to skin, and keep away from flames. Lasts about 3 days; reheat gently to revive it.
"""


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 800 characters,
    # not only white space.
    if not 1 <= len(RECIPE) <= 800:
        raise SystemExit(f"entry must be 1-800 characters, got {len(RECIPE)}")
    if not RECIPE.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
