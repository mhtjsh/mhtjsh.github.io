{
  const $ = (id) => document.getElementById(id);
  const TASKS = [["igsm", "Derivations"], ["tinystories", "Stories"], ["xsum", "Summaries"]];
  const MODELS = { igsm: 35, tinystories: 31, xsum: 31 };
  const escape = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
  const number = (x) => Math.round(x).toLocaleString("en-US");

  /* a row of buttons of which one is pressed */
  function tabs(id, options, start, onPick) {
    const box = $(id);
    const pick = (key) => {
      box.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", b.dataset.key === String(key)));
      onPick(key);
    };
    box.innerHTML = options.map(([key, name]) => `<button type="button" data-key="${key}">${name}</button>`).join("");
    box.onclick = (e) => { const b = e.target.closest("button"); if (b) pick(b.dataset.key); };
    pick(start);
  }

  /* ---------- change one step ---------- */
  function editor(examples) {
    let current = 0, step = 1, value = null;
    const shade = (code) => 0.25 + 0.75 * (code / 999);

    function draw() {
      const ex = examples[current], edited = value !== null;
      $("edit-prompt").textContent = ex.prompt;
      $("edit-gist").innerHTML = ex.gistcode.map((c) => `<i style="opacity:${shade(c)}"></i>`).join("");
      $("edit-steps").innerHTML = ex.steps.map((original, i) => {
        const here = edited && i === step, text = here ? ex.edits[i][value] : original;
        const codes = here ? ex.codes[i][value] : ex.trace[i];
        const chips = codes.map((c, k) => `<i class="${here && c !== ex.trace[i][k] ? "new" : ""}" style="opacity:${shade(c)}"></i>`).join("");
        const shown = escape(text).replace(/(\d+)\.$/, "<mark>$1</mark>.");
        return `<div class="step ${here ? "edited" : ""}" style="--c:var(--s${i})">
          <div class="meta"><b>Step ${i + 1}</b><span class="chips" aria-hidden="true">${chips}</span><span>${here ? "code replaced" : edited ? "same code, same text" : "trace code"}</span></div>
          <div class="value" role="group" aria-label="Value of step ${i + 1}"><button type="button" data-step="${i}" data-by="-1" aria-label="Lower value">−</button><output>${here ? value : ex.values[i]}</output><button type="button" data-step="${i}" data-by="1" aria-label="Higher value">+</button></div>
          <div class="text">${shown}</div></div>`;
      }).join("");
      $("edit-outcome").textContent = edited ? outcome(ex) : "Use the − and + buttons beside a step.";
    }

    function outcome(ex) {
      const wrote = Number((ex.edits[step][value].match(/= (\d+)\.$/) || [])[1]);
      const n = step + 1;
      if (value === ex.values[step]) return `That is the original value of step ${n}, so its code did not change.`;
      if (wrote !== value) return `Step ${n} was asked for ${value} and wrote ${Number.isNaN(wrote) ? "no value" : wrote}: one of the edits a step does not follow.`;
      const letter = (ex.steps[step].match(/ as (\w);/) || [])[1];
      const reader = ex.steps.findIndex((s, i) => i > step && new RegExp(`= [^=]*\\b${letter}\\b`).test(s));
      return `Step ${n} now writes ${value}. ` + (reader < 0 ? "Every other step is unchanged." :
        `Step ${reader + 1} uses it but keeps its old result: its own code records that result, not the computation.`);
    }

    $("edit-steps").onclick = (e) => {
      const b = e.target.closest("button");
      if (!b) return;
      const i = Number(b.dataset.step), from = value !== null && i === step ? value : examples[current].values[i];
      step = i;
      value = (from + Number(b.dataset.by) + 23) % 23;
      draw();
      $("edit-steps").querySelector(`button[data-step="${i}"][data-by="${b.dataset.by}"]`).focus();
    };
    tabs("edit-examples", examples.map((_, i) => [i, `Answer ${i + 1}`]), 1, (key) => { current = Number(key); step = 1; value = null; draw(); });
    value = 4;
    draw();
  }

  /* ---------- bits against score ---------- */
  const LATENTS = [
    ["disc", "DiSC", "--disc", ""], ["ncm", "NCM", "--ncm", ""], ["cola", "Cola-DLM, released", "--cola", ""], ["sonar", "SONAR", "--sonar", ""],
    ["step", "VAE per step", "--disc", "5 4"], ["token", "VAE per token", "--cola", "5 4"],
  ];
  const SCORE = { igsm: "solution accuracy, %", tinystories: "constraint accuracy, %", xsum: "ROUGE-L" };
  const tip = document.body.appendChild(Object.assign(document.createElement("div"), { className: "tip", hidden: true }));

  function rateChart(results) {
    let task = "igsm";
    const svg = $("rate-chart");

    function draw() {
      const W = svg.clientWidth, H = 370, left = 40, right = W < 560 ? 12 : 128, top = 14, bottom = 46;
      const data = results.rate[task], points = LATENTS.flatMap(([k]) => data[k]).filter((p) => p[1] > 0.5);
      const low = Math.log10(Math.min(...points.map((p) => p[0])) * 0.85), high = Math.log10(Math.min(40000, Math.max(...points.map((p) => p[0]))) * 1.08);
      const x = (bits) => left + (Math.log10(bits) - low) / (high - low) * (W - left - right), y = (s) => top + (1 - s / 100) * (H - top - bottom);
      const [bits, target] = data.target;
      let out = [0, 25, 50, 75, 100].map((s) => `<line x1="${left}" x2="${W - right}" y1="${y(s)}" y2="${y(s)}" stroke="var(--line)"/><text x="${left - 8}" y="${y(s) + 4}" text-anchor="end">${s}</text>`).join("");
      for (const t of [100, 300, 1000, 3000, 10000, 30000]) if (Math.log10(t) > low && Math.log10(t) < high) out += `<text x="${x(t)}" y="${H - bottom + 20}" text-anchor="middle">${t.toLocaleString("en-US")}</text>`;
      out += `<text x="${(left + W - right) / 2}" y="${H - 6}" text-anchor="middle">${W < 560 ? "entropy-coded bits (log); up and left is better" : "entropy-coded bits per answer (log scale); up and to the left is better"}</text>`;
      out += `<line x1="${left}" x2="${W - right}" y1="${y(target)}" y2="${y(target)}" stroke="var(--muted)" stroke-dasharray="2 4"/>`;
      const ends = [];
      for (const [key, name, colour, dash] of [...LATENTS].reverse()) {
        const line = data[key].filter((p) => Math.log10(p[0]) >= low && Math.log10(p[0]) <= high);
        out += `<path d="M${line.map((p) => `${x(p[0]).toFixed(1)} ${y(p[1]).toFixed(1)}`).join("L")}" fill="none" stroke="var(${colour})" stroke-width="${key === "disc" ? 3 : 2}" stroke-dasharray="${dash}" stroke-linejoin="round"/>`;
        out += line.map((p) => `<circle cx="${x(p[0])}" cy="${y(p[1])}" r="${key === "disc" ? 5 : 4}" fill="${dash ? "var(--bg)" : `var(${colour})`}" stroke="${dash ? `var(${colour})` : "var(--bg)"}" stroke-width="2"/><circle cx="${x(p[0])}" cy="${y(p[1])}" r="13" fill="transparent" data-tip="${name}: ${p[1].toFixed(1)} at ${number(p[0])} bits"/>`).join("");
        ends.push([key, name, colour, dash]);
      }
      out += `<circle cx="${x(bits)}" cy="${y(target)}" r="9" fill="none" stroke="var(--disc)" stroke-width="2" pointer-events="none"/>`;
      svg.innerHTML = out + (W < 560 ? "" : legend(W - right + 16, 40));
      svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
      small.innerHTML = W < 560 ? LATENTS.map(([, name, colour, dash]) => key(name, colour, dash)).join("") : "";
    }
    const legend = (x, y) => LATENTS.map(([, name, colour, dash], i) => `<line x1="${x}" x2="${x + 18}" y1="${y + i * 40 - 4}" y2="${y + i * 40 - 4}" stroke="var(${colour})" stroke-width="3" stroke-dasharray="${dash}"/><text class="name" x="${x}" y="${y + i * 40 + 13}">${name.replace(", released", "")}</text>`).join("");
    const key = (name, colour, dash) => `<span style="display:inline-flex;align-items:center;gap:7px;margin-right:14px;font-size:14px"><svg width="20" height="4" style="width:20px;height:4px"><line x2="20" y1="2" y2="2" stroke="var(${colour})" stroke-width="3" stroke-dasharray="${dash}"/></svg>${name}</span>`;
    const small = svg.insertAdjacentElement("afterend", document.createElement("div"));

    function table() {
      const rows = LATENTS.flatMap(([k, name]) => results.rate[task][k].map((p) => `<tr><td>${name}</td><td class="n">${number(p[0])}</td><td class="n">${p[1].toFixed(1)}</td></tr>`));
      if ($("rate-table")) $("rate-table").innerHTML = `<table><thead><tr><th>Latent</th><th class="n">Bits</th><th class="n">${SCORE[task]}</th></tr></thead><tbody>${rows.join("")}</tbody></table>`;
      const ratio = results.reach[task].ncm, name = { igsm: "derivations", tinystories: "stories", xsum: "summaries" }[task];
      $("rate-big").innerHTML = `${ratio.toFixed(ratio < 2 ? 2 : 1)}×<small>the bits NCM's position codes need to reach our score on ${name} (${number(results.rate[task].target[0])} bits, score ${results.rate[task].target[1].toFixed(1)})</small>`;
    }
    svg.onpointermove = (e) => {
      const text = e.target.dataset?.tip;
      tip.hidden = !text;
      if (text) { tip.textContent = text; tip.style.left = `${Math.min(e.clientX + 14, innerWidth - 230)}px`; tip.style.top = `${e.clientY + 14}px`; }
    };
    svg.onpointerleave = () => { tip.hidden = true; };
    const sizes = new ResizeObserver(() => draw());
    sizes.observe(svg);
    tabs("rate-tabs", TASKS, task, (t) => { task = t; draw(); table(); });
  }

  const bar = (name, value, note, colour, us, max = 100) => `<div class="row ${us ? "us" : ""}" style="--c:var(${colour})"><span>${name}</span><span class="bar"><i style="width:${100 * value / max}%"></i></span><span>${value.toFixed(1)} <em>${note}</em></span></div>`;

  function controls(results) {
    const names = [["steps", "Step regions"], ["shuffled", "Random segments"], ["overlap", "Overlapping chunks"], ["told", "Told boundaries"], ["chunks", "Position chunks"]];
    tabs("control-tabs", [1, 2, 4, 8].map((k) => [k, k === 1 ? "1 slot" : `${k} slots`]), 4, (k) => {
      $("control-bars").innerHTML = names.map(([key, name]) => {
        const [solved, malformed] = results.controls[key][k];
        return bar(name, solved, `${malformed.toFixed(0)}% malformed`, key === "steps" ? "--disc" : "--ncm", key === "steps", 60);
      }).join("");
    });
  }

  function swaps(results) {
    tabs("swap-tabs", TASKS.slice(1), "tinystories", (task) => {
      const d = results.edits[task], unit = task === "xsum" ? "clause" : "sentence";
      const rows = (i) => bar("DiSC, its trace code", d.disc[i], i ? "" : "by design", "--disc", true) + bar(`NCM, codes inside the ${unit}`, d.inside[i], "", "--ncm") + bar("NCM, every overlapping code", d.overlap[i], "", "--ncm");
      $("swap-bars").innerHTML = `<div class="group">Other ${unit}s unchanged, %</div>${rows(0)}<div class="group">Edited ${unit} follows the new code, %</div>${rows(1)}`;
      $("swap-note").textContent = `One ${unit}'s codes replaced by those of another answer, ${d.pairs} pairs. It follows when the new text is closer to the other answer's than to its own, for NCM at the replaced positions. NCM is read at the level nearest our bits.`;
    });
  }

  function prompts(results) {
    tabs("prompt-tabs", TASKS, "igsm", (task) => {
      const rows = results.prompt[task], mean = (v) => v.reduce((a, b) => a + b) / v.length, max = task === "xsum" ? 30 : 100;
      $("prompt-bars").innerHTML = rows.map(([name, scores, calls]) => {
        const us = name.startsWith("DiSC");
        return bar(escape(name), mean(scores), calls ? `${Math.round(calls)} calls` : "no model", us ? "--disc" : "--muted", us, max);
      }).join("");
    });
  }

  function discussion() {
    const rows = (id, data, max, unit) => { $(id).innerHTML = data.map(([name, v, us]) => bar(name, v, unit, us ? "--disc" : "--muted", us, max)).join(""); };
    rows("plan-bits", [["DiSC, its planners", 163, true], ["Masked diffusion", 45.2], ["GPT", 38.8]], 170, "bits");
    rows("dependent-bars", [["GPT", 97.9], ["Autoregressive, our decoder", 94.3], ["Masked diffusion", 28.3], ["Our decoder, no codes", 21.3], ["DiSC", 11.8, true]], 100, "");
  }

  /* ---------- the same answer at every depth ---------- */
  function reader(depth) {
    let task = "tinystories", example = 0;
    const slider = $("depth-slider");
    const words = (s) => s.split(/(\s+)/);

    /* words of `text` that are not on a longest common subsequence with `reference` */
    function marked(text, reference) {
      const a = words(text), b = words(reference).filter((w) => w.trim()), n = a.length, m = b.length;
      const best = Array.from({ length: n + 1 }, () => new Uint16Array(m + 1));
      for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) best[i][j] = a[i] === b[j] ? best[i + 1][j + 1] + 1 : Math.max(best[i + 1][j], best[i][j + 1]);
      let j = 0;
      return a.map((w, i) => {
        if (!w.trim()) return w;
        while (j < m && a[i] !== b[j] && best[i][j + 1] >= best[i + 1][j] && best[i][j + 1] === best[i][j]) j++;
        if (j < m && a[i] === b[j] && best[i][j] === best[i + 1][j + 1] + 1) { j++; return escape(w); }
        return `<mark>${escape(w)}</mark>`;
      }).join("");
    }

    function draw() {
      const ex = depth[task][example], k = Number(slider.value);
      $("depth-value").textContent = `${ex.depths[k] || "none, the gist code alone"}: ${number(ex.bits[k])} bits`;
      $("depth-text").innerHTML = marked(ex.texts[k], ex.reference);
      $("depth-reference").textContent = ex.reference;
    }
    slider.oninput = draw;
    tabs("depth-tasks", TASKS, task, (t) => {
      task = t;
      tabs("depth-examples", depth[t].map((_, i) => [i, `Answer ${i + 1}`]), t === "tinystories" ? 2 : 0, (i) => { example = Number(i); draw(); });
    });
  }

  /* ---------- light and dark theme; the device's choice until the reader picks one ---------- */
  {
    const root = document.documentElement, button = $("theme-toggle"), system = matchMedia("(prefers-color-scheme: dark)");
    const dark = () => (root.dataset.theme ? root.dataset.theme === "dark" : system.matches);
    const show = () => {
      root.classList.toggle("is-dark", dark());
      button.setAttribute("aria-label", dark() ? "Switch to light theme" : "Switch to dark theme");
    };
    button.onclick = () => {
      root.dataset.theme = dark() ? "light" : "dark";
      try { localStorage.setItem("theme", root.dataset.theme); } catch (e) { /* private mode: the choice lasts for this visit */ }
      show();
    };
    system.addEventListener("change", show);
    show();
  }

  /* ---------- the afterword opens on request ---------- */
  {
    const text = $("afterword-text"), toggle = $("afterword-toggle");
    const set = (open) => {
      text.classList.toggle("folded", !open);
      toggle.setAttribute("aria-expanded", open);
      toggle.textContent = open ? "Show less" : "Read the full afterword";
    };
    toggle.hidden = false;
    set(false);
    toggle.onclick = () => {
      const open = toggle.getAttribute("aria-expanded") !== "true";
      set(open);
      if (!open) $("afterword").scrollIntoView();
    };
  }

  /* ---------- copy buttons ---------- */
  document.querySelectorAll(".copy").forEach((box) => {
    const button = Object.assign(document.createElement("button"), { type: "button", textContent: "Copy" });
    button.onclick = async () => {
      try { await navigator.clipboard.writeText(box.querySelector("code").textContent); button.textContent = "Copied"; }
      catch { getSelection().selectAllChildren(box.querySelector("code")); button.textContent = "Selected"; }
      setTimeout(() => { button.textContent = "Copy"; }, 1600);
    };
    box.append(button);
  });
  document.querySelectorAll("[data-count]").forEach((cell) => { cell.textContent = MODELS[cell.dataset.count]; });
  if (self.renderMathInElement) renderMathInElement(document.body, { delimiters: [{ left: "\\[", right: "\\]", display: true }, { left: "\\(", right: "\\)", display: false }] });
  if (self.hljs) document.querySelectorAll("pre code[class^=language]").forEach((block) => hljs.highlightElement(block));

  const load = (file) => fetch(`static/${file}.json`).then((r) => r.json());
  load("examples").then((x) => { editor(x.edits); reader(x.depth); });
  load("results").then((x) => { rateChart(x); controls(x); swaps(x); prompts(x); });
  discussion();
}
