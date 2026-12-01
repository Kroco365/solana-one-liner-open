#!/usr/bin/env python3
"""Solana One-Liner Open entry.

Writes one line of copy to /output/entry.txt. The line pitches the
Solana network to someone who has never used it: it names something
real the network does well — sending money to anyone, anywhere, in
seconds for less than a cent — in plain words a non-crypto reader can
follow, with no coin, price or promised return in it.
"""

import os

LINE = "Solana lets you send money to anyone, anywhere, in seconds — for less than a cent. No bank, no waiting, no paperwork. Just open a wallet and try it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
