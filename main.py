"""Midnight Pantry Rescue entry: writes the recipe card to /output/entry.txt.

Python standard library only.
"""

import os

CARD = """MUG-RATIO PEANUT NOODLES — no chopping, 10 minutes
Serves 1. Sauce ratio: 3-2-1-1.

YOU NEED
90 g spaghetti (or 1 instant-noodle block, ~85 g)
3 tbsp (48 g) peanut butter
2 tbsp soy sauce
1 tbsp rice vinegar (or lime juice)
1 tbsp sugar or honey
1-2 tsp chilli crisp or chilli oil
Optional: 1 egg, a handful of frozen peas

METHOD
1. Boil noodles in salted water until just tender: 8 min spaghetti, 3 min instant. Peas in for the last 2 min.
2. Meanwhile whisk peanut butter, soy, vinegar, sugar and chilli crisp in your eating bowl.
3. Save 150 ml hot noodle water. Whisk it into the sauce a splash at a time until it pours like double cream.
4. Drain, tip noodles into the bowl, toss 30 seconds until glossy. Top with the egg if using.

PRO TIP
Temper, don't dump: gradual hot water stops the sauce seizing into clumps. If it tightens, loosen with a spoonful of hot water, never oil — starch restores the shine.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
