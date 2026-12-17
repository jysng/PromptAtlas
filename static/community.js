// Community features backed by Supabase (REST, no SDK): anonymous usage events, stats, "was this
// helpful?" feedback, problem reports and site feedback. Loaded only when the build has SUPABASE_*.
// Visitors are identified only by a random id kept in localStorage (used for rate limits and to
// count each vote once). See supabase/migrations/*_community.sql for the matching security rules.
(() => {
  const cfg = window.SUPA;
  const PA = window.PA;
  if (!cfg || !PA) return;
  const esc = PA.esc;

  // ---------- client + REST ----------
  let clientId = PA.store.get("client_id", "");
  if (!/^[0-9a-f-]{36}$/.test(clientId)) {
    clientId = crypto.randomUUID ? crypto.randomUUID()
      : "10000000-1000-4000-8000-100000000000".replace(/[018]/g, (c) => (c ^ (crypto.getRandomValues(new Uint8Array(1))[0] & (15 >> (c / 4)))).toString(16));
    PA.store.set("client_id", clientId);
  }
  const headers = (extra = {}) => ({ apikey: cfg.key, "Content-Type": "application/json", ...extra });
  async function insert(table, row, { keepalive = false } = {}) {
    const rows = Array.isArray(row) ? row.map((r) => ({ ...r, client_id: clientId })) : { ...row, client_id: clientId };
    const res = await fetch(`${cfg.url}/rest/v1/${table}`, {
      method: "POST", keepalive, headers: headers({ Prefer: "return=minimal" }), body: JSON.stringify(rows),
    });
    if (!res.ok) {
      let msg = `Request failed (${res.status})`;
      try { const j = await res.json(); msg = j.message || msg; if (j.code === "23505") msg = "duplicate"; } catch { /* no body */ }
      throw new Error(msg);
    }
  }
  async function rpc(fn, args = {}) {
    const res = await fetch(`${cfg.url}/rest/v1/rpc/${fn}`, { method: "POST", headers: headers(), body: JSON.stringify(args) });
    if (!res.ok) throw new Error(`${fn} failed (${res.status})`);
    return res.json();
  }
  const friendly = (err) => (/too many/i.test(err.message) ? "You're doing that a lot. Please try again in a while."
    : /failed to fetch|network/i.test(err.message) ? "Couldn't reach the server. Check your connection." : "Something went wrong. Please try again.");

  // ---------- usage events (batched) ----------
  const ACTIONS = new Set(["view", "preview", "copy", "copy_step", "open_claude", "open_chatgpt"]);
  let queue = [], timer;
  function track(kind, slug, action) {
    if (!slug || !ACTIONS.has(action) || !/^[a-z0-9-]{1,120}$/.test(slug)) return;
    if (action === "view" || action === "preview") {
      const k = `seen:${kind}:${slug}`; // count one view per tab session
      if (sessionStorage.getItem(k)) return;
      sessionStorage.setItem(k, "1");
    }
    queue.push({ kind, slug, action });
    clearTimeout(timer);
    timer = setTimeout(flush, 4000);
  }
  function flush(keepalive = false) {
    if (!queue.length) return;
    const batch = queue.splice(0, 50);
    insert("events", batch, { keepalive }).catch(() => { /* stats are best-effort */ });
  }
  document.addEventListener("visibilitychange", () => { if (document.visibilityState === "hidden") flush(true); });
  document.addEventListener("pa:track", (ev) => track(ev.detail.kind, ev.detail.slug, ev.detail.action));

  // Page-level hooks for the full prompt page and workflow page.
  const fbMount = document.querySelector(".fb-mount");
  const pageKind = fbMount?.dataset.fbKind, pageSlug = fbMount?.dataset.fbSlug;
  if (pageSlug) {
    track(pageKind, pageSlug, "view");
    document.addEventListener("click", (ev) => {
      if (ev.target.closest("#copy-btn")) track(pageKind, pageSlug, "copy");
      else if (ev.target.closest("[data-copy-step]")) track(pageKind, pageSlug, "copy_step");
      else if (ev.target.closest("#open-claude, [data-claude]")) track(pageKind, pageSlug, "open_claude");
      else if (ev.target.closest("#open-chatgpt, [data-chatgpt]")) track(pageKind, pageSlug, "open_chatgpt");
    });
  }

  // ---------- stats ----------
  const fmt = (n) => (n >= 1000 ? `${(n / 1000).toFixed(n >= 10000 ? 0 : 1)}k` : String(n));
  async function loadStats() {
    const cached = JSON.parse(sessionStorage.getItem("pa-stats") || "null");
    if (cached && Date.now() - cached.t < 10 * 60 * 1000) return cached.rows;
    const rows = await rpc("get_stats");
    sessionStorage.setItem("pa-stats", JSON.stringify({ t: Date.now(), rows }));
    return rows;
  }
  function statLine(st) {
    const bits = [];
    const uses = st.copies + st.opens;
    if (uses) bits.push(`📋 Used ${fmt(uses)} time${uses === 1 ? "" : "s"}`);
    if (st.views >= 5) bits.push(`👀 ${fmt(st.views)} views`);
    const votes = st.helpful + st.not_helpful;
    if (votes >= 3) bits.push(`👍 ${Math.round((st.helpful / votes) * 100)}% found it helpful`);
    return bits.join(" · ");
  }
  loadStats().then((rows) => {
    PA.stats = Object.fromEntries(rows.map((r) => [`${r.kind}:${r.slug}`, r]));
    document.dispatchEvent(new CustomEvent("pa:stats"));
    document.querySelectorAll("[data-stats-slug]").forEach((el) => {
      const st = PA.stats[`${el.dataset.statsKind}:${el.dataset.statsSlug}`];
      if (st) el.textContent = statLine(st);
    });
    renderTrending();
  }).catch(() => { PA.stats = {}; });

  async function renderTrending() {
    const section = document.getElementById("trending");
    if (!section) return;
    const top = Object.values(PA.stats).filter((r) => r.uses_7d >= 2).sort((a, b) => b.uses_7d - a.uses_7d).slice(0, 12);
    if (top.length < 3) return; // not enough signal yet
    const index = await PA.loadIndex();
    const by = Object.fromEntries(index.map((p) => [`${p.kind || "prompt"}:${p.slug}`, p]));
    const items = top.map((r) => by[`${r.kind}:${r.slug}`]).filter(Boolean).slice(0, 6);
    if (items.length < 3) return;
    document.getElementById("trending-grid").innerHTML = items.map(PA.cardHTML).join("");
    PA.refreshSaveButtons();
    section.hidden = false;
  }

  // ---------- modal ----------
  let modal;
  function openModal(title, innerHTML, onSubmit) {
    modal?.remove();
    modal = document.createElement("div");
    modal.className = "modal-wrap";
    modal.innerHTML = `<div class="modal-backdrop" data-close></div>
      <form class="modal panel" role="dialog" aria-modal="true" aria-labelledby="modal-title" novalidate>
        <div class="modal-head"><h2 id="modal-title">${esc(title)}</h2><button type="button" class="icon-btn" data-close aria-label="Close">✕</button></div>
        ${innerHTML}
        <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
        <div class="actions"><button class="btn btn-primary" type="submit">Send</button><span class="muted modal-status" aria-live="polite"></span></div>
      </form>`;
    document.body.appendChild(modal);
    const form = modal.querySelector("form");
    const close = () => { modal?.remove(); modal = null; document.removeEventListener("keydown", onKey); };
    const onKey = (ev) => { if (ev.key === "Escape") close(); };
    document.addEventListener("keydown", onKey);
    modal.addEventListener("click", (ev) => { if (ev.target.closest("[data-close]")) close(); });
    modal.querySelectorAll(".choice").forEach((c) => c.addEventListener("click", () => {
      if (c.dataset.single !== undefined) modal.querySelectorAll(`.choice[data-group="${c.dataset.group}"]`).forEach((o) => o.setAttribute("aria-pressed", "false"));
      c.setAttribute("aria-pressed", c.getAttribute("aria-pressed") === "true" ? "false" : "true");
    }));
    form.addEventListener("submit", async (ev) => {
      ev.preventDefault();
      if (form.website.value) return close(); // honeypot
      const status = form.querySelector(".modal-status");
      const btn = form.querySelector("[type=submit]");
      const picked = (g) => [...form.querySelectorAll(`.choice[data-group="${g}"][aria-pressed="true"]`)].map((c) => c.dataset.value);
      try {
        const err = onSubmit(form, picked);
        if (typeof err === "string") { status.textContent = err; return; }
        btn.disabled = true;
        status.textContent = "Sending…";
        await err;
        close();
        PA.toast("Thanks! We've received it.");
      } catch (e) {
        btn.disabled = false;
        status.textContent = friendly(e);
      }
    });
    setTimeout(() => form.querySelector("textarea, input:not([name=website]), .choice")?.focus(), 0);
  }
  const choices = (group, opts, single = false) => `<div class="choices">${opts.map(([v, label]) =>
    `<button type="button" class="choice" data-group="${group}" data-value="${v}" aria-pressed="false"${single ? " data-single" : ""}>${label}</button>`).join("")}</div>`;

  // ---------- site feedback ----------
  const fab = document.createElement("button");
  fab.type = "button";
  fab.className = "feedback-fab";
  fab.dataset.openFeedback = "";
  fab.innerHTML = '<span aria-hidden="true">💬</span><span class="fab-label">Feedback</span>';
  document.body.appendChild(fab);
  document.addEventListener("click", (ev) => {
    if (!ev.target.closest("[data-open-feedback]")) return;
    openModal("Send feedback", `
      <p class="muted">Ideas, bugs, missing prompts: tell us anything. No account needed.</p>
      ${choices("kind", [["idea", "💡 Idea"], ["bug", "🐞 Bug"], ["missing", "🔍 Missing prompt"], ["other", "💬 Other"]], true)}
      <label>Message<textarea name="message" rows="5" maxlength="2000" required placeholder="What would make this site more useful for you?"></textarea></label>`,
    (form, picked) => {
      const message = form.message.value.trim();
      if (message.length < 3) return "Please write a short message.";
      return insert("site_feedback", { kind: picked("kind")[0] || "other", message, page: location.pathname.slice(0, 300) });
    });
  });

  // ---------- report a problem ----------
  document.addEventListener("click", (ev) => {
    const b = ev.target.closest("[data-report-slug]");
    if (!b) return;
    const kind = b.dataset.reportKind, slug = b.dataset.reportSlug;
    openModal(`Report a problem`, `
      <p class="muted">What's wrong with this ${kind}?</p>
      ${choices("issue", [["typo", "Typo or wording"], ["broken", "Doesn't work"], ["unclear", "Unclear"], ["outdated", "Outdated"], ["harmful", "Harmful or unsafe"], ["other", "Other"]], true)}
      <label>Details <span class="muted">(optional)</span><textarea name="message" rows="4" maxlength="1000"></textarea></label>`,
    (form, picked) => {
      const issue = picked("issue")[0];
      if (!issue) return "Pick the kind of problem.";
      return insert("reports", { kind, slug, issue, message: form.message.value.trim() || null });
    });
  });

  // ---------- was this helpful? ----------
  const REASONS = [["generic", "Too generic"], ["format", "Wrong format"], ["ignored", "Ignored instructions"],
    ["inaccurate", "Inaccurate output"], ["long", "Too long"], ["confusing", "Confusing inputs"]];
  const MODELS = ["Claude", "ChatGPT", "Gemini", "Copilot", "Other"];
  document.querySelectorAll(".fb-mount").forEach((el) => {
    const kind = el.dataset.fbKind, slug = el.dataset.fbSlug, key = `fb:${kind}:${slug}`;
    const done = (msg) => { el.innerHTML = `<p class="fb-thanks">✅ ${msg}</p>`; };
    if (PA.store.get(key, false)) return done("Thanks for your feedback on this " + kind + ".");
    el.innerHTML = `<div class="fb-row"><strong>Was this ${kind} helpful?</strong>
      <button type="button" class="btn btn-ghost btn-sm" data-fb="yes">👍 Yes</button>
      <button type="button" class="btn btn-ghost btn-sm" data-fb="no">👎 No</button></div>`;
    const send = async (row, msg) => {
      try { await insert("feedback", { kind, slug, ...row }); }
      catch (e) { if (e.message !== "duplicate") { PA.toast(friendly(e)); return; } }
      PA.store.set(key, true);
      done(msg);
    };
    el.addEventListener("click", (ev) => {
      const b = ev.target.closest("[data-fb]");
      if (!b) return;
      if (b.dataset.fb === "yes") return send({ helpful: true }, "Thanks! Glad it helped.");
      el.innerHTML = `<form class="fb-form" novalidate><strong>Sorry about that. What went wrong?</strong>
        ${choices("reason", REASONS)}
        <div class="form-row"><label>Which AI did you use?<select name="model"><option value="">Choose…</option>${MODELS.map((m) => `<option>${m}</option>`).join("")}</select></label></div>
        <label>Anything else? <span class="muted">(optional)</span><textarea name="comment" rows="3" maxlength="1000" placeholder="What did you expect instead?"></textarea></label>
        <div class="actions"><button class="btn btn-primary btn-sm" type="submit">Send feedback</button></div></form>`;
      const form = el.querySelector("form");
      form.querySelectorAll(".choice").forEach((c) => c.addEventListener("click", () =>
        c.setAttribute("aria-pressed", c.getAttribute("aria-pressed") === "true" ? "false" : "true")));
      form.addEventListener("submit", (e2) => {
        e2.preventDefault();
        const reasons = [...form.querySelectorAll('.choice[aria-pressed="true"]')].map((c) => c.dataset.value);
        send({ helpful: false, reasons, model: form.model.value || null, comment: form.comment.value.trim() || null },
          "Thanks! This helps us fix the prompt.");
      });
    });
  });

  window.PA.community = { insert, rpc, clientId, track, openModal, friendly };
})();
