#!/usr/bin/env python3
"""Write the deep evergreen RankFootprint guides."""
from chrome import SITE, page, write

ISO = "2026-12-22"
UPDATED = "22 December 2026"


def crumbs(name, url):
    return (
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
        '{"@type":"ListItem","position":1,"name":"Home","item":"https://rankfootprint.com/"},'
        '{"@type":"ListItem","position":2,"name":"Guides","item":"https://rankfootprint.com/help/"},'
        f'{{"@type":"ListItem","position":3,"name":"{name}","item":"{url}"}}]}}</script>'
    )


def article_ld(headline, desc, url):
    return (
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"Article",'
        f'"headline":"{headline}","description":"{desc}",'
        f'"datePublished":"{ISO}","dateModified":"{ISO}",'
        f'"mainEntityOfPage":"{url}","inLanguage":"en",'
        '"author":{"@id":"https://rankfootprint.com/#org"},'
        '"publisher":{"@id":"https://rankfootprint.com/#org"},'
        '"image":"https://rankfootprint.com/assets/og-image.png"}'
        "</script>"
    )


def write_guide(filename, title, description, headline, body):
    url = f"{SITE}/help/{filename}"
    extra = article_ld(headline, description, url) + crumbs(headline, url)
    html_body = f'<main><article>{body}</article></main>'
    write(
        f"help/{filename}",
        page(
            f"help/{filename}",
            title,
            description,
            url,
            html_body,
            extra_head=extra,
            og_type="article",
            help_nav=True,
        ),
    )


