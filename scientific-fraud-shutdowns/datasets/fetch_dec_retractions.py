#!/usr/bin/env python3
"""Download all Crossref retraction updates dated 2026-12-01..2026-12-31.

Uses cursor pagination, 50 rows/page, sequential with sleeps (public pool:
5 req/s, concurrency 1).  Output: crossref_retractions_dec2026.json
"""
import json, time, urllib.request, urllib.parse, os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "crossref_retractions_dec2026.json")
U = "https://api.crossref.org/works"
HDR = {"User-Agent": "DossierResearch/1.0 (mailto:research@example.org)"}

items = []
cursor = "*"
page = 0
while True:
    q = {
        "filter": "update-type:retraction,from-update-date:2026-12-01,until-update-date:2026-12-31",
        "rows": 50,
        "cursor": cursor,
    }
    url = U + "?" + urllib.parse.urlencode(q)
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=HDR), timeout=60) as f:
                d = json.load(f)
            break
        except Exception as e:
            print("retry", attempt, e, flush=True)
            time.sleep(4 + attempt * 3)
    msg = d["message"]
    items.extend(msg["items"])
    page += 1
    print(page, len(items), msg.get("total-results"), flush=True)
    if len(msg["items"]) == 0 or len(items) >= msg.get("total-results", 0):
        break
    cursor = msg["next-cursor"]
    time.sleep(1.0)

json.dump(items, open(OUT, "w"))
print("FINISHED", len(items))
