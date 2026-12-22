# RankFootprint (repo: maps-rank-tracker)

Free Google Business Profile and local Maps reference. Static site (no required compile step) with original guides and client-side tools.

- `/` hub for guides and free tools
- `/help/` evergreen guides on categories, suspensions, service-area rules, citations, reviews, and local 3-pack ranking
- `/tools/` GBP checklist and citation/review-link generator
- About, editorial policy, privacy, and contact pages name Joshua Israel Ventures LLC as operator
- Optional paid help stays on `/pricing.html` and is linked only from the footer, not the main nav

Build / refresh generated pages:

```
python3 scripts/build_site.py
```

Then check internal links:

```
python3 scripts/check_links.py
```

## SEO and hosting
- GA4 tag `G-ZB0BKNS2XN` remains on public pages
- Cloudflare Web Analytics beacon remains on public pages
- `robots.txt`, `CNAME`, Search Console verification, and IndexNow key file are unchanged
- `_redirects` sends retired paid URLs to free tools or guides
- `sitemap.xml` lists live canonical URLs

## IP note
All code, UI, copy, the RankFootprint name, and logo (`assets/logo.svg`) are original works created for Joshua Israel Ventures LLC, or properly licensed.

© 2026 Joshua Israel Ventures LLC.