def categories():
    write_guide(
        "google-business-profile-categories-and-maps-rank.html",
        "Primary vs secondary Google Business Profile categories | RankFootprint",
        "How to choose a primary Google Business Profile category, when secondary categories help local relevance, and which category mistakes create a mismatch with the website.",
        "Primary vs secondary Google Business Profile categories",
        f"""
<h1>Primary vs secondary Google Business Profile categories</h1>
<p class="byline">By the RankFootprint team · Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>Categories are the shortest description Google has of what the business is. The primary category is the one that should match the main job customers hire you for. Secondary categories cover additional real services. Google asks owners to pick the category that best describes the business and to add extra categories only for services they actually offer (<a href="https://support.google.com/business/answer/7249669" rel="nofollow noopener">Google Business Profile Help: Manage your business category</a>).</p>
<nav class="toc" aria-label="On this page"><strong>On this page</strong><ol>
<li><a href="#primary">What the primary category actually does</a></li>
<li><a href="#choose">A working method for choosing it</a></li>
<li><a href="#secondary">When secondary categories earn their place</a></li>
<li><a href="#mismatch">Mismatches that waste the edit</a></li>
<li><a href="#change">How to change categories without thrashing the profile</a></li>
</ol></nav>
<h2 id="primary">What the primary category actually does</h2>
<p>Google's local-ranking help says results are based mainly on relevance, distance, and prominence (<a href="https://support.google.com/business/answer/7091" rel="nofollow noopener">Tips to improve your local ranking on Google</a>). Categories sit on the relevance side. If someone searches "emergency plumber" and your primary category is "contractor", Google has a weaker statement of what you are than a nearby listing whose primary category is "plumber".</p>
<p>The primary category also shapes which attributes, services, and sometimes which profile features Google offers. A restaurant profile is not the same object as a law-firm profile. That is why a vague primary category is not a harmless placeholder. It tells Google, and the customer, the wrong thing first.</p>
<div class="note"><p>You cannot type a custom category. You choose from Google's list. If the perfect phrase is missing, pick the closest accurate category and use services, the description, and the website to cover the rest.</p></div>
<h2 id="choose">A working method for choosing it</h2>
<ol>
<li><strong>Write the job you get paid for most often</strong>, in customer language: "family dentist", "HVAC repair", "personal injury attorney".</li>
<li><strong>Search that phrase on Maps</strong> from a few points in the service area and note the primary categories of the businesses that actually appear. This is observation, not a ranking formula.</li>
<li><strong>Open your own profile and read the current primary category out loud.</strong> If a customer would not use that phrase to describe you, it is a candidate for change.</li>
<li><strong>Check the website homepage and the main service page.</strong> The primary category, the H1, and the services list should describe the same business.</li>
<li><strong>Pick one category and leave it alone</strong> unless the business itself changes. Weekly category experiments make it hard to tell what moved.</li>
</ol>
<table>
<tr><th>Business</th><th>Stronger primary category</th><th>Weaker primary category</th></tr>
<tr><td>A shop that mainly repairs phones and also sells cases</td><td>Cell phone repair shop, if that is the paid work</td><td>Electronics store, if repairs are the reason people search</td></tr>
<tr><td>A dentist who also offers Invisalign</td><td>Dentist</td><td>Orthodontist, unless orthodontics is the practice</td></tr>
<tr><td>A plumber who also installs water heaters</td><td>Plumber</td><td>A stack of loosely related contractor categories as the primary</td></tr>
</table>
<h2 id="secondary">When secondary categories earn their place</h2>
<p>Secondary categories are for additional services a customer could reasonably hire you for today. A dental practice that employs an orthodontist can add an orthodontist category. A plumber who also does drain cleaning can add that if Google offers a matching category and the work is real.</p>
<p>They are a poor place to park keywords. Adding "marketing agency" to a roofing company does not make the roofer relevant for marketing searches in any honest way, and it can make the profile look untrustworthy. Google's representation guidelines also forbid misleading information (<a href="https://support.google.com/business/answer/3038177" rel="nofollow noopener">Guidelines for representing your business on Google</a>).</p>
<ul>
<li>Add a secondary category only if you would be comfortable defending it to a customer who called because of it.</li>
<li>Keep the website service pages aligned. A category with no corresponding page is a weaker, messier signal.</li>
<li>Stop when the list describes the business. A long tail of barely related categories rarely helps and is harder to maintain.</li>
</ul>
<h2 id="mismatch">Mismatches that waste the edit</h2>
<p>Category work fails in predictable ways:</p>
<ul>
<li><strong>The name is stuffed and the category is vague.</strong> "Joe's Plumbing Heating Drain Emergency 24/7" with a primary category of "contractor" is two problems, not a strategy. Keyword-stuffed names break the guidelines and can lead to suspension.</li>
<li><strong>The category is right and the landing page is generic.</strong> If Maps sends people to a homepage that never mentions the service, the visit is weaker even if the listing appears.</li>
<li><strong>Departments and practitioners are mixed up.</strong> Google has separate rules for practitioners and departments. A doctor inside a hospital is not the same listing as the hospital.</li>
<li><strong>The business changed and the category did not.</strong> A shop that stopped doing repairs and now only sells parts needs a category that matches the current business.</li>
</ul>
<h2 id="change">How to change categories without thrashing the profile</h2>
<p>Edit the category in Business Profile, then wait. Google may review edits to core fields (<a href="https://support.google.com/business/answer/3039617" rel="nofollow noopener">Edit your Business Profile</a>). Watch whether the listing still appears for the searches you care about, and whether the wrong searches drop away. Use the <a href="../tools/gbp-optimization-checklist.html">GBP checklist</a> to record the old category, the new one, and the date.</p>
<p>Categories do not replace reviews, a complete profile, or a real location. They also do not override distance. A perfect primary category two towns away still loses to a closer, relevant competitor for many "near me" searches. For the rest of the ranking picture, read <a href="how-to-rank-higher-in-the-local-map-pack.html">how proximity, relevance, and prominence work</a>.</p>
<p>Related: <a href="service-area-business-google-maps-ranking.html">service-area vs storefront rules</a> · <a href="why-did-my-google-business-profile-ranking-drop.html">why a ranking drops</a> · <a href="competitor-outranking-me-on-google-maps.html">competitor comparisons</a></p>
""",
    )


