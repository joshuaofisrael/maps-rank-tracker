#!/usr/bin/env python3
"""Write RankFootprint hub, legal, tool, and redirect pages."""
from chrome import SITE, page, write

UPDATED = "22 December 2026"
ISO = "2026-12-22"


def crumbs(*items):
    els = []
    for i, (name, url) in enumerate(items, 1):
        els.append(f'{{"@type":"ListItem","position":{i},"name":"{name}","item":"{url}"}}')
    return (
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
        + ",".join(els)
        + "]}</script>"
    )


def homepage():
    extra = """<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"WebSite","@id":"https://rankfootprint.com/#site","name":"RankFootprint","url":"https://rankfootprint.com/","publisher":{"@id":"https://rankfootprint.com/#org"}},{"@type":"CollectionPage","name":"Google Business Profile and local Maps reference","url":"https://rankfootprint.com/","description":"Free guides and tools for Google Business Profile optimization, local pack ranking, citations, reviews, and suspension recovery."}]}</script>"""
    body = f"""<div class="hero"><p class="kicker">Free local-search reference</p>
<h1>Google Business Profile guides and tools you can use today</h1>
<p class="lede">Practical, original walkthroughs for small business owners and marketers: categories, suspensions, service-area rules, citation cleanup, reviews, and how the local 3-pack actually ranks businesses.</p>
<p><a class="btn" href="help/">Browse the guides</a> <a class="btn" href="tools/">Open the free tools</a></p></div>
<figure class="photo"><img src="assets/photo-main-street.webp" width="1280" height="720" alt="Independent shops, a cafe with outdoor tables and a plumber's van on a neighbourhood main street at sunset" fetchpriority="high" decoding="async"> <a href="/image-policy/" class="image-policy-link">Image policy</a><figcaption>Most local customers pick from the businesses Google shows on the map near them.</figcaption></figure>
<main>
<section><h2>Start with the problem in front of you</h2>
<div class="cards">
<div class="card"><h3>Profile is suspended or video verification failed</h3><p>Work through causes, what to film, and how to write an appeal that matches Google's guidelines.</p><p><a href="help/fix-google-business-profile-suspension.html">Fix a GBP suspension</a></p></div>
<div class="card"><h3>Wrong category, weak relevance</h3><p>Primary vs secondary categories, when extra categories help, and when they create a mismatch.</p><p><a href="help/google-business-profile-categories-and-maps-rank.html">Choose GBP categories</a></p></div>
<div class="card"><h3>You travel to customers</h3><p>Storefront, service-area, and hybrid setups, including address display and the 20-area limit.</p><p><a href="help/service-area-business-google-maps-ranking.html">Service-area vs storefront rules</a></p></div>
<div class="card"><h3>Listings disagree across the web</h3><p>A citation cleanup sequence: canonical NAP, duplicates, tracking numbers, and SAB address rules.</p><p><a href="help/nap-consistency-and-google-maps.html">Clean up NAP citations</a></p></div>
<div class="card"><h3>You want the 3-pack, not a slogan</h3><p>How proximity, relevance, and prominence interact, and which levers you can actually change.</p><p><a href="help/how-to-rank-higher-in-the-local-map-pack.html">Local 3-pack ranking factors</a></p></div>
<div class="card"><h3>Reviews stalled or look thin</h3><p>What Google says about reviews, how to ask without breaking policy, and how to reply.</p><p><a href="help/do-google-reviews-affect-maps-ranking.html">Review strategy</a></p></div>
</div></section>
<section><h2>Free tools</h2>
<figure class="photo"><img src="assets/photo-laptop-map.webp" width="1152" height="864" alt="Laptop on a desk showing a street map with green, yellow and red location pins" loading="lazy" decoding="async"> <a href="/image-policy/" class="image-policy-link">Image policy</a><figcaption>The tools run in your browser. Nothing is uploaded to RankFootprint.</figcaption></figure>
<div class="cards">
<div class="card"><h3>GBP optimization and suspension-recovery checklist</h3><p>A working checklist covering completeness, guideline risks, verification evidence, and appeal prep. Progress stays on your device.</p><p><a href="tools/gbp-optimization-checklist.html">Open the checklist</a></p></div>
<div class="card"><h3>Citation and review-link generator</h3><p>Format a canonical NAP block, build a Google review URL from a Place ID, and draft citation fields you can paste into directories.</p><p><a href="tools/citation-review-link-generator.html">Open the generator</a></p></div>
<div class="card"><h3>Grid scan planner</h3><p>Work out how many check points and how much spacing you need if you measure Maps visibility across a service area.</p><p><a href="help/grid-scan-planner.html">Open the planner</a></p></div>
</div></section>
<section><h2>How to use this site</h2>
<p>Read the guide that matches the job, then use a tool to apply it. Each guide cites Google's own help pages where Google has published a rule, and labels practitioner opinion as opinion. The guides and tools are free. Nothing on this site guarantees a ranking.</p>
<p>If a fact on a page is wrong, use the <a href="contact/">contact form</a>. How we write and update pages is on the <a href="editorial/">editorial policy</a>.</p></section>
<section><h2>More troubleshooting</h2>
<p><a href="help/why-isnt-my-business-showing-on-google-maps.html">Why isn't my business showing on Google Maps?</a> · <a href="help/why-did-my-google-business-profile-ranking-drop.html">Why did my ranking drop?</a> · <a href="help/competitor-outranking-me-on-google-maps.html">Why is a competitor outranking me?</a> · <a href="help/why-maps-rankings-change-across-town.html">Why rankings change across town</a> · <a href="help/why-is-my-google-maps-ranking-different-when-i-search.html">Why my own search looks different</a></p></section>
</main>"""
    write(
        "index.html",
        page(
            "index.html",
            "Google Business Profile Guides and Free Local SEO Tools | RankFootprint",
            "Free RankFootprint guides and tools for Google Business Profile optimization, local 3-pack ranking factors, citations, reviews, and suspension recovery.",
            f"{SITE}/",
            body,
            extra_head=extra,
        ),
    )


