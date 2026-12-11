"""The 3-Ingredient Home Recipe That Tastes Expensive (max 160).

Selection notes. Candidates considered and why they lost:
- Brown-butter peas with parmesan secretly needed pasta: four items.
- Miso-butter corn was tasty, but charring corn reads as summer only.
- Eggs, chili crisp and rice is breakfast, not fine dining cosplay.
- A lemon-pasta line named lemon, pasta, cream and herbs: too many.
- Whipped ricotta toast leaned on bread nobody counted as free.
Winner: smashed potatoes, whipped feta and hot honey. Exactly three
ingredients, each cheap, none pretending to be something else. The
trick is texture: boil, smash, roast until the edges go lacy, then
salt while screaming hot so it clings. Sweet heat over salty cream
over crisp potato is a small-plate menu item wearing home clothes.
The nineteen-dollar comparison prices the illusion honestly.
"""

import os

LINE = (
    "Crispy smashed potatoes, whipped feta, hot honey: boil, smash, "
    "roast till lacy, salt while screaming hot—it eats like a $19 "
    "small plate."
)


def main() -> None:
    # Gate: one cookable line, 1-160 characters, three ingredients.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "feta" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
