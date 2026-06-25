"""Behaviour-preserving port of the real GnuCOBOL Gilded Rose update.

Reproduces the CURRENT COBOL behaviour exactly, including quirks (pinned, not fixed):
  - normal items get only ONE decrement after sell-by (no doubling);
  - Sulfuras decrements by 1 only if it STARTS at sell_in < 0 with quality > 0;
  - no >50 clamp beyond the per-step `< 50` guards.
"""
LEGENDARY = "Sulfuras, Hand of Ragnaros"
BRIE = "Aged Brie"
PASS = "Backstage passes to a TAFKAL80ETC concert"


def update(item):
    name, sell_in, quality = item.name, item.sell_in, item.quality

    # step 1: pre-decrement quality change (on the INCOMING sell_in)
    if name not in (BRIE, PASS):
        if quality > 0 and name != LEGENDARY:
            quality -= 1
    else:
        if quality < 50:
            quality += 1
        if name == PASS:
            if sell_in < 11 and quality < 50:
                quality += 1
            if sell_in < 6 and quality < 50:
                quality += 1

    # step 2: sell_in decrement (never for Sulfuras)
    if name != LEGENDARY:
        sell_in -= 1

    # step 3: post-sell-by branch
    if sell_in < 0:
        if name != BRIE:
            if name != PASS:
                if quality > 0 and name == LEGENDARY:
                    quality -= 1
            else:
                quality = 0
        else:
            if quality < 50:
                quality += 1

    item.sell_in = sell_in
    item.quality = quality
