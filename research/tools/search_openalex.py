#!/usr/bin/env python3
"""Run literature queries against OpenAlex and append them to research/search_log.csv.

Every query, its date, the total number of hits and the titles screened are logged, so the
search can be repeated and its coverage judged. No personal data is sent: OpenAlex accepts
anonymous requests.

    python research/tools/search_openalex.py "3D cadastre validation" "floor count inference"
"""
import csv
import datetime as dt
import json
import pathlib
import sys
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
LOG = ROOT / "search_log.csv"
HITS = ROOT / "search_hits.jsonl"
FIELDS = "doi,title,publication_year,cited_by_count,authorships,primary_location,best_oa_location"


def query(text: str, per_page: int = 15, since: int = 2005) -> dict:
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({
        "search": text, "per-page": per_page, "select": FIELDS,
        "filter": f"from_publication_date:{since}-01-01",
    })
    req = urllib.request.Request(url, headers={"User-Agent": "literature-review-script/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main(queries: list[str]) -> None:
    known = set()
    if HITS.exists():
        known = {json.loads(line)["title"] for line in HITS.read_text().splitlines() if line.strip()}
    new_file = not LOG.exists()
    with LOG.open("a", newline="") as lf, HITS.open("a") as hf:
        w = csv.writer(lf)
        if new_file:
            w.writerow(["date", "source", "query", "total_hits", "screened", "new_titles"])
        for q in queries:
            try:
                d = query(q)
            except Exception as e:  # noqa: BLE001 - log the failure, keep going
                w.writerow([dt.date.today(), "OpenAlex", q, "ERROR", 0, str(e)[:80]])
                continue
            fresh = 0
            for r in d["results"]:
                title = r["title"] or ""
                if title in known:
                    continue
                known.add(title)
                fresh += 1
                src = (r.get("primary_location") or {}).get("source") or {}
                hf.write(json.dumps({
                    "title": title, "year": r["publication_year"], "doi": r["doi"],
                    "authors": [a["author"]["display_name"] for a in r["authorships"]][:6],
                    "venue": src.get("display_name"), "cited_by": r["cited_by_count"],
                    "licence": (r.get("best_oa_location") or {}).get("license"),
                    "query": q}, ensure_ascii=False) + "\n")
            w.writerow([dt.date.today(), "OpenAlex", q, d["meta"]["count"], len(d["results"]), fresh])
            print(f"{d['meta']['count']:>7} hits, {fresh:>2} new | {q}")
            time.sleep(0.4)


if __name__ == "__main__":
    main(sys.argv[1:] or sys.exit(__doc__))
