import { providers } from "./providers.js";
import { buildGrid } from "./grid.js";
import { json, cors, clean, randomId, now } from "./util.js";
import { reserveSearches, usageStatus, sampleState } from "./usage.js";
import * as auth from "./auth.js";
// stripe.js kept in tree but unused: checkout/billing routes return 410 below.

const PLAN_LIMITS = { free: 0, starter: 5, growth: 7, agency: 9 }; // max grid size per plan
const SITE = "https://rankfootprint.com";

function summarize(results) {
  const found = results.filter(r => r.rank != null);
  return { total: results.length, found: found.length, top3: found.filter(r => r.rank <= 3).length,
    avg: found.length ? +(found.reduce((s, r) => s + r.rank, 0) / found.length).toFixed(1) : null };
}
async function runGrid(env, adapter, points, query, target) {
  const out = [];
  for (const p of points) { // sequential: provider rate limits + Workers free-plan subrequest limit (50)
    try { out.push({ row: p.row, col: p.col, lat: p.lat, lng: p.lng, ...(await adapter.rankAt(env, p, query, target)) }); }
    catch { out.push({ row: p.row, col: p.col, lat: p.lat, lng: p.lng, rank: null, error: true }); }
  }
  return out;
}
async function saveScan(env, s) {
  await env.DB.prepare(`INSERT INTO scans (id,user_id,email,business,keyword,location,center_lat,center_lng,grid_size,radius_km,provider,demo,results,created_at)
    VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13,?14)`).bind(s.id, s.user_id || null, s.email || null, s.business, s.keyword,
    s.location || null, s.center.lat, s.center.lng, s.grid_size, s.radius_km, s.provider, s.demo ? 1 : 0, JSON.stringify(s.results), s.created_at).run();
}

const SAMPLE_STATUS_ORIGINS = ["https://rankfootprint.com", "https://mapthegeneral.com", "https://mapthemidterms.com"];

