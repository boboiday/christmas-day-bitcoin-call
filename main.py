#!/usr/bin/env python3
"""Christmas Day Bitcoin Call - make.fun bounty entry.

Prints the entry to stdout and writes it to /output/entry.txt.
Stdlib only. No network access, no git history, no reads outside this repo.
All market figures were researched at build time (7 Dec 2026) and baked in.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,760 on 7 Dec 2026, up 8.6% in 24h after a "
    "capitulation low near $40,864 on 5 Dec, its lowest since Jan 2024; the "
    "6 Dec close was $46,386.\n\n"
    "The washout cleared leverage: open interest fell $3.65bn on 4-5 Dec to "
    "$14.49bn, a two-year low, Binance alone down $1.55bn. Some $675m of "
    "positions were liquidated in 24h, 57% longs, and funding is near "
    "0.0037%, so longs are no longer crowded.\n\n"
    "The counterweight is ETF selling: US spot funds lost $1.799bn net from "
    "30 Nov to 4 Dec, the second-biggest weekly outflow ever, "
    "including $535.7m on 4 Dec.\n\n"
    "Call: $52,000 on Christmas Day 2026, range $48,000-$55,000, confidence "
    "55%. Assumes ETF outflows slow and the Fed decision this week brings no "
    "rate shock. Wrong if weekly ETF outflows top $1bn or BTC closes below "
    "$44,000."
)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
