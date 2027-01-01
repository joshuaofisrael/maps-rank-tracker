// Prefill "what they want" from ?want= / ?product= when linked from a plan or sample-scan CTA.
const want = document.getElementById("want");
if (want) {
  const q = new URLSearchParams(location.search);
  const pre = q.get("want") || q.get("product");
  if (pre) want.value = pre;
}