def suspension():
    write_guide(
        "fix-google-business-profile-suspension.html",
        "Fix a Google Business Profile suspension and video verification failure | RankFootprint",
        "How to diagnose a Google Business Profile suspension or video verification failure, gather evidence, film a usable verification video, and submit a guideline-based appeal.",
        "Fix a Google Business Profile suspension and video verification failure",
        f"""
<h1>Fix a Google Business Profile suspension and video verification failure</h1>
<p class="byline">By the RankFootprint team · Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>A suspended or disabled profile can disappear from Maps even if the business is real. Video verification can also fail even when the owner filmed "something". The recovery path is slower than people want, and it starts with the actual notice in the profile, not with a new listing.</p>
<nav class="toc" aria-label="On this page"><strong>On this page</strong><ol>
<li><a href="#notice">Read the notice before you edit anything</a></li>
<li><a href="#causes">Causes that show up again and again</a></li>
<li><a href="#video">Why video verification fails</a></li>
<li><a href="#evidence">Build an evidence pack</a></li>
<li><a href="#appeal">Write the appeal around the guideline, not the frustration</a></li>
<li><a href="#after">What to do after reinstatement</a></li>
</ol></nav>
<h2 id="notice">Read the notice before you edit anything</h2>
<p>Open Business Profile Manager and read the exact status. Google distinguishes profiles that need more information, profiles that are suspended, and profiles that are disabled. The published recovery path is on <a href="https://support.google.com/business/answer/4569145" rel="nofollow noopener">Fix suspended or disabled profiles</a>. Screenshot the notice, the profile ID if shown, and the current public Maps view.</p>
<div class="warn"><p>Do not create a second profile for the same business while an appeal is open. Duplicate listings break Google's guidelines and can make reinstatement harder (<a href="https://support.google.com/business/answer/3038177" rel="nofollow noopener">Guidelines for representing your business</a>).</p></div>
<p>If the profile is unverified rather than suspended, the job is verification, not an appeal. Google's verification options and timing are on <a href="https://support.google.com/business/answer/7107242" rel="nofollow noopener">Verify your business on Google</a>.</p>
<h2 id="causes">Causes that show up again and again</h2>
<p>Google does not publish a complete internal trigger list. The public guidelines do name practices that get profiles into trouble:</p>
<table>
<tr><th>Problem</th><th>What it looks like</th><th>What to change before appealing</th></tr>
<tr><td>Keyword-stuffed name</td><td>The profile name includes cities, services, or "best" that are not on the real-world signage</td><td>Use the real business name as customers see it on the storefront, vehicle, or legal documents</td></tr>
<tr><td>Ineligible address</td><td>A virtual office, mailbox, or unstaffed co-working desk used as a storefront</td><td>Use a staffed location customers can visit, or switch to a service-area setup and hide the address if customers do not visit</td></tr>
<tr><td>Service-area business showing a home address</td><td>A plumber working from home with the residential address public</td><td>Hide the address and set a service area, following Google's service-area rules</td></tr>
<tr><td>Fake or duplicate listing</td><td>Two profiles for one location, or a listing for a business that does not operate there</td><td>Keep one accurate profile; close or report extras through the official tools</td></tr>
<tr><td>Prohibited content or deceptive practices</td><td>Fake reviews, impersonation, or a category the business does not offer</td><td>Remove the violation; do not appeal a profile that is still inaccurate</td></tr>
</table>
<p>Fix the live facts first. An appeal that asks Google to restore a still-inaccurate profile is asking for the same problem back.</p>
<h2 id="video">Why video verification fails</h2>
<p>Google may ask for a video that shows the business is real, at the stated location, and under the applicant's control. Failures are often practical, not mysterious:</p>
<ul>
<li><strong>The video never shows the street.</strong> Start outside. Show the street sign, the building number, and the approach to the door. A clip that begins inside a room could have been filmed anywhere.</li>
<li><strong>Signage does not match the profile name.</strong> If the door says "Northside Dental" and the profile says "Best Emergency Dentist Austin", the video documents the mismatch.</li>
<li><strong>The address is not visitable.</strong> A mailbox store, a vacant suite, or a home with no business evidence is a hard video to pass if the profile claims a storefront.</li>
<li><strong>The filmer cannot show control.</strong> Google may ask you to show that you can open the premises, access equipment, or produce business documents. A landlord tour is not the same as operating the business.</li>
<li><strong>Service-area businesses film the wrong thing.</strong> If customers do not visit, the video still needs to show that the business operates: branded vehicle, tools, licenses, and the work location Google asked for. Follow the on-screen instructions in the verification flow; they override generic advice.</li>
<li><strong>The file is unusable.</strong> Dark footage, a few seconds of ceiling, or a clip with no continuous walk-through often fails even when the business is real. Film in daylight, move slowly, and keep the camera on the evidence.</li>
</ul>
<p>Record a practice walk-through before the official attempt if the tool allows you to prepare. Keep licenses, utility bills, and business registration ready in case Google asks for documents after the video.</p>
<h2 id="evidence">Build an evidence pack</h2>
<p>Put these in one folder before you appeal:</p>
<ol>
<li>The suspension or verification notice.</li>
<li>Photos of permanent signage, the storefront or vehicle, and the workspace.</li>
<li>Business registration, professional license if the trade requires one, and a utility bill or lease in the business name at the address you claim.</li>
<li>A short note of what you changed: old name vs new name, address hidden, duplicate closed.</li>
<li>The live website URL showing the same name and contact details.</li>
</ol>
<p>Use the <a href="../tools/gbp-optimization-checklist.html">suspension-recovery checklist</a> so none of these items is left until the form is already open.</p>
<h2 id="appeal">Write the appeal around the guideline, not the frustration</h2>
<p>A useful appeal is short and factual:</p>
<ul>
<li>Identify the business and the profile.</li>
<li>State what was wrong, if something was wrong, and what you changed.</li>
<li>Point to the evidence that the business is real and eligible.</li>
<li>Ask for reinstatement. Do not threaten, and do not paste a ranking complaint into a policy appeal.</li>
</ul>
<p>If the first appeal fails, read the new notice. A second appeal that repeats the first one without new evidence rarely helps. If Google asks for more documents, send exactly what was requested.</p>
<h2 id="after">What to do after reinstatement</h2>
<p>Check that the public name, address display, category, phone, and website match the evidence you submitted. Watch the profile for a few weeks. Ranking can take time to return even after the listing is live again. If the listing is live but still missing for service searches, continue with <a href="why-isnt-my-business-showing-on-google-maps.html">why a business does not show on Maps</a>.</p>
<p>Related: <a href="service-area-business-google-maps-ranking.html">service-area vs storefront rules</a> · <a href="google-business-profile-categories-and-maps-rank.html">category choices</a> · <a href="nap-consistency-and-google-maps.html">NAP cleanup</a></p>
""",
    )


