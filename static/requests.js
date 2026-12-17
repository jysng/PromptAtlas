// /requests/: public board of prompt requests with one upvote per browser, plus the request form.
(() => {
  const list = document.getElementById("req-list");
  const PA = window.PA, C = PA?.community;
  if (!list || !C) return;
  const esc = PA.esc;
  const countEl = document.getElementById("req-count");
  const voted = new Set(PA.store.get("req-votes", []));
  let rows = [];

  function render() {
    const open = rows.filter((r) => r.status === "open");
    countEl.textContent = open.length ? `${open.length} open request${open.length === 1 ? "" : "s"}` : "No open requests yet. Be the first to ask!";
    list.innerHTML = rows.map((r) => `<li class="req ${r.status === "done" ? "is-done" : ""}">
      <button type="button" class="vote" data-vote="${r.id}" aria-pressed="${voted.has(r.id)}" ${r.status !== "open" ? "disabled" : ""}
        aria-label="Upvote: ${esc(r.title)}"><span aria-hidden="true">▲</span><b>${r.votes}</b></button>
      <div><strong>${esc(r.title)}</strong>${r.status === "done" ? ' <span class="badge">✓ Added</span>' : ""}
        ${r.details ? `<p>${esc(r.details)}</p>` : ""}
        <small class="muted">${r.profession ? esc(r.profession) + " · " : ""}${new Date(r.created_at).toLocaleDateString()}</small></div></li>`).join("");
  }
  function load() {
    C.rpc("list_requests").then((data) => { rows = data; render(); })
      .catch(() => { countEl.textContent = "Couldn't load requests right now."; });
  }
  list.addEventListener("click", async (ev) => {
    const b = ev.target.closest("[data-vote]");
    if (!b || voted.has(b.dataset.vote)) return;
    const id = b.dataset.vote;
    voted.add(id);
    PA.store.set("req-votes", [...voted]);
    const r = rows.find((x) => x.id === id);
    r.votes += 1;
    render();
    try { await C.insert("request_votes", { request_id: id }); }
    catch (e) {
      if (e.message === "duplicate") return;
      voted.delete(id); r.votes -= 1; PA.store.set("req-votes", [...voted]); render();
      PA.toast(C.friendly(e));
    }
  });

  const form = document.getElementById("request-form");
  const status = document.getElementById("request-status");
  form.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    if (form.website.value) return;
    const title = form.title.value.trim();
    if (title.length < 8) { status.textContent = "Please describe what you need (8+ characters)."; return; }
    const btn = form.querySelector("[type=submit]");
    btn.disabled = true;
    status.textContent = "Sending…";
    try {
      await C.insert("requests", { title, details: form.details.value.trim() || null, profession: form.profession.value || null });
      form.reset();
      status.textContent = "";
      PA.toast("Thanks! Your request will appear here after a quick review.");
    } catch (e) {
      status.textContent = C.friendly(e);
    } finally {
      btn.disabled = false;
    }
  });
  load();
})();
