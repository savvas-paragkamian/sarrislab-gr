#!/usr/bin/env python3
"""Check the built website for broken internal links and missing pictures.

Usage:  python3 scripts/check_site.py [_site]

Looks at every HTML page in the built site and verifies that each link,
picture, stylesheet and script that points to this website really exists.
Links to other websites are not checked. Exits with an error if something
is broken, so mistakes are caught before they are published.

Needs only Python 3 - nothing to install.
"""

import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

LARGE_IMAGE_BYTES = 1_500_000  # pictures above this size only produce a warning
IMAGE_TYPES = (".jpg", ".jpeg", ".png", ".gif", ".webp")


class PageParser(HTMLParser):
    """Collects the links, the pictures and the anchor ids of one page."""

    WATCHED = {"a": "href", "link": "href", "img": "src", "script": "src", "source": "src"}

    def __init__(self):
        super().__init__()
        self.references = []  # (tag, address)
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        wanted = self.WATCHED.get(tag)
        if wanted and wanted in attrs:
            self.references.append((tag, (attrs[wanted] or "").strip()))


def read_page(path, cache={}):
    if path not in cache:
        parser = PageParser()
        with open(path, encoding="utf-8", errors="replace") as handle:
            parser.feed(handle.read())
        cache[path] = parser
    return cache[path]


def find_base_path(site_dir):
    """The site may live in a sub-folder (username.github.io/sarrislab-gr). Find that prefix."""
    home = read_page(os.path.join(site_dir, "index.html"))
    for tag, address in home.references:
        match = re.match(r"^(.*)/assets/css/style\.css", urlsplit(address).path)
        if tag == "link" and match:
            return match.group(1)
    return ""


def target_file(site_dir, url_path):
    """Return the file a web path points to, or None if there is no such file."""
    candidate = os.path.join(site_dir, unquote(url_path).lstrip("/"))
    if os.path.isdir(candidate):
        candidate = os.path.join(candidate, "index.html")
    return candidate if os.path.isfile(candidate) else None


def main():
    site_dir = sys.argv[1] if len(sys.argv) > 1 else "_site"
    if not os.path.isfile(os.path.join(site_dir, "index.html")):
        sys.exit(f"No built site found in '{site_dir}'. Build the site first (see README.md).")

    base = find_base_path(site_dir)
    problems, warnings, pages, checked = [], [], 0, 0

    for folder, _, files in os.walk(site_dir):
        for name in sorted(files):
            if not name.endswith(".html"):
                continue
            page_file = os.path.join(folder, name)
            page_name = "/" + os.path.relpath(page_file, site_dir).replace(os.sep, "/")
            page_name = re.sub(r"index\.html$", "", page_name)
            page = read_page(page_file)
            pages += 1

            for tag, address in page.references:
                what = "picture" if tag == "img" else "link"
                if not address:
                    problems.append(f"{page_name}: a {what} has an empty address (is a 'link:' or 'image:' line missing or misspelled?)")
                    continue
                parts = urlsplit(address)
                if parts.scheme or address.startswith("//"):
                    continue  # another website, an e-mail address, ...
                checked += 1

                if not parts.path:  # a link to a heading on the same page, like #teaching
                    if parts.fragment and parts.fragment not in page.ids:
                        problems.append(f"{page_name}: {what} to '#{parts.fragment}', but no heading on the page has that name")
                    continue

                path = parts.path
                if not path.startswith("/"):  # relative to the current page
                    path = os.path.normpath(os.path.join(os.path.dirname(page_name), path)).replace(os.sep, "/")
                    path = base + path
                if base and not (path == base or path.startswith(base + "/")):
                    problems.append(f"{page_name}: {what} to '{address}' points outside the site (expected it to start with '{base}/')")
                    continue

                target = target_file(site_dir, path[len(base):])
                if target is None:
                    problems.append(f"{page_name}: {what} to '{path[len(base):]}', which does not exist (check the spelling, including capital letters)")
                elif parts.fragment and target.endswith(".html") and parts.fragment not in read_page(target).ids:
                    problems.append(f"{page_name}: {what} to '{path[len(base):]}#{parts.fragment}', but that page has no heading with that name")

    images_dir = os.path.join(site_dir, "assets", "images")
    for folder, _, files in os.walk(images_dir):
        for name in files:
            size = os.path.getsize(os.path.join(folder, name))
            if name.lower().endswith(IMAGE_TYPES) and size > LARGE_IMAGE_BYTES:
                shown = os.path.relpath(os.path.join(folder, name), site_dir)
                warnings.append(f"{shown} is {size / 1_000_000:.1f} MB - large pictures make the page slow; consider resizing it to about 1600 pixels wide")

    on_github = os.environ.get("GITHUB_ACTIONS") == "true"
    for text in warnings:
        print(f"::warning::{text}" if on_github else f"WARNING  {text}")
    for text in problems:
        print(f"::error::{text}" if on_github else f"PROBLEM  {text}")

    print(f"Checked {checked} links and pictures on {pages} pages" + (f" (site address prefix: '{base}')" if base else "") + ".")
    if problems:
        sys.exit(f"{len(problems)} problem(s) found - please fix them before publishing.")
    print("Everything is fine.")


if __name__ == "__main__":
    main()
