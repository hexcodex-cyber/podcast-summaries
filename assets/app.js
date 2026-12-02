(async function () {
  const [eps, idx] = await Promise.all([
    fetch("episodes.json").then(r => r.json()),
    fetch("search-index.json").then(r => r.json()).catch(() => [])
  ]);
  const text = Object.fromEntries(idx.map(i => [i.folder, i.text.toLowerCase()]));
  const list = document.getElementById("list"), q = document.getElementById("q"),
        bar = document.getElementById("tags"), count = document.getElementById("count");
  const active = new Set();
  const allTags = [...new Set(eps.flatMap(e => e.tags))].sort((a, b) => a.localeCompare(b));
  const esc = s => s.replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
  allTags.forEach(t => {
    const b = document.createElement("button");
    b.className = "tag"; b.textContent = t;
    b.onclick = () => { active.has(t) ? active.delete(t) : active.add(t); b.classList.toggle("on"); render(); };
    bar.appendChild(b);
  });
  function render() {
    const terms = q.value.toLowerCase().split(/\s+/).filter(Boolean);
    const shown = eps.filter(e => {
      if ([...active].some(t => !e.tags.includes(t))) return false;
      const hay = (e.title + " " + e.show + " " + e.tags.join(" ") + " " + (text[e.folder] || "")).toLowerCase();
      return terms.every(t => hay.includes(t));
    });
    count.textContent = shown.length + " of " + eps.length + " episodes";
    list.innerHTML = shown.map(e => `<li><a class="title" href="${e.page}">${esc(e.title)}</a>
      <div class="meta">${esc(e.show)} &middot; ${e.published} &middot; ${esc(e.duration)}</div>
      <div>${e.tags.map(t => `<span class="tag">${esc(t)}</span>`).join("")}</div></li>`).join("");
  }
  q.addEventListener("input", render);
  render();
})();
