"""Emit the judged omelette recipe to entry.txt in the make.fun output directory."""

import os
from pathlib import Path

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

RECIPE = """THE NEVER-RUBBERY CHEESE OMELETTE (serves 1)
You need: 3 eggs, 1 tbsp milk, 1/4 tsp salt, a pinch of black pepper, 10 g butter, 30 g grated cheddar, 1 spring onion (green part, sliced).
1. Whisk eggs, milk, salt and pepper 30 seconds until no white streaks remain, then rest 5 minutes. Air beaten in now makes it fluffy; cold eggs cook unevenly and toughen.
2. Heat a 20 cm nonstick pan on medium-low (3 of 10) for 1 minute. Add butter; swirl until it foams but does not brown, 30 seconds.
3. Pour in the eggs. Wait 10 seconds, then drag a spatula slowly from edges to centre, letting runny egg fill the gaps. Low heat is the secret: high heat makes omelettes rubbery.
4. After 90 seconds the top looks glossy and just wet. Scatter cheddar and spring onion over one half.
5. Fold the other half over. Rest 20 seconds, then slide onto a warm plate, where it finishes: golden, soft, never brown.
Variations: swap cheddar for 30 g feta + 5 halved cherry tomatoes, or whisk in 1 tsp sambal for heat.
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
