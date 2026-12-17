// /admin/: moderation for submissions, reports, requests and feedback. Sign-in uses a Supabase Auth
// magic link; database rules only let users listed in public.admins read or change anything.
(() => {
  const root = document.getElementById("admin-root");
  const cfg = window.SUPA, PA = window.PA;
  if (!root || !cfg || !PA) return;
  const esc = PA.esc;
  const SKEY = "pa-admin-session";
  let session = PA.store.get(SKEY, null);

  // ---------- auth ----------
  const hash = new URLSearchParams(location.hash.slice(1));
  if (hash.get("access_token")) {
    session = { access_token: hash.get("access_token"), refresh_token: hash.get("refresh_token"),
      expires_at: Date.now() + (+hash.get("expires_in") || 3600) * 1000 };
    PA.store.set(SKEY, session);
    history.replaceState(null, "", location.pathname);
  } else if (hash.get("error_description")) {
    root.innerHTML = `<p class="notice">Sign-in failed: ${esc(hash.get("error_description"))}</p>`;
  }
  async function refresh() {
    const res = await fetch(`${cfg.url}/auth/v1/token?grant_type=refresh_token`, {
      method: "POST", headers: { apikey: cfg.key, "Content-Type": "application/json" },
      body: JSON.stringify({ refresh_token: session.refresh_token }),
    });
    if (!res.ok) throw new Error("expired");
    const j = await res.json();
    session = { access_token: j.access_token, refresh_token: j.refresh_token, expires_at: Date.now() + j.expires_in * 1000 };
    PA.store.set(SKEY, session);
  }
  async function api(path, { method = "GET", body, prefer } = {}) {
    if (session.expires_at - Date.now() < 60000) await refresh();
    const res = await fetch(`${cfg.url}${path}`, {
      method, body: body && JSON.stringify(body),
      headers: { apikey: cfg.key, Authorization: `Bearer ${session.access_token}`, "Content-Type": "application/json", ...(prefer ? { Prefer: prefer } : {}) },
    });
    if (res.status === 401) { signOut(); throw new Error("Session expired. Sign in again."); }
    if (!res.ok) throw new Error((await res.json().catch(() => ({}))).message || `Error ${res.status}`);
    return res.status === 204 ? null : res.json();
  }
  const rest = (table, query = "") => api(`/rest/v1/${table}?${query}`);
  const patch = (table, id, body) => api(`/rest/v1/${table}?id=eq.${id}`, { method: "PATCH", body, prefer: "return=minimal" });
  function signOut() { PA.store.set(SKEY, null); session = null; loginView(); }

  function loginView(msg = "") {
    root.innerHTML = `<form class="panel admin-login" id="login">
      <h2>Sign in</h2><p class="muted">We'll email you a one-time sign-in link. Only approved admins can see moderation data.</p>
      <label>Email<input name="email" type="email" required autocomplete="email"></label>
      <div class="actions"><button class="btn btn-primary">Email me a link</button><span class="muted" id="login-status">${esc(msg)}</span></div></form>`;
    root.querySelector("#login").addEventListener("submit", async (ev) => {
      ev.preventDefault();
      const st = root.querySelector("#login-status");
      st.textContent = "Sending…";
      const redirect = location.origin + location.pathname;
      const res = await fetch(`${cfg.url}/auth/v1/otp?redirect_to=${encodeURIComponent(redirect)}`, {
        method: "POST", headers: { apikey: cfg.key, "Content-Type": "application/json" },
        body: JSON.stringify({ email: ev.target.email.value.trim(), create_user: true }),
      });
      st.textContent = res.ok ? "Check your inbox for the sign-in link." : "Couldn't send the link. Check the email and try again.";
    });
  }

  // ---------- dashboard ----------
  const TABS = [["submissions", "📝 Submissions"], ["reports", "🚩 Reports"], ["requests", "🙋 Requests"], ["feedback", "👎 Feedback"], ["site", "💬 Site feedback"], ["stats", "📈 Usage"]];
  let tab = "submissions", subFilter = "pending";
  async function dashboard() {
    let isAdmin = false;
    try { isAdmin = await api("/rest/v1/rpc/is_admin", { method: "POST", body: {} }); } catch (e) { return loginView(e.message); }
    if (!isAdmin) {
      root.innerHTML = `<div class="panel"><h2>Not an admin yet</h2><p>You're signed in, but this account isn't in the admins list. In Supabase → SQL Editor run:</p>
        <pre class="prompt-body">insert into public.admins (user_id) select id from auth.users where email = 'your-email';</pre>
        <div class="actions"><button class="btn btn-ghost" id="recheck">Check again</button><button class="link-btn" id="signout">Sign out</button></div></div>`;
      root.querySelector("#recheck").onclick = dashboard;
      root.querySelector("#signout").onclick = signOut;
      return;
    }
    root.innerHTML = `<div class="admin-bar"><div class="fchips admin-tabs">${TABS.map(([k, l]) => `<button class="fchip" data-tab="${k}">${l}</button>`).join("")}</div>
      <button class="link-btn" id="signout">Sign out</button></div><div id="admin-body"><p class="muted">Loading…</p></div>`;
    root.querySelector("#signout").onclick = signOut;
    root.querySelectorAll("[data-tab]").forEach((b) => b.onclick = () => { tab = b.dataset.tab; show(); });
    show();
  }
  const when = (d) => new Date(d).toLocaleString();
  async function show() {
    root.querySelectorAll("[data-tab]").forEach((b) => b.classList.toggle("is-on", b.dataset.tab === tab));
    const body = root.querySelector("#admin-body");
    body.innerHTML = '<p class="muted">Loading…</p>';
    try { await VIEWS[tab](body); } catch (e) { body.innerHTML = `<p class="notice">${esc(e.message)}</p>`; }
  }

  const VIEWS = {
    async submissions(body) {
      const rows = await rest("submissions", `status=eq.${subFilter}&order=created_at.desc&limit=100`);
      body.innerHTML = `<div class="fchips admin-sub">${["pending", "approved", "published", "rejected"].map((s) =>
        `<button class="fchip ${s === subFilter ? "is-on" : ""}" data-sf="${s}">${s}</button>`).join("")}</div>
        ${rows.length ? "" : `<p class="muted">No ${subFilter} submissions.</p>`}
        ${rows.map((r) => `<form class="panel admin-item" data-id="${r.id}">
          <div class="admin-meta"><span class="badge">${esc(r.status)}</span> ${when(r.created_at)}${r.author_name ? ` · by ${esc(r.author_name)}` : ""}${r.author_url ? ` · <a href="${esc(r.author_url)}" target="_blank" rel="noopener nofollow">link</a>` : ""}${r.pr_url ? ` · <a href="${esc(r.pr_url)}" target="_blank" rel="noopener">PR</a>` : ""}</div>
          <label>Title<input name="title" value="${esc(r.title)}" maxlength="80"></label>
          <label>Description<textarea name="description" rows="2" maxlength="220">${esc(r.description)}</textarea></label>
          <div class="form-row"><label>Category<input name="category" value="${esc(r.category)}"></label>
            <label>Profession<input name="profession" value="${esc(r.profession || "")}"></label>
            <label>Time saved<input name="time_saved" value="${esc(r.time_saved || "")}"></label></div>
          <label>Prompt<textarea name="body" rows="10" class="mono">${esc(r.body)}</textarea></label>
          ${r.notes ? `<p class="muted"><strong>Notes from submitter:</strong> ${esc(r.notes)}</p>` : ""}
          <label>Moderator note <span class="muted">(reason for rejection, internal)</span><input name="moderator_note" value="${esc(r.moderator_note || "")}"></label>
          <div class="actions">${r.status === "published" ? "" : `
            <button class="btn btn-primary btn-sm" data-act="approved">✓ Approve</button>
            <button class="btn btn-ghost btn-sm" data-act="save">Save edits</button>
            <button class="btn btn-ghost btn-sm" data-act="rejected">✗ Reject</button>`}</div></form>`).join("")}`;
      body.querySelectorAll("[data-sf]").forEach((b) => b.onclick = () => { subFilter = b.dataset.sf; show(); });
      body.querySelectorAll(".admin-item").forEach((f) => f.addEventListener("click", async (ev) => {
        const b = ev.target.closest("[data-act]");
        if (!b) return;
        ev.preventDefault();
        const fieldsOut = {};
        for (const k of ["title", "description", "category", "profession", "time_saved", "body", "moderator_note"]) fieldsOut[k] = f[k].value.trim() || null;
        if (b.dataset.act !== "save") { fieldsOut.status = b.dataset.act; fieldsOut.reviewed_at = new Date().toISOString(); }
        try {
          await patch("submissions", f.dataset.id, fieldsOut);
          PA.toast(b.dataset.act === "approved" ? "Approved. It'll be included in the next GitHub pull request." : b.dataset.act === "rejected" ? "Rejected." : "Saved.");
          if (b.dataset.act !== "save") f.remove();
        } catch (e) { PA.toast(e.message); }
      }));
    },
    async reports(body) {
      const rows = await rest("reports", "status=eq.new&order=created_at.desc&limit=200");
      body.innerHTML = rows.length ? `<table class="admin-table"><thead><tr><th>When</th><th>Item</th><th>Issue</th><th>Details</th><th></th></tr></thead><tbody>
        ${rows.map((r) => `<tr><td>${when(r.created_at)}</td><td><a href="${PA.base}${r.kind === "workflow" ? "w" : "p"}/${r.slug}/" target="_blank">${esc(r.slug)}</a></td>
          <td><span class="badge">${esc(r.issue)}</span></td><td>${esc(r.message || "")}</td><td><button class="btn btn-ghost btn-sm" data-done="${r.id}">Done</button></td></tr>`).join("")}</tbody></table>`
        : '<p class="muted">No open reports. 🎉</p>';
      body.querySelectorAll("[data-done]").forEach((b) => b.onclick = async () => { await patch("reports", b.dataset.done, { status: "done" }); b.closest("tr").remove(); });
    },
    async requests(body) {
      const rows = await rest("requests", "status=in.(pending,open)&order=created_at.desc&limit=200");
      body.innerHTML = rows.length ? `<table class="admin-table"><thead><tr><th>When</th><th>Request</th><th>Status</th><th></th></tr></thead><tbody>
        ${rows.map((r) => `<tr><td>${when(r.created_at)}</td><td><strong>${esc(r.title)}</strong><br><small>${esc(r.details || "")}</small><br><small class="muted">${esc(r.profession || "")}</small></td>
          <td><span class="badge">${r.status}</span></td><td class="nowrap">${r.status === "pending"
            ? `<button class="btn btn-primary btn-sm" data-rs="open" data-id="${r.id}">Publish</button> <button class="btn btn-ghost btn-sm" data-rs="rejected" data-id="${r.id}">Reject</button>`
            : `<button class="btn btn-ghost btn-sm" data-rs="done" data-id="${r.id}">Mark added</button>`}</td></tr>`).join("")}</tbody></table>`
        : '<p class="muted">No pending or open requests.</p>';
      body.querySelectorAll("[data-rs]").forEach((b) => b.onclick = async () => { await patch("requests", b.dataset.id, { status: b.dataset.rs }); show(); });
    },
    async feedback(body) {
      const rows = await rest("feedback", "helpful=eq.false&order=created_at.desc&limit=200");
      body.innerHTML = rows.length ? `<table class="admin-table"><thead><tr><th>When</th><th>Item</th><th>Reasons</th><th>AI</th><th>Comment</th></tr></thead><tbody>
        ${rows.map((r) => `<tr><td>${when(r.created_at)}</td><td><a href="${PA.base}${r.kind === "workflow" ? "w" : "p"}/${r.slug}/" target="_blank">${esc(r.slug)}</a></td>
          <td>${r.reasons.map((x) => `<span class="badge">${esc(x)}</span>`).join(" ")}</td><td>${esc(r.model || "")}</td><td>${esc(r.comment || "")}</td></tr>`).join("")}</tbody></table>`
        : '<p class="muted">No negative feedback yet.</p>';
    },
    async site(body) {
      const rows = await rest("site_feedback", "status=eq.new&order=created_at.desc&limit=200");
      body.innerHTML = rows.length ? `<table class="admin-table"><thead><tr><th>When</th><th>Type</th><th>Message</th><th>Page</th><th></th></tr></thead><tbody>
        ${rows.map((r) => `<tr><td>${when(r.created_at)}</td><td><span class="badge">${esc(r.kind)}</span></td><td>${esc(r.message)}</td><td><small>${esc(r.page || "")}</small></td>
          <td><button class="btn btn-ghost btn-sm" data-done="${r.id}">Done</button></td></tr>`).join("")}</tbody></table>`
        : '<p class="muted">No new site feedback.</p>';
      body.querySelectorAll("[data-done]").forEach((b) => b.onclick = async () => { await patch("site_feedback", b.dataset.done, { status: "done" }); b.closest("tr").remove(); });
    },
    async stats(body) {
      const rows = await api("/rest/v1/rpc/get_stats", { method: "POST", body: {} });
      const tot = rows.reduce((a, r) => ({ views: a.views + r.views, uses: a.uses + r.copies + r.opens, up: a.up + r.helpful, down: a.down + r.not_helpful }), { views: 0, uses: 0, up: 0, down: 0 });
      const top = [...rows].sort((a, b) => b.copies + b.opens - (a.copies + a.opens)).slice(0, 25);
      const worst = rows.filter((r) => r.not_helpful >= 2).sort((a, b) => b.not_helpful / (b.helpful + b.not_helpful) - a.not_helpful / (a.helpful + a.not_helpful)).slice(0, 10);
      const link = (r) => `<a href="${PA.base}${r.kind === "workflow" ? "w" : "p"}/${r.slug}/" target="_blank">${esc(r.slug)}</a>`;
      body.innerHTML = `<div class="admin-kpis"><div><strong>${tot.views}</strong><span>views</span></div><div><strong>${tot.uses}</strong><span>copies + opens</span></div>
        <div><strong>${tot.up}</strong><span>👍</span></div><div><strong>${tot.down}</strong><span>👎</span></div></div>
        <h3>Most used</h3><table class="admin-table"><thead><tr><th>Item</th><th>Views</th><th>Copies</th><th>Opens</th><th>Last 7 days</th><th>👍/👎</th></tr></thead><tbody>
        ${top.map((r) => `<tr><td>${link(r)}</td><td>${r.views}</td><td>${r.copies}</td><td>${r.opens}</td><td>${r.uses_7d}</td><td>${r.helpful}/${r.not_helpful}</td></tr>`).join("")}</tbody></table>
        ${worst.length ? `<h3>Needs attention (most 👎)</h3><ul>${worst.map((r) => `<li>${link(r)}: ${r.not_helpful} 👎 / ${r.helpful} 👍</li>`).join("")}</ul>` : ""}`;
    },
  };

  if (session) dashboard(); else if (!hash.get("error_description")) loginView();
})();
