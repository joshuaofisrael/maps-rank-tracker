"""Shared HTML chrome for RankFootprint static pages."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://rankfootprint.com"
GA4 = """<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZB0BKNS2XN"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-ZB0BKNS2XN');
</script>"""
CF = """<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "6592f9e7337a40888bc3cc3e31e921a8"}'></script>"""
ORG = (
    '{"@type":"Organization","@id":"https://rankfootprint.com/#org",'
    '"name":"RankFootprint","legalName":"Joshua Israel Ventures LLC",'
    '"url":"https://rankfootprint.com/",'
    '"logo":"https://rankfootprint.com/assets/logo.svg",'
    '"brand":{"@type":"Brand","name":"RankFootprint"}}'
)


def depth_prefix(rel: str) -> str:
    parts = Path(rel).parts
    # file in root -> ""; file in help/foo.html -> "../"; help/ is a file path
    dirs = len(parts) - 1
    return "../" * dirs


def nav_html(prefix: str, help_home: str | None = None) -> str:
    guides = help_home or f"{prefix}help/"
    return (
        f'<header><a class="brand" href="{prefix}index.html">'
        f'<img src="{prefix}assets/logo.svg" alt="" width="40" height="40" decoding="async"> RankFootprint</a>'
        f'<nav><a href="{guides}">Guides</a>'
        f'<a href="{prefix}tools/">Free tools</a>'
        f'<a href="{prefix}about/">About</a>'
        f'<a href="{prefix}contact/">Contact</a></nav></header>'
    )


def footer_html(prefix: str) -> str:
    return f"""<footer>
<p class="footer-guides"><strong>Guides:</strong> <a href="{prefix}help/google-business-profile-categories-and-maps-rank.html">GBP categories</a> · <a href="{prefix}help/fix-google-business-profile-suspension.html">Fix GBP suspensions</a> · <a href="{prefix}help/service-area-business-google-maps-ranking.html">Service-area vs storefront</a> · <a href="{prefix}help/nap-consistency-and-google-maps.html">NAP citation cleanup</a> · <a href="{prefix}help/how-to-rank-higher-in-the-local-map-pack.html">Local 3-pack ranking factors</a> · <a href="{prefix}help/do-google-reviews-affect-maps-ranking.html">Review strategy</a></p>
<p class="footer-guides"><strong>Free tools:</strong> <a href="{prefix}tools/gbp-optimization-checklist.html">GBP optimization &amp; suspension-recovery checklist</a> · <a href="{prefix}tools/citation-review-link-generator.html">Citation &amp; review-link generator</a> · <a href="{prefix}help/grid-scan-planner.html">Grid scan planner</a></p>
<p><strong>About:</strong> RankFootprint is a free reference and tools site on Google Business Profile, local pack ranking, citations, reviews, and suspension recovery. It is operated by Joshua Israel Ventures LLC.</p>
<p><a href="{prefix}about/">About</a> · <a href="{prefix}editorial/">Editorial policy</a> · <a href="{prefix}privacy.html">Privacy</a> · <a href="{prefix}contact/">Contact</a> · <a href="{prefix}terms.html">Terms</a> · <a href="{prefix}disclaimer.html">Disclaimer</a> · <a href="{prefix}image-policy/">Image policy</a></p>
<p class="site-note">Need more help with local SEO or Google Business Profile optimization? <a href="{prefix}contact/">Contact us</a>.</p>
<p class="site-note">RankFootprint is not affiliated with or endorsed by Google. Guides are general information, not a ranking guarantee. © 2026 Joshua Israel Ventures LLC.</p>
</footer>"""


def page(
    rel: str,
    title: str,
    description: str,
    canonical: str,
    body: str,
    *,
    extra_head: str = "",
    og_type: str = "website",
    robots: str = "index,follow",
    og_image: str = f"{SITE}/assets/og-image.png",
    og_alt: str = "RankFootprint local search reference",
    prefix: str | None = None,
    help_nav: bool = False,
) -> str:
    prefix = depth_prefix(rel) if prefix is None else prefix
    manifest = f"{prefix}site.webmanifest"
    css = f"{prefix}assets/style.css"
    logo = f"{prefix}assets/logo.svg"
    help_home = "index.html" if help_nav else None
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{description}"><meta name="robots" content="{robots}"><link rel="canonical" href="{canonical}"><meta property="og:type" content="{og_type}"><meta property="og:site_name" content="RankFootprint"><meta property="og:title" content="{title}"><meta property="og:description" content="{description}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{og_image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{og_alt}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{description}"><meta name="twitter:image" content="{og_image}">
<meta name="theme-color" content="#0b3d5c"><link rel="manifest" href="{manifest}"><link rel="apple-touch-icon" href="{logo}"><link rel="icon" href="{logo}"><link rel="stylesheet" href="{css}">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"RankFootprint","url":"https://rankfootprint.com/","publisher":{ORG}}}</script>
{extra_head}{GA4}
</head><body>
{nav_html(prefix, help_home)}
{body}
{footer_html(prefix)}{CF}</body></html>
"""


def write(rel: str, html: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
