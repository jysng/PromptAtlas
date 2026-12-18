// Homepage personalization: "What's your role?" picker (6), plus Saved / Recently used / Picks for you (3).
// Role and lists live in localStorage only; nothing leaves the browser.
(() => {
  const PA = window.PA;
  const $ = (id) => document.getElementById(id);
  const meta = JSON.parse($("home-meta").textContent);
  const profs = Object.fromEntries(meta.professions.map((p) => [p.name, p]));
  const pick = $("role-pick"), set = $("role-set");
  let bySlug = {};

  // ---------- hero demo: blanks type themselves in, then "Copied" ----------
  const demo = $("hero-demo");
  if (demo) {
    const marks = [...demo.querySelectorAll("mark[data-fill]")];
    const copyEl = demo.querySelector(".demo-copy");
    const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
    const fillAll = () => { marks.forEach((m) => { m.textContent = m.dataset.fill; m.className = "is-filled"; }); copyEl.textContent = "Copy filled prompt"; };
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) fillAll();
    else {
      let visible = false;
      new IntersectionObserver(([en]) => { visible = en.isIntersecting; }).observe(demo);
      (async () => {
        for (;;) {
          marks.forEach((m) => { m.textContent = m.dataset.ph; m.className = "mark-empty"; });
          copyEl.textContent = "Copy prompt";
          copyEl.classList.remove("is-copied");
          await sleep(1400);
          while (!visible || document.hidden || !demo.offsetParent) await sleep(600);
          for (const m of marks) {
            m.className = "is-typing";
            m.textContent = "";
            for (const ch of m.dataset.fill) { m.textContent += ch; await sleep(34); }
            m.className = "is-filled";
            copyEl.textContent = "Copy filled prompt";
            await sleep(420);
          }
          await sleep(700);
          copyEl.classList.add("is-copied");
          copyEl.textContent = "✓ Copied";
          await sleep(2800);
        }
      })();
    }
  }

  // ---------- category chips: show the top few, "+N more" reveals the rest ----------
  const chipRow = $("cat-chips");
  const SHOW_CHIPS = 7; // "All" + 6 categories
  const allChips = chipRow ? chipRow.querySelectorAll(".fchip[data-cat]") : [];
  if (allChips.length > SHOW_CHIPS) {
    const more = document.createElement("button");
    more.type = "button";
    more.className = "fchip fchip-more";
    more.textContent = `+${allChips.length - SHOW_CHIPS} more`;
    more.addEventListener("click", () => { chipRow.classList.remove("is-collapsed"); more.remove(); });
    chipRow.classList.add("is-collapsed");
    chipRow.append(more);
    // If the page opened on a hidden category (?category=…), show them all.
    if ([...allChips].slice(SHOW_CHIPS).some((c) => c.classList.contains("is-on"))) more.click();
  }

  // ---------- Browse tabs: by task | by role ----------
  const tabs = [...document.querySelectorAll("#browse [data-tab]")];
  function showTab(name, focus = false) {
    tabs.forEach((t) => {
      const on = t.dataset.tab === name;
      t.setAttribute("aria-selected", on);
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
    });
    document.querySelectorAll("#browse [data-panel]").forEach((p) => { p.hidden = p.dataset.panel !== name; });
  }
  tabs.forEach((t, i) => {
    t.addEventListener("click", () => showTab(t.dataset.tab));
    t.addEventListener("keydown", (ev) => {
      if (ev.key !== "ArrowRight" && ev.key !== "ArrowLeft") return;
      ev.preventDefault();
      showTab(tabs[(i + (ev.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length].dataset.tab, true);
    });
  });
  if (tabs.length) showTab(profs[PA.role()] ? "role" : "task");
  document.addEventListener("pa:role", () => tabs.length && showTab(profs[PA.role()] ? "role" : "task"));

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