def sab():
    write_guide(
        "service-area-business-google-maps-ranking.html",
        "Service-area vs storefront rules for Google Business Profile | RankFootprint",
        "When a Google Business Profile should hide its address, how hybrid storefronts work, and why adding cities to a service area does not by itself expand Maps ranking reach.",
        "Service-area vs storefront rules for Google Business Profile",
        f"""
<h1>Service-area vs storefront rules for Google Business Profile</h1>
<p class="byline">By the RankFootprint team · Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>Google treats a business that customers visit differently from a business that travels to customers. Getting that distinction wrong is a common reason a profile is suspended or a home address is published by accident. Getting it right still does not make the business rank in every town on the service-area list.</p>
<nav class="toc" aria-label="On this page"><strong>On this page</strong><ol>
<li><a href="#three">Three setups, not two</a></li>
<li><a href="#address">When the address should be hidden</a></li>
<li><a href="#area">What the service-area field does</a></li>
<li><a href="#rank">How ranking still works when the pin is hidden</a></li>
<li><a href="#citations">Citations and the website for each setup</a></li>
</ol></nav>
<h2 id="three">Three setups, not two</h2>
<table>
<tr><th>Setup</th><th>Customers visit?</th><th>Address on the profile</th><th>Typical examples</th></tr>
<tr><td>Storefront</td><td>Yes</td><td>Shown</td><td>Restaurant, dental office, retail shop</td></tr>
<tr><td>Service-area business</td><td>No</td><td>Hidden</td><td>Mobile locksmith, house cleaner, many plumbers working from home</td></tr>
<tr><td>Hybrid</td><td>Yes, and they also travel</td><td>Shown, plus a service area</td><td>A repair shop that also sends technicians out</td></tr>
</table>
<p>Google's service-area help is the source of truth for the current limits and wording: <a href="https://support.google.com/business/answer/9157481" rel="nofollow noopener">Manage your service areas for service-area and hybrid businesses</a>.</p>
<h2 id="address">When the address should be hidden</h2>
<p>If customers cannot visit the business address during stated hours, Google's guidelines say not to show that address. A home office, a storage unit, or a virtual mailbox is not a storefront. Showing it can confuse customers and can put the profile outside the guidelines (<a href="https://support.google.com/business/answer/3038177" rel="nofollow noopener">Guidelines for representing your business</a>).</p>
<p>If customers do visit a staffed location, show the address. Hiding a real storefront makes directions and "near me" visits harder, and it misrepresents how the business works.</p>
<div class="note"><p>Hiding the address does not hide the business from Google. Google still needs a real base location for verification and for distance. It simply stops publishing that address on Maps.</p></div>
<h2 id="area">What the service-area field does</h2>
<p>The service area tells customers where you are willing to work. Google currently allows up to 20 service areas and says the overall area should not stretch more than about two hours of driving time from the business base. Those are eligibility and display rules. They are not a ranking switch.</p>
<p>Adding every city in the metro does not make the listing appear for searchers in those cities. It can make the profile look inflated if you do not actually serve those places. List the areas you truly cover, using cities or postal codes you can defend.</p>
<h2 id="rank">How ranking still works when the pin is hidden</h2>
<p>Local results still depend mainly on relevance, distance, and prominence (<a href="https://support.google.com/business/answer/7091" rel="nofollow noopener">Tips to improve your local ranking</a>). Distance is measured from the searcher to the business. For a service-area business, that still means the hidden base. A searcher 20 miles away is 20 miles away whether or not the street address is public.</p>
<p>That is why many service-area businesses rank well near the base and fade farther out. Relevance and prominence can extend reach, but not evenly in every direction, and not into every city on the list. If you need to see that fade, check the same search from several points, as described in <a href="how-to-check-google-maps-ranking-in-different-areas.html">how to check ranking in different areas</a>.</p>
<h2 id="citations">Citations and the website for each setup</h2>
<ul>
<li><strong>Storefront:</strong> publish the same street address on the website and major citations that you show on the profile.</li>
<li><strong>Service-area:</strong> do not invent a public street address for directories if the profile hides it. Keep the name and phone consistent, and describe the service area in words. Some directories still require an address; use the real base address in the fields they require, and do not publish a fake storefront address on your own site.</li>
<li><strong>Hybrid:</strong> publish the visitable address, and describe the extra travel area separately.</li>
</ul>
<p>The <a href="../tools/citation-review-link-generator.html">citation generator</a> can format either a storefront NAP block or a service-area contact block. For the cleanup sequence, use <a href="nap-consistency-and-google-maps.html">NAP citation cleanup</a>.</p>
<p>Related: <a href="fix-google-business-profile-suspension.html">suspension recovery</a> · <a href="how-to-rank-higher-in-the-local-map-pack.html">local 3-pack ranking factors</a> · <a href="why-maps-rankings-change-across-town.html">why rankings change across town</a></p>
""",
    )


