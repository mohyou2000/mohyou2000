#!/usr/bin/env python3
"""Check the profile README before it goes live.

The README is the one page people see first, so the things that break it are
worth catching here rather than on the live page:

- a relative asset that is not in the repo, which renders as a broken image
- a link to a repo that does not exist under the account
- a screenshot slot that has been uncommented while its files are still missing
- the content rules: no employer, no school, no dates, no city, no invented
  numbers, and the certificate always "in progress", never claimed as held

    python3 scripts/check_profile.py
    make check

Exit codes: 0 everything passed, 1 at least one check failed.

Stdlib only.
"""

import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(REPO_ROOT, "README.md")

ACCOUNT = "mohyou2000"
# Repos the profile is allowed to link to, plus the profile repo itself.
KNOWN_REPOS = {
    "zabbix-monitoring-lab",
    "grafana-prometheus-lab",
    "ansible-zabbix-agent",
    "log-pipeline-lab",
    "windows-server-virtualization-lab",
    ACCOUNT,
}

# The rules the README has to keep. Each is (label, pattern).
FORBIDDEN = [
    ("no employer name", r"tanger\s*med|tmsa|marsa\s*maroc"),
    ("no school", r"ensa|ensam|lyc[ée]e|universit[ée]"),
    ("no SOC role label", r"\bSOC\b"),
    ("no dates or years", r"\b(19|20)\d{2}\b"),
    ("no city", r"\brabat\b|\bcasablanca\b|\bf[èe]s\b|\btanger\b"),
    ("no invented numbers", r"\b\d{2,}\+?\s*(hosts?|servers?|devices?|alerts?|dashboards?|clients?)\b"),
]

failures = []
checks = 0


def check(description, ok):
    global checks
    checks += 1
    print("[{}] {}".format("ok  " if ok else "FAIL", description))
    if not ok:
        failures.append(description)


def main():
    with open(README) as handle:
        text = handle.read()
    # Anything inside an HTML comment is not rendered, so the live checks run on
    # the visible text only; the commented screenshot slot is checked separately.
    visible = re.sub(r"<!--.*?-->", "", text, flags=re.S)

    check("README.md exists and is not empty", bool(text.strip()))
    check("the banner assets are referenced", "assets/banner" in text)
    check("both banner variants are there",
          "assets/banner-dark.svg" in text and "assets/banner-light.svg" in text)

    # ---- relative assets ----------------------------------------------------
    for asset in sorted(set(re.findall(r'src="(assets/[^"]+)"', visible))):
        path = os.path.join(REPO_ROOT, asset)
        check("{} is in the repo".format(asset), os.path.exists(path))

    # ---- links ---------------------------------------------------------------
    links = re.findall(r"\]\((https?://[^)]+)\)", visible)
    check("the README links somewhere", len(links) > 0)
    for link in links:
        match = re.match(r"https://github\.com/{}/?([^/?#]*)".format(ACCOUNT), link)
        if not match:
            continue
        target = match.group(1).rstrip("/")
        if not target:
            continue
        check("link to {} points at a known repo".format(target),
              target in KNOWN_REPOS)

    # ---- the screenshot slot -------------------------------------------------
    live_images = re.findall(r'<img src="(assets/demo-[^"]+)"', visible)
    if live_images:
        for image in live_images:
            check("live screenshot {} is in the repo".format(image),
                  os.path.exists(os.path.join(REPO_ROOT, image)))
    else:
        check("the screenshot slot stays commented while the files are missing",
              "assets/demo-" in text)

    # ---- the content rules ---------------------------------------------------
    for label, pattern in FORBIDDEN:
        match = re.search(pattern, visible, flags=re.IGNORECASE)
        check(label, match is None)
        if match:
            print("      found: {!r}".format(match.group(0)))

    # the certificate: every mention has to say it is still in progress
    for line in visible.splitlines():
        if "certified" in line.lower():
            check("the certificate is described as in progress", "in progress" in line.lower())
            if "in progress" not in line.lower():
                print("      line: {!r}".format(line.strip()))

    # ---- the sections the page is built around --------------------------------
    for heading in ("cat about.md", "ls labs/", "cat now.md", "tail -f contact"):
        check("the page has the {} section".format(heading), heading in text)
    for repo in sorted(KNOWN_REPOS - {ACCOUNT}):
        check("the page lists {}".format(repo), repo in text)

    print()
    if failures:
        print("{} of {} checks failed".format(len(failures), checks))
        sys.exit(1)
    print("All {} checks passed".format(checks))


if __name__ == "__main__":
    main()
