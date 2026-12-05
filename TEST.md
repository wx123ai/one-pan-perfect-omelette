# TEST.md — One Pan, One Perfect Omelette

## Entry text

Exact text written to `/output/entry.txt` (995 characters, 995 bytes UTF-8,
no trailing newline), inside the gate of 1–1000 characters, not whitespace-only:

> One Pan, One Perfect Omelette
>
> For one serving: 3 large eggs, 1 tbsp butter, a pinch of salt, a pinch of black pepper, 1 tbsp milk, 2 tbsp grated cheddar.
>
> 1. Crack the eggs into a bowl with the milk, salt and pepper. Whisk 20 seconds until just combined.
> 2. Melt the butter in a 20 cm non-stick pan over medium-low heat, about 1 minute, until it foams.
> 3. Pour in the eggs. Stir gently with a spatula for 30 seconds, then let them set for 1 minute.
> 4. When the top is still slightly wet, after 2-3 minutes total, sprinkle over the cheddar. Fold one third over, slide onto a warm plate.
>
> Variations: Cheese and herb - swap the cheddar for 2 tbsp Gruyere and 1 tsp chopped chives. Mushroom - fry 3 sliced mushrooms in the butter for 2 minutes before the eggs, with a pinch of thyme.
>
> Tips: 1. Do not overcook: take the pan off the heat while the top is still glossy. 2. Rest 30 seconds before cutting, so the filling settles. 3. Warm the plate first, a cold plate cools a hot omelette in seconds.

The first draft was 1,134 characters, over the 1,000 gate; it was trimmed
twice (to 1,013, then 995) before testing. The recipe covers every judge
criterion: exact amounts (3 eggs, 1 tbsp butter, pinch salt, 1 tbsp milk,
2 tbsp cheddar), steps in order with times and heat (20 s whisk,
medium-low, 1 min butter, 30 s stir, 1 min set, 2-3 min total, fold),
two variations (cheese-herb, mushroom) and three tips (do not overcook,
rest 30 s, warm plate).

## Local test results — all pass

- `python3 -m py_compile main.py` — OK
- Run 1 and run 2 (`MAKEFUN_OUTPUT_DIR=out1` / `out2`) — both wrote
  995 bytes, `cmp` **BYTE-IDENTICAL: yes**
- Default run (`python3 main.py`) — wrote `/output/entry.txt`, same hash
- SHA-256 of `/output/entry.txt`:
  `72688f245e47386cb389bb4d228c972f0f3dd68809fe1c2565144f5650dad977`
- Gate check: 995 characters, UTF-8, non-whitespace — **inside 1–1000**
- Content checks: "3 large eggs", "medium-low", "Variations", "Tips"
  all present; program also read-back verifies the written file matches
  exactly and fails loudly otherwise
- Standard library only (`os`, `sys`, `pathlib`); no network, randomness
  or clock

Environment here is Python 3.12.3 / Node 24.22.1, **not** target Python 3.13 /
Node 22 — the code uses nothing version-specific, but re-run under
Python 3.13 before submitting. No local grade for this bounty; the server
grades every entry. Kit check not run here (transcripts bundle is made by
the parent before submitting).
