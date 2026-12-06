#!/usr/bin/env python3
"""The Scarcer Supply — one-line entry for Gold or Bitcoin: One Line, One Year Out.

Writes the final line to /output/entry.txt. The line names Bitcoin as the
better store of value a year from today and gives the reason: post-halving
issuance under 1% a year against gold miners' ~1.5%, facing the risk that
ETF inflows stall for a quarter and still landing the pick.
"""
import os

ENTRY = "Bitcoin: issuance under 1% a year after the halving, vs gold miners' ~1.5%; if ETF inflows stall a quarter, scarcer supply wins the year."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
