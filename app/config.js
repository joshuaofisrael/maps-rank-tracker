// Front-end config. No secrets here: provider keys are Cloudflare Worker secrets (see /worker).
// scanApi: deployed Worker URL used by shared results pages. Empty = FormSubmit-only lead capture.
//   If the Worker errors (e.g. 503 "warming_up" until SERPAPI_KEY is set), forms still work via FormSubmit.
// apiBase: Worker URL for accounts (magic-link sign-in). Keep empty until Worker email (Resend) is enabled, or sign-in links never arrive.
// On-site payments are disabled. Plans and sample scans use /quote.html (FormSubmit quote request).
export const config = {
  scanApi: "https://rankfootprint-api.joshofisrael.workers.dev",
  apiBase: "",
  provider: "mock",
  quoteUrl: "https://rankfootprint.com/quote.html"
};
