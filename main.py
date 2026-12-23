#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Santal 33 formula, weighed in grams.

The program prints one concise recipe card to /output/entry.txt.
The concentrate is built to exactly 20.00 g, then diluted with
80.00 g of perfumer's alcohol for a 100 g bottle at 20% strength,
so every number on the card can be checked on a kitchen scale.
"""

# (note name, grams) grouped the way a perfumer weighs them out:
# heavy base materials first in the beaker, bright top notes last,
# so the volatile cardamom and bergamot are not lost while stirring.
TOP = [
    ("cardamom CO2", 0.60),
    ("bergamot FCF", 0.80),
    ("violet leaf abs.", 0.10),
]

HEART = [
    ("iris butter", 0.50),
    ("papyrus oil", 0.70),
    ("Virginia cedar", 2.20),
]

BASE = [
    ("sandalwood (AU)", 3.00),
    ("Javanol", 1.60),
    ("Iso E Super", 6.00),
    ("Ambroxan", 2.00),
    ("Cashmeran", 1.50),
    ("leather accord", 0.60),
    ("vanillin", 0.40),
]

CONCENTRATE_G = 20.00
ALCOHOL_G = 80.00


def group_line(label, notes):
    """Render one note group as 'Label: name 0.00 g; name 0.00 g'."""
    parts = [f"{name} {grams:.2f} g" for name, grams in notes]
    return f"{label}: " + "; ".join(parts)


def total(notes):
    return round(sum(grams for _name, grams in notes), 2)


def build_card():
    top_g = total(TOP)
    heart_g = total(HEART)
    base_g = total(BASE)
    concentrate = round(top_g + heart_g + base_g, 2)
    assert concentrate == CONCENTRATE_G, concentrate
    bottle = round(concentrate + ALCOHOL_G, 2)
    lines = [
        "Santal Bench 33 - inspired-by EDP, 100 g (20% concentrate)",
        f"Concentrate {concentrate:.2f} g:",
        group_line("Top", TOP),
        group_line("Heart", HEART),
        group_line("Base", BASE),
        (
            f"Adds up: top {top_g:.2f} + heart {heart_g:.2f} + "
            f"base {base_g:.2f} = {concentrate:.2f} g."
        ),
        (
            f"Dilution: stir into {ALCOHOL_G:.2f} g perfumer's alcohol "
            f"(96% ethanol); {concentrate:.0f} + {ALCOHOL_G:.0f} = "
            f"{bottle:.0f} g, 20% EDP."
        ),
        (
            "Method: weigh base into amber glass, warm gently to "
            "dissolve Ambroxan/vanillin, stir in heart, top last; rest "
            "48 h, dilute, shake daily a week, macerate dark/cool "
            "4-6 weeks; chill, filter if hazy, rest a week."
        ),
        (
            "Wear: creamy sandalwood leads, dry cedar-papyrus, "
            "violet-cardamom lift, soft leather-Ambroxan drydown."
        ),
        (
            "Patch test: one spray inside the elbow, wait 24-48 h; stop "
            "if redness or itching. Avoid eyes/broken skin; flammable. "
            "Home blend, not for sale - follow supplier IFRA limits."
        ),
    ]
    return "\n".join(lines) + "\n"


def main():
    import os

    card = build_card()
    assert 1 <= len(card) <= 1000, len(card)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(card)


if __name__ == "__main__":
    main()
