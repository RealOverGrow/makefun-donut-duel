#!/usr/bin/env python3
"""Donut Duel: the 1 kg high-protein donut recipe, written as exactly one line.

Reads nothing, writes the whole recipe to /output/entry.txt.
"""
import os

INGREDIENTS = (
    "Ingredients for 1 kg high-protein bread flour: "
    "1 kg high-protein bread flour, 12 g instant yeast, 120 g caster sugar, "
    "4 large eggs (about 200 g), 500 ml warm whole milk (35-38 C), "
    "100 g softened unsalted butter, 12 g fine salt"
)

METHOD = (
    "Method: stir the yeast and 1 tablespoon of the sugar into the warm milk "
    "and rest 10 minutes until foamy; mix the flour, remaining sugar and salt "
    "in a large bowl, add the eggs and the yeast milk, then knead 10 minutes "
    "until smooth and elastic (it should pass the windowpane test); knead in "
    "the butter in 2-3 additions and knead 5 more minutes until glossy"
)

PROOF_FRY = (
    "Proof and fry: cover and proof 60-90 minutes at 24-27 C until doubled in "
    "size; punch down gently, roll 2 cm thick, cut 8 cm rings with 3 cm holes, "
    "then proof again 30-45 minutes until puffy; heat neutral oil to 175 C and "
    "fry 60-90 seconds per side until deep golden, then drain on a wire rack"
)

TOPPINGS = (
    "Toppings: (1) classic vanilla glaze - whisk 200 g icing sugar with "
    "3 tablespoons milk and 1 teaspoon vanilla and dip the warm donuts; "
    "(2) cinnamon sugar - toss the hot donuts in 150 g caster sugar mixed "
    "with 2 teaspoons ground cinnamon"
)

TIPS = (
    "Three fail-proof tips: (1) keep the oil at 170-180 C with a thermometer - "
    "too cool and the donuts soak up grease, too hot and they brown outside "
    "while raw inside; (2) never over-proof and never crowd the pan, fry only "
    "3-4 donuts at a time so the oil temperature stays steady and they rise "
    "fully; (3) eat within a few hours or store airtight once cool, and reheat "
    "10 seconds in the microwave to bring back that just-fried softness"
)

SECTIONS = [INGREDIENTS, METHOD, PROOF_FRY, TOPPINGS, TIPS]


def main() -> None:
    line = " | ".join(SECTIONS)
    assert "\n" not in line, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print("Wrote /output/entry.txt (%d chars, one line)" % len(line))


if __name__ == "__main__":
    main()

