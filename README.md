# Anime Champions X player-count CSV exporter

Convert a compatible history snapshot to two columns for a spreadsheet or chart. Each row represents players online at one observation time. Gaps between observations remain gaps. The [Anime Champions X Hub](https://animechampionsxhub.com/) homepage explains how the fan site collects its Roblox activity snapshots.

## Try the example

Run `python export_activity.py example.json` with Python 3.11 or later. The sample contains invented counts, an out-of-order timestamp and one duplicate. Expected output:

```csv
checked_at,playing
2026-01-01T00:00:00Z,100
2026-01-01T00:04:00Z,125
```

To use your own snapshot, replace example.json with its path. The rows array must contain a timezone-aware ISO timestamp, a nonnegative integer playing count and universe_id 10778033190. The exporter sorts observations by instant, collapses matching duplicate counts and rejects conflicting readings at one instant. Redirect standard output to save the CSV.
