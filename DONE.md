# DONE

## What was built

A make.fun bounty entry for the "One-Pan One-Perfect Omelette" bounty.

- `main.py` — Python 3 (stdlib only) script holding the judged recipe text as a
  single string literal. It reads `MAKEFUN_OUTPUT_DIR` (default `/output`),
  creates the directory if needed (including parents), and writes `entry.txt`
  as UTF-8 with exactly one trailing newline.
- `LICENSE` — MIT, copyright ardikusuma25.
- `.makefun/owner.json` — owner wallet.
- `README.md` — description plus the three required make.fun badges.
- `.gitignore` — `__pycache__/` and `/output/`.

## Verification

- Ran `MAKEFUN_OUTPUT_DIR=/tmp/.../nested/out python3 -I main.py`; the nested
  scratch directory and `entry.txt` were created.
- `cmp` against the judged text: byte-identical.
- Character count: **996** (limit 1000), file ends with exactly one newline.
- After one small improvement edit (docstring + clearer variable name), re-ran
  the program and again got a byte-identical result.
