// Homepage search: weighted client-side search over search-index.json, type-ahead suggestions,
// category chips, ready-to-use toggle, sorting, and a helpful empty state. Uses window.PA from app.js.
(() => {
  const PA = window.PA;
  const $ = (id) => document.getElementById(id);
  const q = $("q"), suggest = $("suggest"), fProf = $("f-profession"), fReady = $("f-ready"), fSort = $("f-sort");
  const results = $("results"), count = $("result-count"), title = $("results-title"), more = $("load-more");
  const emptyEl = $("empty-state"), activeEl = $("active-filters"), chipsEl = $("cat-chips");
  const browse = document.querySelectorAll("[data-browse]");
  const meta = JSON.parse($("home-meta").textContent);
  const PAGE = 24;
  const state = { cat: "" };
  let index = [], list = [], shown = 0, vocab = [];

  const esc = PA.esc;
  const norm = (s) => s.toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "");
  const terms = () => norm(q.value).split(/\s+/).filter(Boolean);
  const WEIGHTS = { title: 6, tags: 4, category: 3, professions: 3, description: 2, text: 1 };

  function prep(p) {
    p._f = {
      title: norm(p.title), tags: norm(p.tags.join(" ")), category: norm(p.category),
      professions: norm(p.professions.join(" ")), description: norm(p.description), text: norm(p.text),
    };
    return p;
  }

  function score(p, ts) {
    let total = 0;
    for (const t of ts) {
      let best = 0;
      for (const [field, w] of Object.entries(WEIGHTS)) {
        const hay = p._f[field], i = hay.indexOf(t);
        if (i === -1) continue;
        best = Math.max(best, w * (i === 0 || /\W/.test(hay[i - 1]) ? 2 : 1));
      }
      if (!best) return 0;
      total += best;
    }
    return total;
  }

  const forRole = (p, role) => (role && p.professions.includes(role) ? 0 : 1);
  function filtered() {
    const prof = fProf.value, ready = fReady.checked;
    return index.filter((p) => (!state.cat || p.category === state.cat) && (!prof || p.professions.includes(prof)) && (!ready || !p.vars));
  }
  function ranked(items, ts) {
    const role = PA.role();
    if (ts.length) {
      return items.map((p) => [score(p, ts), p]).filter(([s]) => s > 0)
        .sort((a, b) => b[0] - a[0] || forRole(a[1], role) - forRole(b[1], role) || a[1].rank - b[1].rank)
        .map(([, p]) => p);
    }
    const sort = fSort.value;
    if (sort === "pop") {
      const st = PA.stats || {};
      const pop = (p) => {
        const r = st[`${p.kind || "prompt"}:${p.slug}`];
        return r ? r.uses_7d * 3 + r.copies + r.opens + r.views * 0.2 + (r.helpful - r.not_helpful) * 2 : 0;
      };
      return [...items].sort((a, b) => pop(b) - pop(a) || a.rank - b.rank || a.title.localeCompare(b.title));
    }
    return [...items].sort((a, b) =>
      sort === "az" ? a.title.localeCompare(b.title)
        : sort === "vars" ? a.vars - b.vars || a.rank - b.rank || a.title.localeCompare(b.title)
          : forRole(a, role) - forRole(b, role) || a.rank - b.rank || a.title.localeCompare(b.title));
  }

  // ---------- results ----------
  // The index mixes prompts and workflows; count them separately so the totals match the rest of the site.
  const isWf = (p) => p.kind === "workflow";
  const plural = (n, word) => `${n.toLocaleString()} ${word}${n === 1 ? "" : "s"}`;
  function countText(items) {
    const wf = items.filter(isWf).length, pr = items.length - wf;
    const allWf = index.filter(isWf).length, allPr = index.length - allWf;
    const prompts = pr === allPr ? plural(pr, "prompt") : `${pr.toLocaleString()} of ${plural(allPr, "prompt")}`;
    return wf ? `${prompts} · ${plural(wf, "workflow")}` : prompts;
  }
  function renderMore() {
    const next = list.slice(shown, shown + PAGE);
    results.insertAdjacentHTML("beforeend", next.map(PA.cardHTML).join(""));
    shown += next.length;
    more.hidden = shown >= list.length;
  }

  function renderActive() {
    const chips = [];
    if (q.value.trim()) chips.push(["q", `“${q.value.trim()}”`]);
    if (state.cat) chips.push(["cat", state.cat]);
    if (fProf.value) chips.push(["prof", fProf.value]);
    if (fReady.checked) chips.push(["ready", "Ready to use"]);
    activeEl.innerHTML = chips.map(([k, label]) =>
      `<button type="button" class="active-chip" data-clear="${k}" aria-label="Remove filter ${esc(label)}">${esc(label)} <span aria-hidden="true">✕</span></button>`).join("")
      + (chips.length > 1 ? '<button type="button" class="link-btn" data-clear="all">Clear all</button>' : "");
  }

  function render({ keepUrl = false } = {}) {
    const ts = terms();
    const active = ts.length || state.cat || fProf.value || fReady.checked;
    list = ranked(filtered(), ts);
    browse.forEach((el) => (el.hidden = !!active));
    title.textContent = ts.length ? `Results for “${q.value.trim()}”` : state.cat ? state.cat : active ? "Filtered prompts" : "All prompts";
    count.textContent = countText(list);
    fSort.disabled = !!ts.length;
    fSort.title = ts.length ? "Search results are sorted by relevance" : "";
    results.innerHTML = "";
    shown = 0;
    renderMore();
    renderActive();
    renderEmpty(ts);
    chipsEl.querySelectorAll(".fchip").forEach((c) => {
      const on = c.dataset.cat === state.cat;
      c.classList.toggle("is-on", on);
      c.setAttribute("aria-pressed", on);
    });
    if (keepUrl) return;
    const params = new URLSearchParams();
    if (q.value) params.set("q", q.value);
    if (state.cat) params.set("category", state.cat);
    if (fProf.value) params.set("profession", fProf.value);
    if (fReady.checked) params.set("ready", "1");
    if (fSort.value !== "rec") params.set("sort", fSort.value);
    history.replaceState(history.state, "", params.toString() ? `?${params}#all` : location.pathname + location.hash);
  }

  // ---------- empty state (9) ----------
  function lev(a, b) {
    if (Math.abs(a.length - b.length) > 2) return 9;
    const d = Array.from({ length: a.length + 1 }, (_, i) => [i]);
    for (let j = 1; j <= b.length; j++) d[0][j] = j;
    for (let i = 1; i <= a.length; i++)
      for (let j = 1; j <= b.length; j++)
        d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return d[a.length][b.length];
  }
  function didYouMean(ts) {
    let changed = false;
    const fixed = ts.map((t) => {
      if (t.length < 4 || index.some((p) => p._f.title.includes(t) || p._f.tags.includes(t))) return t;
      let best = t, bestD = t.length > 6 ? 3 : 2;
      for (const w of vocab) { const dist = lev(t, w); if (dist < bestD) { bestD = dist; best = w; } }
      if (best !== t) changed = true;
      return best;
    });
    const guess = fixed.join(" ");
    return changed && score2(fixed) ? guess : "";
  }
  const score2 = (ts) => index.some((p) => score(p, ts) > 0);
  function renderEmpty(ts) {
    emptyEl.hidden = list.length > 0;
    if (list.length) return;
    const filters = state.cat || fProf.value || fReady.checked;
    const guess = ts.length ? didYouMean(ts) : "";
    const withoutFilters = ts.length && filters ? ranked(index, ts).length : 0;
    const cats = Object.entries(meta.categories).slice(0, 8);
    emptyEl.innerHTML = `
      <div class="empty-icon">🔍</div>
      <h3>No prompts match${ts.length ? ` “${esc(q.value.trim())}”` : ""}${filters ? " with these filters" : ""}</h3>
      ${guess ? `<p>Did you mean <button type="button" class="link-btn" data-try="${esc(guess)}">${esc(guess)}</button>?</p>` : ""}
      ${withoutFilters ? `<p><button type="button" class="btn btn-ghost btn-sm" data-clear="filters">Show ${withoutFilters} result${withoutFilters === 1 ? "" : "s"} without filters</button></p>` : ""}
      <p class="muted">Try a popular search:</p>
      <div class="pills">${meta.quick.map((s) => `<button type="button" class="pill" data-try="${esc(s)}">${esc(s)}</button>`).join("")}</div>
      <p class="muted">Or browse a category:</p>
      <div class="pills">${cats.map(([n, [icon]]) => `<button type="button" class="pill" data-try-cat="${esc(n)}">${icon} ${esc(n)}</button>`).join("")}</div>`;
  }

  // ---------- type-ahead (4) ----------
  let active = -1, sugg = [];
  function highlight(text, ts) {
    let html = esc(text);
    for (const t of ts) {
      if (t.length < 2) continue;
      html = html.replace(new RegExp(`(${t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})`, "ig"), "<b>$1</b>");
    }
    return html;
  }
  function showSuggest() {
    const ts = terms();
    if (!ts.length || document.activeElement !== q) return hideSuggest();
    sugg = ranked(filtered(), ts).slice(0, 6);
    active = -1;
    if (!sugg.length) return hideSuggest();
    suggest.innerHTML = sugg.map((p, i) => {
      const [icon, hue] = meta.categories[p.category] || ["📁", 220];
      const wf = p.kind === "workflow";
      const sub = wf ? `🔗 Workflow · ${p.steps} steps · saves ${esc(p.time)}`
        : `${esc(p.category)}${p.vars ? ` · ${p.vars} variable${p.vars === 1 ? "" : "s"}` : " · Ready to use"}`;
      return `<a role="option" id="sg-${i}" class="suggest-item" href="${PA.base}${wf ? "w" : "p"}/${p.slug}/" style="--h:${hue}" aria-selected="false">
        <span class="card-icon">${icon}</span>
        <span class="suggest-text"><strong>${highlight(p.title, ts)}</strong><small>${sub}</small></span>
        <span class="suggest-go" aria-hidden="true">↵</span></a>`;
    }).join("") + `<button type="button" class="suggest-all" data-all>See all ${list.length.toLocaleString()} results <kbd>Enter</kbd></button>`;
    suggest.hidden = false;
    q.setAttribute("aria-expanded", "true");
  }
  function hideSuggest() {
    suggest.hidden = true;
    q.setAttribute("aria-expanded", "false");
    q.removeAttribute("aria-activedescendant");
    active = -1;
  }
  function moveActive(delta) {
    if (suggest.hidden) return showSuggest();
    // cycle through -1 (the input itself) and 0..n-1
    active += delta;
    if (active >= sugg.length) active = -1;
    else if (active < -1) active = sugg.length - 1;
    suggest.querySelectorAll(".suggest-item").forEach((el, i) => el.setAttribute("aria-selected", i === active));
    if (active >= 0) q.setAttribute("aria-activedescendant", `sg-${active}`);
    else q.removeAttribute("aria-activedescendant");
  }
  q.addEventListener("keydown", (ev) => {
    if (ev.key === "ArrowDown") { ev.preventDefault(); moveActive(1); }
    else if (ev.key === "ArrowUp") { ev.preventDefault(); moveActive(-1); }
    else if (ev.key === "Escape") { if (!suggest.hidden) { ev.preventDefault(); hideSuggest(); } }
    else if (ev.key === "Enter") {
      ev.preventDefault();
      if (active >= 0 && sugg[active]) {
        const hit = sugg[active];
        hideSuggest();
        if (hit.kind === "workflow") location.href = `${PA.base}w/${hit.slug}/`;
        else PA.openDrawer(hit.slug);
      }
      else { hideSuggest(); q.blur(); $("all").scrollIntoView({ behavior: "smooth" }); }
    }
  });
  q.addEventListener("focus", showSuggest);
  q.addEventListener("blur", () => setTimeout(hideSuggest, 150));
  suggest.addEventListener("mousedown", (ev) => ev.preventDefault()); // keep focus so the click lands
  suggest.addEventListener("click", (ev) => {
    if (ev.target.closest("[data-all]")) { hideSuggest(); q.blur(); $("all").scrollIntoView({ behavior: "smooth" }); }
    else if (ev.target.closest(".suggest-item")) setTimeout(hideSuggest, 0); // app.js opens the drawer
  });

  // ---------- wiring ----------
  function setCat(cat) { state.cat = cat; render(); }
  function clear(kind) {
    if (kind === "q" || kind === "all") q.value = "";
    if (kind === "cat" || kind === "all" || kind === "filters") state.cat = "";
    if (kind === "prof" || kind === "all" || kind === "filters") fProf.value = "";
    if (kind === "ready" || kind === "all" || kind === "filters") fReady.checked = false;
    render();
  }
  chipsEl.addEventListener("click", (ev) => {
    const c = ev.target.closest(".fchip");
    if (c) setCat(c.dataset.cat === state.cat ? "" : c.dataset.cat);
  });
  document.addEventListener("click", (ev) => {
    const c = ev.target.closest("[data-clear]");
    if (c) return clear(c.dataset.clear);
    const t = ev.target.closest("[data-try]");
    if (t) { q.value = t.dataset.try; return render(); }
    const tc = ev.target.closest("[data-try-cat]");
    if (tc) { q.value = ""; fProf.value = ""; fReady.checked = false; return setCat(tc.dataset.tryCat); }
  });
  document.querySelectorAll(".hero .pill[data-q]").forEach((b) =>
    b.addEventListener("click", () => { q.value = b.dataset.q; render(); $("all").scrollIntoView({ behavior: "smooth" }); }));
  document.addEventListener("keydown", (ev) => {
    if (ev.key === "/" && document.activeElement !== q && !/^(input|textarea|select)$/i.test(document.activeElement.tagName)
        && !document.body.classList.contains("drawer-open")) {
      ev.preventDefault(); q.focus(); q.select();
    }
  });
  more.addEventListener("click", renderMore);
  document.addEventListener("pa:role", () => render({ keepUrl: true }));

  const params = new URLSearchParams(location.search);
  q.value = params.get("q") || "";
  state.cat = params.get("category") || "";
  fProf.value = params.get("profession") || "";
  fReady.checked = params.get("ready") === "1";
  fSort.value = ["az", "vars", "pop"].includes(params.get("sort")) && [...fSort.options].some((o) => o.value === params.get("sort")) ? params.get("sort") : "rec";
  document.addEventListener("pa:stats", () => { if (fSort.value === "pop" && index.length) render({ keepUrl: true }); });

  PA.loadIndex()
    .then((data) => {
      index = data.map(prep);
      vocab = [...new Set(index.flatMap((p) => (p._f.title + " " + p._f.tags).split(/[^a-z0-9]+/)).filter((w) => w.length >= 4))];
      let t;
      q.addEventListener("input", () => { clearTimeout(t); t = setTimeout(() => { render(); showSuggest(); }, 70); });
      for (const el of [fProf, fReady, fSort]) el.addEventListener("change", () => render());
      // Keep server-rendered cards if nothing is active and the role doesn't change the order.
      if (q.value || state.cat || fProf.value || fReady.checked || fSort.value !== "rec" || PA.role()) render({ keepUrl: !params.toString() });
      else { list = ranked(filtered(), []); shown = results.children.length; more.hidden = shown >= list.length; }
    })
    .catch(() => (count.textContent = "Search index failed to load."));
})();
