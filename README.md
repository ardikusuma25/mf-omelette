# One-Pan One-Perfect Omelette

[![make.fun bounty](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/ardikusuma25/mf-omelette/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/ardikusuma25/mf-omelette/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

A make.fun bounty entry that writes a single-serve, low-heat cheese omelette
recipe to `entry.txt`. The recipe is timed step by step, explains why low heat
and a rested egg mix keep the omelette soft, and lists two variations at the
end.

## Running it

```sh
python3 main.py
```

The script writes `entry.txt` into the directory named by
`MAKEFUN_OUTPUT_DIR`, or `/output` if that variable is unset. It creates the
directory first if it doesn't exist. Python 3 standard library only.

## Files

- `main.py` holds the recipe text and the write logic.
- `.makefun/owner.json` holds the bounty owner wallet.
