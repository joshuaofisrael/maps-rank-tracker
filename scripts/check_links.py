#!/usr/bin/env python3
"""Fail if public HTML has broken internal links or leftover sales copy."""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
HREF = re.compile(r"""(?:href|src)=["']([^"']+)["']""", re.I)
SALES = re.compile(r"See pricing|plans from \$19|Join the early list|Founding plans", re.I)
PAID_OK = {
    "pricing.html",
    "free-scan.html",
    "thank-you.html",
    "account/index.html",
}
AI_LABEL = re.compile(r"AI generated", re.I)


class Collector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.add(d["id"])


def resolve(page: Path, href: str) -> Path | None:
    if href.startswith(("http://", "https://", "mailto:", "tel:", "javascript:")):
        return None
    parsed = urlparse(href)
    path = unquote(parsed.path)
    if not path:
        return page
    if path.startswith("/"):
        target = ROOT / path.lstrip("/")
    else:
        target = (page.parent / path).resolve()
    if str(target).endswith("/") or target.is_dir():
        target = target / "index.html"
    elif target.suffix == "":
        if (target / "index.html").exists():
            target = target / "index.html"
        elif target.with_suffix(".html").exists():
            target = target.with_suffix(".html")
    return target


def main() -> int:
    errors: list[str] = []
    pages = [p for p in ROOT.rglob("*.html") if "worker" not in p.parts]
    ids_by_page: dict[Path, set[str]] = {}
    for page in pages:
        parser = Collector()
        text = page.read_text(encoding="utf-8")
        parser.feed(text)
        ids_by_page[page] = parser.ids
        rel = page.relative_to(ROOT).as_posix()
        if SALES.search(text):
            errors.append(f"{rel}: leftover sales-wall copy")
        if "buy.stripe.com" in text and rel not in PAID_OK:
            errors.append(f"{rel}: Stripe checkout link outside the optional paid pages")
        if rel == "index.html":
            nav = text.split("<nav>", 1)[-1].split("</nav>", 1)[0]
            hero = text.split('class="hero"', 1)[-1].split("</div>", 1)[0]
            if "pricing.html" in nav or "buy.stripe.com" in nav or "pricing.html" in hero or "buy.stripe.com" in hero:
                errors.append("index.html: homepage nav and hero should stay guides and tools first")
        if AI_LABEL.search(text):
            errors.append(f"{page.relative_to(ROOT)}: visible AI-generated label")
        if "G-ZB0BKNS2XN" not in text and page.name != "google4e121eec3fdeca39.html":
            errors.append(f"{page.relative_to(ROOT)}: missing GA4 tag")
    for page in pages:
        text = page.read_text(encoding="utf-8")
        for href in HREF.findall(text):
            target = resolve(page, href)
            if target is None:
                continue
            try:
                target.relative_to(ROOT)
            except ValueError:
                errors.append(f"{page.relative_to(ROOT)}: link escapes site: {href}")
                continue
            if not target.exists():
                errors.append(f"{page.relative_to(ROOT)}: broken link {href}")
                continue
            frag = urlparse(href).fragment
            if frag and target.suffix == ".html" and frag not in ids_by_page.get(target, set()):
                errors.append(f"{page.relative_to(ROOT)}: missing fragment #{frag} on {href}")
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    if "Sitemap: https://rankfootprint.com/sitemap.xml" not in robots:
        errors.append("robots.txt sitemap line missing")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"checked {len(pages)} html files; no broken internal links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
