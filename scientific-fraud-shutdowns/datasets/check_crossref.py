#!/usr/bin/env python3
"""Pull Crossref metadata for the 500 DOIs in Blacklight's seeded_in_paper.csv.

Single-connection, 0.45 s spacing to respect the public pool (5 req/s, concurrency 1).
Output: crossref_status.json  (one record per DOI)
"""
import csv, json, time, urllib.request, urllib.error, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(BASE, "blacklight_seeded_in_paper.csv")
OUT = os.path.join(BASE, "crossref_status.json")

rows = list(csv.DictReader(open(IN, encoding="utf-8")))
dois = [r["paper_link"].split("doi.org/")[-1].strip() for r in rows]

existing = {}
if os.path.exists(OUT):
    existing = json.load(open(OUT))
print("already have", len(existing), "of", len(dois), flush=True)

for d in dois:
    if d in existing:
        continue
    url = "https://api.crossref.org/works/" + d
    rec = {"doi": d, "ok": False}
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "DossierResearch/1.0 (mailto:research@example.org)"}
            )
            with urllib.request.urlopen(req, timeout=30) as f:
                m = json.load(f)["message"]
            rec = {
                "doi": d,
                "ok": True,
                "title": (m.get("title") or [""])[0],
                "container": (m.get("container-title") or [""])[0],
                "published": m.get("published", {}).get("date-parts", [[None]])[0],
                "created": m.get("created", {}).get("date-time"),
                "deposited": m.get("deposited", {}).get("date-time"),
                "update_to": m.get("update-to", []),
                "updated_by": m.get("updated-by", []),
                "relation": m.get("relation", {}),
                "cited_by": m.get("is-referenced-by-count"),
                "type": m.get("type"),
                "publisher": m.get("publisher"),
            }
            break
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(5 + attempt * 5)
                continue
            rec = {"doi": d, "ok": False, "error": "HTTP %s" % e.code}
            break
        except Exception as e:
            rec = {"doi": d, "ok": False, "error": str(e)}
            break
    existing[d] = rec
    time.sleep(1.2)
    if len(existing) % 25 == 0:
        json.dump(existing, open(OUT, "w"), indent=1)
        print("done", len(existing), flush=True)

json.dump(existing, open(OUT, "w"), indent=1)
print("FINISHED", len(existing), flush=True)
