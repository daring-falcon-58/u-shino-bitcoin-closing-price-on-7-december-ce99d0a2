#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry program.

Writes the chosen call to /output/entry.txt: exactly one exact Bitcoin price
in USD for the Binance BTC/USDT daily close on 7 December 2026, plus one
sentence of concrete reasoning naming the level behind that number.

The call ($44,411) is earned in ANALYSIS.md: venue-native Binance candles
fetched 2026-12-06 04:22 WIB — the $40,833 crash low held twice on
six-times-normal capitulation volume, and the recovery stalled at $44,411,
the highest hourly close since that low, under $45,000 resistance.
Backtest over the last 24h of 1h candles: n=1, sample too small, so the call
leans on trend + structure, not a hit-rate number. Daily trend is bearish,
1h is basing — the disagreement is stated in ANALYSIS.md, not hidden.
"""

import os
import re

ENTRY_TEXT = (
    "$44,411, the highest hourly close since the $40,833 low held twice on "
    "six-times-normal capitulation volume, where the recovery stalled under "
    "$45,000 resistance."
)

MAX_CHARS = 240

# Dollar amounts in the text: the call itself ($44,411) plus the two levels
# the reasoning names ($40,833, $45,000). The gate forbids a SECOND price
# call, so it requires the call to be first and unique, and the reasoning
# levels to appear only in their fixed positions after it — a rival price
# anywhere else fails the check.
PRICE_RE = re.compile(r"\$\d{2,3},\d{3}")


def main():
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    prices = PRICE_RE.findall(text)
    assert prices == ["$44,411", "$40,833", "$45,000"], (
        f"entry must open with the single price call $44,411 followed only by "
        f"the two reasoning levels, got {prices}"
    )
    assert text.endswith("."), "entry must be one complete sentence"
    # The reasoning levels are allowed as context, but they must not read as
    # a second call: they appear only after "since" / "under", never as a
    # standalone figure at the start of the text.
    assert text.startswith("$44,411"), "entry must open with the single price call"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