def about():
    extra = crumbs(("Home", f"{SITE}/"), ("About", f"{SITE}/about/")) + f'<script type="application/ld+json">{{"@context":"https://schema.org","@type":"AboutPage","name":"About RankFootprint","url":"{SITE}/about/","dateModified":"{ISO}","about":{{"@id":"{SITE}/#org"}}}}</script>'
    body = f"""<main><h1>About RankFootprint</h1>
<p class="byline">Operated by Joshua Israel Ventures LLC · Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>RankFootprint is a free reference and tools site for people who manage a Google Business Profile. It covers profile optimization, local map-pack ranking factors, citation cleanup, review practice, and suspension or video-verification recovery.</p>
<h2>Who operates the site</h2>
<p>Joshua Israel Ventures LLC, a Florida limited liability company, owns and operates RankFootprint. The mailing address is 5640 W Maple Rd, Ste 101, West Bloomfield, MI 48322. Editorial questions and corrections go through the <a href="../contact/">contact page</a>.</p>
<h2>What you will find here</h2>
<ul>
<li>Long-form guides written for a specific job, such as choosing a primary category or recovering a suspended profile.</li>
<li>Client-side tools that run in the browser: a GBP checklist and a citation and review-link generator.</li>
<li>Plain explanations of Google's published local-ranking factors: relevance, distance, and prominence.</li>
</ul>
<h2>What this site is not</h2>
<p>The public site is a free reference. It is not affiliated with, endorsed by, or sponsored by Google. Nothing here guarantees a map position, a reinstatement, or a volume of calls. Optional paid help, if you want a person involved, is listed separately on the <a href="../pricing.html">optional paid help</a> page and is not part of the guides.</p>
<h2>How pages are maintained</h2>
<p>Guides are updated when Google's published rules change or when a page is found to be wrong. Sources and the correction process are described in the <a href="../editorial/">editorial policy</a>.</p>
</main>"""
    write(
        "about/index.html",
        page(
            "about/index.html",
            "About RankFootprint and Joshua Israel Ventures LLC",
            "RankFootprint is a free Google Business Profile reference operated by Joshua Israel Ventures LLC.",
            f"{SITE}/about/",
            body,
            extra_head=extra,
        ),
    )


