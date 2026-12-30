#!/usr/bin/env python3
"""Check that internal links, images and #section links in the built site work.

    python3 scripts/check_site.py _site

Exits 1 and lists the problems if any don't.
"""
import re
import sys
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

OWN_HOSTS = {"cltpaws.com", "www.cltpaws.com", "cltpaws.github.io"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        for name in ("href", "src"):
            if attrs.get(name):
                self.links.add(attrs[name].strip())
        # Redirect pages for the old Squarespace addresses
        if tag == "meta" and (attrs.get("http-equiv") or "").lower() == "refresh":
            target = re.search(r"url=(.+)", attrs.get("content") or "", re.I)
            if target:
                self.links.add(target.group(1).strip())


def find(site, path):
    """Return the file GitHub Pages would serve for a path, or None."""
    target = site / unquote(path).lstrip("/")
    for file in (target, target / "index.html", Path(f"{target}.html")):
        if file.is_file():
            return file
    return None


def main():
    site = Path(sys.argv[1])
    if not (site / "index.html").is_file():
        sys.exit(f"No home page in {site}")
    pages = {}
    for file in sorted(site.rglob("*.html")):
        pages[file] = Page()
        pages[file].feed(file.read_text(encoding="utf-8"))
    missing = defaultdict(set)
    for file, page in pages.items():
        name = file.relative_to(site).as_posix()
        for link in page.links:
            url = urlsplit(urljoin(f"https://www.cltpaws.com/{name}", link))
            if url.scheme not in ("http", "https") or url.hostname not in OWN_HOSTS:
                continue
            target = find(site, url.path or "/")
            if target is None:
                missing[url.path].add(name)
            elif url.fragment and target in pages and url.fragment not in pages[target].ids:
                missing[f"{url.path}#{url.fragment}"].add(name)
    for path, where in sorted(missing.items()):
        print(f"{path} is missing; linked from {', '.join(sorted(where))}")
    print(f"Checked {len(pages)} pages: {len(missing)} missing targets")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
