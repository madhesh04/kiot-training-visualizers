/* KIOT Training Visualizers — shared behaviour */
(function () {
  const root = document.documentElement;

  /* ---------- theme ---------- */
  let saved = null;
  try { saved = localStorage.getItem("kiot-theme"); } catch (e) {}
  if (saved) root.dataset.theme = saved;
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-theme-toggle]");
    if (!b) return;
    root.dataset.theme = root.dataset.theme === "light" ? "dark" : "light";
    try { localStorage.setItem("kiot-theme", root.dataset.theme); } catch (e) {}
  });

  /* ---------- C syntax highlighter ---------- */
  const KW = new Set("auto break case const continue default do else enum extern for goto if register return signed sizeof static struct switch typedef union unsigned volatile while".split(" "));
  const TY = new Set("int char float double long short void FILE size_t".split(" "));
  const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  function hlLine(line) {
    if (/^\s*#/.test(line)) return `<span class="tk-pp">${esc(line)}</span>`;
    const re = /(\/\/.*$|\/\*.*?\*\/)|("(?:\\.|[^"\\])*")|('(?:\\.|[^'\\])*')|(\b\d+(?:\.\d+)?[fFuUlL]*\b|\b0x[0-9a-fA-F]+\b)|([A-Za-z_]\w*)(?=\s*\()|([A-Za-z_]\w*)/g;
    let out = "", last = 0, m;
    while ((m = re.exec(line))) {
      out += esc(line.slice(last, m.index));
      const t = m[0];
      if (m[1]) out += `<span class="tk-com">${esc(t)}</span>`;
      else if (m[2] || m[3]) out += `<span class="tk-str">${esc(t)}</span>`;
      else if (m[4]) out += `<span class="tk-num">${esc(t)}</span>`;
      else if (m[5]) out += KW.has(t) ? `<span class="tk-kw">${t}</span>` : TY.has(t) ? `<span class="tk-ty">${t}</span>` : `<span class="tk-fn">${t}</span>`;
      else out += KW.has(t) ? `<span class="tk-kw">${t}</span>` : TY.has(t) ? `<span class="tk-ty">${t}</span>` : t;
      last = re.lastIndex;
    }
    return out + esc(line.slice(last));
  }
  function highlight(pre) {
    const src = pre.textContent.replace(/^\n/, "").replace(/\s+$/, "");
    pre.innerHTML = src.split("\n").map((l) => `<span class="ln">${hlLine(l) || " "}</span>`).join("");
  }
  window.KIOT = window.KIOT || {};
  KIOT.highlight = highlight;
  KIOT.hlLine = hlLine;
  KIOT.esc = esc;

  /* ---------- Step player ----------
     KIOT.player(container, {steps:[{cap, hl:[lineIdx]}], render(i), code: preEl, auto:ms}) */
  KIOT.player = function (host, opt) {
    const steps = opt.steps;
    host.classList.add("player");
    host.innerHTML = `
      <button class="btn sm" data-a="reset" title="Restart">⏮</button>
      <button class="btn sm" data-a="prev" title="Back">◀</button>
      <button class="btn sm primary" data-a="next" title="Next step">Next ▶</button>
      <button class="btn sm" data-a="play" title="Auto-play">⏯ Auto</button>
      <span class="cnt"></span>
      <div class="dots">${steps.map(() => "<i></i>").join("")}</div>
      <div class="cap"></div>`;
    const cap = host.querySelector(".cap"), cnt = host.querySelector(".cnt"), dots = [...host.querySelectorAll(".dots i")];
    let i = 0, timer = null;
    function go(n) {
      i = Math.max(0, Math.min(steps.length - 1, n));
      const s = steps[i];
      cap.innerHTML = s.cap;
      cnt.textContent = `${i + 1}/${steps.length}`;
      dots.forEach((d, k) => d.classList.toggle("on", k <= i));
      if (opt.code) {
        const lines = opt.code.querySelectorAll(".ln");
        lines.forEach((l, k) => l.classList.toggle("hl", (s.hl || []).includes(k)));
      }
      host.querySelector('[data-a="prev"]').disabled = i === 0;
      host.querySelector('[data-a="next"]').disabled = i === steps.length - 1;
      opt.render(i, s);
    }
    function stop() { clearInterval(timer); timer = null; host.querySelector('[data-a="play"]').classList.remove("on"); }
    host.addEventListener("click", (e) => {
      const a = e.target.closest("[data-a]"); if (!a) return;
      const act = a.dataset.a;
      if (act === "reset") { stop(); go(0); }
      if (act === "prev") { stop(); go(i - 1); }
      if (act === "next") { stop(); go(i + 1); }
      if (act === "play") {
        if (timer) return stop();
        if (i === steps.length - 1) go(0);
        a.classList.add("on");
        timer = setInterval(() => { if (i >= steps.length - 1) stop(); else go(i + 1); }, opt.auto || 2200);
      }
    });
    go(0);
    return { go, get i() { return i; } };
  };

  /* ---------- predict-then-reveal ---------- */
  function wirePredict(p) {
    const ans = p.dataset.answer;
    p.querySelectorAll(".opts button").forEach((b) => {
      b.addEventListener("click", () => {
        if (b.textContent.trim() === ans) {
          b.classList.add("right");
          p.querySelectorAll(".opts button").forEach((x) => { if (x.textContent.trim() === ans) x.classList.add("right"); });
          p.classList.add("done");
        } else {
          b.classList.add("wrong");
          setTimeout(() => b.classList.remove("wrong"), 400);
          p.dataset.tries = (+p.dataset.tries || 0) + 1;
          if (+p.dataset.tries >= 2) { p.querySelectorAll(".opts button").forEach((x) => { if (x.textContent.trim() === ans) x.classList.add("right"); }); p.classList.add("done"); }
        }
      });
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll("pre.code").forEach(highlight);
    document.querySelectorAll(".predict").forEach(wirePredict);

    /* reading progress */
    const bar = document.createElement("div"); bar.className = "progress"; document.body.appendChild(bar);
    const onScroll = () => {
      const h = document.documentElement.scrollHeight - innerHeight;
      bar.style.width = (h > 0 ? (scrollY / h) * 100 : 0) + "%";
    };
    addEventListener("scroll", onScroll, { passive: true }); onScroll();

    /* TOC scroll-spy */
    const links = [...document.querySelectorAll(".toc a[href^='#']")];
    if (links.length && "IntersectionObserver" in window) {
      const map = new Map(links.map((a) => [a.getAttribute("href").slice(1), a]));
      const io = new IntersectionObserver((ents) => {
        ents.forEach((en) => {
          if (en.isIntersecting) { links.forEach((l) => l.classList.remove("active")); const a = map.get(en.target.id); if (a) a.classList.add("active"); }
        });
      }, { rootMargin: "-30% 0px -60% 0px" });
      map.forEach((_, id) => { const s = document.getElementById(id); if (s) io.observe(s); });
    }

    /* reveal on scroll */
    if ("IntersectionObserver" in window) {
      const rio = new IntersectionObserver((ents) => ents.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("in"); rio.unobserve(en.target); } }), { threshold: 0.08 });
      document.querySelectorAll(".rv").forEach((el) => rio.observe(el));
    } else document.querySelectorAll(".rv").forEach((el) => el.classList.add("in"));

    /* keyboard: → / ← drive the player nearest the viewport centre */
    addEventListener("keydown", (e) => {
      if (["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      const ps = [...document.querySelectorAll(".player")];
      let best = null, bd = 1e9;
      ps.forEach((p) => { const r = p.getBoundingClientRect(); const d = Math.abs(r.top + r.height / 2 - innerHeight / 2); if (r.bottom > 0 && r.top < innerHeight && d < bd) { bd = d; best = p; } });
      if (!best) return;
      e.preventDefault();
      best.querySelector(e.key === "ArrowRight" ? '[data-a="next"]' : '[data-a="prev"]').click();
    });
  });
})();