def editorial():
    extra = crumbs(("Home", f"{SITE}/"), ("Editorial policy", f"{SITE}/editorial/"))
    body = f"""<main><h1>Editorial policy</h1>
<p class="byline">By the RankFootprint team · Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>RankFootprint is operated by Joshua Israel Ventures LLC. This policy explains how guides and tools on the site are written, sourced, and corrected.</p>
<h2>Purpose</h2>
<p>Pages exist to help a business owner or marketer complete a real local-search task: fix a profile, recover from a suspension, clean citations, or understand why map results change. We do not publish city-swapped or niche-swapped copies of the same article.</p>
<h2>Sourcing</h2>
<p>When Google has published a rule, we cite the relevant Google Business Profile Help or Search Central page. Practitioner surveys and common agency practice are labelled as opinion. We do not invent ranking formulas, reinstatement timelines, or client results.</p>
<h2>Independence</h2>
<p>Guides are not paid placements. RankFootprint does not sell Google ranking, review generation, or suspension reinstatement. Optional paid help is kept off the guide pages and out of the main navigation. If advertising is added later, ads will be labelled as ads and will not change the editorial recommendations on a page.</p>
<h2>Updates and corrections</h2>
<p>Each guide shows a last-updated date. We revise a page when a cited Google rule changes, when a tool's behaviour changes, or when a reader reports an error. Send corrections through the <a href="../contact/">contact form</a> with the page URL and the sentence in question.</p>
<h2>Tools</h2>
<p>Free tools run in the browser. Checklist progress is stored in local storage on the visitor's device. The citation generator does not send form fields to RankFootprint.</p>
<h2>Images</h2>
<p>Photographs and graphics are used as illustrations. Captions describe what the image shows. See the <a href="../image-policy/">image policy</a>.</p>
</main>"""
    write(
        "editorial/index.html",
        page(
            "editorial/index.html",
            "Editorial policy | RankFootprint",
            "How RankFootprint writes, sources, updates, and corrects Google Business Profile guides and free tools.",
            f"{SITE}/editorial/",
            body,
            extra_head=extra,
        ),
    )


def contact():
    extra = crumbs(("Home", f"{SITE}/"), ("Contact", f"{SITE}/contact/")) + "<style>.sent{display:none;border:1px solid #2a9d8f;padding:1rem;border-radius:8px}.sent:target{display:block}</style>"
    body = """<main><h1>Contact us</h1>
<p>Questions about a guide, a correction, or a privacy request? Send a message and we reply by email, usually within one business day. If you already bought optional paid help, include the business name and the email used at checkout.</p>
<div id="thanks" class="sent" role="status"><strong>Thanks, your message was sent.</strong> We'll reply by email soon.</div>
<form action="https://formsubmit.co/4497ee41a1200e746e967998473d21da" method="POST">
<input type="hidden" name="_subject" value="RankFootprint contact"><input type="hidden" name="_next" value="https://rankfootprint.com/contact/#thanks"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
<div hidden><label for="_honey">Leave blank</label><input type="text" id="_honey" name="_honey" tabindex="-1" autocomplete="off"></div>
<label for="name">Name</label><input id="name" name="name" required>
<label for="email">Email</label><input id="email" name="email" type="email" required>
<label for="message">Message</label><textarea id="message" name="message" rows="6" required></textarea>
<p><button class="btn">Send message</button></p><p><small>We use your name, email and message only to reply to you. Messages are delivered by FormSubmit. See our <a href="../privacy.html">Privacy Policy</a>.</small></p></form>
<h2>Business details</h2>
<p>RankFootprint is owned and operated by Joshua Israel Ventures LLC, a Florida limited liability company.<br>Mailing address: 5640 W Maple Rd, Ste 101, West Bloomfield, MI 48322</p>
<p class="legal-copyright">© 2026 Joshua Israel Ventures LLC. All rights reserved. RankFootprint is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company.</p></main>"""
    write(
        "contact/index.html",
        page(
            "contact/index.html",
            "Contact RankFootprint",
            "Contact RankFootprint, operated by Joshua Israel Ventures LLC, for guide corrections, questions, or privacy requests.",
            f"{SITE}/contact/",
            body,
            extra_head=extra,
        ),
    )


