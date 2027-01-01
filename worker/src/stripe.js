// DISABLED 1 Jan 2027: on-site payments removed.
// Routes that used these helpers now return 410 and point to https://rankfootprint.com/quote.html.
// Module kept so path history remains; exports are inert stubs (no payment-provider API calls).
const QUOTE = "https://rankfootprint.com/quote.html";
const GONE = {
  error: "On-site payments are disabled. Request a quote; we reply by email with a price.",
  code: "payments_disabled",
  quote: QUOTE
};

export async function portalUrl() {
  return { ...GONE, status: 410 };
}
export async function verifyWebhook() {
  return false;
}
export async function applyEvent() {
  return;
}
export async function claimSampleSession() {
  return { ok: false, disabled: true, quote: QUOTE };
}
