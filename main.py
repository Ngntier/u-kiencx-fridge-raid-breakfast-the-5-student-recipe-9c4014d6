"""Fridge Raid Breakfast entry: writes the recipe to entry.txt.

Deterministic, stdlib only, no network, no file reads outside the repo.
"""

import os

RECIPE = """The Fridge-Raid Fold: Cheesy Eggs & Oats in 10 Minutes
Serves 1 | Ready in 10 minutes | About 30 g protein per serving

Ingredients
- 2 large eggs
- 100 g Greek yogurt
- 30 g rolled oats
- 1 slice bread
- 30 g cheddar, grated
- 100 g frozen mixed veg
- 1 tsp oil or butter
- Pinch of salt, black pepper and paprika

Method
1. Heat the oil in a pan over medium heat, add the frozen veg and cook 2 minutes until thawed and sizzling.
2. While it cooks, whisk the eggs, yogurt, oats, salt, pepper and paprika in a mug.
3. Pour in the egg mixture, scatter over the cheddar, and stir slowly for about 2 minutes until just set and creamy - take it off the heat while still slightly wet.
4. Toast the bread while the eggs finish.
5. Pile the eggs onto the toast, add paprika or hot sauce if you have it, and eat hot.

Why it works: the yogurt and oats make the eggs thick and filling, the cheddar melts through, the veg adds crunch - one pan, done.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
