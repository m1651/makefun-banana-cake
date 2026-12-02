"""One Pound, One Perfect Banana Cake — writes the recipe to /output/entry.txt."""

import os

ENTRY = """One-Pound Banana Cake

Golden, buttery and deeply banana-scented, with a tender crumb that stays moist for days.

You need: 1 lb (454 g) plain flour, 1 lb (454 g) soft butter, 1 lb (454 g) caster sugar, 1 lb (454 g) eggs (about 8), beaten, 1 lb (454 g) very ripe bananas, mashed, plus 2 tsp baking powder and 1 tsp vanilla.

Heat oven to 180°C (350°F). Grease and line a 23 cm round tin.
1. Beat butter and sugar 4 min until pale and fluffy.
2. Beat in eggs one at a time, then vanilla and banana.
3. Fold in flour and baking powder until just combined.
4. Bake 55-60 min until golden and springy; a skewer comes out clean. Cool 15 min in the tin, then on a rack.

Variations: Stir in 100 g dark chocolate chips for a rich, melty bite. Or add 80 g chopped walnuts and 1 tsp cinnamon for warmth and crunch.

Tips: Use black-spotted bananas — green ones taste bland. Don't overmix once flour is in, or the crumb turns dry and tough. Bake on a low shelf so it rises evenly, without doming or sinking."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
