// Workflow runner: shared inputs filled once, then each step compiled with those inputs plus the
// pasted answer from the previous step ({{previous_output}}). Progress and inputs persist per tab.
(() => {
  const dataEl = document.getElementById("workflow-data");
  if (!dataEl) return;
  const PA = window.PA;
  const { slug, variables, steps } = JSON.parse(dataEl.textContent);
  const VAR_RE = /\{\{\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\}\}/g;
  const PREV = "previous_output";
  const key = `workflow:${slug}`;
  const state = Object.assign({ values: {}, prev: {}, done: {} }, JSON.parse(sessionStorage.getItem(key) || "{}"));
  const save = () => sessionStorage.setItem(key, JSON.stringify(state));
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const human = (v) => v.replace(/_/g, " ").replace(/^\w/, (c) => c.toUpperCase());
  const form = document.getElementById("wf-form");
  const q = (sel) => document.querySelector(sel);

  // ---------- inputs ----------
  if (!variables.length) form.innerHTML = '<p class="muted">No shared inputs. Start with step 1.</p>';
  for (const name of variables) {
    const label = document.createElement("label");
    label.textContent = human(name);
    const input = document.createElement("textarea");
    input.name = name;
    input.placeholder = `{{${name}}}`;
    input.rows = /notes|text|transcript|draft|data|details|context|description|content/i.test(name) ? 4 : 2;
    input.value = state.values[name] || "";
    input.addEventListener("input", () => { state.values[name] = input.value; save(); renderAll(); });
    label.appendChild(input);
    form.appendChild(label);
  }
  document.querySelectorAll("textarea[data-prev]").forEach((ta) => {
    ta.value = state.prev[ta.dataset.prev] || "";
    ta.addEventListener("input", () => { state.prev[ta.dataset.prev] = ta.value; save(); renderAll(); });
  });

  // ---------- compile ----------
  function compile(i) {
    return steps[i].body.replace(VAR_RE, (m, name) => {
      if (name === PREV) return state.prev[i - 1] || m;
      return state.values[name] || m;
    });
  }
  function render(i) {
    const body = steps[i].body;
    let html = "", last = 0;
    body.replace(VAR_RE, (m, name, idx) => {
      html += esc(body.slice(last, idx));
      const val = name === PREV ? state.prev[i - 1] : state.values[name];
      if (val) {
        const shown = name === PREV && val.length > 400 ? val.slice(0, 400) + ` … (+${(val.length - 400).toLocaleString()} chars)` : val;
        html += `<mark>${esc(shown)}</mark>`;
      } else {
        html += `<mark class="${name === PREV ? "mark-prev" : ""}" title="Not filled in">${esc(name === PREV ? `{{answer from step ${i}}}` : m)}</mark>`;
      }
      last = idx + m.length;
    });
    q(`[data-out="${i}"]`).innerHTML = html + esc(body.slice(last));
    const enc = encodeURIComponent(compile(i));
    const tooLong = enc.length > 12000;
    const claude = q(`[data-claude="${i}"]`), chatgpt = q(`[data-chatgpt="${i}"]`);
    claude.hidden = chatgpt.hidden = tooLong;
    claude.href = `https://claude.ai/new?q=${enc}`;
    chatgpt.href = `https://chatgpt.com/?q=${enc}`;
  }
  function renderProgress() {
    const n = steps.filter((_, i) => state.done[i]).length;
    q("#wf-bar").style.width = `${(n / steps.length) * 100}%`;
    q("#wf-progress-text").textContent = n === steps.length ? `All ${n} steps done 🎉` : `${n} of ${steps.length} steps done`;
    document.querySelectorAll(".wf-step").forEach((el) => el.classList.toggle("is-done", !!state.done[el.dataset.step]));
    document.querySelectorAll(".wf-outline li").forEach((li, i) => li.classList.toggle("is-done", !!state.done[i]));
  }
  function renderAll() { steps.forEach((_, i) => render(i)); renderProgress(); }

  // ---------- actions ----------
  document.addEventListener("click", async (ev) => {
    const b = ev.target.closest("[data-copy-step]");
    if (!b) return;
    const i = +b.dataset.copyStep;
    const missing = variables.filter((v) => steps[i].body.includes(v) && !state.values[v]);
    try {
      await navigator.clipboard.writeText(compile(i));
      const needsPrev = i > 0 && steps[i].body.includes(PREV) && !state.prev[i - 1];
      PA?.toast(needsPrev ? `Copied. Tip: paste step ${i}'s answer above first so this step has context.`
        : missing.length ? `Copied. ${missing.length} input${missing.length === 1 ? " is" : "s are"} still empty.` : `Step ${i + 1} copied. Paste it into your AI assistant.`);
    } catch {
      PA?.toast("Couldn't copy. Select the text manually.");
    }
  });
  document.querySelectorAll("[data-done]").forEach((cb) => {
    cb.checked = !!state.done[cb.dataset.done];
    cb.addEventListener("change", () => {
      state.done[cb.dataset.done] = cb.checked;
      save();
      renderProgress();
      const next = document.getElementById(`step-${+cb.dataset.done + 2}`);
      if (cb.checked && next) next.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });
  // Pasting an answer marks the previous step as done.
  document.querySelectorAll("textarea[data-prev]").forEach((ta) => ta.addEventListener("change", () => {
    if (ta.value.trim() && !state.done[ta.dataset.prev]) {
      state.done[ta.dataset.prev] = true;
      const cb = q(`[data-done="${ta.dataset.prev}"]`);
      if (cb) cb.checked = true;
      save();
      renderProgress();
    }
  }));

  renderAll();
})();
