#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun entry.

Writes a tight, evidence-based BTC forecast for Christmas Day 2026 to
entry.txt. Python 3 stdlib only, no network, no secrets, no file reads
outside this repository.
"""

import os
import sys

# Chosen call: $45,000 on Christmas Day 2026, range $42,000-$48,500,
# 65% confidence. Price at decision time: CoinGecko BTC/USD $47,478
# (+2.10% in 24h), read 2026-12-08 07:09:57 WIB.
ENTRY_TEXT = (
    "Bitcoin trades at $47,478 on 8 December, up 2.1% in 24 hours but still "
    "nursing a 13.9% crash on 4 December. The driver that matters is ETF "
    "flow, and it is decisively negative: US spot ETFs lost $1.38B in the "
    "first four December sessions, $6.2B in November, and $8.22B since "
    "30 October, with outflows on 22 of 25 sessions. Cumulative inflows "
    "since January 2024 still stand at $49.5B, so this is distribution, not "
    "capitulation, and the bounce shows dip buyers exist. Thin "
    "Christmas-week liquidity will amplify moves in both directions. Call: "
    "$45,000 on Christmas Day, range $42,000-$48,500, 65% confidence. "
    "Wrong if ETFs print three straight inflow days or BTC reclaims "
    "$50,000; a break below $42,000 opens $38,000."
)


def main() -> int:
    text = ENTRY_TEXT
    # Gate (from the kit): entry.txt must be UTF-8 text of 1 to 800
    # characters, not only white space.
    assert isinstance(text, str)
    assert 1 <= len(text) <= 800, f"entry length {len(text)} outside 1-800"
    assert text.strip(), "entry is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
