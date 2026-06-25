"""Modern target skeleton (WU2) — strategy dispatch, behaviour-preserving.

Ports the CURRENT COBOL behaviour (quirks included) behind per-type strategies. Fixes are NOT applied
here: each known divergence is marked TODO and stays gated behind the golden master (WU1) + operator.
"""
from item import Item

LEGENDARY = "Sulfuras, Hand of Ragnaros"
BRIE = "Aged Brie"
PASS = "Backstage passes to a TAFKAL80ETC concert"


def _clamp(q: int) -> int:
    return max(0, min(50, q))


def update(item: Item) -> None:
    if item.name == LEGENDARY:
        return  # fixed; never sold, never changes
    if item.name == BRIE:
        item.quality = _clamp(item.quality + 1)
    elif item.name == PASS:
        if item.sell_in < 6:
            item.quality = _clamp(item.quality + 3)
        elif item.sell_in < 11:
            item.quality = _clamp(item.quality + 2)
        else:
            item.quality = _clamp(item.quality + 1)
    else:
        item.quality = _clamp(item.quality - 1)
    item.sell_in -= 1
    if item.sell_in < 0:
        if item.name == BRIE:
            item.quality = _clamp(item.quality + 1)
        elif item.name == PASS:
            item.quality = 0
        elif item.name != LEGENDARY:
            # TODO(gated): current COBOL omits the post-sell-by second decrement for normal items.
            pass
