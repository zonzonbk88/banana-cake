"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes the winning recipe (1-1000 chars) to /output/entry.txt.
"""

import os

ENTRY = (
    "First cake? Start here. One pound of everything: 454g flour, 454g butter, "
    "454g sugar, 454g eggs (about 8), 454g very ripe bananas \u2014 nearly black. "
    "Also: 1 tsp baking soda, a pinch of salt, 1 tsp vanilla. Step 1: heat the "
    "oven to 175C (350F) and butter a 9x5-inch loaf pan. Step 2: beat butter and "
    "sugar 4 minutes until pale. Step 3: add eggs one at a time, then mashed "
    "bananas and vanilla. Step 4: stir in flour, soda and salt until the flour "
    "disappears \u2014 then stop. Step 5: bake 45-55 minutes; done when a skewer "
    "comes out clean and the top springs back. Cool 10 minutes in the pan. You "
    "get a golden loaf, moist and close-crumbed, buttery at the edges, smelling "
    "of caramelised banana. Variations: marble with 100g melted dark chocolate; "
    "or spoon the same batter into 12 muffin cups and bake 20-25 minutes. Tips: "
    "ripe bananas make the flavour \u2014 green ones taste of nothing; stop "
    "stirring once the flour vanishes, or the cake turns tough; do not open the "
    "oven before 40 minutes, or the middle sinks."
)

OUTPUT_PATH = "/output/entry.txt"


def verify_entry(text):
    """Check the entry fits the bounty gate: 1-1000 chars, clean whitespace."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} out of range (1-1000)")
    if not text.strip() or text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "  " in text:
        raise ValueError("entry contains double spaces")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc


def main():
    verify_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    verify_entry(written)
    if written != ENTRY:
        raise ValueError("read-back does not match ENTRY")
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