def privacy():
    body = f"""<main><h1>Privacy Policy</h1>
<p><em>Last updated {UPDATED}</em></p>
<p>Joshua Israel Ventures LLC, a Florida limited liability company, operates RankFootprint and respects your privacy.</p>
<h2>What we collect</h2>
<p>If you use the contact form, we receive the name, email address, and message you submit. Free tools on this site run in your browser. Checklist ticks are stored in local storage on your device and are not sent to us. If you buy optional paid help, Stripe processes the payment.</p>
<h2>How we use it</h2>
<p>We use contact-form details to reply to you and to handle correction or privacy requests. We do not sell personal information.</p>
<h2>Sharing</h2>
<p>We use service providers who help us run the site: Cloudflare (hosting, DNS, and privacy-focused analytics), GitHub Pages where applicable, Google Analytics, FormSubmit (formsubmit.co), which delivers contact-form submissions to our email inbox, and Stripe, which processes optional paid-help checkouts. We never see full card numbers. We share data otherwise only where law requires.</p>
<h2>Analytics</h2>
<p>We use Cloudflare Web Analytics to count page views and measure site performance. It is privacy-focused: it sets no cookies, does not use local storage, does not fingerprint you or track you across sites, and does not collect personal information such as your IP address for tracking. See Cloudflare's privacy policy for details.</p>
<h2 id="google-analytics">Google Analytics</h2>
<p>We use Google Analytics 4 (measurement ID G-ZB0BKNS2XN), a service of Google LLC, to understand how visitors use this site. Google Analytics may set cookies such as <code>_ga</code> and <code>_ga_*</code> and collect information such as pages viewed, referring site, device and browser type, and an approximate location derived from IP address. See <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses information from sites that use its services</a>. You can opt out with the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out browser add-on</a>.</p>
<h2>Advertising</h2>
<p>This site is designed so it can carry advertising, including Google AdSense, in the future. If ads are enabled, Google and other vendors may use cookies to serve ads based on visits to this and other sites. You can manage Google ad personalization in <a href="https://adssettings.google.com/" rel="noopener">Google Ads Settings</a>. Until ads are enabled, we do not load advertising tags.</p>
<h2>Cookies and local storage</h2>
<p>We use Google Analytics cookies (<code>_ga</code>, <code>_ga_*</code>) as described above. The GBP checklist stores progress in your browser's local storage. We do not set account or billing cookies.</p>
<h2>Your choices</h2>
<p>You can ask us to access or delete contact-form data through the <a href="contact/">contact form</a>. You can clear checklist progress by clearing site data in your browser.</p>
<h2>Governing law</h2>
<p>This policy is governed by Florida law.</p>
<p class="legal-copyright">© 2026 Joshua Israel Ventures LLC. All rights reserved. RankFootprint is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company.</p></main>"""
    write(
        "privacy.html",
        page(
            "privacy.html",
            "Privacy Policy – RankFootprint",
            "How Joshua Israel Ventures LLC collects, uses, and protects data on RankFootprint, including Google Analytics and contact-form messages.",
            f"{SITE}/privacy.html",
            body,
        ),
    )


def terms():
    body = f"""<main><h1>Terms of Service</h1>
<p><em>Last updated {UPDATED}</em></p>
<p>These Terms govern your use of RankFootprint, operated by Joshua Israel Ventures LLC, a Florida limited liability company (“we”). By using the site you agree to them.</p>
<h2>The site</h2>
<p>RankFootprint publishes free guides and browser tools about Google Business Profile and local search. RankFootprint is not affiliated with, endorsed by, or sponsored by Google. Guides are general information. We do not guarantee rankings, reinstatement, traffic, or sales.</p>
<h2>Acceptable use</h2>
<p>Do not misuse the site, attempt to break it, scrape it in a way that degrades service, or present our guides as Google policy.</p>
<h2>Tools</h2>
<p>Checklist and generator tools run on your device. You are responsible for how you use generated text, review links, and citation fields.</p>
<h2>Optional paid help</h2>
<p>Paid plans, if you choose them, are billed through Stripe. Fees already paid are non-refundable except where law requires. Paid help does not guarantee rankings, reinstatement, traffic, or sales. Existing customers can manage billing from the <a href="account/">billing page</a>.</p>
<h2>Liability</h2>
<p>To the fullest extent permitted by law, the site is provided as is, and we are not liable for indirect or consequential losses arising from use of the guides or tools.</p>
<h2>Governing law</h2>
<p>These Terms are governed by the laws of the State of Florida, USA. Disputes will be heard in the state or federal courts located in Florida.</p>
<h2>Changes</h2>
<p>We may update these Terms and will post the new date here.</p>
<p class="legal-copyright">© 2026 Joshua Israel Ventures LLC. All rights reserved. RankFootprint is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company.</p></main>"""
    write(
        "terms.html",
        page(
            "terms.html",
            "Terms of Service – RankFootprint",
            "Terms of Service for RankFootprint, a free local-search reference operated by Joshua Israel Ventures LLC under Florida law.",
            f"{SITE}/terms.html",
            body,
        ),
    )


