"""Export timestamped player counts from an Anime Champions X Hub history snapshot."""
import argparse
import csv
import json
import sys
from datetime import datetime
from pathlib import Path


def observations(history):
    counts = {}
    for row in history["rows"]:
        if row["universe_id"] != 10778033190:
            raise ValueError("Unexpected Roblox universe")
        timestamp = row["checked_at"]
        instant = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        players = row["playing"]
        if instant.utcoffset() is None or type(players) is not int or players < 0:
            raise ValueError("Invalid timestamp or player count")
        if instant in counts and counts[instant][1] != players:
            raise ValueError("Conflicting counts at the same timestamp")
        counts[instant] = (timestamp, players)
    return [counts[key] for key in sorted(counts)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("history", type=Path)
    args = parser.parse_args()
    rows = observations(json.loads(args.history.read_text(encoding="utf-8-sig")))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["checked_at", "playing"])
    writer.writerows(rows)
