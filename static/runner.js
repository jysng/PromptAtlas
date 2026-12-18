// Interactive prompt runner: turns {{variables}} into inputs and compiles the prompt live.
(() => {
  const dataEl = document.getElementById("prompt-data");
  if (!dataEl) return;
  const { body, variables } = JSON.parse(dataEl.textContent);
  const form = document.getElementById("runner-form");
  const out = document.getElementById("runner-output");
  const copyBtn = document.getElementById("copy-btn");
  const status = document.getElementById("copy-status");
  const claude = document.getElementById("open-claude");
  const chatgpt = document.getElementById("open-chatgpt");
  const VAR_RE = /\{\{\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\}\}/g;
  const storeKey = `prompt-vars:${location.pathname}`;
  const saved = JSON.parse(sessionStorage.getItem(storeKey) || "{}");
  const values = {};

  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const human = (v) => v.replace(/_/g, " ").replace(/^\w/, (c) => c.toUpperCase());

  if (!variables.length) {
    form.innerHTML = '<p class="muted">This prompt has no variables — copy it as is.</p>';
  }
  for (const name of variables) {
    const label = document.createElement("label");
    label.textContent = human(name);
    const input = document.createElement("textarea");
    input.name = name;
    input.placeholder = `{{${name}}}`;
    input.value = saved[name] || "";
    input.rows = /code|snippet|query|notes|draft|text/i.test(name) ? 6 : 2;
    input.addEventListener("input", update);
    label.appendChild(input);
    form.appendChild(label);
  }

  function compile() {
    return body.replace(VAR_RE, (m, name) => (values[name] ? values[name] : m));
  }

  function update() {
    for (const el of form.elements) values[el.name] = el.value;
    sessionStorage.setItem(storeKey, JSON.stringify(values));
    // Highlight filled values and unfilled placeholders in the preview.
    let html = "", last = 0;
    body.replace(VAR_RE, (m, name, idx) => {
      html += esc(body.slice(last, idx));
      html += values[name] ? `<mark>${esc(values[name])}</mark>` : `<mark title="Not filled in">${esc(m)}</mark>`;
      last = idx + m.length;
    });
    html += esc(body.slice(last));
    out.innerHTML = html;
    const filled = variables.filter((v) => values[v] && values[v].trim()).length;
    copyBtn.textContent = filled ? "Copy filled prompt" : "Copy prompt";
    const q = encodeURIComponent(compile());
    // Very long prompts exceed practical URL limits; fall back to copy-only.
    const tooLong = q.length > 12000;
    for (const a of [claude, chatgpt]) {
      a.hidden = tooLong;
    }
    if (tooLong) status.textContent = "Prompt is too long to open via link. Copy it instead.";
    claude.href = `https://claude.ai/new?q=${q}`;
    chatgpt.href = `https://chatgpt.com/?q=${q}`;
  }

  copyBtn.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(compile());
      const empty = variables.filter((v) => !(values[v] && values[v].trim())).length;
      status.textContent = empty === variables.length ? "Copied!"
        : empty ? `Filled prompt copied. ${empty} field${empty === 1 ? " is" : "s are"} still empty.` : "Filled prompt copied!";
    } catch {
      status.textContent = "Copy failed — select the text manually.";
    }
    setTimeout(() => (status.textContent = ""), 2000);
  });

  update();
})();
