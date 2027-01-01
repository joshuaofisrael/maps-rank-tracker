import { config } from "../app/config.js";
const $ = id => document.getElementById(id), api = p => `${config.apiBase}${p}`;
if (new URLSearchParams(location.search).get("error")) $("msg").textContent = "That sign-in link has expired or was already used. Request a new one.";
async function load() {
  if (!config.apiBase) { $("msg").textContent ||= "Accounts open very soon. To buy a plan, use the quote form."; return; }
  const me = await fetch(api("/api/me"), { credentials: "include" }).then(r => r.json()).catch(() => ({}));
  if (!me.signedIn) return;
  $("signed-out").hidden = true; $("signed-in").hidden = false; $("who").textContent = me.email; $("plan").textContent = me.plan;
  for (const s of me.scans) { const li = document.createElement("li"), a = document.createElement("a");
    a.href = `../results/?id=${s.id}`; a.textContent = `${s.business}: ${s.keyword} (${s.grid_size}×${s.grid_size}, ${new Date(s.created_at).toLocaleDateString()})`; li.append(a); $("scans").append(li); }
}
$("login").onsubmit = async e => {
  e.preventDefault();
  if (!config.apiBase) { $("msg").textContent = "Accounts open very soon."; return; }
  const r = await fetch(api("/api/auth/request"), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ email: $("email").value }) });
  $("msg").textContent = r.ok ? "Check your inbox for a sign-in link (valid 15 minutes)." : "Please enter a valid email.";
};
$("logout").onclick = async () => { await fetch(api("/api/auth/logout"), { method: "POST", credentials: "include", headers: { "Content-Type": "application/json" }, body: "{}" }); location.reload(); };
load();
