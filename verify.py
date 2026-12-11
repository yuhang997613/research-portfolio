#!/usr/bin/env python3
"""Repository gate for the public research portfolio.

Checks, with no network:
  * portfolio.json parses and has the expected schema;
  * every public repository appears once, with a direction that exists;
  * every direction covers at least one repository and all repositories are
    covered by a direction;
  * local Markdown links in README / README.zh-CN / docs resolve;
  * required documents exist.

This does not fetch GitHub. It proves the release manifest and its narrative are
internally consistent; CI and a human check prove the external URLs.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REQUIRED = [
    "README.md",
    "README.zh-CN.md",
    "LICENSE",
    "portfolio.json",
    "docs/DIRECTIONS.md",
    "docs/RESEARCH_NARRATIVE.md",
    "docs/RESEARCH_NARRATIVE.zh-CN.md",
    "docs/CLAIMS_AND_EVIDENCE.md",
    "docs/RELEASE_POLICY.md",
]
EXPECTED_REPOS = 13
EXPECTED_DIRECTIONS = 7


def fail(msg: str) -> None:
    print(f"FAIL {msg}")
    raise SystemExit(1)


def check_links() -> int:
    pages = [ROOT / "README.md", ROOT / "README.zh-CN.md", *sorted((ROOT / "docs").glob("*.md"))]
    checked = 0
    for page in pages:
        text = page.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            target = target.strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = (page.parent / target.split("#")[0]).resolve()
            checked += 1
            if not path.exists():
                fail(f"{page.relative_to(ROOT)} -> missing {target}")
    return checked


def main() -> int:
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            fail(f"missing required file {rel}")

    data = json.loads((ROOT / "portfolio.json").read_text(encoding="utf-8"))
    directions = data.get("directions", [])
    repos = data.get("repos", [])
    if len(directions) != EXPECTED_DIRECTIONS:
        fail(f"expected {EXPECTED_DIRECTIONS} directions, got {len(directions)}")
    if len(repos) != EXPECTED_REPOS:
        fail(f"expected {EXPECTED_REPOS} repositories, got {len(repos)}")

    dir_ids = {d["id"] for d in directions}
    if len(dir_ids) != len(directions):
        fail("duplicate direction id")

    names = [r["name"] for r in repos]
    if len(set(names)) != len(names):
        fail("duplicate repository name")

    for r in repos:
        for key in ("name", "direction", "title", "language", "status", "maturity",
                    "summary", "evidence", "limitations"):
            if not r.get(key):
                fail(f"{r.get('name', '?')}: missing field {key}")
        if r["direction"] not in dir_ids:
            fail(f"{r['name']}: unknown direction {r['direction']}")
        if r["status"] != "public":
            fail(f"{r['name']}: expected status public, got {r['status']}")

    covered = {r["name"] for r in repos}
    for d in directions:
        if not d.get("repos"):
            fail(f"direction {d['id']} has no repositories")
        for name in d["repos"]:
            if name not in covered:
                fail(f"direction {d['id']} references unknown repository {name}")

    links = check_links()
    print(f"ok   manifest: {len(repos)} repositories, {len(directions)} directions")
    print(f"ok   local links: {links}")
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
