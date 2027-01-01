// Plan CTAs open the quote form with the plan name pre-filled.
for (const card of document.querySelectorAll("[data-plan]")) {
  const a = card.querySelector(".plan-btn"), plan = card.dataset.plan;
  if (!a || !plan) continue;
  const label = plan.charAt(0).toUpperCase() + plan.slice(1) + " plan";
  a.href = `quote.html?want=${encodeURIComponent(label)}`;
  a.textContent = "Request a quote";
}
