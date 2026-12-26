#!/usr/bin/env python3
"""Run the audit of the project's own claims.

    python research/audit/run.py --root ../before             # all findings, against a checkout of commit da069c5 or older
    python research/audit/run.py --root ../before A4 A5       # only these
    python research/audit/run.py --root ../before --json out.json

Exit code 0 means every check passed.
"""
import argparse
import json
import logging
import pathlib
import sys
import warnings

import compat

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("codes", nargs="*")
    ap.add_argument("--root", required=True)
    ap.add_argument("--json")
    args = ap.parse_args()
    warnings.filterwarnings("ignore")
    logging.disable(logging.CRITICAL)
    out = pathlib.Path(args.json).resolve() if args.json else None       # before the setup changes the folder
    compat.setup(args.root)
    from findings import CHECKS

    rows = []
    for code, (title, check) in CHECKS.items():
        if args.codes and code not in args.codes:
            continue
        try:
            ok, seen = check()
        except Exception as e:  # noqa: BLE001 - a crash is a failed check
            ok, seen = False, f"check crashed: {type(e).__name__}: {e}"
        rows.append({"finding": code, "requirement": title, "passed": bool(ok), "observed": seen})
        print(f"{'pass' if ok else 'FAIL'}  {code:<4} {title}\n            {seen}")
    print(f"\n{sum(r['passed'] for r in rows)} of {len(rows)} checks pass")
    if out:
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(rows, fh, indent=2)
            fh.write("\n")
    sys.exit(0 if all(r["passed"] for r in rows) else 1)
