# Gilded Rose (COBOL) - hazards + divergences (real analysis)

Found by reasoning over the real `COBOL/Gnu/GildedRose.cbl`, corroborated by live hart-os governed runs
and pinned by the executed characterisation suite (`modern/test_gilded_rose.py`).

## Current-behaviour divergences (PINNED, not fixed - need golden master + operator before any fix)
1. **Normal items miss the post-sell-by second decrement.** After sell-by a normal item degrades by 1,
   not 2 (kata intends double speed). The COBOL's `sell_in<0` branch has no normal-item decrement.
2. **Sulfuras is not fully legendary.** It decrements by 1 if it STARTS at `sell_in<0` with `quality>0`
   (the `sell_in<0 & name=Sulfuras` guard is reachable for a negative starting sell_in). A true
   legendary item should never change.

## Modernisation hazards (structure, not behaviour)
3. **`GO TO` control flow** - the update loop is driven by `GO TO`, not a structured loop.
4. **Magic-string name dispatch** - item types are exact string matches; an unknown name silently
   takes the normal path.

## Note on the analysis tier
A live hart-os deputy run mis-evaluated the Backstage `sell_in==11` boundary (`11<11` treated as true,
giving +2). The executed characterisation suite pins the correct value (+1). This is the test gate
earning its place: generated logic is only as trustworthy as the net that gates it.
