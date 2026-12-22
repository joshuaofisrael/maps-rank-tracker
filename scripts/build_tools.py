#!/usr/bin/env python3
"""Write the free client-side RankFootprint tools."""
from chrome import SITE, page, write

ISO = "2026-12-22"
UPDATED = "22 December 2026"


def crumbs(name, url):
    return (
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
        '{"@type":"ListItem","position":1,"name":"Home","item":"https://rankfootprint.com/"},'
        '{"@type":"ListItem","position":2,"name":"Free tools","item":"https://rankfootprint.com/tools/"},'
        f'{{"@type":"ListItem","position":3,"name":"{name}","item":"{url}"}}]}}</script>'
    )


CHECKLIST_JS = r"""
<script>
(function(){
  const KEY = "rf-gbp-checklist-v1";
  const boxes = Array.from(document.querySelectorAll("[data-check]"));
  const bar = document.getElementById("bar");
  const label = document.getElementById("progress-label");
  const saved = JSON.parse(localStorage.getItem(KEY) || "{}");
  boxes.forEach(box => { box.checked = !!saved[box.dataset.check]; });
  function render(){
    const done = boxes.filter(b => b.checked).length;
    const pct = boxes.length ? Math.round(done / boxes.length * 100) : 0;
    bar.style.width = pct + "%";
    label.textContent = done + " of " + boxes.length + " items complete (" + pct + "%)";
    const state = {};
    boxes.forEach(b => { if (b.checked) state[b.dataset.check] = true; });
    localStorage.setItem(KEY, JSON.stringify(state));
  }
  boxes.forEach(b => b.addEventListener("change", render));
  document.getElementById("reset").addEventListener("click", () => {
    boxes.forEach(b => b.checked = false);
    localStorage.removeItem(KEY);
    render();
  });
  document.getElementById("print").addEventListener("click", () => window.print());
  render();
})();
</script>
"""

GENERATOR_JS = r"""
<script>
(function(){
  const $ = id => document.getElementById(id);
  const out = $("out");
  function val(id){ return $(id).value.trim(); }
  function napLines(){
    const name = val("name");
    const phone = val("phone");
    const site = val("site");
    const mode = val("mode");
    const lines = [];
    if (name) lines.push(name);
    if (mode === "storefront") {
      const street = [val("street"), val("suite")].filter(Boolean).join(", ");
      const cityline = [val("city"), val("region"), val("postal")].filter(Boolean).join(", ");
      if (street) lines.push(street);
      if (cityline) lines.push(cityline);
    } else {
      const area = val("area");
      if (area) lines.push("Service area: " + area);
    }
    if (phone) lines.push(phone);
    if (site) lines.push(site);
    return lines;
  }
  function reviewUrl(){
    const place = val("place");
    if (!place) return "";
    return "https://search.google.com/local/writereview?placeid=" + encodeURIComponent(place);
  }
  function mapsUrl(){
    const place = val("place");
    if (!place) return "";
    return "https://www.google.com/maps/search/?api=1&query=Google&query_place_id=" + encodeURIComponent(place);
  }
  function render(){
    const lines = napLines();
    const review = reviewUrl();
    const maps = mapsUrl();
    const chunks = [];
    chunks.push("Canonical NAP");
    chunks.push(lines.length ? lines.join("\n") : "(enter the business details)");
    chunks.push("");
    chunks.push("Citation fields");
    chunks.push("Name: " + (val("name") || ""));
    chunks.push("Phone: " + (val("phone") || ""));
    chunks.push("Website: " + (val("site") || ""));
    if (val("mode") === "storefront") {
      chunks.push("Street: " + [val("street"), val("suite")].filter(Boolean).join(", "));
      chunks.push("City: " + val("city"));
      chunks.push("Region: " + val("region"));
      chunks.push("Postal code: " + val("postal"));
    } else {
      chunks.push("Address display: hide street address; customers do not visit");
      chunks.push("Service area: " + val("area"));
    }
    chunks.push("");
    chunks.push("Google review link");
    chunks.push(review || "(paste a Place ID that starts with ChIJ...)");
    chunks.push("");
    chunks.push("Google Maps place link");
    chunks.push(maps || "(Place ID required)");
    out.textContent = chunks.join("\n");
  }
  ["name","phone","site","mode","street","suite","city","region","postal","area","place"].forEach(id => {
    $(id).addEventListener("input", render);
    $(id).addEventListener("change", render);
  });
  $("mode").addEventListener("change", () => {
    const store = val("mode") === "storefront";
    $("storefront-fields").hidden = !store;
    $("sab-fields").hidden = store;
    render();
  });
  $("copy").addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(out.textContent); $("copied").textContent = "Copied."; }
    catch { $("copied").textContent = "Copy failed. Select the text instead."; }
  });
  $("mode").dispatchEvent(new Event("change"));
})();
</script>
"""


