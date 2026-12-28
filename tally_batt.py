import collections, datetime, json, sys

counts = collections.Counter()
for line in sys.stdin:
    rec = json.loads(line)
    if rec.get("anomaly"):
        dt = datetime.datetime.fromtimestamp(rec["ts"], datetime.timezone.utc)
        counts[dt.strftime("%Y-%m-%dT%HZ")] += 1
for bucket, n in sorted(counts.items()):
    print(f"{bucket} {'#' * n} ({n})")