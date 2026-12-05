#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact BTC price call plus one sentence of reasoning
to /output/entry.txt. Pure Python stdlib, no network, no secrets.
"""

import os

# The call: Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07.
CALL_PRICE_USD = 45600

# One sentence of reasoning, naming concrete levels from the build-time
# market snapshot (2026-12-05 17:55 UTC): BTC $44,430, -11.57% in 24h,
# 24h high $50,140, 24h low $41,034 (CoinGecko + Coinbase spot).
REASON = (
    "After an 11.5% flush to its $41,034 intraday low, buyers defend the "
    "$44,000 zone and the relief bounce targets the midpoint of the day's "
    "$50,140-$41,034 range."
)

ENTRY_TEXT = f"Bitcoin closes at ${CALL_PRICE_USD:,} on 7 December. {REASON}"

# Gate: the entry must be UTF-8 text of 1 to 280 characters, not only
# whitespace, with exactly one price called (one "$N" in the call itself).
assert 1 <= len(ENTRY_TEXT) <= 280, f"entry length {len(ENTRY_TEXT)} out of range"
assert ENTRY_TEXT.strip(), "entry must not be only whitespace"


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} chars to {out_path}")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
