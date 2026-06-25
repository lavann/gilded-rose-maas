# Gilded Rose — business rules + divergences (WU3)

## Intended rules (kata)
- Normal items: quality -1/day, -2/day after sell-by; quality in [0,50].
- Aged Brie: appreciates (+1, +2 after sell-by), capped 50.
- Sulfuras: legendary — never sold, quality fixed (80), never changes.
- Backstage passes: +1; +2 within 10 days; +3 within 5 days; drops to 0 after the concert.

## Divergences observed in the current COBOL (HAZARDS — pinned, not fixed)
1. **Normal items miss the post-sell-by second decrement** — only -1 after expiry. (current-behaviour bug)
2. **Odd Sulfuras guard under sell-in<0** — a `quality-1` branch gated on name = Sulfuras that the
   legendary rule should make unreachable. Flagged for review; behaviour pinned by the golden master.
3. **Control flow uses GO TO** and **name-based magic-string dispatch** — modernisation hazards, not behaviour.

No fix is applied until the golden-master net (WU1) is green and the operator authorises a behaviour change.
