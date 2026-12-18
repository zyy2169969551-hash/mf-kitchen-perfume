"""DIY kitchen perfumery entry: a Libre-inspired lavender-vanilla scent.

Writes the full recipe (grams, steps, patch test) to entry.txt.
This is an original home formula inspired by the lavender / orange
blossom / vanilla accord, not a copy of any commercial product.
"""

import os
from pathlib import Path

# (ingredient, grams) for a 30.00 g batch, roughly a 5.5% eau de toilette.
FORMULA = [
    ("perfumer's alcohol (or 190-proof grain alcohol)", 25.50),
    ("distilled water", 1.50),
    ("lavender essential oil", 0.90),
    ("sweet orange essential oil", 0.30),
    ("bergamot FCF essential oil (furanocoumarin-free)", 0.30),
    ("orange blossom absolute, 10% dilution in alcohol", 0.60),
    ("vanilla absolute, 10% dilution in alcohol", 0.75),
    ("benzoin resinoid, 10% dilution in alcohol", 0.15),
]

ENTRY = """\
Kitchen Perfumery: Lavender-Vanilla, Inspired by Libre (30 g batch)

THE IDEA
Libre's signature is a tension between cool, aromatic lavender and warm,
creamy vanilla, brightened by orange blossom. This kitchen version rebuilds
that accord from weighable ingredients at about 5.5% fragrance strength
(eau de toilette level), so it wears soft and close rather than loud.

FORMULA (weigh everything on a 0.01 g kitchen scale; total = 30.00 g)
- 25.50 g  perfumer's alcohol (or 190-proof grain alcohol)
-  1.50 g  distilled water
-  0.90 g  lavender essential oil            (the cool, herbal heart)
-  0.30 g  sweet orange essential oil        (sparkling top)
-  0.30 g  bergamot FCF essential oil        (furanocoumarin-free, so it
                                              will not make skin sun-sensitive)
-  0.60 g  orange blossom absolute, 10% dilution in alcohol (floral glow)
-  0.75 g  vanilla absolute, 10% dilution in alcohol        (warm base)
-  0.15 g  benzoin resinoid, 10% dilution in alcohol        (fixes the dry-down)

STEPS
1. Put a clean, dry glass beaker or jam jar on the scale and tare it.
2. Add the lavender, sweet orange and bergamot oils first, then the orange
   blossom, vanilla and benzoin dilutions, re-taring between each addition.
3. Pour in the alcohol, swirl gently until fully dissolved and clear, then
   add the distilled water last and swirl again. If it turns slightly hazy,
   that is normal and usually clears as it rests.
4. Transfer to a dark glass spray bottle, label it with the name and date,
   and store it in a cool, dark cupboard away from heat and open flame.
5. Macerate 7-14 days, shaking gently once a day. The lavender softens and
   the vanilla rounds out noticeably after the first week.
6. If any sediment formed, pour once through a paper coffee filter into the
   final bottle. Rest one more day before wearing.

PATCH TEST (do not skip)
Before wearing it properly, spray once on the inner elbow or behind the ear
and wait a full 24 hours. If you get redness, itching, burning or a rash,
wash the area with soap and water and do not use the perfume. Never apply
undiluted essential oils to skin, keep the bottle away from eyes, children
and pets, and do not use it on broken or freshly shaved skin. If you are
pregnant, nursing, or sensitive to fragrance, check with a clinician first.

WEARING NOTES
Two sprays (neck and wrist, do not rub wrists together) give a bright
lavender-citrus opening for ~30 minutes, an orange-blossom heart, and a
soft vanilla-benzoin dry-down that lasts roughly 4-6 hours on skin and
longer on fabric. For a stronger version, remake with 24.00 g alcohol and
scale every fragrance ingredient up by 1.5x, keeping the total at 30.00 g.
"""


# Neat fragrance material in each line: the three essential oils count in
# full; the absolutes/resinoid are 10% dilutions, so only a tenth counts.
_NEAT_FRACTION = [0.0, 0.0, 1.0, 1.0, 1.0, 0.1, 0.1, 0.1]


def check(text: str) -> None:
    total = round(sum(grams for _, grams in FORMULA), 2)
    if total != 30.00:
        raise ValueError(f"formula totals {total} g, expected 30.00 g")
    neat = sum(g * f for (_, g), f in zip(FORMULA, _NEAT_FRACTION))
    load = neat / total * 100
    if not 5.0 <= load <= 6.0:
        raise ValueError(f"fragrance load {load:.2f}% is off the ~5.5% target")
    # Stronger variant in the notes must also balance to 30.00 g:
    # 24.00 g alcohol + 1.50 g water + 1.5x the 3.00 g of fragrance lines.
    fragrance_lines = sum(g for _, g in FORMULA[2:])
    if round(24.00 + 1.50 + 1.5 * fragrance_lines, 2) != 30.00:
        raise ValueError("stronger-variant maths in the notes does not balance")
    for name, grams in FORMULA:
        if f"{grams:.2f} g" not in text:
            raise ValueError(f"{name} ({grams:.2f} g) missing from entry text")
    for required in ("PATCH TEST", "24 hours", "STEPS", "FORMULA"):
        if required not in text:
            raise ValueError(f"entry is missing required section: {required}")


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
