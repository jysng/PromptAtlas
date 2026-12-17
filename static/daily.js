// "Prompt of the day": picks pool[dayNumber % pool.length] for the visitor's local date, so
// everyone sees the same prompt on a given day and it changes at local midnight with no rebuild.
// If the visitor picked a role (home.js) and enough prompts suit it, the pick comes from those.
(() => {
  const root = document.getElementById("daily");
  const dataEl = document.getElementById("daily-data");
  if (!root || !dataEl) return;
  const all = JSON.parse(dataEl.textContent);
  if (!all.length) return;
  const base = window.SITE_BASE || "/";
  const PA = window.PA;
  const $ = (k) => root.querySelector(`[data-d="${k}"]`);
  const nextBtn = document.getElementById("daily-next");
  const todayBtn = document.getElementById("daily-today");
  const badge = root.querySelector(".daily-badge");

  const now = new Date();
  const dayNumber = Math.floor(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 86400000);
  let pool, todayIndex, current, role;

  function choosePool() {
    role = PA?.role() || "";
    const mine = role ? all.filter((d) => d.professions.includes(role)) : [];
    pool = mine.length >= 20 ? mine : all;
    if (pool === all) role = "";
    todayIndex = dayNumber % pool.length;
    current = todayIndex;
  }

  function render(i) {
    const d = pool[i];
    const href = `${base}p/${d.slug}/`;
    root.style.setProperty("--h", d.hue);
    $("icon").textContent = d.icon;
    $("category").textContent = d.category;
    $("link").textContent = d.title;
    $("link").href = href;
    $("cta").href = href;
    $("copy").dataset.copySlug = d.slug;
    $("save").dataset.saveSlug = d.slug;
    $("description").textContent = d.description;
    $("vars").textContent = d.vars ? `${d.vars} variable${d.vars === 1 ? "" : "s"} to fill in` : "Ready to use as-is";
    $("source").textContent = d.source;
    $("preview").textContent = d.preview;
    const isToday = i === todayIndex;
    root.classList.toggle("is-random", !isToday);
    badge.textContent = isToday ? (role ? `🌟 Today's pick for you` : "🌟 Prompt of the day") : "🎲 Random pick";
    todayBtn.hidden = isToday;
    PA?.refreshSaveButtons();
  }

  document.getElementById("daily-date").textContent =
    now.toLocaleDateString(undefined, { weekday: "long", month: "long", day: "numeric" });
  nextBtn.hidden = false;
  nextBtn.addEventListener("click", () => {
    let i;
    do { i = Math.floor(Math.random() * pool.length); } while (pool.length > 1 && i === current);
    current = i;
    render(i);
  });
  todayBtn.addEventListener("click", () => { current = todayIndex; render(todayIndex); });
  document.addEventListener("pa:role", () => { choosePool(); render(todayIndex); });
  choosePool();
  render(todayIndex);
})();