def checklist():
    url = f"{SITE}/tools/gbp-optimization-checklist.html"
    extra = crumbs("GBP optimization and suspension-recovery checklist", url) + """<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication","name":"GBP optimization and suspension-recovery checklist","applicationCategory":"BusinessApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"url":"https://rankfootprint.com/tools/gbp-optimization-checklist.html"}</script>"""
    items = {
        "Eligibility": [
            ("elig-real", "The business is real, operating, and eligible for a Business Profile."),
            ("elig-one", "There is one profile for this location or service-area business, not a duplicate."),
            ("elig-name", "The profile name matches real-world branding and does not add keywords or cities."),
            ("elig-address", "A storefront shows a staffed, visitable address. A service-area business hides the address."),
        ],
        "Relevance and completeness": [
            ("rel-primary", "The primary category is the closest honest match for the main paid work."),
            ("rel-secondary", "Secondary categories cover only real additional services."),
            ("rel-hours", "Hours, including special hours, are current."),
            ("rel-services", "Services or products are filled in with plain, accurate names."),
            ("rel-desc", "The description says what the business does without keyword stuffing."),
            ("rel-photos", "Photos show the real storefront, team, work, or vehicles."),
            ("rel-site", "The website URL works and matches the profile name and contact details."),
        ],
        "NAP and citations": [
            ("nap-canon", "A canonical name, address, and phone are written down."),
            ("nap-site", "The website footer matches that canonical NAP, or the service-area equivalent."),
            ("nap-dirs", "Major directories and map platforms have been checked for old phones or addresses."),
            ("nap-dupes", "Duplicate listings have been closed or merged where the platform allows it."),
        ],
        "Reviews": [
            ("rev-link", "A working Google review link has been tested on a phone."),
            ("rev-ask", "Review requests go to real customers, with no incentives and no gating."),
            ("rev-reply", "Recent reviews, including critical ones, have a calm public reply."),
        ],
        "Suspension and video verification": [
            ("sus-notice", "The exact notice in Business Profile Manager has been screenshotted."),
            ("sus-fix", "Guideline problems were corrected before any appeal."),
            ("sus-video", "If video was requested, the clip shows street, signage, and proof of control."),
            ("sus-docs", "Registration, license, and address evidence are in one folder."),
            ("sus-appeal", "The appeal states what changed and asks for reinstatement without creating a new profile."),
        ],
    }
    groups = []
    for title, rows in items.items():
        labels = "\n".join(
            f'<label><input type="checkbox" data-check="{key}"> {text}</label>' for key, text in rows
        )
        groups.append(f'<section class="check-group tool-panel"><h2>{title}</h2>{labels}</section>')
    body = f"""<main>
<h1>GBP optimization and suspension-recovery checklist</h1>
<p class="byline">Free client-side tool · Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>Use this checklist while you clean up a Google Business Profile or prepare a suspension appeal. Ticks stay in this browser. Nothing is uploaded.</p>
<div class="tool-panel">
<p id="progress-label" role="status">0 items complete</p>
<div class="progress" aria-hidden="true"><span id="bar"></span></div>
<p class="copy-row"><button class="btn" type="button" id="print">Print</button> <button class="btn" type="button" id="reset">Reset checklist</button></p>
</div>
{''.join(groups)}
<p>Read the matching guides: <a href="../help/google-business-profile-categories-and-maps-rank.html">categories</a>, <a href="../help/fix-google-business-profile-suspension.html">suspension recovery</a>, <a href="../help/nap-consistency-and-google-maps.html">NAP cleanup</a>, and <a href="../help/do-google-reviews-affect-maps-ranking.html">reviews</a>.</p>
</main>
{CHECKLIST_JS}"""
    write(
        "tools/gbp-optimization-checklist.html",
        page(
            "tools/gbp-optimization-checklist.html",
            "GBP optimization and suspension-recovery checklist | RankFootprint",
            "Free Google Business Profile checklist covering eligibility, categories, citations, reviews, video verification, and suspension appeal prep.",
            url,
            body,
            extra_head=extra,
        ),
    )


