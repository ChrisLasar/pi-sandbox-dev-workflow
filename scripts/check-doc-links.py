#!/usr/bin/env python3
"""Check internal links and anchors of the built documentation site.

Usage:
    python3 scripts/check-doc-links.py [BASE_URL] [--page PATH]

BASE_URL defaults to http://127.0.0.1:4000, the Jekyll preview port used by
the Jekyll kit. The checker crawls the site from / and verifies
that every internal page link resolves and that every #fragment exists on
the target page. Use --page to check the links of a single page instead
of crawling the whole site.

External links and non-HTML assets are skipped. The checker needs only the
Python standard library. Exit status is 1 when a link or anchor is missing,
2 on usage errors or when the base URL is unreachable.
"""

from __future__ import annotations

import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

DEFAULT_BASE = "http://127.0.0.1:4000"
TIMEOUT = 10


class PageParser(HTMLParser):
    """Collect anchor targets and the ids defined on a page."""

    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name == "id" and value:
                self.ids.add(value)
            elif tag == "a" and name == "href" and value:
                self.links.append(value)


def canonical(path: str) -> str:
    """Treat /index.html and / as the same page."""
    if path.endswith("/index.html"):
        return path[: -len("index.html")] or "/"
    return path


def fetch(base: str, path: str) -> PageParser:
    url = urllib.parse.urljoin(base, path)
    with urllib.request.urlopen(url, timeout=TIMEOUT) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        body = response.read().decode(charset, errors="replace")
    parser = PageParser()
    parser.feed(body)
    return parser


def check(base: str, start: str, single_page: bool) -> int:
    pages: dict[str, PageParser] = {}
    missing: dict[str, str] = {}
    failures: list[str] = []
    pending = [start]
    queued = {start}
    checked = 0

    def load(path: str) -> PageParser | None:
        if path in pages:
            return pages[path]
        if path in missing:
            return None
        try:
            pages[path] = fetch(base, path)
        except (urllib.error.URLError, TimeoutError) as error:
            missing[path] = str(error)
            return None
        return pages[path]

    while pending:
        page_path = pending.pop()
        page = load(page_path)
        if page is None:
            continue
        for href in page.links:
            target = urllib.parse.urlsplit(urllib.parse.urljoin(page_path, href))
            if target.scheme or target.netloc:
                continue  # external link
            if target.path == page_path and target.fragment and not target.query:
                checked += 1
                if target.fragment not in page.ids:
                    failures.append(f"{page_path} -> {href}: anchor missing")
                continue
            if not (target.path.endswith(".html") or target.path.endswith("/")):
                continue  # asset
            checked += 1
            target_path = canonical(target.path)
            linked = load(target_path)
            if linked is None:
                failures.append(f"{page_path} -> {href}: page missing ({missing[target_path]})")
            elif target.fragment and target.fragment not in linked.ids:
                failures.append(f"{page_path} -> {href}: anchor missing")
            if not single_page and target_path not in queued:
                queued.add(target_path)
                pending.append(target_path)

    print(f"Checked {checked} links on {len(pages)} pages under {base}.")
    for failure in failures:
        print(f"FAIL {failure}")
    if failures:
        print(f"{len(failures)} broken link(s) or anchor(s).")
        return 1
    print("No broken links or anchors.")
    return 0


def main(argv: list[str]) -> int:
    base = DEFAULT_BASE
    start = "/"
    single_page = False
    args = list(argv)
    if "--help" in args or "-h" in args:
        print(__doc__)
        return 0
    if "--page" in args:
        index = args.index("--page")
        try:
            start = args[index + 1]
        except IndexError:
            print("Missing path after --page.", file=sys.stderr)
            return 2
        if not start.startswith("/") or not (start.endswith(".html") or start.endswith("/")):
            print(
                "Use an absolute .html or / path, e.g. /how-tos/preview-documentation.html or /how-tos/.",
                file=sys.stderr,
            )
            return 2
        single_page = True
        del args[index : index + 2]
    if len(args) > 1:
        print("Usage: check-doc-links.py [BASE_URL] [--page PATH]", file=sys.stderr)
        return 2
    if args:
        base = args[0].rstrip("/")
    try:
        fetch(base, start)
    except (urllib.error.URLError, TimeoutError) as error:
        print(f"Cannot reach {base}{start}: {error}", file=sys.stderr)
        print("Start the Jekyll preview or pass its base URL.", file=sys.stderr)
        return 2
    return check(base, start, single_page)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
