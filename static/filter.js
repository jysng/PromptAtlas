// In-page filter for category / profession / tag listing pages.
(() => {
  const input = document.getElementById("local-filter");
  if (!input) return;
  const cards = [...document.querySelectorAll("#local-grid .card")];
  const empty = document.getElementById("local-empty");
  input.addEventListener("input", () => {
    const terms = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    let n = 0;
    for (const c of cards) {
      const hay = c.dataset.search || "";
      const ok = terms.every((t) => hay.includes(t));
      c.hidden = !ok;
      if (ok) n++;
    }
    empty.hidden = n > 0;
  });
})();
