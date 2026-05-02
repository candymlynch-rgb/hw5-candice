# lucky-flight-picker

A reusable AI skill that randomly selects a flight destination from your available routes, weighted so cheaper flights have a higher chance of being picked.

## What It Does

You give it your points balance and a list of routes (CSV). The script filters out destinations you can't afford, assigns each affordable route a weight inversely proportional to its points cost, and draws a weighted random top 3 with odds shown. The model then presents the results in a fun, travel-flavored way.

## Why I Built This

I work at an airline and play the lottery — so I liked the idea of combining both worlds. Deciding where to fly with points is genuinely hard: there are too many options and it's easy to always default to the same safe choice. This skill adds a little randomness and surprise, while still favoring the deals.

The script is genuinely load-bearing here. Weighted random sampling on numeric data is exactly the kind of thing a language model gets wrong — it will fake randomness, miscalculate probabilities, or silently ignore the weighting logic. The Python script handles all of that deterministically and correctly.

## How to Use

1. Prepare a CSV with your available routes:
   ```
   destination,points_cost,distance_miles
   Tokyo,35000,6740
   Miami,12000,1200
   Las Vegas,9000,1400
   ```

2. Run the script directly:
   ```bash
   python .agents/skills/lucky-flight-picker/scripts/pick_destination.py \
     --points 45000 \
     --routes my_routes.csv
   ```

3. Or invoke it through an agent — the skill is discoverable via its name and description. Ask something like:
   > *"I have 45,000 points and can't decide where to fly. Pick something for me."*

### Options

| Flag | Description | Default |
|------|-------------|---------|
| `--points` | Your points balance (required) | — |
| `--routes` | Path to routes CSV (required) | — |
| `--picks` | Number of top picks to return | 3 |
| `--seed` | Random seed for reproducibility | None |

## What the Script Does

`scripts/pick_destination.py`:
- Loads and validates the CSV (skips bad rows with warnings)
- Filters out destinations the user can't afford
- Computes inverse-cost weights (`weight = 1 / points_cost`)
- Normalizes weights and runs weighted sampling without replacement
- Returns a JSON object with top picks, odds, and excluded destinations

If the user can't afford anything, it returns a clear error with how many more points they need.

## Test Cases

**Normal case** (45,000 points):
```json
{
  "picks": [
    {"rank": 1, "destination": "New York", "points_cost": 11000, "odds": "17.5%"},
    {"rank": 2, "destination": "Tokyo", "points_cost": 35000, "odds": "5.5%"},
    {"rank": 3, "destination": "Miami", "points_cost": 12000, "odds": "16.0%"}
  ],
  "excluded": ["Sydney"]
}
```

**Edge case** (10,000 points — only one affordable destination):
```json
{
  "picks": [{"rank": 1, "destination": "Las Vegas", "points_cost": 9000, "odds": "100.0%"}],
  "excluded": ["Tokyo", "Cancun", "London", ...]
}
```

**Decline case** (5,000 points — can't afford anything):
```json
{"error": "You cannot afford any destination on this list.", "points_needed": 4000}
```

## What Worked Well

- The inverse-cost weighting formula is simple and intuitive — cheaper = more likely, but everything affordable gets a shot
- The script handles bad data gracefully (missing columns, non-numeric costs, zero costs)
- The JSON output is clean and easy for a model to present conversationally
- The `--seed` flag makes results reproducible for testing

## Limitations

- Works only with user-provided route data — no live flight or points API
- Does not account for distance in weighting (only cost)
- Does not handle one-way vs round-trip distinction
- Points costs in the CSV must be manually kept up to date

## Video Walkthrough

https://youtu.be/pFMG4CEexVY

## Folder Structure

```
hw5/
├── .agents/
│   └── skills/
│       └── lucky-flight-picker/
│           ├── SKILL.md
│           ├── scripts/
│           │   └── pick_destination.py
│           ├── references/
│           │   └── weighting-logic.md
│           └── assets/
│               └── sample_routes.csv
└── README.md
```
