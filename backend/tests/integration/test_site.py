"""One program for everything: with ULPIN_SITE the server also delivers the finished website."""
import json
import os
import subprocess
import sys

import pytest

from ulpin3d.paths import ROOT

ASK = """
import json, sys
from fastapi.testclient import TestClient
from ulpin3d.api.main import app
c = TestClient(app, follow_redirects=False)
print(json.dumps({p: [r.status_code, r.text[:40]] for p in sys.argv[1:] for r in [c.get(p)]}))
"""


def ask(site, *paths):
    env = os.environ | {"PYTHONPATH": str(ROOT / "backend"), "ULPIN_SITE": str(site)}
    return subprocess.run([sys.executable, "-W", "ignore", "-c", ASK, *paths], capture_output=True, text=True, env=env, cwd=ROOT, timeout=120)


def test_the_server_delivers_the_website_and_still_answers(tmp_path):
    site = tmp_path / "site"
    (site / "assets").mkdir(parents=True)
    (site / "index.html").write_text("<title>the site</title>")
    (site / "assets" / "a.js").write_text("run()")
    (tmp_path / "secret.txt").write_text("not for the web")
    r = ask(site, "/", "/assets/a.js", "/health", "/api/models", "/docs", "/../secret.txt", "/%2e%2e/secret.txt", "/nothing")
    answer = json.loads(r.stdout.splitlines()[-1])
    assert answer["/"] == [200, "<title>the site</title>"] and answer["/assets/a.js"] == [200, "run()"]
    assert [answer[p][0] for p in ("/health", "/api/models", "/docs")] == [200, 200, 200]
    assert [answer[p][0] for p in ("/../secret.txt", "/%2e%2e/secret.txt", "/nothing")] == [404, 404, 404]


@pytest.mark.parametrize("site, first", [("", 307), ("missing-folder", None)])
def test_without_a_site_the_server_shows_its_requests_and_a_wrong_folder_stops_it(site, first):
    r = ask(site, "/")
    if first:
        assert json.loads(r.stdout.splitlines()[-1])["/"][0] == first
    else:
        assert r.returncode != 0 and "there is no index.html" in r.stderr