export default {
  async fetch(req, env) {
    const url = new URL(req.url), path = url.pathname;
    if (path === "/api/sample-status") {
      const o = req.headers.get("Origin") || "";
      const sc = { "Access-Control-Allow-Origin": SAMPLE_STATUS_ORIGINS.includes(o) ? o : "https://rankfootprint.com",
        "Access-Control-Allow-Methods": "GET, OPTIONS", "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Max-Age": "86400", "Vary": "Origin" };
      if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: sc });
      if (req.method === "GET" || req.method === "HEAD") {
        try { const st = await sampleState(env); delete st.serpapi_left;
          return new Response(JSON.stringify(st), { status: 200, headers: { "Content-Type": "application/json", "Cache-Control": "public, max-age=120", ...sc } });
        } catch (e) { return new Response(JSON.stringify({ error: "Server error" }), { status: 500, headers: { "Content-Type": "application/json", ...sc } }); }
      }
    }
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(env, req) });
    const providerName = providers[env.PROVIDER] ? env.PROVIDER : "mock", adapter = providers[providerName];
    try {
      if (path === "/api/sample-status") { const st = await sampleState(env); delete st.serpapi_left; return json(env, req, st, 200, { "Cache-Control": "public, max-age=120" }); }
      if (path === "/api/health") return json(env, req, { ok: true, provider: providerName, ...(await usageStatus(env)) });

      // Public, shareable result (id is 128-bit random, unguessable).
      if (req.method === "GET" && path.startsWith("/api/results/")) {
        const id = path.split("/").pop();
        if (!/^[a-f0-9]{32}$/.test(id)) return json(env, req, { error: "Not found" }, 404);
        const r = await env.DB.prepare("SELECT id,business,keyword,location,center_lat,center_lng,grid_size,radius_km,provider,demo,results,created_at FROM scans WHERE id=?1").bind(id).first();
        if (!r) return json(env, req, { error: "Not found" }, 404);
        const results = JSON.parse(r.results);
        return json(env, req, { ...r, demo: !!r.demo, results, summary: summarize(results) }, 200, { "Cache-Control": "public, max-age=300" });
      }

      if (req.method === "GET" && path === "/api/auth/verify") {
        const cookie = await auth.verify(env, url.searchParams.get("token"));
        return new Response(null, { status: 302, headers: { Location: `${SITE}/account/${cookie ? "" : "?error=link"}`, ...(cookie ? { "Set-Cookie": cookie } : {}) } });
      }
      if (req.method === "GET" && path === "/api/me") {
        const u = await auth.currentUser(env, req);
        if (!u) return json(env, req, { signedIn: false });
        const scans = await env.DB.prepare("SELECT id,business,keyword,grid_size,created_at FROM scans WHERE user_id=?1 OR email=?2 ORDER BY created_at DESC LIMIT 50").bind(u.id, u.email).all();
        return json(env, req, { signedIn: true, email: u.email, plan: u.plan, maxGrid: PLAN_LIMITS[u.plan] ?? 0, scans: scans.results });
      }

      if (path === "/api/stripe/webhook") {
        // Disabled: on-site Stripe removed. Keep path for history; do not process events.
        return json(env, req, {
          error: "On-site payments are disabled. Request a quote; we reply by email with a price.",
          code: "payments_disabled",
          quote: "https://rankfootprint.com/quote.html"
        }, 410);
      }

      if (req.method !== "POST") return json(env, req, { error: "Not found" }, 404);
      let body; try { body = await req.json(); } catch { return json(env, req, { error: "Invalid JSON" }, 400); }

      // Public sample-scan purchase path disabled (1 Jan 2027). Use FormSubmit quote form.
      if (path === "/api/free-scan") {
        const st = await sampleState(env);
        return json(env, req, {
          error: "Sample scans are quoted on request. No payment is taken on this site.",
          code: "payments_disabled",
          quote: st.quote || "https://rankfootprint.com/quote.html?want=3%C3%973%20sample%20scan"
        }, 410);
      }

      // Paid scans: signed-in users, grid size limited by plan.
      if (path === "/api/scan") {
        const u = await auth.currentUser(env, req);
        if (!u) return json(env, req, { error: "Sign in required" }, 401);
        const n = +body.grid_size, max = PLAN_LIMITS[u.plan] ?? 0;
        if (![3, 5, 7, 9].includes(n) || n > max) return json(env, req, { error: max ? `Your plan allows grids up to ${max}×${max}` : "Custom scans need an accepted plan quote. Request one at /quote.html." }, 403);
        const lat = +body.lat, lng = +body.lng, radius = Math.min(Math.max(+body.radius_km || 3, 0.2), 40);
        const keyword = clean(body.keyword, 80), target = clean(body.target);
        if (!isFinite(lat) || !isFinite(lng) || !keyword || !target) return json(env, req, { error: "lat, lng, keyword, target required" }, 400);
        const cap = await reserveSearches(env, n * n, "paid");
        if (!cap.ok) return json(env, req, { error: cap.error, used: cap.used, cap: cap.cap }, cap.status);
        const results = await runGrid(env, adapter, buildGrid(lat, lng, n, radius), keyword, target);
        const scan = { id: randomId(16), user_id: u.id, business: target, keyword, center: { lat, lng }, grid_size: n, radius_km: radius,
          provider: providerName, demo: providerName === "mock", results, created_at: now() };
        await saveScan(env, scan);
        return json(env, req, { ok: true, id: scan.id, url: `${SITE}/results/?id=${scan.id}`, summary: summarize(results), results });
      }

      if (path === "/api/auth/request") { const r = await auth.requestLink(env, body.email); return json(env, req, r.body, r.status); }
      if (path === "/api/auth/logout") return json(env, req, { ok: true }, 200, { "Set-Cookie": await auth.logout(env, req) });
      if (path === "/api/billing/portal") {
        // Disabled: Stripe billing portal removed. Point clients at the quote form.
        return json(env, req, {
          error: "On-site billing is disabled. Request a quote; we reply by email with a price.",
          code: "payments_disabled",
          quote: "https://rankfootprint.com/quote.html"
        }, 410);
      }
      return json(env, req, { error: "Not found" }, 404);
    } catch (e) {
      console.error(e);
      return json(env, req, { error: "Server error" }, 500);
    }
  }
};