def nap():
    write_guide(
        "nap-consistency-and-google-maps.html",
        "NAP citation cleanup for Google Maps | RankFootprint",
        "A practical NAP citation cleanup sequence: choose a canonical name, address, and phone, find mismatches, handle tracking numbers, and treat service-area businesses differently from storefronts.",
        "NAP citation cleanup for Google Maps",
        f"""
<h1>NAP citation cleanup for Google Maps</h1>
<p class="byline">By the RankFootprint team · Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>NAP means name, address, and phone. Citations are mentions of those details on directories, maps, social profiles, and the business website. Cleanup is unglamorous work. It will not invent prominence on its own. It does stop customers and data sources from seeing two different businesses where there is one.</p>
<nav class="toc" aria-label="On this page"><strong>On this page</strong><ol>
<li><a href="#canonical">Choose one canonical NAP</a></li>
<li><a href="#inventory">Build an inventory before you edit</a></li>
<li><a href="#order">Fix sources in a useful order</a></li>
<li><a href="#phone">Tracking numbers and call routing</a></li>
<li><a href="#sab">Service-area businesses</a></li>
<li><a href="#done">How to know the cleanup is finished enough</a></li>
</ol></nav>
<h2 id="canonical">Choose one canonical NAP</h2>
<p>Write the canonical version down before you touch a directory:</p>
<ul>
<li><strong>Name:</strong> the real business name, matching the Google Business Profile and the real-world branding. Do not add keywords.</li>
<li><strong>Address:</strong> the visitable street address for a storefront, including suite, spelled the same way each time. Pick "Street" or "St" and stick to it.</li>
<li><strong>Phone:</strong> the primary number that reaches the business. If you use a tracking number, use that same number everywhere you can.</li>
</ul>
<p>Generate a paste-ready block with the <a href="../tools/citation-review-link-generator.html">citation and review-link generator</a> so every directory gets the same strings.</p>
<h2 id="inventory">Build an inventory before you edit</h2>
<p>Search the exact business name plus city, the phone number, and the old phone number if it changed. Open the results that customers actually see: Google, Apple Maps, Bing Places, Facebook, Yelp, industry directories, the website footer, and any chamber or association page. Record the URL, the NAP shown, and whether you can log in.</p>
<p>Look for four failure types:</p>
<ol>
<li>An old address after a move.</li>
<li>An old tracking number that now rings nowhere.</li>
<li>A duplicate listing created by a previous agency or a data aggregator.</li>
<li>A directory that expanded the name with keywords.</li>
</ol>
<h2 id="order">Fix sources in a useful order</h2>
<ol>
<li><strong>Google Business Profile and the website.</strong> These are the two sources you fully control. If they disagree, every later citation is a guess.</li>
<li><strong>Major map and data platforms</strong> that feed other sites.</li>
<li><strong>High-visibility directories</strong> in your industry.</li>
<li><strong>Long-tail citations</strong> that still rank for the business name.</li>
</ol>
<p>Close or merge duplicates where the platform allows it. A second listing with an old suite number can keep appearing in branded searches long after the main profile is clean.</p>
<h2 id="phone">Tracking numbers and call routing</h2>
<p>A tracking number is acceptable if it rings the business and is used consistently. Problems start when the website shows one number, the profile shows another, and a directory still shows a number from three vendors ago. If you must keep a tracking number on ads, still pick one public NAP phone for the profile, the site, and core citations.</p>
<h2 id="sab">Service-area businesses</h2>
<p>If the profile hides the address, do not "fix" citations by publishing a fake storefront. Keep name and phone identical. On your own website, describe the service area instead of printing a residential street. Some directories require an address in the backend; that is different from advertising a visitable location you do not have. See <a href="service-area-business-google-maps-ranking.html">service-area vs storefront rules</a>.</p>
<h2 id="done">How to know the cleanup is finished enough</h2>
<p>You are done with the first pass when a branded search shows the same name and phone on the profile, the website, and the major platforms, and when old addresses no longer appear on those pages. Recheck after a move, a rebrand, or a phone change. Citation cleanup supports trust and consistency. Ranking still depends on relevance, distance, and prominence, which is covered in <a href="how-to-rank-higher-in-the-local-map-pack.html">the local 3-pack guide</a>.</p>
<p>Related: <a href="google-business-profile-categories-and-maps-rank.html">GBP categories</a> · <a href="why-isnt-my-business-showing-on-google-maps.html">not showing on Maps</a> · <a href="../tools/gbp-optimization-checklist.html">GBP checklist</a></p>
""",
    )


