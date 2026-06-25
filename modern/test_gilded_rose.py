"""Executed characterisation suite - pins the CURRENT COBOL behaviour (quirks included).

Standalone (no pytest): python modern/test_gilded_rose.py  -> exit 0 = all pinned, 1 = a divergence.
Each case is traced through the real COBOL order (quality, then sell_in, then post-expiry).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gilded_rose import update
from item import Item

# name, sell_in, quality -> expected_sell_in, expected_quality, note
CASES = [
    ("Normal", 5, 10, 4, 9, "degrade 1 before sell-by"),
    ("Normal", 0, 2, -1, 1, "QUIRK: single decrement after sell-by (kata expects 2)"),
    ("Normal", -1, 1, -2, 0, "quality floor at 0"),
    ("Normal", 5, 0, 4, 0, "quality>0 guard keeps it at 0"),
    ("Aged Brie", 5, 10, 4, 11, "appreciates +1"),
    ("Aged Brie", 5, 50, 4, 50, "cap at 50"),
    ("Aged Brie", 0, 10, -1, 12, "+1 then +1 again after sell-by"),
    ("Aged Brie", -1, 49, -2, 50, "post-sell-by +1 capped at 50"),
    ("Sulfuras, Hand of Ragnaros", 0, 80, 0, 80, "legendary fixed, sell_in not decremented"),
    ("Sulfuras, Hand of Ragnaros", 5, 80, 5, 80, "legendary fixed"),
    ("Sulfuras, Hand of Ragnaros", -1, 80, -1, 79, "QUIRK: decrements iff started sell_in<0"),
    ("Backstage passes to a TAFKAL80ETC concert", 12, 20, 11, 21, "+1 (outside 11)"),
    ("Backstage passes to a TAFKAL80ETC concert", 11, 20, 10, 21, "BOUNDARY: 11<11 false -> +1 only"),
    ("Backstage passes to a TAFKAL80ETC concert", 10, 20, 9, 22, "+2 within 10 days"),
    ("Backstage passes to a TAFKAL80ETC concert", 6, 20, 5, 22, "BOUNDARY: 6<6 false -> +2"),
    ("Backstage passes to a TAFKAL80ETC concert", 5, 20, 4, 23, "+3 within 5 days"),
    ("Backstage passes to a TAFKAL80ETC concert", 1, 20, 0, 23, "+3 at sell_in 1"),
    ("Backstage passes to a TAFKAL80ETC concert", 0, 20, -1, 0, "drops to 0 after concert"),
    ("Backstage passes to a TAFKAL80ETC concert", 10, 49, 9, 50, "cap at 50 mid-step"),
]


def run():
    failures = 0
    for name, s, q, es, eq, note in CASES:
        it = Item(name, s, q)
        update(it)
        ok = it.sell_in == es and it.quality == eq
        if not ok:
            failures += 1
            print(f"FAIL [{name} {s}/{q}] expected ({es},{eq}) got ({it.sell_in},{it.quality}) - {note}")
    print(f"{len(CASES) - failures}/{len(CASES)} characterisation cases pinned"
          + (" - ALL GREEN" if failures == 0 else f" - {failures} DIVERGENCE(S)"))
    return failures


if __name__ == "__main__":
    sys.exit(1 if run() else 0)
