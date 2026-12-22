// Front-end config. No secrets here: provider keys are Cloudflare Worker secrets (see /worker).
// scanApi: deployed Worker URL used by the free scan form and shared results pages. Empty = free scan form posts to FormSubmit only.
//   If the Worker errors (e.g. 503 "warming_up" until SERPAPI_KEY is set, or the free budget is used), the form falls back to FormSubmit.
// apiBase: Worker URL for accounts (magic-link sign-in). Keep empty until Worker email (Resend) is enabled, or sign-in links never arrive.
// Public checkout is no longer offered. Further help goes through /contact/.
export const config = {
  scanApi: "https://rankfootprint-api.joshofisrael.workers.dev",
  apiBase: "",
  provider: "mock",
  paidOpen: false,
  paymentLinks: {},
  portalLogin: ""
};