def disclaimer():
    body = f"""<main><h1>Disclaimer</h1>
<p><em>Last updated {UPDATED}</em></p>
<p>RankFootprint is operated by Joshua Israel Ventures LLC, a Florida limited liability company. Guides and tools are general information about Google Business Profile and local search. RankFootprint is not affiliated with, endorsed by, or sponsored by Google. Google, Google Maps, and Google Business Profile are trademarks of Google LLC. We do not guarantee rankings, profile reinstatement, review volume, traffic, or sales. Always confirm current rules in Google's own help pages before you change a live profile. This disclaimer is governed by Florida law.</p>
<p class="legal-copyright">© 2026 Joshua Israel Ventures LLC. All rights reserved. RankFootprint is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company.</p></main>"""
    write(
        "disclaimer.html",
        page(
            "disclaimer.html",
            "Disclaimer – RankFootprint",
            "RankFootprint disclaimer: guides are general information, not Google policy, and rankings or reinstatement are not guaranteed.",
            f"{SITE}/disclaimer.html",
            body,
        ),
    )


def image_policy():
    extra = crumbs(("Home", f"{SITE}/"), ("Image policy", f"{SITE}/image-policy/"))
    body = """<main><h1>Image policy</h1>
<p class="byline">By the RankFootprint team</p>
<p>This page explains how images are used on RankFootprint.</p>
<p>Most pages use diagrams, the RankFootprint logo, and simple graphics. When a page includes a photograph, the caption describes the scene and links back to this policy.</p>
<p>We do not use a photo to invent a client result. The logo and social preview are original graphics.</p>
<p>Questions about an image can go through the <a href="../contact/">Contact</a> page.</p>
</main>"""
    write(
        "image-policy/index.html",
        page(
            "image-policy/index.html",
            "Image policy | RankFootprint",
            "How RankFootprint uses diagrams, graphics, and photographs.",
            f"{SITE}/image-policy/",
            body,
            extra_head=extra,
        ),
    )


