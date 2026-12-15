"""Refresh the auto-updated sections of README.md.

Fills the blocks between <!-- releases starts/ends --> and <!-- blog starts/ends -->
with the latest GitHub releases and blog posts. Standard library only.

Usage: GITHUB_TOKEN=... python scripts/build_readme.py
"""

import email.utils
import html
import json
import os
import pathlib
import re
import urllib.request
import xml.etree.ElementTree as ET

USER = "Hun-Bot2"
FEED_URL = "https://hun-bot.dev/ko/rss.xml"
LIMIT = 5
# Shorter display names for repositories with long names.
DISPLAY_NAMES = {"smart-korean-grammar-assistant": "BKGA"}
README = pathlib.Path(__file__).resolve().parent.parent / "README.md"

RELEASES_QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, privacy: PUBLIC, isFork: false, ownerAffiliations: OWNER,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes {
        name
        releases(first: 5, orderBy: {field: CREATED_AT, direction: DESC}) {
          nodes { tagName publishedAt url isDraft isPrerelease }
        }
      }
    }
  }
}
"""


def fetch_releases(token):
    body = json.dumps({"query": RELEASES_QUERY, "variables": {"login": USER}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-readme-builder"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if "errors" in data:
        raise RuntimeError(data["errors"])
    releases = []
    for repo in data["data"]["user"]["repositories"]["nodes"]:
        for rel in repo["releases"]["nodes"]:
            if rel["isDraft"] or not rel["publishedAt"]:
                continue
            releases.append(
                {
                    "repo": DISPLAY_NAMES.get(repo["name"], repo["name"]),
                    "tag": rel["tagName"],
                    "url": rel["url"],
                    "date": rel["publishedAt"][:10],
                    "ts": rel["publishedAt"],
                }
            )
    # Show only the newest release of each repository, like a changelog of projects.
    releases.sort(key=lambda r: r["ts"], reverse=True)
    latest, seen = [], set()
    for rel in releases:
        if rel["repo"] not in seen:
            seen.add(rel["repo"])
            latest.append(rel)
    return latest[:LIMIT]


def fetch_posts():
    req = urllib.request.Request(FEED_URL, headers={"User-Agent": "profile-readme-builder"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        root = ET.fromstring(resp.read())
    posts = []
    for i, item in enumerate(root.iter("item")):
        date = email.utils.parsedate_to_datetime(item.findtext("pubDate"))
        posts.append(
            {
                "title": html.unescape(item.findtext("title", "").strip()),
                "url": item.findtext("link", "").strip(),
                "date": date.strftime("%Y-%m-%d"),
                "order": i,
            }
        )
    # Newest first; keep feed order for posts on the same day.
    posts.sort(key=lambda p: (p["date"], -p["order"]), reverse=True)
    return posts[:LIMIT]


def md_escape(text):
    return text.replace("[", "\\[").replace("]", "\\]")


def replace_block(content, marker, lines):
    pattern = re.compile(
        rf"(<!-- {marker} starts -->).*?(<!-- {marker} ends -->)", re.DOTALL
    )
    if not pattern.search(content):
        raise ValueError(f"marker '{marker}' not found in README")
    block = "\n" + "\n".join(f"- {line}" for line in lines) + "\n"
    return pattern.sub(lambda m: m.group(1) + block + m.group(2), content)


def main():
    content = README.read_text(encoding="utf-8")

    token = os.environ.get("GITHUB_TOKEN")
    if token:
        releases = fetch_releases(token)
        content = replace_block(
            content,
            "releases",
            [f"[{r['repo']} {r['tag']}]({r['url']}) <sub>{r['date']}</sub>" for r in releases],
        )
    else:
        print("GITHUB_TOKEN not set; skipping releases")

    posts = fetch_posts()
    content = replace_block(
        content,
        "blog",
        [f"[{md_escape(p['title'])}]({p['url']}) <sub>{p['date']}</sub>" for p in posts],
    )

    README.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
