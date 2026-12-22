#!/usr/bin/env python3
"""Update remaining RankFootprint pages: nav, footer, sales CTAs, AI labels."""
from __future__ import annotations

import re
from pathlib import Path

from chrome import ROOT, footer_html, nav_html, depth_prefix

SKIP = {
    "index.html",
    "privacy.html",
    "terms.html",
    "disclaimer.html",
    "pricing.html",
    "free-scan.html",
    "thank-you.html",
    "404.html",
    "about/index.html",
    "contact/index.html",
    "editorial/index.html",
    "image-policy/index.html",
    "help/index.html",
    "help/google-business-profile-categories-and-maps-rank.html",
    "help/nap-consistency-and-google-maps.html",
    "help/service-area-business-google-maps-ranking.html",
    "help/how-to-rank-higher-in-the-local-map-pack.html",
    "help/do-google-reviews-affect-maps-ranking.html",
    "help/fix-google-business-profile-suspension.html",
    "tools/index.html",
    "tools/gbp-optimization-checklist.html",
    "tools/citation-review-link-generator.html",
    "account/index.html",
    "results/index.html",
    "app/index.html",
}

SALES_CARD = re.compile(
    r'<div class="card"><h2>.*?</h2><p>.*?(?:\$1|pricing|Agency plan|SerpApi).*?</p><p>.*?</p></div>',
    re.S,
)
AI_CAPTION = re.compile(
    r'<figcaption[^>]*>AI generated[^<]*</figcaption>',
    re.I,
)


def patch_file(path: Path) -> None:
    rel = path.relative_to(ROOT).as_posix()
    html = path.read_text(encoding="utf-8")
    prefix = depth_prefix(rel)
    help_home = "index.html" if rel.startswith("help/") else None
    html = re.sub(r"<header>.*?</header>", nav_html(prefix, help_home), html, count=1, flags=re.S)
    html = re.sub(r"<footer>.*?</footer>", footer_html(prefix), html, count=1, flags=re.S)
    html = SALES_CARD.sub(
        '<div class="callout"><p>Next, use the <a href="'
        + prefix
        + 'tools/gbp-optimization-checklist.html">GBP checklist</a> or read <a href="'
        + prefix
        + 'help/how-to-rank-higher-in-the-local-map-pack.html">how the local 3-pack ranks businesses</a>.</p></div>',
        html,
    )
    html = AI_CAPTION.sub("<figcaption>Illustration for this guide.</figcaption>", html)
    replacements = {
        f'href="{prefix}free-scan.html"': f'href="{prefix}tools/"',
        f'href="{prefix}pricing.html"': f'href="{prefix}tools/"',
        'href="../free-scan.html"': 'href="../tools/"',
        'href="../pricing.html"': 'href="../tools/"',
        'href="free-scan.html"': 'href="tools/"',
        'href="pricing.html"': 'href="tools/"',
        "request a $1 3×3 sample scan": "open the free tools",
        "run a $1 sample scan": "open the free tools",
        "Run a $1 sample scan": "Open the free tools",
        "or see <a href=\"../tools/\">pricing</a>": 'or open the <a href="../tools/">free tools</a>',
        "A $1 3×3 sample scan is available without a plan.": "Free tools on this site need no account.",
        "RankFootprint also offers a $1 3×3 sample scan.": "You can also use the free grid scan planner on this site.",
        '"legalName":"Joshua Israel Ventures LLC",': '"legalName":"Joshua Israel Ventures LLC",',
    }
    for old, new in replacements.items():
        html = html.replace(old, new)
    html = html.replace(
        '"name": "RankFootprint", "url": "https://rankfootprint.com/"',
        '"name": "RankFootprint", "legalName": "Joshua Israel Ventures LLC", "url": "https://rankfootprint.com/"',
    )
    html = html.replace(
        '"name":"RankFootprint","url":"https://rankfootprint.com/"',
        '"name":"RankFootprint","legalName":"Joshua Israel Ventures LLC","url":"https://rankfootprint.com/"',
    )
    path.write_text(html, encoding="utf-8")
    print("patched", rel)


def main() -> None:
    for path in sorted(ROOT.rglob("*.html")):
        rel = path.relative_to(ROOT).as_posix()
        if rel in SKIP or rel.startswith("worker/"):
            continue
        patch_file(path)


if __name__ == "__main__":
    main()
