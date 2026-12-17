// /submit/: community prompt submission with the same house-style checks as scripts/validate.py,
// a sensitive-data warning, and a local draft. Rows land in Supabase `submissions` as "pending".
(() => {
  const form = document.getElementById("submit-form");
  const PA = window.PA, C = PA?.community;
  if (!form || !C) return;
  const checksEl = document.getElementById("submit-checks");
  const varsEl = document.getElementById("submit-vars");
  const status = document.getElementById("submit-status");
  const btn = document.getElementById("submit-btn");
  const VAR_RE = /\{\{\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\}\}/g;
  const DRAFT = "submit-draft";
  const fields = ["title", "description", "category", "profession", "time_saved", "body", "author_name", "author_url", "notes"];

  const draft = PA.store.get(DRAFT, {});
  for (const f of fields) if (draft[f]) form[f].value = draft[f];

  function checks() {
    const t = form.title.value.trim(), d = form.description.value.trim(), b = form.body.value.trim();
    const vars = [...new Set([...b.matchAll(VAR_RE)].map((m) => m[1]))];
    const norm = (s) => s.toLowerCase().replace(/\W/g, "");
    const list = [
      // [ok, label, blocking]
      [t.length >= 5 && t.length <= 80, "Title is 5–80 characters", true],
      [/^[A-Z0-9]/.test(t), "Title starts with a capital letter", true],
      [!(t.length > 6 && t === t.toUpperCase()), "Title isn't ALL CAPS", true],
      [!/^(act|acting)\s+as\b|^you are\b|^i want you/i.test(t), "Title names the task, not “Act as…”", true],
      [!/[_*#>`]|[\u{1F000}-\u{1FAFF}☀-➿]/u.test(t), "Title has no emoji or Markdown", true],
      [d.length >= 25 && d.length <= 220, "Description is 25–220 characters", true],
      [/^[A-Z0-9]/.test(d) && /[.!?)"”]$/.test(d), "Description is a sentence (capital start, ends with punctuation)", true],
      [!/^(act|acting)\s+as\b|^you\b|^i want you/i.test(d), "Description is third person (“Turns…”, “Reviews…”)", true],
      [!/\{\{|https?:\/\/|`|\*\*|<[a-z/]/i.test(d), "Description is plain text", true],
      [!d || norm(d) !== norm(t), "Description says more than the title", true],
      [!!form.category.value, "Category chosen", true],
      [b.length >= 50, "Prompt is at least 50 characters", true],
      [vars.length > 0, "Uses at least one {{variable}} for user input", false],
      [/output|format|return|produce|respond with/i.test(b), "Says what the output should look like", false],
      [!/[\w.+-]+@[\w-]+\.[\w.]+|\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b|\b\d{3}-\d{2}-\d{4}\b/.test(b + " " + d), "No emails, phone or ID numbers (keep data out)", false],
    ];
    return { list, vars };
  }

  function render() {
    const { list, vars } = checks();
    checksEl.innerHTML = list.map(([ok, label, block]) =>
      `<li class="${ok ? "ok" : block ? "bad" : "warn"}">${ok ? "✓" : block ? "✗" : "!"} ${PA.esc(label)}</li>`).join("");
    varsEl.innerHTML = vars.length ? vars.map((v) => `<span class="chip">{{${PA.esc(v)}}}</span>`).join("") : '<span class="muted">None yet</span>';
    const blocking = list.filter(([ok, , block]) => !ok && block).length;
    btn.disabled = blocking > 0;
    btn.title = blocking ? `Fix ${blocking} check${blocking === 1 ? "" : "s"} first` : "";
    const d = {};
    for (const f of fields) d[f] = form[f].value;
    PA.store.set(DRAFT, d);
  }
  form.addEventListener("input", render);
  form.addEventListener("change", render);
  render();

  form.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    if (form.website.value) return; // honeypot
    const { list } = checks();
    if (list.some(([ok, , block]) => !ok && block)) { status.textContent = "Fix the checks marked ✗ first."; return; }
    const url = form.author_url.value.trim();
    if (url && !/^https:\/\//.test(url)) { status.textContent = "Links must start with https://"; return; }
    const id = crypto.randomUUID();
    const row = {
      id,
      title: form.title.value.trim(), description: form.description.value.trim(), category: form.category.value,
      profession: form.profession.value || null, time_saved: form.time_saved.value || null,
      body: form.body.value.trim(), author_name: form.author_name.value.trim() || null,
      author_url: url || null, notes: form.notes.value.trim() || null,
    };
    btn.disabled = true;
    status.textContent = "Sending…";
    try {
      await C.insert("submissions", row);
      localStorage.removeItem(DRAFT);
      form.outerHTML = `<div class="panel submit-done">
        <div class="empty-icon">🎉</div><h2>Thanks! Your prompt is in the review queue.</h2>
        <p>A moderator checks every submission. Once approved, it's added to the library${row.author_name ? ` with credit to <strong>${PA.esc(row.author_name)}</strong>` : ""}.</p>
        <p class="muted">Reference: <code>${id.slice(0, 8)}</code></p>
        <div class="actions"><a class="btn btn-primary" href="${PA.base}submit/">Submit another</a><a class="btn btn-ghost" href="${PA.base}">Back to the library</a></div></div>`;
    } catch (e) {
      btn.disabled = false;
      status.textContent = C.friendly(e);
    }
  });
})();
