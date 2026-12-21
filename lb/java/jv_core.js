/* ===== Java Day 1 visualizer: engine (flowchart, lab, knowledge check, planner) ===== */
(function () {
  "use strict";
  const JV = (window.JV = { demos: {}, quiz: {}, done: {}, KEYS: ["intro", "types", "ops", "decide", "loops", "methods"] });
  const esc = (s) => KIOT.esc(String(s)).replace(/"/g, "&quot;");
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => [...(r || document).querySelectorAll(s)];
  const fmt = (t) => esc(t).replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\n/g, "<br>");
  let _u = 0; const uid = () => ++_u;
  Object.assign(JV, { esc, $, $$, fmt, uid });

  /* ---------- Flowchart (SVG) ----------
     spec: {w,h,label,lanes:[{x,y,w,h,t}],nodes:[{id,t:start|end|proc|dec|io,x,y,txt,w?,h?}],
            edges:[{a,b,f:'t|b|l|r',t:'t|b|l|r',via:[[x,y]],l:'Yes',lp:[x,y],id?}]}  */
  JV.flow = function (spec) {
    const k = uid(), D = { start: [124, 38], end: [124, 38], proc: [176, 46], dec: [196, 80], io: [184, 46] };
    const N = {};
    spec.nodes.forEach((n) => { const d = D[n.t] || D.proc; N[n.id] = Object.assign({ w: d[0], h: d[1] }, n); });
    const anc = (n, s) => (s === "t" ? [n.x, n.y - n.h / 2] : s === "b" ? [n.x, n.y + n.h / 2] : s === "l" ? [n.x - n.w / 2, n.y] : [n.x + n.w / 2, n.y]);
    const vert = (s) => s === "t" || s === "b";
    function route(e) {
      const A = N[e.a], B = N[e.b], f = e.f || "b", t = e.t || "t", p = anc(A, f), q = anc(B, t);
      if (e.via) return [p, ...e.via, q];
      if (vert(f) && vert(t)) { const my = (p[1] + q[1]) / 2; return p[0] === q[0] ? [p, q] : [p, [p[0], my], [q[0], my], q]; }
      if (!vert(f) && !vert(t)) { const mx = (p[0] + q[0]) / 2; return p[1] === q[1] ? [p, q] : [p, [mx, p[1]], [mx, q[1]], q]; }
      return vert(f) ? [p, [p[0], q[1]], q] : [p, [q[0], p[1]], q];
    }
    let s = `<svg viewBox="0 0 ${spec.w} ${spec.h}" role="img" aria-label="${esc(spec.label || "Flowchart")}" style="max-width:${spec.w}px">`;
    s += `<defs><marker id="ma${k}" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" orient="auto"><path d="M0 0L10 5L0 10z" style="fill:var(--ink3)"/></marker><marker id="mb${k}" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" orient="auto"><path d="M0 0L10 5L0 10z" style="fill:var(--brand)"/></marker></defs>`;
    (spec.lanes || []).forEach((l) => { s += `<g class="lane"><rect x="${l.x}" y="${l.y}" width="${l.w}" height="${l.h}" rx="16"/><text x="${l.x + 14}" y="${l.y + 20}">${esc(l.t)}</text></g>`; });
    spec.edges.forEach((e) => {
      const pts = route(e), id = e.id || e.a + ">" + e.b, d = "M" + pts.map((p) => p.join(" ")).join("L");
      s += `<path class="fe" data-id="${id}" d="${d}" marker-end="url(#ma${k})"/>`;
      if (e.l) {
        const f = e.f || "b", p = pts[0], lp = e.lp || [p[0] + (f === "l" ? -8 : 9), p[1] + (f === "b" ? 15 : f === "t" ? -9 : -8)];
        s += `<text class="fl" data-lid="${id}" x="${lp[0]}" y="${lp[1]}" text-anchor="${f === "l" ? "end" : "start"}">${esc(e.l)}</text>`;
      }
    });
    spec.nodes.forEach((n0) => {
      const n = N[n0.id], x = n.x, y = n.y, w = n.w, h = n.h; let shape;
      if (n.t === "start" || n.t === "end") shape = `<rect class="sh" x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="${h / 2}"/>`;
      else if (n.t === "dec") shape = `<polygon class="sh" points="${x},${y - h / 2} ${x + w / 2},${y} ${x},${y + h / 2} ${x - w / 2},${y}"/>`;
      else if (n.t === "io") shape = `<polygon class="sh" points="${x - w / 2 + 14},${y - h / 2} ${x + w / 2},${y - h / 2} ${x + w / 2 - 14},${y + h / 2} ${x - w / 2},${y + h / 2}"/>`;
      else shape = `<rect class="sh" x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="8"/>`;
      const L = String(n.txt).split("\n"), lh = 15;
      const text = L.map((t, i) => `<text x="${x}" y="${y - ((L.length - 1) * lh) / 2 + i * lh}">${esc(t)}</text>`).join("");
      s += `<g class="fn ${n.t}" data-id="${n.id}">${shape}${text}</g>`;
    });
    s += "</svg>";
    const el = document.createElement("div"); el.className = "jflow"; el.innerHTML = s;
    const gs = {}, ps = {}, ls = {};
    $$(".fn", el).forEach((g) => (gs[g.dataset.id] = g));
    $$(".fe", el).forEach((p) => (ps[p.dataset.id] = p));
    $$(".fl", el).forEach((t) => (ls[t.dataset.lid] = t));
    function set(st) {
      st = st || {}; const seen = new Set(st.seen || []), on = new Set(st.edges || []);
      Object.keys(gs).forEach((id) => { gs[id].classList.toggle("cur", id === st.cur); gs[id].classList.toggle("seen", seen.has(id) && id !== st.cur); });
      Object.keys(ps).forEach((id) => { const o = on.has(id); ps[id].classList.toggle("on", o); ps[id].setAttribute("marker-end", `url(#${o ? "mb" : "ma"}${k})`); if (ls[id]) ls[id].classList.toggle("on", o); });
    }
    return { el, set };
  };
  /* flow state for step i of a node path */
  JV.at = (path, i, keepSeen) => ({ cur: path[i], seen: keepSeen === false ? [] : path.slice(0, i), edges: i > 0 ? [path[i - 1] + ">" + path[i]] : [] });

  /* ---------- Lab: code + (flowchart) + variables + output + step player ---------- */
  JV.lab = function (host, cfg) {
    host.classList.add("jlab");
    const inputs = cfg.inputs || [], hasFlow = !!cfg.flow, hasExtra = !!cfg.extra;
    const mk = (i) => {
      i._id = "in" + uid();
      if (i.type === "select") return `<label for="${i._id}">${i.label}</label><select id="${i._id}">${i.opts.map((o) => { const v = Array.isArray(o) ? o[0] : o, t = Array.isArray(o) ? o[1] : o; return `<option value="${esc(v)}"${String(v) === String(i.def) ? " selected" : ""}>${esc(t)}</option>`; }).join("")}</select>`;
      if (i.type === "text") return `<label for="${i._id}">${i.label}</label><input id="${i._id}" type="text" value="${esc(i.def)}" maxlength="${i.max || 24}" style="width:${i.w || 140}px">`;
      return `<label for="${i._id}">${i.label}</label><input id="${i._id}" type="number" value="${i.def}" min="${i.min}" max="${i.max}" style="width:${i.w || 84}px">`;
    };
    host.innerHTML =
      (inputs.length ? `<div class="ctrls">${inputs.map(mk).join("")}${cfg.note ? `<span class="muted">${cfg.note}</span>` : ""}</div>` : "") +
      `<div class="jgrid${hasFlow || hasExtra ? "" : " single"}"><div class="jl"><div class="jhead">Java code</div><pre class="code" data-plain></pre><div class="jphase"></div></div>` +
      (hasFlow || hasExtra ? `<div class="jr">${hasFlow ? `<div><div class="jhead">Flowchart</div><div class="jfh"></div></div>` : ""}${hasExtra ? `<div class="jxh"></div>` : ""}</div>` : "") +
      `</div><div class="jstate"><div class="jvars"></div><div class="jheap"></div></div><div class="out" aria-live="polite"></div><div class="jpl"></div>`;
    const pre = $("pre.code", host), jfh = $(".jfh", host), jxh = $(".jxh", host), jph = $(".jphase", host), jvars = $(".jvars", host), jheap = $(".jheap", host), out = $(".out", host), plHost = $(".jpl", host);
    let player = null, flowObj = null, prev = {};
    function vals() {
      const v = {};
      inputs.forEach((i) => {
        const el = document.getElementById(i._id);
        if (i.type === "select" || i.type === "text") v[i.id] = el.value;
        else { let n = parseInt(el.value, 10); if (!isFinite(n)) n = i.def; v[i.id] = Math.max(i.min, Math.min(i.max, n)); }
      });
      return v;
    }
    function render(i, s) {
      if (flowObj) flowObj.set(s.flow);
      const now = {};
      jvars.innerHTML = (s.vars || []).map((x) => {
        now[x.n] = String(x.v);
        const cls = !(x.n in prev) ? "new" : prev[x.n] !== now[x.n] ? "chg" : "";
        return `<div class="vbox ${cls}"><i>${esc(x.t || "")}${x.s ? " · " + esc(x.s) : ""}</i><b>${esc(x.n)}</b><em>${esc(x.v)}</em></div>`;
      }).join("");
      prev = now;
      jheap.innerHTML = (s.heap || []).map((x) => `<div class="hbox"><small>heap object</small><b>${esc(x.a)}</b><em>${esc(x.v)}</em></div>`).join("");
      out.textContent = s.out || "";
      jph.innerHTML = (s.phase ? `<span class="ph ph-${esc(s.phase.toLowerCase())}">${esc(s.phase)}</span>` : "") + (s.chips || []).map((c) => `<span class="jchip"><b>${esc(c[0])}</b>${esc(c[1])}</span>`).join("");
      if (jxh) {
        if (s.stack) jxh.innerHTML = `<div class="jhead">Call stack (top = running)</div><div class="jstack">${s.stack.slice().reverse().map((f, k) => `<div class="frame${k === 0 ? " top" : ""}"><b>${esc(f.n)}</b><br>${(f.rows || []).map((r) => `<span>${esc(r[0])} = <em>${esc(r[1])}</em></span>`).join("")}</div>`).join("")}</div>`;
        else jxh.innerHTML = s.extra || "";
      }
    }
    function build() {
      const v = vals(); if (player) player.stop();
      const code = typeof cfg.code === "function" ? cfg.code(v) : cfg.code;
      pre.textContent = code.join("\n"); KIOT.highlight(pre); pre.classList.add("nums");
      if (hasFlow) { flowObj = JV.flow(typeof cfg.flow === "function" ? cfg.flow(v) : cfg.flow); jfh.replaceChildren(flowObj.el); }
      prev = {};
      player = KIOT.player(plHost, { code: pre, steps: cfg.make(v), auto: cfg.auto || 1900, render });
    }
    /* keep the highlighted line visible inside the code panel (scrolls the panel only, never the page) */
    new MutationObserver(() => {
      const h = pre.querySelector(".ln.hl"); if (!h) return;
      const top = h.offsetTop, bot = top + h.offsetHeight;
      if (top < pre.scrollTop + 24 || bot > pre.scrollTop + pre.clientHeight - 24) pre.scrollTop = Math.max(0, top - pre.clientHeight / 2 + h.offsetHeight / 2);
    }).observe(pre, { subtree: true, attributes: true, attributeFilter: ["class"] });
    inputs.forEach((i) => host.addEventListener("input", (e) => { if (e.target.id === i._id) build(); }));
    host.addEventListener("change", (e) => { if (inputs.some((i) => i._id === e.target.id)) build(); });
    build();
    return { rebuild: build };
  };

  /* ---------- Knowledge check ---------- */
  function codeBlock(src) { const p = document.createElement("pre"); p.className = "code"; p.setAttribute("data-plain", ""); p.textContent = src; KIOT.highlight(p); p.classList.add("nums"); return p; }
  JV.kc = function (host, key) {
    const Q = JV.quiz[key]; if (!Q) return;
    const st = { mcq: 0, pred: 0, ans: 0, total: Q.mcq.length + Q.pred.length };
    host.classList.add("kc");
    host.innerHTML = `<h3>Knowledge check <span class="muted">· 5 MCQs · 2 output predictions · 2 coding challenges · 1 concept question</span></h3>
      <div class="kcbar"><button class="btn sm on" data-t="mcq">5 MCQs</button><button class="btn sm" data-t="pred">2 Output prediction</button><button class="btn sm" data-t="code">2 Coding challenges</button><button class="btn sm" data-t="con">1 Concept</button><span class="kcscore"></span></div>
      <div class="kcpanel"></div>
      <div class="kcfoot"><button class="btn sm" data-done>✓ Mark this topic complete</button><span class="muted kcmsg"></span></div>`;
    const panel = $(".kcpanel", host), score = $(".kcscore", host), msg = $(".kcmsg", host);
    const upd = () => {
      score.textContent = `MCQ ${st.mcq}/${Q.mcq.length} · Predict ${st.pred}/${Q.pred.length}`;
      if (st.ans === st.total) msg.textContent = st.mcq + st.pred === st.total ? "Perfect score. Mark the topic complete." : "All answered. Re-read the explanations, then mark the topic complete.";
    };
    function quiz(list, kind, label) {
      return list.map((q, n) => {
        const d = document.createElement("div"); d.className = "qz";
        d.innerHTML = `<div class="qt"><small>${label} ${n + 1}</small>${fmt(q.q)}</div><div class="opts">${q.o.map((o, i) => `<button type="button" data-i="${i}">${fmt(o)}</button>`).join("")}</div><div class="fb"></div>`;
        if (q.code) $(".qt", d).after(codeBlock(q.code));
        $$("button", d).forEach((b) => b.addEventListener("click", () => {
          if (d.classList.contains("done")) return;
          const i = +b.dataset.i, ok = i === q.a;
          b.classList.add(ok ? "right" : "wrong"); if (!ok) $$("button", d)[q.a].classList.add("right");
          d.classList.add("done"); st.ans++; if (ok) st[kind]++;
          $(".fb", d).innerHTML = `<b class="${ok ? "ok" : "no"}">${ok ? "✓ Correct." : "✗ Not quite."}</b> ${fmt(q.e)}`; upd();
        }));
        return d;
      });
    }
    function codes() {
      return Q.code.map((c, n) => {
        const d = document.createElement("div"); d.className = "qz";
        d.innerHTML = `<div class="qt"><small>Coding challenge ${n + 1}</small>${fmt(c.t)}</div>
          <div class="sample">${c.inp ? `<div class="out inp">${esc(c.inp)}</div>` : ""}<div class="out">${esc(c.out)}</div></div>
          <div class="chiprow2"><button type="button" data-h>💡 Hint</button><button type="button" data-s>Show solution</button></div>
          <div class="fb"><b class="ok">Hint:</b> ${fmt(c.h)}</div><div class="sol"></div>`;
        $("[data-h]", d).onclick = () => d.classList.toggle("done");
        $("[data-s]", d).onclick = () => { const o = d.classList.toggle("open"); $("[data-s]", d).textContent = o ? "Hide solution" : "Show solution"; };
        $(".sol", d).append(codeBlock(c.sol));
        if (c.why) { const p = document.createElement("p"); p.className = "note"; p.innerHTML = fmt(c.why); $(".sol", d).append(p); }
        return d;
      });
    }
    function concept() {
      const d = document.createElement("div"); d.className = "qz";
      d.innerHTML = `<div class="qt"><small>Concept question</small>${fmt(Q.con.q)}</div><textarea placeholder="Write your answer in your own words, then compare with the model answer." aria-label="Your answer"></textarea>
        <div class="chiprow2" style="margin-top:10px"><button type="button" data-s>Show model answer</button></div><div class="sol"><div class="verdict ok">${fmt(Q.con.a)}</div></div>`;
      $("[data-s]", d).onclick = () => { const o = d.classList.toggle("open"); $("[data-s]", d).textContent = o ? "Hide model answer" : "Show model answer"; };
      return [d];
    }
    const tabs = { mcq: () => quiz(Q.mcq, "mcq", "MCQ"), pred: () => quiz(Q.pred, "pred", "Predict the output"), code: codes, con: concept };
    const cache = {};
    function show(t) { $$(".kcbar [data-t]", host).forEach((b) => b.classList.toggle("on", b.dataset.t === t)); cache[t] = cache[t] || tabs[t](); panel.replaceChildren(...cache[t]); }
    $(".kcbar", host).addEventListener("click", (e) => { const b = e.target.closest("[data-t]"); if (b) show(b.dataset.t); });
    $("[data-done]", host).onclick = () => JV.setDone(key, !JV.done[key]);
    show("mcq"); upd(); JV.syncDone();
  };

  /* ---------- Planner & progress ---------- */
  JV.PLAN = [
    { k: "intro", t: "Introduction to Java", sub: ["What and why of Java", "JDK · JRE · JVM", "Structure of a program", "Compile → bytecode → run"], obj: "Explain how a .java file becomes output, name the parts of main, run Hello World.", m: 30, pr: "Run and edit Hello World · fix 3 errors" },
    { k: "types", t: "Data types, variables & Scanner", sub: ["Variables and naming rules", "8 primitive types", "Widening and narrowing casts", "Scanner input"], obj: "Choose the right type, predict a cast result, read input without the newline bug.", m: 35, pr: "Read two numbers · name and age" },
    { k: "ops", t: "Operators", sub: ["Arithmetic · relational · logical", "Assignment · unary · ++/--", "Bitwise · ternary", "Precedence"], obj: "Evaluate any mixed expression on paper and match Java's answer.", m: 25, pr: "Predict 5 expressions · ternary even/odd" },
    { k: "decide", t: "Decision making", sub: ["if · if-else", "else-if ladder · nested if", "switch and fall-through"], obj: "Pick the right structure, trace a flowchart, avoid missing-break bugs.", m: 25, pr: "Voting check · day-name switch" },
    { k: "loops", t: "Looping statements", sub: ["for · while · do-while", "break · continue", "Nested loops and patterns"], obj: "Trace init → condition → body → update, and print a star pattern.", m: 30, pr: "Sum 1..n · triangle pattern" },
    { k: "methods", t: "Methods", sub: ["Declare · call · return", "Parameters and overloading", "static methods"], obj: "Write and call methods, predict overload choice, explain pass-by-value.", m: 30, pr: "isEven() · overloaded area()" },
  ];
  const LS = "kiot-j7-done";
  try { JV.done = JSON.parse(localStorage.getItem(LS) || "{}") || {}; } catch (e) { JV.done = {}; }
  JV.setDone = (k, v) => { JV.done[k] = !!v; try { localStorage.setItem(LS, JSON.stringify(JV.done)); } catch (e) {} JV.syncDone(); };
  JV.syncDone = () => {
    const n = JV.KEYS.filter((k) => JV.done[k]).length, pct = Math.round((n / JV.KEYS.length) * 100);
    $$(".plan input[type=checkbox]").forEach((c) => { c.checked = !!JV.done[c.dataset.k]; c.closest("tr").classList.toggle("done", c.checked); });
    $$("[data-done]").forEach((b) => { const k = b.closest(".kc").dataset.kc; b.classList.toggle("on", !!JV.done[k]); b.textContent = JV.done[k] ? "✓ Topic complete (click to undo)" : "✓ Mark this topic complete"; });
    $$(".toc a").forEach((a) => { const h = (a.getAttribute("href") || "").slice(1); a.classList.toggle("done", !!JV.done[h]); });
    const left = JV.PLAN.filter((p) => !JV.done[p.k]).reduce((s, p) => s + p.m, 0);
    const pp = $("#jvProg"); if (pp) pp.innerHTML = `<b>${n}</b> / ${JV.KEYS.length} done`;
    const r = $("#jvRing"); if (r) { r.style.setProperty("--p", pct); r.innerHTML = `<b>${pct}%</b>`; }
    const b = $("#jvBar"); if (b) b.style.width = pct + "%";
    const t = $("#jvTxt"); if (t) t.innerHTML = n === JV.KEYS.length ? "All six topics complete. Take the logic-building ladder next." : `<b>${n} of ${JV.KEYS.length}</b> topics complete · about <b>${left} min</b> of learning time left`;
  };
  JV.planner = function (host) {
    host.innerHTML = `<div class="pstat"><div class="ring" id="jvRing" style="--p:0"><b>0%</b></div><div style="flex:1;min-width:220px"><div id="jvTxt" style="margin-bottom:10px"></div><div class="pbar"><i id="jvBar"></i></div><p class="note" style="margin:10px 0 0">Tick a row when you have finished the topic and its knowledge check. Your progress is saved in this browser.</p></div></div>
      <div class="tbl-wrap" style="margin-top:var(--s4)"><table class="t plan"><thead><tr><th>Done</th><th>Topic</th><th>Subtopics</th><th>Learning objective</th><th>Time</th><th>Practice</th></tr></thead><tbody>
      ${JV.PLAN.map((p, i) => `<tr><td><input type="checkbox" data-k="${p.k}" aria-label="Mark ${esc(p.t)} complete"></td><td><b>${i + 1}. <a href="#${p.k}">${esc(p.t)}</a></b></td><td><ul>${p.sub.map((s) => `<li>${esc(s)}</li>`).join("")}</ul></td><td>${esc(p.obj)}</td><td class="min">${p.m} min</td><td>${esc(p.pr)}</td></tr>`).join("")}
      </tbody><tfoot><tr><td></td><td colspan="3"><b>Total learning time</b> (plus a 15-minute break in the 9:00–12:15 session)</td><td class="min">${JV.PLAN.reduce((s, p) => s + p.m, 0)} min</td><td></td></tr></tfoot></table></div>`;
    host.addEventListener("change", (e) => { const c = e.target.closest("input[data-k]"); if (c) JV.setDone(c.dataset.k, c.checked); });
    JV.syncDone();
  };

  document.addEventListener("DOMContentLoaded", () => {
    $$("[data-demo]").forEach((el) => { const f = JV.demos[el.dataset.demo]; if (!f) { console.error("missing demo", el.dataset.demo); return; } try { f(el); } catch (e) { console.error("demo failed:", el.dataset.demo, e); el.innerHTML = '<p class="warnline">Demo failed to load: ' + esc(e.message) + "</p>"; } });
    $$("[data-kc]").forEach((el) => JV.kc(el, el.dataset.kc));
    const pl = $("[data-planner]"); if (pl) JV.planner(pl);
    JV.syncDone();
  });
})();
