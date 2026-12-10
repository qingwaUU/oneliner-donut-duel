#!/usr/bin/env python3
"""Donut Duel entry: writes one donut recipe to /output/entry.txt.

Vanilla custard-filled brioche donuts — the filled donut no one else in
the field entered. Standard library only, deterministic, no network.
"""

import os

ENTRY = """Vanilla Custard-Filled Brioche Donuts (makes 12)

Dough: 500g bread flour, 7g instant yeast (2 1/4 tsp), 60g sugar, 10g salt (2 tsp), 2 eggs, 240ml warm whole milk (38C), 60g soft butter, 1 tsp vanilla extract.
Custard: 500ml whole milk, 100g sugar, 4 egg yolks, 40g cornstarch, 30g butter, 1 tbsp vanilla, pinch of salt.
Coating: 100g caster sugar + 1 tsp vanilla sugar.

1. Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; knead 8 min, then knead in butter, 5 min more, until smooth.
2. Cover; rise 60-90 min until doubled.
3. Custard: heat milk until steaming. Whisk yolks, sugar, cornstarch; pour in hot milk, return to pan, stir 2 min until thick. Off heat, stir in butter and vanilla. Chill 1 hr, film on surface.
4. Divide into 12 balls (about 80g each). Rest 30-40 min until puffy.
5. Heat oil to 175C. Fry 3 at a time, 60-75 sec per side, until deep golden. Drain.
6. While warm, roll in vanilla sugar. Poke a hole, pipe in custard until heavy. Eat warm."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
