// Homepage personalization: "What's your role?" picker (6), plus Saved / Recently used / Picks for you (3).
// Role and lists live in localStorage only; nothing leaves the browser.
(() => {
  const PA = window.PA;
  const $ = (id) => document.getElementById(id);
  const meta = JSON.parse($("home-meta").textContent);
  const profs = Object.fromEntries(meta.professions.map((p) => [p.name, p]));
  const pick = $("role-pick"), set = $("role-set");
  let bySlug = {};

  // ---------- role picker ----------
  function applyRole() {
    const role = PA.role();
    const prof = profs[role];
    pick.hidden = !!prof;
    set.hidden = !prof;
    document.querySelectorAll(".role-chip").forEach((c) => c.setAttribute("aria-pressed", c.dataset.role === role));
    if (prof) {
      $("role-name").textContent = role;
      $("role-icon").textContent = prof.icon;
      set.style.setProperty("--h", prof.hue);
    }
    // Put the role's categories and profession tile first; restore build order otherwise.
    reorder($("category-tiles"), (el) => (prof && prof.categories.includes(el.dataset.name) ? 0 : 1));
    reorder($("profession-tiles"), (el) => (el.dataset.name === role ? 0 : 1));
    document.querySelectorAll("#profession-tiles .tile").forEach((el) => el.classList.toggle("is-mine", el.dataset.name === role));
    reorder($("featured"), (el) => (prof && bySlug[el.dataset.slug]?.professions.includes(role) ? 0 : 1));
    roleWorkflows(prof ? role : "");
    renderMine();
  }
  // The homepage shows 9 workflows (one per profession first). With a role set, lead with that
  // role's workflows from the index, then the default picks, still 9 in total.
  const wfGrid = $("home-workflows");
  const wfDefault = wfGrid ? [...wfGrid.children] : [];
  function roleWorkflows(role) {
    if (!wfGrid) return;
    const mine = role ? Object.values(bySlug).filter((p) => p.kind === "workflow" && p.professions[0] === role) : [];
    const rest = wfDefault.filter((el) => !mine.some((m) => m.slug === el.dataset.wf));
    wfGrid.replaceChildren();
    mine.forEach((p) => wfGrid.insertAdjacentHTML("beforeend", PA.cardHTML(p)));
    rest.slice(0, Math.max(0, wfDefault.length - mine.length)).forEach((el) => wfGrid.appendChild(el));
  }
  function reorder(container, key) {
    if (!container) return;
    const items = [...container.children];
    items.forEach((el, i) => (el.dataset.order ??= i));
    items.sort((a, b) => key(a) - key(b) || a.dataset.order - b.dataset.order).forEach((el) => container.appendChild(el));
  }
  function setRole(role) {
    PA.store.set("role", role);
    applyRole();
    document.dispatchEvent(new CustomEvent("pa:role"));
    if (role) PA.toast(`Personalized for ${role}.`);
  }
  pick.addEventListener("click", (ev) => {
    const c = ev.target.closest(".role-chip");
    if (c) setRole(c.dataset.role);
  });
  $("role-change").addEventListener("click", () => { pick.hidden = false; set.hidden = true; pick.querySelector(".role-chip")?.focus(); });
  $("role-clear").addEventListener("click", () => setRole(""));

  // ---------- saved / recent / for you ----------
  function block(key, slugs, limit) {
    const items = slugs.map((s) => bySlug[s]).filter(Boolean).slice(0, limit);
    $(`${key}-block`).hidden = !items.length;
    $(`${key}-grid`).innerHTML = items.map(PA.cardHTML).join("");
    return items.length;
  }
  function renderMine() {
    if (!Object.keys(bySlug).length) return;
    const saved = PA.saved();
    const recent = PA.recent().filter((s) => !saved.includes(s));
    const role = PA.role();
    let n = block("saved", saved, 12) + block("recent", recent, 6);
    if (profs[role]) {
      const seen = new Set([...saved, ...recent]);
      const picks = Object.values(bySlug).filter((p) => p.professions.includes(role) && !seen.has(p.slug))
        .sort((a, b) => a.rank - b.rank || a.title.localeCompare(b.title));
      $("foryou-title").textContent = `${profs[role].icon} Top picks for your role`;
      $("foryou-blurb").textContent = `Chosen for ${role}. Curated sources first.`;
      $("foryou-more").href = `${PA.base}profession/${profs[role].slug}/`;
      n += block("foryou", picks.map((p) => p.slug), 6);
    } else {
      $("foryou-block").hidden = true;
    }
    $("mine").hidden = !n;
  }
  $("recent-clear").addEventListener("click", () => { PA.clearRecent(); PA.toast("History cleared."); });
  document.addEventListener("pa:saved", renderMine);
  // Don't reshuffle the section under the user's cursor while they're using it; refresh on next visit instead.
  document.addEventListener("pa:recent", () => { if ($("recent-block").hidden) renderMine(); });

  PA.loadIndex().then((data) => {
    bySlug = Object.fromEntries(data.map((p) => [p.slug, p]));
    applyRole();
    if (location.hash === "#mine" && !$("mine").hidden) $("mine").scrollIntoView();
  });
  applyRole();
})();
