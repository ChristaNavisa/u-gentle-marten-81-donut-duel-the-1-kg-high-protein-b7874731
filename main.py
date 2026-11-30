#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. Deterministic: the same bytes on every run.
"""

import os

RECIPE = """GOLDEN HONEY DONUTS - 1 kg High-Protein Flour (24 donuts)

DOUGH: 1 kg high-protein flour, 580 ml warm milk (38C), 11 g instant yeast, 120 g sugar, 2 eggs, 80 g butter, 15 g salt.

1. Stir yeast + sugar into the milk; rest 5 min until foamy.
2. Add flour, salt and eggs; rest 20 min so the strong flour hydrates (autolyse).
3. Knead 10-12 min to windowpane; knead in butter 3 min more.
4. Proof 60-90 min at 28C until doubled.
5. Roll 1.5 cm thick, cut rings; proof 30-45 min until puffy - poke test: dent springs back slowly.
6. Fry 170-175C, 60-90 s a side, until deep gold; drain on a rack.

TOPPINGS
A) Honey-vanilla glaze: 150 g icing sugar + 3 tbsp honey + 2 tbsp milk + 1 tsp vanilla.
B) Cinnamon sugar: 100 g sugar + 2 tsp cinnamon; toss warm donuts in it.

3 FAIL-PROOF TIPS
1. Not greasy: hold oil at 170-175C; fry 3-4 at a time - cool oil soaks in.
2. Full rise: never rush proofing; the poke test beats the clock.
3. Stay soft: fry just to gold, cool on a rack, store airtight.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
