"""Kitchen perfumery: inspired-by Santal 33 formula.

Writes one deterministic formula text (at most 1000 characters)
to /output/entry.txt: top, heart and base notes in grams, a
dilution ratio, mixing and maceration steps, and a patch-test
safety note for the home perfumer.
"""

import os

TEXT = (
    "Santal-inspired eau de parfum, 100g at 16% dilution "
    "(16g concentrate + "
    "84g perfumer's alcohol). Top: cardamom oil 0.8g, violet leaf "
    "absolute 0.4g. Heart: orris (iris) butter 2.2g, papyrus accord "
    "1.6g. Base: sandalwood oil 6.5g, cedarwood oil 2g, ambroxan "
    "1.5g, leather accord 1g. Dissolve the ambroxan in the alcohol, "
    "then add base, heart and top in that order, capping and "
    "shaking between each. Macerate sealed in the dark 3-4 weeks, "
    "shake daily for a week, chill 48 hours, filter, and rest one "
    "more week before bottling. Patch test on the inner elbow for "
    "24 hours before wearing; stop if irritated. Flammable: keep "
    "from flame, eyes and broken skin."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 1000 characters, not only white space.
    assert 1 <= len(TEXT) <= 1000 and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
