// Shared behaviour for every page: theme toggle, toasts, copy, saved/recent prompts (localStorage),
// the quick-preview drawer, and keyboard shortcuts. Exposes window.PA for search.js / home.js / daily.js.
(() => {
  const base = window.SITE_BASE || "/";
  const root = document.documentElement;
  const VAR_RE = /\{\{\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\}\}/g;
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const human = (v) => v.replace(/_/g, " ").replace(/^\w/, (c) => c.toUpperCase());
  const store = {
    get(k, d) { try { const v = JSON.parse(localStorage.getItem(k)); return v ?? d; } catch { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* private mode */ } },
  };
  const emit = (name) => document.dispatchEvent(new CustomEvent(name));
  // Usage events for community.js (no-op when Supabase is off).
  const track = (slug, action, kind = "prompt") => document.dispatchEvent(new CustomEvent("pa:track", { detail: { kind, slug, action } }));
  const COPY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>';
  const STAR_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.6l2.6 5.3 5.8.8-4.2 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z"/></svg>';
  const SUN_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
  const MOON_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>';
  const slugRe = new RegExp("^" + base.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "p/([a-z0-9-]+)/?$");
  const isPromptPage = !!document.getElementById("prompt-data");

  // ---------- theme (7) ----------
  const themeBtn = document.getElementById("theme-toggle");
  const sysDark = matchMedia("(prefers-color-scheme: dark)");
  const theme = () => root.dataset.theme || (sysDark.matches ? "dark" : "light");
  function paintTheme() {
    if (!themeBtn) return;
    const dark = theme() === "dark";
    themeBtn.innerHTML = dark ? SUN_SVG : MOON_SVG;
    themeBtn.setAttribute("aria-label", dark ? "Switch to light mode" : "Switch to dark mode");
    themeBtn.title = themeBtn.getAttribute("aria-label");
  }
  themeBtn?.addEventListener("click", () => {
    root.dataset.theme = theme() === "dark" ? "light" : "dark";
    store.set("theme", root.dataset.theme);
    paintTheme();
  });
  sysDark.addEventListener("change", paintTheme);
  paintTheme();

  // ---------- toast ----------
  const toastEl = document.createElement("div");
  toastEl.className = "toast";
  toastEl.setAttribute("role", "status");
  toastEl.setAttribute("aria-live", "polite");
  document.body.appendChild(toastEl);
  let toastTimer;
  function toast(msg, action) {
    toastEl.textContent = msg;
    if (action) {
      const a = document.createElement("a");
      a.className = "toast-action";
      a.href = action.href;
      a.textContent = action.label;
      if (action.onClick) a.addEventListener("click", action.onClick);
      toastEl.append(" ", a);
    }
    toastEl.classList.toggle("has-action", !!action);
    toastEl.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove("show"), action ? 5000 : 2600);
  }

  // ---------- data ----------
  const promptCache = new Map();
  function getPrompt(slug) {
    if (!promptCache.has(slug)) {
      promptCache.set(slug, fetch(`${base}p/${slug}/prompt.json`).then((r) => {
        if (!r.ok) throw new Error(r.status);
        return r.json();
      }).catch((err) => { promptCache.delete(slug); throw err; }));
    }
    return promptCache.get(slug);
  }
  let indexPromise;
  const loadIndex = () => (indexPromise ||= fetch(`${base}search-index.json`).then((r) => r.json()));

  // ---------- recent + saved (3) ----------
  const saved = () => store.get("saved", []);
  const recent = () => store.get("recent", []);
  const isSaved = (slug) => saved().includes(slug);
  function addRecent(slug) {
    store.set("recent", [slug, ...recent().filter((s) => s !== slug)].slice(0, 12));
    emit("pa:recent");
  }
  function clearRecent() { store.set("recent", []); emit("pa:recent"); }
  function refreshSaveButtons() {
    const list = saved();
    document.querySelectorAll("[data-save-slug]").forEach((b) => {
      const on = list.includes(b.dataset.saveSlug);
      b.setAttribute("aria-pressed", on);
      b.title = on ? "Remove from saved (s)" : "Save (s)";
      b.setAttribute("aria-label", on ? "Remove from saved" : "Save prompt");
    });
    const count = document.getElementById("saved-count");
    if (count) { count.textContent = list.length; count.hidden = !list.length; }
  }
  function toggleSave(slug) {
    const list = saved();
    const on = !list.includes(slug);
    store.set("saved", on ? [slug, ...list] : list.filter((s) => s !== slug));
    refreshSaveButtons();
    if (on) toast("Saved.", { href: `${base}#mine`, label: "View saved →", onClick: goToSaved });
    else toast("Removed from saved.");
    emit("pa:saved");
  }

  // "View saved" from the toast: on the homepage close the preview and scroll to the saved list;
  // elsewhere the link simply navigates to it.
  function goToSaved(ev) {
    const mine = document.getElementById("mine");
    if (!mine) return;
    ev.preventDefault();
    toastEl.classList.remove("show");
    const go = () => setTimeout(() => { mine.hidden = !saved().length; mine.scrollIntoView({ behavior: "smooth", block: "start" }); }, 30);
    // Closing the preview steps back in history, which restores the old scroll position; scroll after it.
    if (current !== null && history.state?.drawer) window.addEventListener("popstate", go, { once: true });
    else go();
    if (current !== null) { lastFocus = null; closeDrawer(); }
  }

  // ---------- copy (2) ----------
  async function writeClipboard(textPromise) {
    // Safari only allows clipboard writes inside the click, so hand it a promise via ClipboardItem.
    if (window.ClipboardItem && navigator.clipboard?.write) {
      try {
        const blob = Promise.resolve(textPromise).then((t) => new Blob([t], { type: "text/plain" }));
        await navigator.clipboard.write([new ClipboardItem({ "text/plain": blob })]);
        return true;
      } catch { /* fall through */ }
    }
    try { await navigator.clipboard.writeText(await textPromise); return true; } catch { return false; }
  }
  async function copySlug(slug) {
    const data = getPrompt(slug);
    const ok = await writeClipboard(data.then((d) => d.body));
    if (!ok) return toast("Couldn't copy. Open the prompt and copy it from there.");
    addRecent(slug);
    track(slug, "copy");
    const d = await data.catch(() => null);
    const n = d?.variables?.length || 0;
    toast(n ? `Copied. Replace the ${n} {{placeholder${n === 1 ? "" : "s"}}} before sending.` : "Copied to clipboard.");
  }

  // ---------- card markup (must match card() in scripts/build.py) ----------
  let catMeta = {};
  try { catMeta = JSON.parse(document.getElementById("home-meta")?.textContent || "{}").categories || {}; } catch { /* none */ }
  let profMeta = {};
  try { profMeta = Object.fromEntries((JSON.parse(document.getElementById("home-meta")?.textContent || "{}").professions || []).map((x) => [x.name, x])); } catch { /* none */ }
  function workflowCardHTML(p) {
    const prof = profMeta[p.professions[0]] || { icon: "🧩", hue: 250 };
    return `<article class="card card-wf" style="--h:${prof.hue}" data-wf="${p.slug}" data-prof="${esc(p.professions[0])}" tabindex="-1">
      <div class="card-top"><span class="card-icon">${prof.icon}</span><span class="card-cat">${esc(p.professions[0])}</span><span class="wf-badge">Workflow</span></div>
      <h3><a href="${base}w/${p.slug}/">${esc(p.title)}</a></h3>
      <p>${esc(p.description)}</p>
      <div class="wf-steps" aria-hidden="true">${"<i></i>".repeat(p.steps)}</div>
      <div class="card-meta"><span>${p.steps} steps</span><span>⏱ Saves ${esc(p.time)}</span></div>
    </article>`;
  }
  // Badges: editor's pick (our own prompts) and, once usage stats load, "trending this week".
  const TREND_MIN = 3;
  const trendBadge = (n) => `<span class="cbadge cbadge-trend">🔥 ${n} uses this week</span>`;
  function badgesHTML(p) {
    const uses = window.PA?.stats?.[`prompt:${p.slug}`]?.uses_7d || 0;
    return uses >= TREND_MIN ? `<div class="card-badges">${trendBadge(uses)}</div>` : "";
  }
  // Add trending badges to cards already on the page (server-rendered or rendered before stats loaded).
  function decorateCards() {
    const stats = window.PA?.stats;
    if (!stats) return;
    const ver = String(decorateCards.ver || 0);
    document.querySelectorAll(".card[data-slug]").forEach((c) => {
      if (c.dataset.decorated === ver) return;
      c.dataset.decorated = ver;
      const uses = stats[`prompt:${c.dataset.slug}`]?.uses_7d || 0;
      if (uses < TREND_MIN || c.querySelector(".cbadge-trend")) return;
      let row = c.querySelector(".card-badges");
      if (!row) {
        row = document.createElement("div");
        row.className = "card-badges";
        c.querySelector(".card-meta").before(row);
      }
      row.insertAdjacentHTML("afterbegin", trendBadge(uses));
    });
  }
  document.addEventListener("pa:stats", () => { decorateCards.ver = (decorateCards.ver || 0) + 1; decorateCards(); });
  let decoQueued = false;
  new MutationObserver(() => {
    if (decoQueued || !window.PA?.stats) return;
    decoQueued = true;
    requestAnimationFrame(() => { decoQueued = false; decorateCards(); });
  }).observe(document.body, { childList: true, subtree: true });

  function cardHTML(p) {
    if (p.kind === "workflow") return workflowCardHTML(p);
    const [icon, hue] = catMeta[p.category] || ["📁", 220];
    const vars = p.vars ? `${p.vars} variable${p.vars === 1 ? "" : "s"}` : "Ready to use";
    const on = isSaved(p.slug);
    return `<article class="card" style="--h:${hue}" data-slug="${p.slug}" tabindex="-1">
      <div class="card-top"><span class="card-icon">${icon}</span><span class="card-cat">${esc(p.category)}</span><span class="card-actions"><button type="button" class="icon-btn" data-copy-slug="${p.slug}" aria-label="Copy prompt" title="Copy prompt (c)">${COPY_SVG}</button><button type="button" class="icon-btn save-btn" data-save-slug="${p.slug}" aria-label="${on ? "Remove from saved" : "Save prompt"}" aria-pressed="${on}" title="${on ? "Remove from saved (s)" : "Save (s)"}">${STAR_SVG}</button></span></div>
      <h3><a href="${base}p/${p.slug}/">${esc(p.title)}</a></h3>
      <p>${esc(p.description)}</p>
      ${badgesHTML(p)}
      <div class="card-meta"><span>${p.source === "Original" ? `<b class="pick" title="Written and tested by the PromptAtlas team">⭐ Editor's pick</b> · ` : ""}${vars}</span><span>${p.time ? `⏱ Saves ${esc(p.time)}` : esc(p.source)}</span></div>
    </article>`;
  }

  // ---------- quick-preview drawer (1) ----------
  let drawer, backdrop, lastFocus, current = null, values = {}, data = null;
  function buildDrawer() {
    backdrop = document.createElement("div");
    backdrop.className = "drawer-backdrop";
    drawer = document.createElement("aside");
    drawer.className = "drawer";
    drawer.setAttribute("role", "dialog");
    drawer.setAttribute("aria-modal", "true");
    drawer.setAttribute("aria-labelledby", "drawer-title");
    drawer.innerHTML = `
      <header class="drawer-head">
        <div class="card-top"><span class="card-icon" id="drawer-icon"></span><span class="card-cat" id="drawer-cat"></span></div>
        <button type="button" class="icon-btn" id="drawer-close" aria-label="Close preview" title="Close (Esc)">✕</button>
      </header>
      <div class="drawer-body">
        <h2 id="drawer-title"></h2>
        <p class="drawer-desc" id="drawer-desc"></p>
        <div class="panel-head"><h3 id="drawer-vars-title">Fill in variables</h3><span class="muted" id="drawer-vars-count"></span></div>
        <form class="runner-form" id="drawer-form"></form>
        <div class="panel-head"><h3>Your prompt</h3></div>
        <pre class="prompt-body" id="drawer-output"></pre>
      </div>
      <footer class="drawer-foot">
        <button type="button" class="btn btn-primary" id="drawer-copy">Copy prompt</button>
        <a class="btn btn-ghost" id="drawer-claude" target="_blank" rel="noopener">Claude ↗</a>
        <a class="btn btn-ghost" id="drawer-chatgpt" target="_blank" rel="noopener">ChatGPT ↗</a>
        <button type="button" class="icon-btn icon-btn-lg save-btn" id="drawer-save" aria-pressed="false">${STAR_SVG}</button>
        <a class="link-more drawer-page" id="drawer-page">Full page →</a>
      </footer>`;
    document.body.append(backdrop, drawer);
    backdrop.addEventListener("click", () => closeDrawer());
    drawer.querySelector("#drawer-close").addEventListener("click", () => closeDrawer());
    drawer.querySelector("#drawer-copy").addEventListener("click", async () => {
      if (!data) return;
      const ok = await writeClipboard(compile());
      const empty = data.variables.filter((v) => !values[v]?.trim()).length;
      toast(!ok ? "Couldn't copy. Select the text manually."
        : !filledAny() ? "Copied to clipboard."
          : empty ? `Filled prompt copied. ${empty} field${empty === 1 ? " is" : "s are"} still empty.` : "Filled prompt copied.");
      if (ok) { addRecent(current); track(current, "copy"); }
    });
    for (const id of ["drawer-claude", "drawer-chatgpt"]) {
      drawer.querySelector("#" + id).addEventListener("click", () => {
        addRecent(current);
        track(current, id === "drawer-claude" ? "open_claude" : "open_chatgpt");
      });
    }
  }
  const $d = (id) => drawer.querySelector("#" + id);
  const varsKey = (slug) => `prompt-vars:${base}p/${slug}/`; // same key runner.js uses on the full page
  function compile() {
    return data.body.replace(VAR_RE, (m, name) => values[name] || m);
  }
  const filledAny = () => Object.values(values).some((v) => v && v.trim());
  function updateDrawer() {
    for (const el of $d("drawer-form").elements) values[el.name] = el.value;
    sessionStorage.setItem(varsKey(current), JSON.stringify(values));
    let html = "", last = 0;
    data.body.replace(VAR_RE, (m, name, idx) => {
      html += esc(data.body.slice(last, idx));
      html += values[name] ? `<mark>${esc(values[name])}</mark>` : `<mark title="Not filled in">${esc(m)}</mark>`;
      last = idx + m.length;
    });
    $d("drawer-output").innerHTML = html + esc(data.body.slice(last));
    $d("drawer-copy").textContent = filledAny() ? "Copy filled prompt" : "Copy prompt";
    const q = encodeURIComponent(compile());
    const tooLong = q.length > 12000;
    $d("drawer-claude").hidden = $d("drawer-chatgpt").hidden = tooLong;
    $d("drawer-claude").href = `https://claude.ai/new?q=${q}`;
    $d("drawer-chatgpt").href = `https://chatgpt.com/?q=${q}`;
  }
  async function openDrawer(slug, { push = true } = {}) {
    if (!drawer) buildDrawer();
    const wasOpen = current !== null;
    current = slug;
    data = null;
    if (!wasOpen) lastFocus = document.activeElement;
    const card = document.querySelector(`.card[data-slug="${slug}"]`);
    $d("drawer-title").textContent = card?.querySelector("h3")?.textContent || "Loading…";
    $d("drawer-desc").textContent = card?.querySelector("p")?.textContent || "";
    $d("drawer-form").innerHTML = "";
    if (promptCache.has(slug)) $d("drawer-output").textContent = "";
    else $d("drawer-output").innerHTML = '<span class="skel"></span><span class="skel"></span><span class="skel skel-short"></span>';
    $d("drawer-page").href = `${base}p/${slug}/`;
    const save = $d("drawer-save");
    save.dataset.saveSlug = slug;
    refreshSaveButtons();
    drawer.classList.add("open");
    backdrop.classList.add("open");
    document.body.classList.add("drawer-open");
    if (push && !wasOpen) history.pushState({ ...(history.state || {}), drawer: slug }, "");
    $d("drawer-close").focus({ preventScroll: true });
    let d;
    try { d = await getPrompt(slug); } catch {
      $d("drawer-output").textContent = "Couldn't load this prompt. Try the full page.";
      return;
    }
    if (current !== slug) return;
    data = d;
    addRecent(slug);
    track(slug, "preview");
    const [icon, hue] = catMeta[d.category] || [card?.querySelector(".card-icon")?.textContent || "📁", 220];
    drawer.style.setProperty("--h", card ? getComputedStyle(card).getPropertyValue("--h") : hue);
    $d("drawer-icon").textContent = icon;
    $d("drawer-cat").textContent = d.category;
    $d("drawer-title").textContent = d.title;
    $d("drawer-desc").textContent = d.description;
    const savedVals = JSON.parse(sessionStorage.getItem(varsKey(slug)) || "{}");
    values = {};
    $d("drawer-vars-count").textContent = d.variables.length ? `${d.variables.length} field${d.variables.length === 1 ? "" : "s"}` : "";
    $d("drawer-vars-title").textContent = d.variables.length ? "Fill in variables" : "Ready to use";
    const form = $d("drawer-form");
    if (!d.variables.length) form.innerHTML = '<p class="muted">No variables. Copy it as is.</p>';
    for (const name of d.variables) {
      const label = document.createElement("label");
      label.textContent = human(name);
      const input = document.createElement("textarea");
      input.name = name;
      input.placeholder = `{{${name}}}`;
      input.value = savedVals[name] || "";
      input.rows = /code|snippet|query|notes|draft|text|content|input/i.test(name) ? 4 : 2;
      input.addEventListener("input", updateDrawer);
      label.appendChild(input);
      form.appendChild(label);
    }
    updateDrawer();
    form.querySelector("textarea")?.focus({ preventScroll: true });
  }
  function closeDrawer({ fromPop = false } = {}) {
    if (current === null) return;
    if (!fromPop && history.state?.drawer) { history.back(); return; } // popstate closes it
    current = null;
    drawer.classList.remove("open");
    backdrop.classList.remove("open");
    document.body.classList.remove("drawer-open");
    if (lastFocus?.isConnected) lastFocus.focus({ preventScroll: true });
  }
  window.addEventListener("popstate", (ev) => {
    if (current !== null && !ev.state?.drawer) closeDrawer({ fromPop: true });
    else if (current === null && ev.state?.drawer) openDrawer(ev.state.drawer, { push: false });
  });

  // ---------- clicks ----------
  document.addEventListener("click", (ev) => {
    if (ev.button !== 0 || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
    const copyBtn = ev.target.closest("[data-copy-slug]");
    if (copyBtn) { ev.preventDefault(); copySlug(copyBtn.dataset.copySlug); return; }
    const saveBtn = ev.target.closest("[data-save-slug]");
    if (saveBtn) { ev.preventDefault(); toggleSave(saveBtn.dataset.saveSlug); return; }
    const savedLink = ev.target.closest("#header-saved");
    if (savedLink && !saved().length) { ev.preventDefault(); toast("Nothing saved yet. Tap ☆ on any prompt to keep it here."); return; }
    if (isPromptPage) return;
    const a = ev.target.closest("a[href]");
    if (!a || a.target || a.closest(".drawer")) return;
    const m = new URL(a.href, location.href).pathname.match(slugRe);
    if (!m) return;
    ev.preventDefault();
    openDrawer(m[1]);
  });

  // Warm the cache as soon as the user shows intent (hover, touch, keyboard focus) so the drawer
  // usually opens with the prompt already loaded instead of waiting on the network.
  if (!isPromptPage) {
    let warmTimer;
    const slugOf = (el) => {
      const card = el.closest?.(".card[data-slug]");
      if (card) return card.dataset.slug;
      const a = el.closest?.("a[href]");
      const m = a && !a.target && new URL(a.href, location.href).pathname.match(slugRe);
      return m ? m[1] : "";
    };
    const warm = (slug) => { if (slug) getPrompt(slug).catch(() => { /* retried on click */ }); };
    document.addEventListener("pointerover", (ev) => {
      clearTimeout(warmTimer);
      const slug = slugOf(ev.target);
      if (slug) warmTimer = setTimeout(() => warm(slug), 60); // skip cards the pointer merely sweeps across
    }, { passive: true });
    document.addEventListener("touchstart", (ev) => warm(slugOf(ev.target)), { passive: true });
    document.addEventListener("focusin", (ev) => warm(slugOf(ev.target)));
  }

  // Hover preview: after a short pause on a prompt card, show the first lines of the prompt.
  if (matchMedia("(hover: hover) and (pointer: fine)").matches) {
    const peek = document.createElement("div");
    peek.className = "peek";
    peek.setAttribute("aria-hidden", "true");
    document.body.appendChild(peek);
    let peekTimer, peekCard = null;
    const hidePeek = () => { clearTimeout(peekTimer); peekCard = null; peek.classList.remove("show"); };
    const peekHTML = (body) => {
      let t = body.trim().split("\n").filter((ln) => ln.trim() && !/^\s*#/.test(ln)).join("\n");
      if (t.length > 420) t = t.slice(0, 420).replace(/\s+\S*$/, "") + " …";
      return esc(t).replace(/\{\{\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\}\}/g, "<mark>{{$1}}</mark>");
    };
    function placePeek(card) {
      const r = card.getBoundingClientRect();
      const w = Math.max(r.width, 340);
      const left = Math.min(Math.max(8, r.left), innerWidth - w - 8);
      peek.style.width = `${w}px`;
      peek.style.left = `${left}px`;
      const below = innerHeight - r.bottom, h = peek.offsetHeight || 240;
      peek.style.top = below > h + 16 || below > r.top ? `${r.bottom + 8}px` : `${Math.max(8, r.top - h - 8)}px`;
    }
    document.addEventListener("pointerover", (ev) => {
      const card = ev.target.closest?.(".card[data-slug]");
      if (card === peekCard) return;
      hidePeek();
      if (!card || card.closest(".drawer") || ev.target.closest(".card-actions")) return;
      peekCard = card;
      peekTimer = setTimeout(() => {
        getPrompt(card.dataset.slug).then((d) => {
          if (peekCard !== card || !card.matches(":hover")) return;
          peek.innerHTML = `<div class="peek-head">Prompt preview</div><pre>${peekHTML(d.body)}</pre>`;
          placePeek(card);
          peek.classList.add("show");
        }).catch(() => {});
      }, 550);
    }, { passive: true });
    addEventListener("scroll", hidePeek, { passive: true });
    document.addEventListener("pointerdown", hidePeek);
    document.addEventListener("keydown", hidePeek);
  }

  // ---------- keyboard (10) ----------
  const typing = (el) => el && (/^(input|textarea|select)$/i.test(el.tagName) || el.isContentEditable);

  // Header search is on every page. On the homepage it drives the main search box and stays hidden
  // while that big box is on screen; elsewhere it submits to the homepage (?q=...#all).
  const hq = document.getElementById("hq"), heroQ = document.getElementById("q");
  const siteHeader = document.querySelector(".site-header");
  if (hq && heroQ) {
    new IntersectionObserver(([en]) => siteHeader.classList.toggle("hero-search-visible", en.isIntersecting),
      { rootMargin: "-64px 0px 0px 0px" }).observe(heroQ);
    const showResults = () => {
      const all = document.getElementById("all"), r = all?.getBoundingClientRect();
      if (r && (r.top > innerHeight * 0.6 || r.bottom < 120)) all.scrollIntoView({ block: "start" });
    };
    const sync = () => { heroQ.value = hq.value; heroQ.dispatchEvent(new Event("input")); showResults(); };
    hq.value = new URLSearchParams(location.search).get("q") || "";
    hq.addEventListener("input", sync);
    hq.form.addEventListener("submit", (ev) => { ev.preventDefault(); sync(); });
    heroQ.addEventListener("input", () => { if (document.activeElement !== hq) hq.value = heroQ.value; });
  }
  // "/" (when not typing) or Ctrl/Cmd+K (anywhere) jumps to search.
  const isMac = /Mac|iP(hone|ad|od)/.test(navigator.platform || navigator.userAgent);
  if (hq) hq.title = `Search (press / or ${isMac ? "⌘K" : "Ctrl K"})`;
  document.addEventListener("keydown", (ev) => {
    const slash = ev.key === "/" && !ev.metaKey && !ev.ctrlKey && !ev.altKey && !typing(document.activeElement);
    const cmdK = (ev.key === "k" || ev.key === "K") && (isMac ? ev.metaKey : ev.ctrlKey) && !ev.altKey && !ev.shiftKey;
    if (!(slash || cmdK) || !hq) return;
    ev.preventDefault();
    ev.stopImmediatePropagation();
    if (current !== null) { lastFocus = null; closeDrawer(); }
    const target = heroQ && siteHeader.classList.contains("hero-search-visible") ? heroQ : hq;
    setTimeout(() => { target.focus(); target.select(); }, 0);
  });
  const visibleCards = () => [...document.querySelectorAll(".card")].filter((c) => c.offsetParent !== null);
  document.addEventListener("keydown", (ev) => {
    if (current !== null) {
      if (ev.key === "Escape") { ev.preventDefault(); closeDrawer(); }
      else if (ev.key === "Tab") {
        const f = [...drawer.querySelectorAll("button, a[href], textarea, input")].filter((el) => !el.hidden && el.offsetParent !== null);
        if (!f.length) return;
        const first = f[0], last = f[f.length - 1];
        if (ev.shiftKey && document.activeElement === first) { ev.preventDefault(); last.focus(); }
        else if (!ev.shiftKey && document.activeElement === last) { ev.preventDefault(); first.focus(); }
      }
      return;
    }
    if (ev.metaKey || ev.ctrlKey || ev.altKey || typing(document.activeElement)) return;
    const cur = document.activeElement?.closest?.(".card");
    if (ev.key === "j" || ev.key === "k") {
      const cards = visibleCards();
      if (!cards.length) return;
      ev.preventDefault();
      let i = cur ? cards.indexOf(cur) : -1;
      if (i === -1) {
        // start from the first card in view
        i = cards.findIndex((c) => c.getBoundingClientRect().bottom > 80);
        if (ev.key === "k" && i > 0) i--;
      } else i = Math.max(0, Math.min(cards.length - 1, i + (ev.key === "j" ? 1 : -1)));
      cards[Math.max(i, 0)].focus({ preventScroll: true });
      cards[Math.max(i, 0)].scrollIntoView({ block: "nearest", behavior: "smooth" });
    } else if (cur && ev.key === "Enter" && document.activeElement === cur) {
      ev.preventDefault();
      if (cur.dataset.wf) location.href = cur.querySelector("h3 a").href;
      else openDrawer(cur.dataset.slug);
    } else if (cur && cur.dataset.wf) {
      // copy/save apply to single prompts only
    } else if (cur && ev.key === "c") {
      copySlug(cur.dataset.slug);
    } else if (cur && ev.key === "s") {
      toggleSave(cur.dataset.slug);
    } else if (ev.key === "?") {
      toast("Shortcuts: / or ⌘K search · j/k move · Enter preview · c copy · s save · Esc close");
    }
  });

  // ---------- example outputs (prompt + workflow pages) ----------
  const exData = document.getElementById("example-data");
  if (exData) {
    const inputs = JSON.parse(exData.textContent);
    document.addEventListener("click", (ev) => {
      if (!ev.target.closest("[data-try-example]")) return;
      const form = document.getElementById("runner-form") || document.getElementById("wf-form");
      if (!form) return;
      for (const el of form.querySelectorAll("[name]")) {
        if (!(el.name in inputs)) continue;
        el.value = inputs[el.name];
        el.dispatchEvent(new Event("input", { bubbles: true }));
      }
      form.scrollIntoView({ behavior: "smooth", block: "start" });
      toast("Filled with the example inputs. Edit them, then copy.");
    });
    const md = document.querySelector(".ex-md"), more = document.querySelector(".ex-expand");
    if (md && more) md.classList.add("is-clamped");
    if (md && more && md.scrollHeight <= md.clientHeight + 40) md.classList.remove("is-clamped");
    else if (md && more) {
      more.hidden = false;
      more.addEventListener("click", () => { md.classList.remove("is-clamped"); more.remove(); });
    }
  }

  // ---------- full prompt page ----------
  if (isPromptPage) {
    const m = location.pathname.match(slugRe);
    if (m) {
      addRecent(m[1]);
      const actions = document.querySelector("#runner .actions");
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "icon-btn icon-btn-lg save-btn";
      btn.dataset.saveSlug = m[1];
      btn.innerHTML = STAR_SVG;
      btn.setAttribute("aria-label", "Save prompt");
      actions?.append(btn);
      document.getElementById("copy-btn")?.addEventListener("click", () => addRecent(m[1]));
    }
  }
  refreshSaveButtons();

  window.PA = { base, esc, store, toast, cardHTML, loadIndex, getPrompt, copySlug, toggleSave, isSaved,
    saved, recent, clearRecent, refreshSaveButtons, openDrawer, role: () => store.get("role", "") };
})();
