#!/usr/bin/env python3
"""Check everything on this branch against the code and the result files. CI runs it.

    python tools/check.py            exit code 0 means that all of it holds
    python tools/check.py --paper    write the measured numbers for the paper to paper/numbers.tex
"""
import html
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import yaml

from folders import CODE, ROOT

import check_claims  # noqa: E402  from the code
import check_docs    # noqa: E402  from the code
import results_page  # noqa: E402
from ulpin3d.identity.grammar import is_public_id, verify_check_symbol  # noqa: E402  from the code

LIST = ROOT / "docs" / "claims.yaml"
PAPER = ROOT / "paper" / "numbers.tex"
OLD = ("docs/archive/", "docs/problem/", "progress.md", "code/")   # kept as they were written, or not ours
HERE, THERE = (f"https://github.com/piyushshukla11/3D_ULPIN/(?:blob|tree)/{branch}" for branch in ("papers-and-docs", "pro1"))


def read(path: Path) -> str:
    """The text of a document. Of a presentation: one paragraph per line, with the speaker notes."""
    if path.suffix != ".pptx":
        return path.read_text(encoding="utf-8")
    with zipfile.ZipFile(path) as z:
        parts = [z.read(f).decode("utf-8") for f in sorted(z.namelist()) if re.fullmatch(r"ppt/(slides|notesSlides)/[^/]+\.xml", f)]
    return "\n".join(html.unescape("".join(re.findall(r"<a:t>([^<]*)</a:t>", p))) for part in parts for p in part.split("</a:p>"))


def pages(folder: Path, skip: tuple = ()) -> list[Path]:
    listed = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "*.md"], cwd=folder, capture_output=True, text=True, check=True).stdout.splitlines()
    return [folder / f for f in listed if not f.startswith(skip) and (folder / f).exists()]


def links() -> list[str]:
    """Links inside this branch, and links from here to the code and back."""
    found = check_docs.broken_links(ROOT, OLD)
    for page, branch, target in [(p, THERE, CODE) for p in pages(ROOT, OLD)] + [(p, HERE, ROOT) for p in pages(CODE)]:
        for path, heading in re.findall(branch + r"/?([^)\s\"#]*)(?:#([^)\s\"]+))?", page.read_text(encoding="utf-8")):
            if not (target / path).exists() or (heading and path.endswith(".md") and heading not in check_docs.anchors(target / path)):
                found.append(f"{page}: {path}{'#' + heading if heading else ''} is not on the other branch")
    return found


def paper(claims) -> str:
    lines = ["% Written by tools/check.py --paper from the result files. Do not edit."]
    for name, c in claims["results"].items():
        text = check_claims.written(check_claims.value(c["from"]), c["as"]).replace("%", r"\%").replace("-", "$-$").replace(",", "{,}")
        lines.append(rf"\newcommand{{\{name}}}{{{text}}}")
    return "\n".join(lines) + "\n"


def numbers(claims) -> list[str]:
    found = check_claims.problems(claims, ROOT, read)
    if not found and PAPER.read_text(encoding="utf-8") != paper(claims):
        found.append("paper/numbers.tex is out of date: run make tables")
    if results_page.PAGE.read_text(encoding="utf-8") != results_page.page():
        found.append("docs/evaluation/results.md is out of date: run make tables")
    return found


def example_ids() -> list[str]:
    """The specification once showed an ID with a wrong check character."""
    text = "\n".join(p.read_text(encoding="utf-8") for p in pages(ROOT / "docs", ("archive/", "problem/")))
    ids = set(re.findall(r"\b[A-Z0-9][A-Z0-9-]{12}[A-Z0-9]-B[0-9A-Z]{4}-[SBLUCPATEI][0-9A-Z]{5}-[0-9A-Z]\b", text))
    public = set(re.findall(r"\b[A-Z]{2}-[0-9A-Z]{10}-[0-9A-Z]\b", text))
    if not ids or not public:
        return ["no example IDs found in docs/, so nothing was checked"]
    return [f"wrong check character: {i}" for i in sorted(ids) if not verify_check_symbol(i)] + [f"wrong public ID: {i}" for i in sorted(public) if not is_public_id(i)]


def second_source() -> list[str]:
    """The page about the limits says how often a second source agrees with our demonstration buildings."""
    sys.path.insert(0, str(CODE / "backend" / "tests" / "integration"))
    from test_real_footprints import compared_with_a_second_source
    compared, agree = compared_with_a_second_source()
    text = " ".join((ROOT / "docs" / "evaluation" / "limitations.md").read_text(encoding="utf-8").split())
    return [] if f"For {compared} of them" in text and f"only {len(agree)} agree within 15%" in text else [f"limitations.md should say {compared} compared, {len(agree)} agree"]


def indian_records() -> list[str]:
    """The same page counts where the numbers of our Indian buildings come from."""
    sys.path.insert(0, str(CODE / "backend" / "tests" / "integration"))
    from test_india_cities import what_the_sources_say
    n = what_the_sources_say()
    text = " ".join((ROOT / "docs" / "evaluation" / "limitations.md").read_text(encoding="utf-8").split())
    wanted = (f"For {n['both sources']} of the {n['buildings']} buildings both give a floor count, and for {n['of these different']} of these",
              f"{n['heights stated']} are stated by a source, {n['heights from space']} were estimated by Google from space, and {n['heights assumed']} are assumed",
              f"The other {n['old and kept']} stood between {n['moved by at least m']} m and {n['moved by at most km']} km", f"{n['old with wrong floors']} had a wrong floor count")
    return [f"limitations.md should say: {w}" for w in wanted if w not in text]


def locked() -> list[str]:
    done = subprocess.run(["sha256sum", "--check", "--quiet", "docs/problem/SHA256SUMS"], cwd=ROOT, capture_output=True, text=True)
    return (done.stdout + done.stderr).splitlines() if done.returncode else []


def quotes() -> list[str]:
    done = subprocess.run([sys.executable, "research/tools/check_quotes.py"], cwd=ROOT, capture_output=True, text=True)
    return (done.stdout + done.stderr).splitlines() if done.returncode else []


def main() -> int:
    claims = yaml.safe_load(LIST.read_text(encoding="utf-8"))
    if "--paper" in sys.argv:
        PAPER.write_text(paper(claims), encoding="utf-8")
        print(f"wrote {PAPER.relative_to(ROOT)}")
        return 0
    wrong = 0
    for name, found in ((f"{len(claims['results'])} numbers match their result files", numbers(claims)), ("links lead somewhere, also between the branches", links()),
                        ("example IDs are valid", example_ids()), ("the limits name the right counts", second_source() + indian_records()),
                        ("every source of the paper is in the table", quotes()), ("locked documents are unchanged", locked())):
        print(f"{'WRONG' if found else 'ok   '} {name}", *found, sep="\n      " if found else "")
        wrong += len(found)
    return bool(wrong)


if __name__ == "__main__":
    sys.exit(main())