def generator():
    url = f"{SITE}/tools/citation-review-link-generator.html"
    extra = crumbs("Citation and review-link generator", url) + """<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication","name":"Citation and review-link generator","applicationCategory":"BusinessApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"url":"https://rankfootprint.com/tools/citation-review-link-generator.html"}</script>"""
    body = f"""<main>
<h1>Local citation and review-link generator</h1>
<p class="byline">Free client-side tool · Last updated <time datetime="{ISO}">{UPDATED}</time></p>
<p>Enter the canonical business details once. The tool formats a NAP block, directory fields, a Google review URL, and a Maps place URL. It runs in this browser and does not look up Place IDs for you.</p>
<div class="tool-panel">
<label for="mode">Business setup</label>
<select id="mode"><option value="storefront">Storefront or hybrid (customers visit)</option><option value="service">Service-area business (address hidden)</option></select>
<label for="name">Business name</label><input id="name" autocomplete="organization" placeholder="Northside Dental">
<label for="phone">Primary phone</label><input id="phone" autocomplete="tel" placeholder="(555) 010-0199">
<label for="site">Website</label><input id="site" autocomplete="url" placeholder="https://example.com">
<div id="storefront-fields">
<label for="street">Street address</label><input id="street" placeholder="120 Main Street">
<label for="suite">Suite or unit (optional)</label><input id="suite" placeholder="Ste 4">
<label for="city">City</label><input id="city" placeholder="Ann Arbor">
<label for="region">State or region</label><input id="region" placeholder="MI">
<label for="postal">Postal code</label><input id="postal" placeholder="48104">
</div>
<div id="sab-fields" hidden>
<label for="area">Service area, in words</label><input id="area" placeholder="Ann Arbor, Ypsilanti, and nearby townships">
</div>
<label for="place">Google Place ID</label><input id="place" placeholder="ChIJ...">
<p class="muted">Find a Place ID with Google's Place ID finder, or from a Maps URL your team already uses. Test the generated review link on a phone before you publish it.</p>
</div>
<h2>Generated output</h2>
<pre class="out-box" id="out" role="status"></pre>
<p class="copy-row"><button class="btn" type="button" id="copy">Copy output</button> <span id="copied" role="status"></span></p>
<p>Use the same strings on every citation. For the cleanup order, read <a href="../help/nap-consistency-and-google-maps.html">NAP citation cleanup</a>. For review requests, read <a href="../help/do-google-reviews-affect-maps-ranking.html">review strategy</a>.</p>
</main>
{GENERATOR_JS}"""
    write(
        "tools/citation-review-link-generator.html",
        page(
            "tools/citation-review-link-generator.html",
            "Local citation and review-link generator | RankFootprint",
            "Free tool that formats a canonical NAP block, directory citation fields, and a Google review link from a Place ID.",
            url,
            body,
            extra_head=extra,
        ),
    )


def main():
    checklist()
    generator()
    print("tools written")


if __name__ == "__main__":
    main()