def help_hub():
    extra = crumbs(("Home", f"{SITE}/"), ("Guides", f"{SITE}/help/"))
    body = f"""<main><article>
<h1>Google Business Profile and local Maps guides</h1>
<p class="byline">Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>These guides are written for a specific job. Start with the page that matches the problem, then use a <a href="../tools/">free tool</a> if you need a checklist or a formatted citation block.</p>
<h2>Core references</h2>
<ul class="guide-list">
<li><a href="google-business-profile-categories-and-maps-rank.html">Primary vs secondary Google Business Profile categories</a><br>How to pick one honest primary category, when secondary categories help relevance, and which category mistakes create a mismatch with the website.</li>
<li><a href="fix-google-business-profile-suspension.html">Fix a Google Business Profile suspension and video verification failure</a><br>Soft vs hard suspensions, evidence to gather, what to film, and how to write an appeal that matches the guidelines.</li>
<li><a href="service-area-business-google-maps-ranking.html">Service-area vs storefront rules</a><br>When to hide an address, how hybrid businesses work, and why listing extra cities does not expand ranking reach.</li>
<li><a href="nap-consistency-and-google-maps.html">NAP citation cleanup</a><br>A practical sequence for canonical name, address, and phone; duplicates; tracking numbers; and service-area citations.</li>
<li><a href="how-to-rank-higher-in-the-local-map-pack.html">How proximity, relevance, and prominence work in the local 3-pack</a><br>What Google has published, what you can change, and why nobody ranks first from every street.</li>
<li><a href="do-google-reviews-affect-maps-ranking.html">Google review strategy for local ranking</a><br>What reviews can and cannot do, how to ask without breaking policy, and how to reply.</li>
</ul>
<h2>Troubleshooting</h2>
<ul class="guide-list">
<li><a href="why-isnt-my-business-showing-on-google-maps.html">Why isn't my business showing on Google Maps?</a></li>
<li><a href="why-did-my-google-business-profile-ranking-drop.html">Why did my Google Business Profile ranking drop?</a></li>
<li><a href="competitor-outranking-me-on-google-maps.html">Why is a competitor outranking me on Google Maps?</a></li>
<li><a href="why-is-my-google-maps-ranking-different-when-i-search.html">Why does my ranking look different when I search for myself?</a></li>
<li><a href="why-maps-rankings-change-across-town.html">Why Maps rankings change across town</a></li>
</ul>
<h2>Measuring visibility</h2>
<ul class="guide-list">
<li><a href="what-is-grid-rank-tracking.html">What is grid rank tracking?</a></li>
<li><a href="how-to-check-google-maps-ranking-in-different-areas.html">How to check Google Maps ranking in different areas</a></li>
<li><a href="how-to-read-a-maps-rank-grid.html">How to read a Maps rank grid</a></li>
<li><a href="choosing-grid-size-and-radius.html">Choosing grid size and radius</a></li>
<li><a href="how-often-to-check-google-maps-rankings.html">How often to check Google Maps rankings</a></li>
<li><a href="how-to-report-google-maps-rankings-to-clients.html">How to report Google Maps rankings to clients</a></li>
<li><a href="grid-scan-planner.html">Grid scan planner (free tool)</a></li>
</ul>
</article></main>"""
    write(
        "help/index.html",
        page(
            "help/index.html",
            "Google Business Profile and local Maps guides | RankFootprint",
            "Free RankFootprint guides on GBP categories, suspensions, service-area rules, citation cleanup, reviews, and local 3-pack ranking factors.",
            f"{SITE}/help/",
            body,
            extra_head=extra,
            help_nav=True,
        ),
    )


def tools_hub():
    extra = crumbs(("Home", f"{SITE}/"), ("Free tools", f"{SITE}/tools/"))
    body = """<main>
<h1>Free local-search tools</h1>
<p>These tools run in your browser. They do not require an account, and they do not send your business details to RankFootprint.</p>
<div class="cards">
<div class="card"><h2>GBP optimization and suspension-recovery checklist</h2><p>Tick through profile completeness, guideline risks, verification evidence, and appeal prep. Progress is saved on this device.</p><p><a class="btn" href="gbp-optimization-checklist.html">Open the checklist</a></p></div>
<div class="card"><h2>Citation and review-link generator</h2><p>Build a canonical NAP block, a Google review URL from a Place ID, and directory-ready citation fields.</p><p><a class="btn" href="citation-review-link-generator.html">Open the generator</a></p></div>
<div class="card"><h2>Grid scan planner</h2><p>Calculate search points, spacing, and coverage for a Maps visibility grid.</p><p><a class="btn" href="../help/grid-scan-planner.html">Open the planner</a></p></div>
</div>
<p>Read the matching guides: <a href="../help/fix-google-business-profile-suspension.html">suspension recovery</a>, <a href="../help/nap-consistency-and-google-maps.html">citation cleanup</a>, and <a href="../help/do-google-reviews-affect-maps-ranking.html">review strategy</a>.</p>
</main>"""
    write(
        "tools/index.html",
        page(
            "tools/index.html",
            "Free Google Business Profile tools | RankFootprint",
            "Free client-side tools: a GBP optimization and suspension-recovery checklist, a citation and review-link generator, and a grid scan planner.",
            f"{SITE}/tools/",
            body,
            extra_head=extra,
        ),
    )