def pack():
    write_guide(
        "how-to-rank-higher-in-the-local-map-pack.html",
        "How proximity, relevance, and prominence work in the local 3-pack | RankFootprint",
        "How Google's published local ranking factors — relevance, distance, and prominence — interact in the Maps 3-pack, and which levers a business can actually change.",
        "How proximity, relevance, and prominence work in the local 3-pack",
        f"""
<h1>How proximity, relevance, and prominence work in the local 3-pack</h1>
<p class="byline">By the RankFootprint team · Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>The local 3-pack is the short list of businesses Google shows with a map for many local searches. Google says those results are based mainly on <strong>relevance</strong>, <strong>distance</strong>, and <strong>prominence</strong> (<a href="https://support.google.com/business/answer/7091" rel="nofollow noopener">Tips to improve your local ranking on Google</a>). The useful question is not "how do I rank first everywhere?" Distance makes that impossible. The useful question is which of the three factors is actually limiting you for the searches and streets that matter.</p>
<nav class="toc" aria-label="On this page"><strong>On this page</strong><ol>
<li><a href="#relevance">Relevance: does Google understand the business?</a></li>
<li><a href="#distance">Distance and proximity: the factor you cannot edit</a></li>
<li><a href="#prominence">Prominence: how well known the business is</a></li>
<li><a href="#interact">How the three factors interact on one search</a></li>
<li><a href="#work">A practical order of work</a></li>
</ol></nav>
<h2 id="relevance">Relevance: does Google understand the business?</h2>
<p>Relevance is how well the listing matches the search. Google points to complete, accurate information: categories, hours, services, and other profile details. A complete profile is not decoration. It is how Google and the customer confirm that this listing is a plausible answer.</p>
<p>The primary category is usually the first relevance decision. After that come services, the description, photos that show the real work, and a website that uses the same language. If the profile is a weak match, reviews will not rescue the search. See <a href="google-business-profile-categories-and-maps-rank.html">primary vs secondary categories</a>.</p>
<h2 id="distance">Distance and proximity: the factor you cannot edit</h2>
<p>Distance is how far the business is from the searcher, or from the place named in the search. Google uses the searcher's location when it is available. That is why the same query returns a different order a mile away, and why checking from your own shop flatters you. Read <a href="why-maps-rankings-change-across-town.html">why rankings change across town</a> and <a href="why-is-my-google-maps-ranking-different-when-i-search.html">why your own search looks different</a>.</p>
<p>You cannot move the ranking algorithm closer to a customer. You can choose an honest location, avoid fake addresses, and understand the radius in which you are actually competitive. Service-area businesses still have a base; hiding the pin does not erase distance. See <a href="service-area-business-google-maps-ranking.html">service-area vs storefront rules</a>.</p>
<h2 id="prominence">Prominence: how well known the business is</h2>
<p>Google describes prominence as how well known a business is. It cites information from across the web, including links, articles, and directories, and it says review count and score can influence local ranking. Prominence is slower than a category edit. It is also harder to fake without breaking the rules.</p>
<p>Reviews are part of this picture, not the whole of it. A closer, more relevant competitor with fewer reviews can still win a given search. For the review side, use <a href="do-google-reviews-affect-maps-ranking.html">the review strategy guide</a>. For messy listings, use <a href="nap-consistency-and-google-maps.html">NAP citation cleanup</a>.</p>
<h2 id="interact">How the three factors interact on one search</h2>
<table>
<tr><th>What you observe</th><th>Likely limiter</th><th>What to inspect first</th></tr>
<tr><td>You appear for your name but not for the service</td><td>Relevance</td><td>Primary category, services, website match</td></tr>
<tr><td>You rank near the shop and vanish two miles out</td><td>Distance plus local competition</td><td>Who appears at the weak points; whether those businesses are closer</td></tr>
<tr><td>You are relevant and nearby, but still below two rivals</td><td>Prominence</td><td>Review pattern, replies, local mentions, site quality</td></tr>
<tr><td>You vanished everywhere overnight</td><td>Eligibility, not ranking</td><td>Verification, suspension, or a duplicate; see <a href="fix-google-business-profile-suspension.html">suspension recovery</a></td></tr>
</table>
<p>Practitioner surveys such as the <a href="https://whitespark.ca/local-search-ranking-factors/" rel="nofollow noopener">Whitespark Local Search Ranking Factors</a> try to weight these factors. Treat those weights as informed opinion. Google has not published a point system.</p>
<h2 id="work">A practical order of work</h2>
<ol>
<li>Confirm the profile is verified, eligible, and not suspended.</li>
<li>Set an honest primary category and a real business name.</li>
<li>Complete hours, services, photos, and a plain description.</li>
<li>Make the website and core citations agree with the profile.</li>
<li>Ask real customers for reviews and reply to them.</li>
<li>Earn local mentions you would be willing to show a customer.</li>
<li>Measure from more than one point, on a schedule, rather than from your desk.</li>
</ol>
<p>Do not buy reviews, stuff keywords into the name, or create extra listings for nearby towns. Those tactics can produce a short bump and a long suspension. Use the <a href="../tools/gbp-optimization-checklist.html">GBP checklist</a> to work through the profile in order.</p>
<p>Related: <a href="competitor-outranking-me-on-google-maps.html">why a competitor outranks you</a> · <a href="why-did-my-google-business-profile-ranking-drop.html">why a ranking drops</a> · <a href="how-often-to-check-google-maps-rankings.html">how often to check rankings</a></p>
""",
    )


