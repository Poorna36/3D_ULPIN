#!/usr/bin/env python3
"""Build literature_matrix.csv and references.bib from literature.json.

Titles, authors, years and venues of entries with a DOI are taken from the DOI registries
(Crossref, or DataCite for arXiv and Zenodo), not typed by hand. The script fails if a DOI
does not resolve, so a wrong reference cannot slip through.
"""
import csv
import json
import pathlib
import re
import sys
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
UA = {"User-Agent": "literature-review-script/1.0", "Accept": "application/json"}
READ_ORDER = ["full", "key sections", "dataset page", "abstract", "title and metadata", "licence only"]


def get(url: str) -> dict:
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except Exception:  # noqa: BLE001 - retried, then raised below
            if attempt == 2:
                raise
            time.sleep(3)
    raise AssertionError("unreachable")


def registry(doi: str) -> dict:
    """Title, authors, year and venue for a DOI."""
    if doi.startswith(("10.48550/", "10.5281/", "10.4121/")):
        a = get(f"https://api.datacite.org/dois/{doi}")["data"]["attributes"]
        names = [c.get("familyName") or c["name"].split(",")[0] for c in a["creators"]]
        return {"title": a["titles"][0]["title"], "authors": names, "year": a["publicationYear"],
                "venue": a.get("publisher") if isinstance(a.get("publisher"), str) else a["publisher"]["name"]}
    m = get(f"https://api.crossref.org/works/{doi}")["message"]
    year = next((m[k]["date-parts"][0][0] for k in ("published-print", "published", "issued")
                 if m.get(k) and m[k]["date-parts"][0][0]), None)
    return {"title": " ".join(re.sub(r"<[^>]+>", "", m["title"][0]).split()),
            "authors": [a.get("family") or a.get("name", "?") for a in m.get("author", [])],
            "year": year, "venue": (m.get("container-title") or [m.get("publisher", "")])[0]}


def bibtex(e: dict) -> str:
    esc = lambda s: str(s).replace("&", r"\&").replace("_", r"\_")  # noqa: E731
    fields = [("title", "{" + esc(e["title"]) + "}"), ("author", " and ".join(map(esc, e["authors"]))),
              ("year", e["year"]), ("howpublished", esc(e["venue"]))]
    if e.get("doi"):
        fields.append(("doi", e["doi"]))
    fields.append(("url", e.get("url") or f"https://doi.org/{e['doi']}"))
    fields.append(("note", f"Accessed {e['accessed']}"))
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in fields)
    return f"@misc{{{e['key']},\n{body}\n}}\n"


def main() -> int:
    entries, failed = json.loads((ROOT / "literature.json").read_text()), []
    for e in entries:
        e.setdefault("accessed", "2026-12-24")
        if e.get("doi"):
            try:
                e.update({k: v for k, v in registry(e["doi"]).items() if v})
            except Exception as err:  # noqa: BLE001 - reported together at the end
                failed.append(f"{e['key']} {e['doi']}: {err}")
                continue
            time.sleep(0.15)
        else:
            e["authors"] = [a.strip() for a in e["authors"].split(";")]
    if failed:
        print("DOIs that did not resolve:\n  " + "\n  ".join(failed))
        return 1
    entries.sort(key=lambda e: (e["topic"], READ_ORDER.index(e["read"]), e["key"]))
    with (ROOT / "literature_matrix.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["key", "topic", "authors", "year", "title", "venue", "link", "how much was read",
                    "main finding", "how we use it"])
        for e in entries:
            a = e["authors"]
            w.writerow([e["key"], e["topic"], ", ".join(a[:3]) + (" et al." if len(a) > 3 else ""), e["year"],
                        e["title"], e["venue"], e.get("url") or f"https://doi.org/{e['doi']}", e["read"],
                        e["finding"], e["use"]])
    (ROOT / "references.bib").write_text("\n".join(bibtex(e) for e in sorted(entries, key=lambda e: e["key"])))
    print(f"{len(entries)} references written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
