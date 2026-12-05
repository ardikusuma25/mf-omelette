"""Emit the judged omelette recipe to entry.txt in the make.fun output directory."""

import os
from pathlib import Path

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

RECIPE = """NEVER-RUBBERY CHEESE OMELETTE (serves 1)
3 eggs (room temperature), 14 g butter, 1 tsp cold water, 1/4 tsp salt, pinch of pepper, 30 g grated cheddar, 1 spring onion, chopped.
1. Whisk eggs, water and salt with a fork for 1 minute, till pale. Rest 5 min: the salt must dissolve first.
2. 20 cm non-stick pan, medium-low heat, 90 seconds. Butter in: foam, not brown. If it browns, lift the pan off 10 seconds.
3. Eggs in. After 10 seconds, drag set edges to the centre, tilting so raw egg flows underneath, for 90 seconds.
4. Top set at edges, still glossy: cheddar and spring onion on one half.
5. Fold, slide onto a warm plate, rest 30 seconds. Leftover heat finishes it: soft, golden, never rubbery.
Variations: (1) Western: swap cheese for 2 tbsp diced pepper and onion, pre-cooked and drained. (2) Souffle-light: whisk 1 white to soft peaks, fold through at step 1.
Fluffy tips: low heat the whole way; off the heat while the top still shines; salt in the bowl, never at the table.
"""


def main() -> None:
    """Write RECIPE to entry.txt, creating the output directory if missing."""
    output_root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_root.mkdir(parents=True, exist_ok=True)
    entry_path = output_root / ENTRY_FILENAME
    entry_path.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {len(RECIPE)} characters to {entry_path}")


if __name__ == "__main__":
    main()
