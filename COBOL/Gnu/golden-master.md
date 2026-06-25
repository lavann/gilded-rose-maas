# Golden-master characterisation cases (WU1) — pins CURRENT behaviour, quirks included

| name | sell_in | quality | -> sell_in | -> quality | rule family |
|---|---|---|---|---|---|
| Elixir (normal) | 10 | 20 | 9 | 19 | degrade 1 before sell-by |
| Elixir (normal) | 0 | 20 | -1 | 19 | NOTE: current COBOL drops only 1 after sell-by (expected 2) — pinned as-is |
| Aged Brie | 2 | 0 | 1 | 1 | appreciates |
| Aged Brie | -1 | 49 | -2 | 50 | appreciates x2 after sell-by, capped 50 |
| Sulfuras | 0 | 80 | 0 | 80 | legendary, fixed |
| Backstage | 11 | 20 | 10 | 21 | +1 outside 10 days |
| Backstage | 10 | 20 | 9 | 22 | +2 within 10 days |
| Backstage | 5 | 20 | 4 | 23 | +3 within 5 days |
| Backstage | 0 | 20 | -1 | 0 | drops to 0 after concert |

Capture method: run the current GnuCOBOL `GildedRose` over `in-items`, record `items` verbatim.
This net gates every behaviour-changing thread. A thin net => escalate to specialist-hart, do not weave.
