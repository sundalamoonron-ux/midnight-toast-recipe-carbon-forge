#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest - make.fun entry (program/v1).

Writes one short toast recipe to /output/entry.txt: a single slice of
bread, four ordinary pantry ingredients, and steps a first-time cook can
follow in about five minutes, no special equipment.
"""

import os

RECIPE = """THE 2 A.M. HONEY-BUTTER CRUNCH

One thick slice of white bread. Four pantry staples: salted butter, honey, cinnamon, flaky sea salt.

Butter both sides generously, then pan-toast on medium heat until deep gold and crackling at the edges - about 2 minutes a side. Drizzle honey over the hot toast so it bubbles and pools in the craters. Dust with cinnamon, finish with a pinch of flaky salt. Eat at once, standing at the counter, while the butter is still molten and the crust shatters. Sweet, salty, warm - gone in four bites."""

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(f"Wrote {len(RECIPE.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