def reviews():
    write_guide(
        "do-google-reviews-affect-maps-ranking.html",
        "Google review strategy for local Maps ranking | RankFootprint",
        "How Google reviews relate to local prominence, how to ask customers without breaking policy, and how to reply in a way that helps both ranking and conversion.",
        "Google review strategy for local Maps ranking",
        f"""
<h1>Google review strategy for local Maps ranking</h1>
<p class="byline">By the RankFootprint team · Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>Reviews affect local visibility because Google treats them as part of prominence, alongside other signs that a business is well known. They also affect whether a searcher who already sees the listing decides to call. A review strategy has to serve both jobs, and it has to stay inside Google's rules.</p>
<nav class="toc" aria-label="On this page"><strong>On this page</strong><ol>
<li><a href="#what">What Google has actually said</a></li>
<li><a href="#cannot">What reviews cannot fix</a></li>
<li><a href="#ask">How to ask without gating or buying</a></li>
<li><a href="#reply">Replies that help the next customer</a></li>
<li><a href="#pattern">Patterns that look manipulated</a></li>
</ol></nav>
<figure><img src="../assets/ai-do-reviews-affect-maps-ranking.webp" width="1200" height="675" alt="Illustration of star ratings above a local business map pin" loading="eager" decoding="async"> <a href="../image-policy/" class="image-policy-link">Image policy</a><figcaption>Reviews sit on the listing a customer sees after the map pack appears.</figcaption></figure>
<h2 id="what">What Google has actually said</h2>
<p>Google's local-ranking tips say prominence is based on information such as how many websites link to the business and how many reviews it has, and that more reviews and positive ratings can help local ranking (<a href="https://support.google.com/business/answer/7091" rel="nofollow noopener">Tips to improve your local ranking</a>). Google also publishes advice on getting reviews from real customers (<a href="https://support.google.com/business/answer/3474122" rel="nofollow noopener">Tips to get more reviews</a>).</p>
<p>That is not a published formula. Google does not say that a 4.9 beats a 4.6 by a fixed amount, or that the 50th review is worth more than a local news mention. What it does say is enough to set priorities: earn genuine reviews, keep the profile relevant, and do not expect reviews to cancel distance.</p>
<h2 id="cannot">What reviews cannot fix</h2>
<ul>
<li>A suspended or unverified profile. Recover eligibility first: <a href="fix-google-business-profile-suspension.html">suspension recovery</a>.</li>
<li>A primary category that does not match the search.</li>
<li>A searcher who is much closer to a relevant competitor.</li>
<li>A listing with the wrong phone number or a closed storefront.</li>
</ul>
<p>If a rival with fewer reviews still outranks you, compare distance and category before you launch a review campaign. See <a href="competitor-outranking-me-on-google-maps.html">competitor checks</a>.</p>
<h2 id="ask">How to ask without gating or buying</h2>
<p>Ask customers who actually used the business. A simple request after the job, with a direct review link, is enough. Google's review policies prohibit fake engagement and incentives that distort ratings (<a href="https://support.google.com/contributionpolicy/answer/7400114" rel="nofollow noopener">Prohibited and restricted content for Maps user contributions</a>).</p>
<ul>
<li>Do not offer a discount, gift, or refund in exchange for a review.</li>
<li>Do not ask only happy customers and send unhappy ones to a private form. That is review gating.</li>
<li>Do not have staff, friends, or paid reviewers pose as customers.</li>
<li>Do send the same public review link to every customer you ask.</li>
</ul>
<p>Build the link from the Place ID with the <a href="../tools/citation-review-link-generator.html">review-link generator</a>, then test it on a phone before you print it on a card or invoice.</p>
<h2 id="reply">Replies that help the next customer</h2>
<p>Reply to reviews, including critical ones. A useful reply is specific, calm, and short. Thank the person, mention the job if you can do so without exposing private details, and offer a way to continue the conversation offline if something went wrong. Do not paste the same sentence under every review, and do not argue in public about facts you cannot document.</p>
<p>Owners sometimes ignore reviews once the star average looks acceptable. The next customer still reads the recent ones. A listing with fresh reviews and visible replies looks operated. A listing whose last review is two years old looks abandoned, even if the average is high.</p>
<h2 id="pattern">Patterns that look manipulated</h2>
<p>Sudden bursts of similar five-star text, reviews from accounts with no other activity, or reviews that repeat the same keyword phrase can be filtered or removed. They can also draw a policy problem onto the profile. A slower stream of specific reviews from real jobs is more useful than a weekend spike.</p>
<p>Measure the business outcome, not only the star count: calls, direction requests, and whether the listing appears for the searches you care about. Ranking still depends on relevance and distance as well as prominence, which is the subject of <a href="how-to-rank-higher-in-the-local-map-pack.html">the local 3-pack guide</a>.</p>
<p>Related: <a href="how-often-to-check-google-maps-rankings.html">how often to check rankings</a> · <a href="../tools/gbp-optimization-checklist.html">GBP checklist</a> · <a href="nap-consistency-and-google-maps.html">NAP cleanup</a></p>
""",
    )


def main():
    categories()
    suspension()
    sab()
    nap()
    pack()
    reviews()
    print("deep guides written")


if __name__ == "__main__":
    main()