def optional_paid():
    extra = crumbs(("Home", f"{SITE}/"), ("Optional paid help", f"{SITE}/pricing.html"))
    body = f"""<main>
<h1>Optional paid help</h1>
<p class="byline">Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>The guides and tools on RankFootprint are free. This page is a quiet secondary option for people who want Joshua Israel Ventures LLC to do paid work. It is not required to use the site, and it does not change the editorial advice in the guides.</p>
<p>Paid help does not buy a Google ranking, a guaranteed reinstatement, or a set number of calls. Checkout is handled by Stripe. After paying, reply to the receipt or use the <a href="contact/">contact form</a> with the business name, city, and the pages or profile you want reviewed.</p>
<div class="cards">
<div class="card"><h2>Starter</h2><p><strong>$19/mo</strong></p><p>Optional monthly help for one business.</p><p><a class="btn" href="https://buy.stripe.com/aFa8wQ0jS5858NN2rSb3r16" rel="noopener">Continue to Stripe checkout</a></p></div>
<div class="card"><h2>Growth</h2><p><strong>$29/mo</strong></p><p>Optional monthly help covering two businesses.</p><p><a class="btn" href="https://buy.stripe.com/cNi8wQ5Ecbwte878Qgb3r17" rel="noopener">Continue to Stripe checkout</a></p></div>
<div class="card"><h2>Agency</h2><p><strong>$49/mo</strong></p><p>Optional monthly help covering up to five businesses.</p><p><a class="btn" href="https://buy.stripe.com/9B63cw3w4aspggf4A0b3r18" rel="noopener">Continue to Stripe checkout</a></p></div>
</div>
<p>A one-time <a href="free-scan.html">$1 sample scan</a> is also available if you want a small paid check rather than a monthly plan. Existing customers can open the <a href="account/">billing portal</a>.</p>
<p>See the <a href="terms.html">Terms</a> and <a href="privacy.html">Privacy Policy</a>. Prefer to do the work yourself? Start with the <a href="help/">free guides</a> and <a href="tools/gbp-optimization-checklist.html">GBP checklist</a>.</p>
</main>"""
    write(
        "pricing.html",
        page(
            "pricing.html",
            "Optional paid help | RankFootprint",
            "Optional paid local-search help from Joshua Israel Ventures LLC. The RankFootprint guides and tools remain free.",
            f"{SITE}/pricing.html",
            body,
            extra_head=extra,
            robots="index,follow",
        ),
    )


def optional_scan():
    extra = crumbs(("Home", f"{SITE}/"), ("Optional sample scan", f"{SITE}/free-scan.html")) + "<style>.sent{display:none;border:1px solid #2a9d8f;padding:1rem;border-radius:8px}.sent:target{display:block}</style>"
    body = """<main>
<h1>Optional $1 sample scan</h1>
<p>This is a secondary paid option. The guides and tools on this site stay free. The sample scan costs $1, paid once through Stripe (<a href="https://buy.stripe.com/8x28wQc2Abwt4xx2rSb3r1T" rel="noopener">pay $1 here</a>). After paying, return here, tell us the business and one search phrase, and we email results.</p>
<div id="sent" class="sent" role="status"><strong>Request received.</strong> We'll email your sample scan results.</div>
<form id="scan" action="https://formsubmit.co/4497ee41a1200e746e967998473d21da" method="POST">
<input type="hidden" name="_subject" value="RankFootprint sample scan request"><input type="hidden" name="_next" value="https://rankfootprint.com/free-scan.html#sent"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
<div hidden><label for="_honey">Leave blank</label><input type="text" id="_honey" name="_honey" tabindex="-1" autocomplete="off"></div>
<label for="biz">Business name</label><input id="biz" name="business" required>
<label for="loc">Business address or city/ZIP</label><input id="loc" name="address_city" required>
<label for="kw">Search phrase (keyword)</label><input id="kw" name="keyword" placeholder="e.g. plumber near me" required>
<label for="em">Email</label><input id="em" name="email" type="email" required>
<p><button class="btn">Pay $1 and run my scan</button></p>
<p><small>The scan runs only after the $1 payment is confirmed. See the <a href="privacy.html">Privacy Policy</a>.</small></p>
</form>
<p id="msg" role="status" hidden></p>
<p>Prefer a free starting point? Use the <a href="tools/gbp-optimization-checklist.html">GBP checklist</a> or read <a href="help/how-to-read-a-maps-rank-grid.html">how to read a Maps rank grid</a>.</p>
</main>"""
    html = page(
        "free-scan.html",
        "Optional $1 sample scan | RankFootprint",
        "Optional $1 Google Maps sample scan. RankFootprint guides and tools remain free.",
        f"{SITE}/free-scan.html",
        body,
        extra_head=extra,
    )
    html = html.replace("</body>", '<script type="module" src="assets/free-scan.js"></script></body>')
    write("free-scan.html", html)


