#!/usr/bin/env python3
"""Midnight Hot-Honey Garlic Butter Toast.

Writes one original toast recipe to /output/entry.txt: one slice of
bread and four ordinary pantry ingredients, nothing else.
"""

import os

RECIPE = """Midnight Hot-Honey Garlic Butter Toast

One thick slice of white bread, toasted deep golden. Melt 1 tablespoon salted butter in a small pan with 1 small clove of garlic, finely grated, for 30 seconds, until the garlic turns pale gold - never brown, or it turns bitter. Brush the molten butter over the toast, edge to edge. Drizzle 1 teaspoon honey in slow ribbons - it melts into the butter and turns glossy. Scatter a pinch of chilli flakes for a warm, slow heat. Eat at once, while the crust still crackles and the butter runs.
"""


def main() -> None:
    text = RECIPE.strip()
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry must be 1-600 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
