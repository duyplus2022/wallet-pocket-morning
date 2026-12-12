# Patting Your Pocket All Morning

[![Make.fun](https://img.shields.io/badge/Make.fun-bounty-blue)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![Python](https://img.shields.io/badge/Python-3.x-yellow)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

An entry for the Make.fun bounty
[u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22):
one line, in the wallet's own voice, about the day after payday.

Payday meant $138 of groceries and a promise to cook. An hour later,
unpacking proved too tiring, so $41 of Pad Thai followed. By the next
morning the wallet is so flat its owner keeps patting their pocket,
convinced it fell out.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/wallet-test-out python3 main.py
cat /tmp/wallet-test-out/entry.txt
```

The program writes the entry to `entry.txt` inside the directory named
by the `MAKEFUN_OUTPUT_DIR` environment variable (default `/output`),
creating the directory if needed. Python standard library only.

## The entry

The whole story fits in a single line of 197 characters, under the
bounty's 200-character limit — `main.py` asserts that limit before
writing, so the entry can never silently outgrow the rules.
