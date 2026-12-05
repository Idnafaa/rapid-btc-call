#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes one committed Bitcoin call to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 160 characters. The call below was made
on 2026-12-05 at ~07:50 WIB with BTC at $44,770 (CoinGecko spot, cross-checked
at $44,661 on Coinbase): down 15.4% in 24 hours and 25.2% in a week, with an
intraday capitulation wick to $42,615 against a 24h high of $53,521.
"""

import os
from pathlib import Path

# The call itself: one direction (up), one level ($48k), one timeframe
# (24 hours), one signal — the $42.6k wick shows the forced selling climaxed,
# and the shorts who pressed into it are trapped above a rising floor, so
# their covering fuels the bounce. The closing clause keeps it honest: after
# a -15% day this is a relief rally inside a weekly downtrend, not a bottom.
CALL = (
    "BTC bounces off the $42.6k capitulation wick toward $48k within 24 hours "
    "as trapped shorts cover, but it is a relief rally inside a downtrend, "
    "not a bottom."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = CALL.strip()
    assert 1 <= len(text) <= 160, f"call must be 1-160 chars, got {len(text)}"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars")


if __name__ == "__main__":
    main()