def thank_you():
    body = """<main>
<h1>Thank you</h1>
<p>If you just completed a Stripe checkout, Stripe will email your receipt. Reply to that receipt, or use the <a href="contact/">contact form</a>, with the business name, city, and search phrases.</p>
<p>You can manage a monthly plan from the <a href="account/">billing page</a>. Meanwhile, the <a href="help/">free guides</a> and <a href="tools/">free tools</a> stay available.</p>
</main>"""
    write(
        "thank-you.html",
        page(
            "thank-you.html",
            "Thank you | RankFootprint",
            "Thanks for contacting RankFootprint or completing an optional paid checkout.",
            f"{SITE}/thank-you.html",
            body,
            robots="noindex,follow",
        ),
    )


def account():
    body = """<main>
<h1>Billing</h1>
<p>Existing customers can manage a monthly plan in the Stripe billing portal. This page is not part of the free guides.</p>
<p><a class="btn" href="https://billing.stripe.com/p/login/bJeaEY2s0585fcbeaAb3q00" rel="noopener">Open the billing portal</a></p>
<p>Need help? Use the <a href="../contact/">contact form</a>.</p>
</main>"""
    write(
        "account/index.html",
        page(
            "account/index.html",
            "Billing | RankFootprint",
            "Manage an existing RankFootprint paid plan in the Stripe billing portal.",
            f"{SITE}/account/",
            body,
            robots="noindex,follow",
        ),
    )


def retired(rel, title, dest, dest_label, canonical, robots="noindex,follow"):
    prefix = "../" if "/" in rel.rstrip("/") else ""
    body = f"""<main>
<h1>{title}</h1>
<p>RankFootprint is now a free reference and tools site. Paid scans, subscriptions, and account billing are no longer offered.</p>
<p><a class="btn" href="{dest}">{dest_label}</a></p>
<p>You can also browse the <a href="{prefix}help/">guides</a> or <a href="{prefix}tools/">free tools</a>.</p>
</main>"""
    write(
        rel,
        page(rel, f"{title} | RankFootprint", "This RankFootprint URL now points visitors to free Google Business Profile guides and tools.", canonical, body, robots=robots),
    )


def not_found():
    body = """<main><h1>We couldn't find that page</h1>
<p>The link may be old or mistyped. Here's where most people are headed:</p>
<ul class="links404">
<li><a href="/help/">Guide hub</a></li>
<li><a href="/tools/">Free tools</a></li>
<li><a href="/help/fix-google-business-profile-suspension.html">Fix a GBP suspension</a></li>
<li><a href="/help/google-business-profile-categories-and-maps-rank.html">GBP categories</a></li>
<li><a href="/help/nap-consistency-and-google-maps.html">NAP citation cleanup</a></li>
<li><a href="/help/how-to-rank-higher-in-the-local-map-pack.html">Local 3-pack ranking factors</a></li>
<li><a href="/tools/gbp-optimization-checklist.html">GBP checklist</a></li>
<li><a href="/about/">About</a></li>
<li><a href="/">RankFootprint home</a></li>
</ul></main>"""
    html = page(
        "404.html",
        "Page not found | RankFootprint",
        "That RankFootprint page doesn't exist. Jump to Google Business Profile guides or free local-search tools.",
        f"{SITE}/404.html",
        body,
        robots="noindex,follow",
        prefix="/",
    )
    # 404 uses absolute asset paths
    html = html.replace('href="site.webmanifest"', 'href="/site.webmanifest"')
    html = html.replace('href="assets/', 'href="/assets/')
    html = html.replace('src="assets/', 'src="/assets/')
    write("404.html", html)


def main():
    homepage()
    about()
    editorial()
    contact()
    privacy()
    terms()
    disclaimer()
    image_policy()
    help_hub()
    tools_hub()
    optional_paid()
    optional_scan()
    thank_you()
    account()
    retired("results/index.html", "Shared scan results are retired", "../help/how-to-read-a-maps-rank-grid.html", "Read how Maps grids work", f"{SITE}/results/")
    retired("app/index.html", "The scan preview is retired", "../help/grid-scan-planner.html", "Open the free grid planner", f"{SITE}/app/")
    not_found()
    print("hub pages written")


if __name__ == "__main__":
    main()
