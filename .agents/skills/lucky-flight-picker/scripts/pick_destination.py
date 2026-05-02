import argparse, csv, json, random, sys

def load_routes(path):
    routes = []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            try:
                routes.append({"destination": row["destination"].strip(), "points_cost": int(row["points_cost"].replace(",",""))})
            except: pass
    return routes

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--points", type=int, required=True)
    p.add_argument("--routes", type=str, required=True)
    p.add_argument("--picks", type=int, default=3)
    p.add_argument("--seed", type=int, default=None)
    args = p.parse_args()
    if args.seed: random.seed(args.seed)
    routes = load_routes(args.routes)
    affordable = [r for r in routes if r["points_cost"] <= args.points]
    excluded = [r["destination"] for r in routes if r["points_cost"] > args.points]
    if not affordable:
        print(json.dumps({"error": "Cannot afford any destination.", "points_balance": args.points}))
        return
    weights = [1/r["points_cost"] for r in affordable]
    total = sum(weights)
    norm = [w/total for w in weights]
    picks = random.choices(affordable, weights=norm, k=min(args.picks, len(affordable)))
    print(json.dumps({"points_balance": args.points, "picks": [{"rank": i+1, "destination": p["destination"], "points_cost": p["points_cost"], "odds": f"{norm[affordable.index(p)]*100:.1f}%"} for i,p in enumerate(picks)], "excluded": excluded}, indent=2))

main()
