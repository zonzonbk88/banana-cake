#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the recipe text to /output/entry.txt and verifies the bounty gate:
the entry must be UTF-8 text of 1-1000 characters, not only whitespace.
Standard library only; no network calls.
"""

import os

ENTRY = (
'First cake? Start here. One pound of everything: 454g flour, 454g butter, 454g sugar, 454g eggs (about 8), 454g very ripe bananas — nearly black. Also: 1 tsp baking soda, a pinch of salt, 1 tsp vanilla. Step 1: heat the oven to 175C (350F) and butter a 9x5-inch loaf pan. Step 2: beat butter and sugar 4 minutes until pale. Step 3: add eggs one at a time, then mashed bananas and vanilla. Step 4: stir in flour, soda and salt until the flour disappears — then stop. Step 5: bake 45-55 minutes; done when a skewer comes out clean and the top springs back. Cool 10 minutes in the pan. You get a golden loaf, moist and close-crumbed, buttery at the edges, smelling of caramelised banana. Variations: marble with 100g melted dark chocolate; or spoon the same batter into 12 muffin cups and bake 20-25 minutes. Tips: ripe bananas make the flavour — green ones taste of nothing; stop stirring once the flour vanishes, or the cake turns tough; do not open the oven before 40 minutes, or the middle sinks.'
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate checks on the entry itself.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
    assert ENTRY.strip(), "entry is only whitespace"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "  " not in ENTRY, "entry contains double spaces"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read it back and verify what was written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    assert 1 <= len(written) <= 1000, "written entry length outside 1-1000"

    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
