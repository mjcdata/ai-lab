"""Generate a local, ignored true-shooting review artifact from existing caches."""
import argparse
from collections import defaultdict
import hashlib
import heapq
import json
import math
from pathlib import Path
from statistics import fmean, pstdev

from nba_player_similarity.preparation import number
from nba_player_similarity.seasonal import CURRENT, FEATURES, load

WEIGHT = 0.25


def true_shooting(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[str(row["PLAYER_ID"])].append(row)
    result = {}
    for player, games in groups.items():
        values = [[number(game.get(k)) for k in ("PTS", "FGA", "FTA")] for game in games]
        if any(v is None or v < 0 for game in values for v in game):
            continue
        pts, fga, fta = map(sum, zip(*values))
        denominator = 2 * (fga + 0.44 * fta)
        if denominator > 0:
            result[player] = 100 * pts / denominator
    return result


def compare(target, candidates, shooting, weight=WEIGHT):
    a = shooting[(target["season"], target["PLAYER_ID"])]
    def scored():
        for candidate in candidates:
            if candidate["PLAYER_ID"] == target["PLAYER_ID"]:
                continue
            b = shooting[(candidate["season"], candidate["PLAYER_ID"])]
            delta = (b[1] - a[1])**2 * weight
            base = math.fsum((candidate["z"][k] - target["z"][k])**2 for k in FEATURES)
            yield (base + delta, candidate["season"], candidate["PLAYER_ID"], candidate, b[0], delta)
    closest = heapq.nsmallest(5, scored(), key=lambda item: item[:3])
    return {
        "referenceTrueShooting": a[0],
        "candidateCount": sum(p["PLAYER_ID"] != target["PLAYER_ID"] for p in candidates),
        "comparisons": [{
            "player_id": pid, "season": season, "name": p["name"], "distance": math.sqrt(squared),
            "checkpoint": {k: p[k] for k in ("games", "cumulative_minutes", "GAME_DATE")},
            "trueShooting": {"reference": a[0], "comparison": rate, "contribution": delta},
            "features": {k: {
                "reference": target["per36"][k], "comparison": p["per36"][k],
                "difference": p["per36"][k] - target["per36"][k],
                "reference_z": target["z"][k], "comparison_z": p["z"][k],
                "squared_distance_contribution": (p["z"][k] - target["z"][k]) ** 2,
            } for k in FEATURES},
        } for squared, season, pid, p, rate, delta in closest],
    }


def generate(data, snapshots, sample=()):
    pointer = json.loads((snapshots / "current.json").read_bytes())
    snapshot = pointer["snapshot_id"]
    manifest_bytes = (snapshots / "releases" / snapshot / "manifest.json").read_bytes()
    if hashlib.sha256(manifest_bytes).hexdigest() != pointer["manifest_sha256"]:
        raise ValueError("Snapshot manifest integrity check failed")
    manifest = json.loads(manifest_bytes)
    model, hashes = load(data)
    if hashes != manifest["source_sha256"]:
        raise ValueError("Raw caches must match the reviewed baseline snapshot")
    profiles = defaultdict(list)
    for p in model.records:
        profiles[p["season"]].append(p)
    shooting = {}
    for season, players in profiles.items():
        rates = true_shooting(json.loads((data / "raw" / f"{season}.json").read_bytes()))
        eligible = {p["PLAYER_ID"]: rates[p["PLAYER_ID"]] for p in players if p["PLAYER_ID"] in rates}
        if len(eligible) < 2 or not (scale := pstdev(eligible.values())):
            continue
        mean = fmean(eligible.values())
        shooting.update({(season, pid): (rate, (rate - mean) / scale) for pid, rate in eligible.items()})
    candidates = [p for p in model.records if p["season"] < CURRENT and (p["season"], p["PLAYER_ID"]) in shooting]
    chosen = set(sample)
    return {"snapshotId": snapshot, "weight": WEIGHT, "players": {
        pid: compare(target, candidates, shooting)
        for pid, target in model.latest.items()
        if (CURRENT, pid) in shooting and (not chosen or target["name"] in chosen)
    }}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("data"))
    parser.add_argument("--snapshots", type=Path, default=Path("artifacts/snapshots"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--sample", action="append", default=[])
    args = parser.parse_args()
    result = generate(args.data, args.snapshots, args.sample)
    args.output.write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":"), allow_nan=False), encoding="utf-8")
