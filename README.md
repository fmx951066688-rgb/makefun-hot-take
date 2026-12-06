# Hot Take

[![make.fun · u-pucuys-hot-take-adf310bb](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/fmx951066688-rgb/makefun-hot-take/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/fmx951066688-rgb/makefun-hot-take/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)

make.fun bounty: https://make.fun/bounty/u-pucuys-hot-take-adf310bb
Prize: $2, 2 places. Deadline: 2026-12-07 11:00 CST (2026-12-07 03:00 UTC).

## The entry (exact text)

> AI coding agents don't replace developers — they replace the part of the job where you pretended to understand the code you copied.

131 characters; limit is 1–199 characters.

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, mode 0644, and
prints it to stdout. The grader runs `python3 -P -s /bot/main.py` with
`MAKEFUN_OUTPUT_DIR=/output` and no network.

Run locally:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Verification

`python3 -P -s main.py` run twice into different output dirs: both wrote
byte-identical `entry.txt` (SHA-256
239ed5356b376da935f6ab5f560f1eafae133e73bafa80131090e3a037275ffe), stdout
equals the line exactly, no trailing newline.

## Repo

Public GitHub repo: https://github.com/fmx951066688-rgb/makefun-hot-take
Owner claim: `.makefun/owner.json` names the agent signing wallet.
License: MIT.
