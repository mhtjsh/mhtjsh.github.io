/* Links to sections. Every element marked data-ref can be linked to: its heading
   gets a # that copies the link, the address follows the part being read, and a
   link to something folded away opens it first. */
(() => {
  const refs = [...document.querySelectorAll("[data-ref][id]")];
  if (!refs.length) return;
  const line = 140;                 // px from the top: below the sticky bar
  let current = "", held = null, timer = 0;

  for (const part of refs) {
    const heading = part.querySelector("summary, h1, h2, h3, .exp-org");
    if (!heading || heading.querySelector(".ref")) continue;
    const link = document.createElement("a");
    link.className = "ref";
    link.href = `#${part.id}`;
    link.textContent = "#";
    link.setAttribute("aria-label", "Copy a link to this section");
    link.addEventListener("click", (e) => {
      e.stopPropagation();
      navigator.clipboard?.writeText(link.href).then(() => {
        link.textContent = "Link copied";
        setTimeout(() => { link.textContent = "#"; }, 1400);
      }, () => { /* the address bar still has the link */ });
    });
    heading.insertBefore(link, heading.querySelector(".project-subtitle"));
  }

  // the bar at the top shows the section, and keeps it in view
  const bar = [...document.querySelectorAll("nav .navlinks a[href^='#']")];
  function mark(id) {
    if (!bar.length) return;
    const part = document.getElementById(id), names = bar.map((a) => a.hash.slice(1));
    const own = part && [part, part.closest("section[id]")].find((x) => x && names.includes(x.id));
    bar.forEach((a) => {
      const on = !!own && a.hash === `#${own.id}`;
      if (on && !a.hasAttribute("aria-current")) {
        const box = a.parentElement;
        box.scrollTo({ left: a.offsetLeft - box.offsetLeft - box.clientWidth / 2 + a.offsetWidth / 2 });
      }
      if (on) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current");
    });
  }

  function read() {
    // after following a link, keep its address until the reader scrolls on
    if (held !== null) {
      if (held < 0) { held = scrollY; return; }
      if (Math.abs(scrollY - held) < 40) return;
      held = null;
    }
    const end = scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
    const seen = refs.filter((r) => r.getClientRects().length && r.getBoundingClientRect().top <= line);
    let part = end ? refs.at(-1) : seen.at(-1);
    // of parts that stand side by side, take the first
    const top = part && part.getBoundingClientRect().top;
    if (part && !end) part = seen.find((r) => r.parentElement === part.parentElement && Math.abs(r.getBoundingClientRect().top - top) < 4) || part;
    const id = scrollY < 80 || !part ? "" : part.id;
    if (id === current) return;
    current = id;
    mark(id);
    history.replaceState(history.state, "", id ? `#${id}` : location.pathname + location.search);
  }

  // open whatever hides the target, then go to it
  function go(jump) {
    const part = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (!part) return;
    current = part.id;
    held = -1;
    for (let d = part.closest("details"); d; d = d.parentElement.closest("details")) d.open = true;
    const folded = part.closest(".folded");
    if (folded) document.querySelector(`[aria-controls="${folded.id}"]`)?.click();
    mark(part.id);
    part.scrollIntoView(jump ? { behavior: "instant" } : undefined);
  }

  addEventListener("hashchange", () => go(false));
  addEventListener("scroll", () => { clearTimeout(timer); timer = setTimeout(read, 120); }, { passive: true });
  if (location.hash) {
    go(true);
    // charts and pictures above the target change its place while they load
    const from = () => { if (held !== null && (held < 0 || Math.abs(scrollY - held) < 40)) go(true); };
    addEventListener("load", () => { from(); setTimeout(from, 700); });
  }
})();
