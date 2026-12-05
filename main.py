#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Writes one complete omelette recipe to /output/entry.txt.
Python standard library only, no network, no randomness, no clock:
the same input always produces the same bytes.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "One Pan, One Perfect Omelette\n"
    "\n"
    "For one serving: 3 large eggs, 1 tbsp butter, a pinch of salt, "
    "a pinch of black pepper, 1 tbsp milk, 2 tbsp grated cheddar.\n"
    "\n"
    "1. Crack the eggs into a bowl with the milk, salt and pepper. "
    "Whisk 20 seconds until just combined.\n"
    "2. Melt the butter in a 20 cm non-stick pan over medium-low heat, "
    "about 1 minute, until it foams.\n"
    "3. Pour in the eggs. Stir gently with a spatula for 30 seconds, "
    "then let them set for 1 minute.\n"
    "4. When the top is still slightly wet, after 2-3 minutes total, "
    "sprinkle over the cheddar. Fold one third over, slide onto a warm "
    "plate.\n"
    "\n"
    "Variations: Cheese and herb - swap the cheddar for 2 tbsp Gruyere "
    "and 1 tsp chopped chives. Mushroom - fry 3 sliced mushrooms "
    "in the butter for 2 minutes before the eggs, with a pinch "
    "of thyme.\n"
    "\n"
    "Tips: 1. Do not overcook: take the pan off the heat while the top "
    "is still glossy. "
    "2. Rest 30 seconds before cutting, so the filling settles. "
    "3. Warm the plate first, a cold plate cools a hot omelette in seconds."
)


def main() -> int:
    # Gate: 1-1000 characters, UTF-8, not whitespace-only.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        print("recipe must be 1-1000 characters", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(TEXT, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != TEXT:
        print("output differs from recipe", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
