---
name: lucky-flight-picker
description: Randomly selects a flight destination from a list of available routes, weighted by points cost so cheaper flights have a higher chance of being picked. Use when the user can't decide where to fly, wants a surprise destination, or wants to see top picks with odds based on their points balance and a route list.
---

# lucky-flight-picker

## When to Use
- User says they can't decide where to fly
- User wants a random or surprise destination picked for them
- User provides a points balance and a list of routes and wants a weighted random draw

## When NOT to Use
- User wants real-time flight availability or live pricing
- User wants to book a flight
- User has no points balance or no route list

## Expected Inputs
1. Points balance — a single integer (e.g. 45000)
2. Route list — a CSV with columns: destination, points_cost, distance_miles

## Steps
1. Collect points balance and route CSV from user
2. Run: python scripts/pick_destination.py --points BALANCE --routes FILE
3. Present top 3 picks with odds in a fun, travel-flavored way
4. Offer to re-roll if user wants

## Output Format
Top 3 destinations with points cost and odds. Exclude unaffordable routes.
