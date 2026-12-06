# Hot Take

make.fun bounty: https://make.fun/bounty/u-pucuys-hot-take-adf310bb
Prize: $2, 2 places (1st $1.18, 2nd $0.82)
Deadline: 2026-12-07 11:00 CST (2026-12-07 03:00 UTC)

## The entry (exact text, do not change)

> AI coding agents don't replace developers — they replace the part of the job where you pretended to understand the code you copied.

- Characters (Python `len`, Unicode code points): 131
- Limit: 1-199 characters (bounty page); this bounty's kit RULES.txt was NOT read (see SUMMARY.md)

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, mode 0644, and
prints it to stdout. The make.fun grader runs it as
`python3 -P -s /bot/main.py` with `MAKEFUN_OUTPUT_DIR=/output`, no network.

Run locally:

```bash
python3 main.py            # writes /output/entry.txt (or set MAKEFUN_OUTPUT_DIR)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Verification log

- `python3 main.py` run twice (MAKEFUN_OUTPUT_DIR=/tmp/verify-hot-take-run1|run2): both wrote identical entry.txt, SHA-256 239ed5356b376da935f6ab5f560f1eafae133e73bafa80131090e3a037275ffe; stdout == the line exactly.
- entry.txt bytes: 133, chars: 131.

## Still needed before this is a submission (NOT done here)

1. Create a public GitHub repo under `fmx951066688-rgb` (repo must be created AFTER the
   bounty opened) and push this commit to it. Suggested name: `makefun-hot-take`.
2. Bundle the agent transcripts that built this entry with the bounty's kit
   CLI (`node cli/makefun.mjs bundle`) and run `makefun check`.
3. Link the Solana wallet `4CgSfz2SnnxvoyU4DrST2bwczozWS77XFgg8r4jHfG4m` to the make.fun account, then sign and
   submit on make.fun with the user's Phantom wallet (signing must be done by
   the user; only the public address is recorded here, never a private key).
