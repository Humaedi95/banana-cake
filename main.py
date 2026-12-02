"""One Pound, One Perfect Banana Cake.

Writes the complete classic banana cake recipe to /output/entry.txt.
Python standard library only; no arguments needed.
"""

import os

RECIPE = """ONE POUND BANANA CAKE
Cream 1 lb (454 g) soft butter with 1 lb (454 g) sugar 4 min until pale, fluffy. Beat in 1 lb (454 g) eggs one at a time, then 1 lb (454 g) mashed black-skinned very ripe bananas and 1 tsp vanilla. Fold in 1 lb (454 g) flour, 1 tsp baking powder, 1/2 tsp salt, just until combined. Spoon into a greased 9-inch (23 cm) tin lined with paper. Bake at 180\u00b0C (350\u00b0F) for 55-60 min until golden and risen; a skewer comes out with moist crumbs. Cool 15 min in the tin, then on a rack. Slice warm: tender golden crumb, buttery edges, caramel-sweet, almost toffee-like banana flavour.
Variations: (1) Chocolate swirl: fold in 100 g dark chocolate chips, 2 tbsp cocoa. (2) Spiced walnut: 1 tsp cinnamon, 1/2 tsp nutmeg, 80 g toasted walnuts.
Tips: (1) Moist crumb: stop once flour streaks vanish; overmixing toughens it. (2) Even rise: room-temperature eggs and butter; bake on the middle shelf. (3) Banana flavour: use bananas that smell sweet through the skin; pale fruit bakes bland."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
