"""Fridge Raid Breakfast entry: writes one complete 10-minute, high-protein
student breakfast recipe to /output/entry.txt.

The recipe is a fixed, hand-written text: three eggs folded through garlicky
frozen spinach and melted cheddar, piled on buttered toast, with Greek yogurt
on the side. Protein is a rough honest sum of its parts (~40 g per serving)
and the plate costs about $2 from a basic student fridge. The program is
pure stdlib and deterministic: the same bytes on every run, no network,
no clock, no randomness.
"""

import os

ENTRY = """The Golden Fridge-Raid Scramble -- 10 minutes, one pan, ~40 g protein

Fluffy eggs folded through garlicky spinach and melted cheddar, piled on hot buttered toast, with a cool spoonful of yogurt on the side.

Cost: about $2 a plate. Serves 1.

Ingredients
- 3 large eggs
- 2 tbsp Greek yogurt
- 30 g cheddar, grated
- 50 g frozen spinach
- 1 tbsp butter or oil
- 2 slices bread
- Salt, black pepper, chilli flakes, garlic powder

Steps
1. Melt the butter in a pan over medium heat and toast the bread in it, then set aside.
2. Tip in the spinach with a pinch of salt and garlic powder; cook 2 minutes until wilted and dry.
3. Beat the eggs with the yogurt, salt and pepper until pale and frothy.
4. Pour the eggs into the pan; stir slowly until just set and glossy, about 2 minutes.
5. Kill the heat, fold in the cheddar until melted, then pile onto the toast. Finish with chilli flakes.

Protein: ~40 g per serving (eggs 18 g, yogurt 10 g, cheddar 7 g, bread 5 g).
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
