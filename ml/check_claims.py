#!/usr/bin/env python3
"""Fail when a number in the README or a model card does not match the result file it comes from.

ml/claims.yaml lists the numbers. Two things are checked for each document named there:
  1. every number listed for the document stands in it, written exactly as the result file gives it;
  2. every percentage, decimal or large number in the document is listed, either as a result or as a constant with a reason.
Documents under `free` may quote any result, so only the second check applies to them.
The branch papers-and-docs uses the same functions for its documents, the paper and the slides.
"""
import json
import re
import sys
from pathlib import Path
from typing import Callable

import yaml

ML = Path(__file__).resolve().parent
LIST = ML / "claims.yaml"
NUMBER = re.compile(r"(?<![\w.,/-])\d{1,3}(?:,\d{3})+(?![\w,])|(?<![\w.,/-])\d+(?:\.\d+)?%|(?<![\w.,/-])\d+\.\d+(?!\w|[.,]\d)")


def value(source: list):
    """[E07_units, results, doors only, …, flats_recovered] from ml/results/E07_units.json"""
    name, *keys = source
    path = ML / name if name.endswith(".json") else ML / "results" / f"{name}.json"
    found = json.loads(path.read_text(encoding="utf-8"))
    for k in keys:
        found = found[int(k)] if isinstance(found, list) else found[str(k)]
    return found


def written(v: float, form: str) -> str:
    """percent 1 → 94.0%, points 1 → 11.1, number 2 → 0.08, count → 10,066, cm → 15"""
    kind, _, digits = form.partition(" ")
    digits = int(digits or 0)
    if kind == "count":
        return f"{v:,.0f}"
    if kind == "percent" and v in (0, 1):
        return f"{100 * v:.0f}%"
    text = f"{v * {'percent': 100, 'points': 100, 'cm': 100}.get(kind, 1):.{digits}f}"
    if kind == "percent" and float(text) in (0, 100):
        raise ValueError(f"{v} would be rounded to {text}%")
    return text + ("%" if kind == "percent" else "")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def prose(text: str) -> str:
    """The text of a document without code, link targets, comments and HTML tags."""
    for pattern, new in (("−", "-"), (r"```.*?```", " "), (r"<!--.*?-->", " "), (r"</?[a-z][^<>]*>", " "), (r"`[^`\n]*`", " "), (r"\]\([^)]*\)", "]"), (r"https?://\S+", " ")):
        text = re.sub(pattern, new, text, flags=re.S)
    return text


def problems(claims, root: Path = ML.parent, read: Callable[[Path], str] = read) -> list[str]:
    """What is wrong in the documents of the list, whose paths start at `root`."""
    found, listed, results = [], {}, set()
    texts = {k: prose(read(root / v)) for k, v in claims["documents"].items()}
    for name, c in claims["results"].items():
        try:
            text = written(value(c["from"]), c["as"])
        except (KeyError, IndexError, TypeError, ValueError, OSError) as error:
            found.append(f"{name}: {type(error).__name__} {error}")
            continue
        results.add(text.lstrip("-"))
        if c["as"].startswith("points"):
            results.add(text.lstrip("-") + "%")      # the end of a range, as in 87.7 to 98.0%
        for doc in c.get("in", []):
            listed.setdefault(doc, set()).add(text)
            if not re.search(rf"(?<![\d.,]){re.escape(text)}(?![\d%]|[.,]\d)", texts[doc]):
                found.append(f"{claims['documents'][doc]}: {name} should read {text}")
    general = {str(k) for k in claims["constants"]["everywhere"]}
    for doc, text in texts.items():
        for phrase in claims["phrases"]:
            text = re.sub(phrase, " ", text)
        known = {t.lstrip("-") for t in listed.get(doc, set())} | general | {str(k) for k in claims["constants"].get(doc) or {}} | (results if doc in claims["free"] else set())
        found += [f"{claims['documents'][doc]}: {n} is not in claims.yaml" for n in sorted(set(NUMBER.findall(text)) - known)]
    return found


if __name__ == "__main__":
    claims = yaml.safe_load(LIST.read_text(encoding="utf-8"))
    found = problems(claims)
    print("\n".join(found) or f"{len(claims['results'])} numbers match their result files")
    sys.exit(bool(found))
