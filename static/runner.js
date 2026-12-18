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

  const fillBar = document.getElementById("fill-bar");
  const fillNext = document.getElementById("fill-next");
  // A plain-language hint beats showing the raw {{variable_name}} as placeholder text.
  const hint = (name) => {
    const n = human(name).toLowerCase();
    if (/code|snippet|diff|query|sql|stack_?trace|logs?$/i.test(name)) return `Paste the ${n} here…`;
    if (/url|link/i.test(name)) return "https://…";
    if (/date|deadline/i.test(name)) return "e.g. 15 March 2027";
    if (/^(number|count|num)_|_count$|length|words/i.test(name)) return "e.g. 5";
    return `Type or paste the ${n}…`;
  };
  for (const name of variables) {
    const label = document.createElement("label");
    label.textContent = human(name);
    const input = document.createElement("textarea");
    input.name = name;
    input.id = `var-${name}`;
    input.placeholder = hint(name);
    input.value = saved[name] || "";
    input.rows = /code|snippet|query|notes|draft|text/i.test(name) ? 6 : 2;
    input.addEventListener("input", update);
    label.appendChild(input);
    form.appendChild(label);
  }

  function compile() {
    return body.replace(VAR_RE, (m, name) => (values[name] ? values[name] : m));
  }

  const emptyVars = () => variables.filter((v) => !(values[v] && values[v].trim()));
  function focusVar(name) {
    const input = document.getElementById(`var-${name}`);
    if (!input) return;
    input.scrollIntoView({ behavior: "smooth", block: "center" });
    input.focus({ preventScroll: true });
  }

  function update() {
    if (form) for (const el of form.elements) values[el.name] = el.value;
    sessionStorage.setItem(storeKey, JSON.stringify(values));
    // Highlight filled values and unfilled placeholders in the preview.
    let html = "", last = 0;
    body.replace(VAR_RE, (m, name, idx) => {
      html += esc(body.slice(last, idx));
      html += values[name] ? `<mark data-var="${name}" title="Click to edit">${esc(values[name])}</mark>`
        : `<mark class="mark-empty" data-var="${name}" title="Click to fill in">${esc(m)}</mark>`;
      last = idx + m.length;
    });
    html += esc(body.slice(last));
    out.innerHTML = html;
    const empty = emptyVars(), filled = variables.length - empty.length;
    copyBtn.textContent = filled ? "Copy filled prompt" : "Copy prompt";
    if (fillBar) {
      fillBar.style.width = `${variables.length ? (filled / variables.length) * 100 : 100}%`;
      fillNext.textContent = empty.length ? `${filled} of ${variables.length} filled · Next blank →` : `All ${variables.length} filled ✓`;
      fillNext.disabled = !empty.length;
      fillNext.closest(".fill-progress").classList.toggle("is-done", !empty.length);
    }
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

  // Click a highlighted blank in the preview to jump to its field.
  out.addEventListener("click", (ev) => {
    const m = ev.target.closest("mark[data-var]");
    if (m) focusVar(m.dataset.var);
  });
  fillNext?.addEventListener("click", () => { const [next] = emptyVars(); if (next) focusVar(next); });

  copyBtn.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(compile());
      const empty = variables.filter((v) => !(values[v] && values[v].trim())).length;
      status.textContent = empty === variables.length ? "Copied!"
        : empty ? `Filled prompt copied. ${empty} field${empty === 1 ? " is" : "s are"} still empty.` : "Filled prompt copied!";
    } catch {
      status.textContent = "Copy failed — select the text manually.";
    }
    setTimeout(() => (status.textContent = ""), 3000);
  });

  update();
})();
