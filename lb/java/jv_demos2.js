/* ===== Section 3: Operators ===== */
(function () {
  "use strict";
  const JV = window.JV, esc = JV.esc, $ = JV.$, $$ = JV.$$;
  const D = JV.demos;
  const num = (el, d, lo, hi) => { let n = parseInt(el.value, 10); if (!isFinite(n)) n = d; return Math.max(lo, Math.min(hi, n)); };

  /* ---------- arithmetic ---------- */
  D.arith = (host) => {
    host.innerHTML = `<div class="ctrls"><label for="arA">a</label><input id="arA" type="number" value="17" min="-100" max="100" style="width:84px"><label for="arB">b</label><input id="arB" type="number" value="5" min="-100" max="100" style="width:84px"><span class="muted">Both are <code>int</code>. Try b = 0 and negative values.</span></div><div class="rgrid" data-g></div><div class="verdict ok" data-n></div>`;
    const A = $("#arA", host), B = $("#arB", host), g = $("[data-g]", host), n = $("[data-n]", host);
    function run() {
      const a = num(A, 17, -100, 100), b = num(B, 5, -100, 100), z = b === 0;
      const c = (t, v, bad) => `<div class="rcell ${bad ? "f" : ""}"><small>${t}</small><em>${v}</em></div>`;
      const dd = z ? (a === 0 ? "NaN" : a > 0 ? "Infinity" : "-Infinity") : String(a / b);
      g.innerHTML = c(`a + b`, a + b) + c(`a - b`, a - b) + c(`a * b`, a * b) + c(`a / b  (int ÷ int)`, z ? "ArithmeticException" : Math.trunc(a / b), z) + c(`a % b  (remainder)`, z ? "ArithmeticException" : a % b, z) + c(`(double) a / b`, dd.includes(".") || /[a-z]/i.test(dd) ? dd : dd + ".0");
      n.innerHTML = z ? "<b>Division by zero:</b> with <code>int</code> it throws an <code>ArithmeticException</code>. With a <code>double</code> it gives Infinity or NaN and does not crash." : `<code>${a} / ${b}</code> is <b>integer division</b>: the decimals are dropped, not rounded. To keep them, make one side a double: <code>(double) a / b</code>. The sign of <code>%</code> follows the <b>left</b> operand.`;
    }
    host.addEventListener("input", run); run();
  };

  /* ---------- relational ---------- */
  D.rel = (host) => {
    host.innerHTML = `<div class="ctrls"><label for="rlA">a</label><input id="rlA" type="number" value="7" min="-50" max="50" style="width:84px"><label for="rlB">b</label><input id="rlB" type="number" value="7" min="-50" max="50" style="width:84px"><span class="muted">Every relational operator returns a <code>boolean</code>.</span></div><div class="rgrid" data-g></div>`;
    const A = $("#rlA", host), B = $("#rlB", host), g = $("[data-g]", host);
    function run() {
      const a = num(A, 7, -50, 50), b = num(B, 7, -50, 50);
      g.innerHTML = [["a == b", a === b], ["a != b", a !== b], ["a > b", a > b], ["a < b", a < b], ["a >= b", a >= b], ["a <= b", a <= b]].map((x) => `<div class="rcell ${x[1] ? "t" : "f"}"><small>${x[0]}</small><em>${x[1]}</em></div>`).join("");
    }
    host.addEventListener("input", run); run();
  };

  /* ---------- truth table ---------- */
  D.truth = (host) => {
    let A = true, B = false;
    host.innerHTML = `<div class="tg2"><span class="muted">Click to toggle</span><button type="button" class="tgb" data-v="A"></button><button type="button" class="tgb" data-v="B"></button></div><div class="rgrid" data-g style="margin-top:var(--s3)"></div>
      <div class="tbl-wrap" style="margin-top:var(--s4)"><table class="t"><thead><tr><th>A</th><th>B</th><th><code>A &amp;&amp; B</code></th><th><code>A || B</code></th><th><code>A ^ B</code></th><th><code>!A</code></th></tr></thead><tbody data-t></tbody></table></div>`;
    const ba = $('[data-v="A"]', host), bb = $('[data-v="B"]', host), g = $("[data-g]", host), tb = $("[data-t]", host);
    const rows = [[true, true], [true, false], [false, true], [false, false]];
    tb.innerHTML = rows.map((r) => `<tr data-a="${r[0]}" data-b="${r[1]}"><td>${r[0]}</td><td>${r[1]}</td><td>${r[0] && r[1]}</td><td>${r[0] || r[1]}</td><td>${r[0] !== r[1]}</td><td>${!r[0]}</td></tr>`).join("");
    function run() {
      [[ba, A, "A"], [bb, B, "B"]].forEach(([b, v, n]) => { b.textContent = `${n} = ${v}`; b.className = "tgb " + (v ? "t" : "f"); });
      g.innerHTML = [["A && B  (AND)", A && B], ["A || B  (OR)", A || B], ["A ^ B  (XOR)", A !== B], ["!A  (NOT)", !A]].map((x) => `<div class="rcell ${x[1] ? "t" : "f"}"><small>${x[0]}</small><em>${x[1]}</em></div>`).join("");
      $$("tr", tb).forEach((r) => { const on = r.dataset.a === String(A) && r.dataset.b === String(B); r.style.background = on ? "color-mix(in srgb,var(--accent) 16%,transparent)" : ""; });
    }
    ba.onclick = () => { A = !A; run(); }; bb.onclick = () => { B = !B; run(); }; run();
  };

  /* ---------- expression evaluator (step by step) ---------- */
  function tokenize(src) {
    const re = /\s*(\d+\.\d+|\d+|&&|\|\||==|!=|<=|>=|true|false|[-+*/%()<>!])/y, toks = []; src = src.trim(); let pos = 0;
    while (pos < src.length) { re.lastIndex = pos; const m = re.exec(src); if (!m) throw new Error(`Unexpected character "${src[pos]}" at position ${pos + 1}`); toks.push(m[1]); pos = re.lastIndex; while (/\s/.test(src[pos] || "")) pos++; }
    return toks;
  }
  const PREC = { "||": 1, "&&": 2, "==": 3, "!=": 3, "<": 4, ">": 4, "<=": 4, ">=": 4, "+": 5, "-": 5, "*": 6, "/": 6, "%": 6 };
  function parse(toks) {
    let p = 0; const peek = () => toks[p], next = () => toks[p++];
    function primary() {
      const t = next(); if (t === undefined) throw new Error("The expression ends too early");
      if (t === "(") { const x = expr(1); if (next() !== ")") throw new Error("Missing closing bracket )"); return { k: "par", x }; }
      if (t === "true" || t === "false") return { k: "lit", t: "boolean", v: t === "true" };
      if (/^\d/.test(t)) { if (t.includes(".")) return { k: "lit", t: "double", v: parseFloat(t) }; const n = parseInt(t, 10); if (n > 2147483647) throw new Error("Integer number too large for int"); return { k: "lit", t: "int", v: n }; }
      throw new Error(`Unexpected "${t}"`);
    }
    function unary() { const t = peek(); if (t === "-" || t === "!") { next(); return { k: "un", op: t, x: unary() }; } return primary(); }
    function expr(minp) { let l = unary(); for (;;) { const op = peek(), pr = PREC[op]; if (pr === undefined || pr < minp) break; next(); const r = expr(pr + 1); l = { k: "bin", op, l, r }; } return l; }
    const ast = expr(1); if (p < toks.length) throw new Error(`Unexpected "${peek()}"`); return ast;
  }
  const fl = (n) => (n.t === "boolean" ? String(n.v) : n.t === "double" ? (Number.isInteger(n.v) ? n.v.toFixed(1) : String(n.v)) : String(n.v));
  function redex(n) {
    if (n.k === "lit") return null;
    if (n.k === "par" || n.k === "un") return redex(n.x) || n;
    const a = redex(n.l); if (a) return a;
    if ((n.op === "&&" && n.l.v === false) || (n.op === "||" && n.l.v === true)) return n;
    if (n.op === "&&" || n.op === "||") return redex(n.r) || n;
    return redex(n.r) || n;
  }
  function show(n, t) {
    let s;
    if (n.k === "lit") s = fl(n); else if (n.k === "par") s = "(" + show(n.x, t) + ")"; else if (n.k === "un") s = n.op + show(n.x, t); else s = show(n.l, t) + " " + esc(n.op) + " " + show(n.r, t);
    return n === t ? `<mark>${s}</mark>` : s;
  }
  const plain = (n) => (n.k === "lit" ? fl(n) : n.k === "par" ? "(" + plain(n.x) + ")" : n.k === "un" ? n.op + plain(n.x) : plain(n.l) + " " + n.op + " " + plain(n.r));
  function apply(n) {
    const bad = (m) => { throw new Error(m); };
    if (n.k === "par") return { t: n.x.t, v: n.x.v, cap: `Brackets first: <code>${esc(plain(n))}</code> becomes <code>${fl(n.x)}</code>.`, why: "Brackets override every priority." };
    if (n.k === "un") {
      const x = n.x;
      if (n.op === "-") { if (x.t === "boolean") bad("bad operand type boolean for unary operator '-'"); return { t: x.t, v: -x.v, cap: `Unary minus: <code>-${fl(x)}</code> = <b>${fl({ t: x.t, v: -x.v })}</b>.`, why: "Unary operators bind tighter than * / %." }; }
      if (x.t !== "boolean") bad("bad operand type " + x.t + " for unary operator '!'");
      return { t: "boolean", v: !x.v, cap: `NOT flips the value: <code>!${x.v}</code> = <b>${!x.v}</b>.`, why: "Unary operators are done first." };
    }
    const L = n.l, R = n.r, op = n.op;
    if (op === "&&" || op === "||") {
      if (L.t !== "boolean") bad(`bad operand types for binary operator '${op}' (${L.t} and ${R.t ? R.t : "?"})`);
      if ((op === "&&" && L.v === false) || (op === "||" && L.v === true)) return { t: "boolean", v: L.v, cap: `<b>Short-circuit:</b> the left side of <code>${op}</code> is <code>${L.v}</code>, so the answer is <b>${L.v}</b> and the right side is <b>never evaluated</b>.`, why: "That is why <code>x != 0 && 10 / x > 1</code> is safe." };
      if (R.t !== "boolean") bad(`bad operand types for binary operator '${op}'`);
      const v = op === "&&" ? L.v && R.v : L.v || R.v;
      return { t: "boolean", v, cap: `<code>${L.v} ${op} ${R.v}</code> = <b>${v}</b>. ${op === "&&" ? "AND is true only when both sides are true." : "OR is true when at least one side is true."}`, why: "Priority: <code>&&</code> before <code>||</code>, both after comparisons." };
    }
    if (op === "==" || op === "!=") {
      if ((L.t === "boolean") !== (R.t === "boolean")) bad(`incomparable types: ${L.t} and ${R.t}`);
      const v = op === "==" ? L.v === R.v : L.v !== R.v;
      return { t: "boolean", v, cap: `<code>${fl(L)} ${op} ${fl(R)}</code> = <b>${v}</b>. Comparisons always give a boolean.`, why: "Priority: equality comes after relational, after arithmetic." };
    }
    if (L.t === "boolean" || R.t === "boolean") bad(`bad operand types for binary operator '${op}' (${L.t} and ${R.t})`);
    const dbl = L.t === "double" || R.t === "double", mix = L.t !== R.t;
    if (["<", ">", "<=", ">="].includes(op)) {
      const v = op === "<" ? L.v < R.v : op === ">" ? L.v > R.v : op === "<=" ? L.v <= R.v : L.v >= R.v;
      return { t: "boolean", v, cap: `<code>${fl(L)} ${esc(op)} ${fl(R)}</code> = <b>${v}</b>. Comparisons always give a boolean.`, why: "Priority: relational operators come after arithmetic." };
    }
    let v, note = "";
    if (op === "+") v = L.v + R.v; else if (op === "-") v = L.v - R.v; else if (op === "*") v = dbl ? L.v * R.v : Math.imul(L.v, R.v);
    else if (op === "/") { if (!dbl) { if (R.v === 0) bad("ArithmeticException: / by zero"); v = Math.trunc(L.v / R.v); note = " int ÷ int is <b>integer division</b>: the decimals are dropped."; } else { v = L.v / R.v; note = " With a double the decimals are kept."; } }
    else { if (!dbl && R.v === 0) bad("ArithmeticException: / by zero"); v = L.v % R.v; note = " <code>%</code> gives the remainder; its sign follows the left operand."; }
    if (!dbl && op !== "/" && op !== "%") v = v | 0;
    if (mix) note += " The int is promoted to double first.";
    const res = { t: dbl ? "double" : "int", v };
    return { t: res.t, v, cap: `<code>${fl(L)} ${op} ${fl(R)}</code> = <b>${fl(res)}</b>.${note}`, why: op === "*" || op === "/" || op === "%" ? "Priority: <code>* / %</code> are done before <code>+ -</code>, left to right." : "Priority: <code>+ -</code> come after <code>* / %</code>, left to right." };
  }
  function build(src) {
    const ast = parse(tokenize(src)), steps = [{ label: "Start", cap: `Evaluate <code>${esc(src.trim())}</code>. Java decides the <b>next operation</b> by priority (precedence), and goes <b>left to right</b> when priorities are equal.`, expr: show(ast, null) }];
    let guard = 0;
    while (ast.k !== "lit" && guard++ < 60) {
      const r = redex(ast), before = show(ast, r), lbl = plain(r).slice(0, 18);
      let o;
      try { o = apply(r); } catch (e) { steps.push({ label: "Error", cap: `<b>${esc(e.message)}</b>`, expr: before }); return steps; }
      steps.push({ label: lbl, cap: `${o.cap} <span class="muted">${o.why}</span>`, expr: before });
      Object.keys(r).forEach((k) => delete r[k]); Object.assign(r, { k: "lit", t: o.t, v: o.v });
    }
    steps.push({ label: "Result", cap: `Final value: <b>${fl(ast)}</b> (type <code>${ast.t}</code>).`, expr: `<span class="res">${fl(ast)}</span>` });
    return steps;
  }
  D.expr = (host) => {
    const PRE = ["10 + 6 / 4 * 2 % 3", "(10 + 6) / 4 * 2", "2 + 3 * 4 - 6 / 2", "7 / 2 * 2.0", "7 / 2.0", "-7 % 3", "5 + 3 * 2 > 10 && 4 % 2 == 0", "10 > 5 || 1 / 0 == 1", "5 > 3 && 2 > 4"];
    host.innerHTML = `<div class="ctrls"><label for="exIn">Expression</label><input id="exIn" type="text" value="${esc(PRE[0])}" maxlength="60" style="width:min(380px,100%)" autocomplete="off" spellcheck="false"><span class="muted">Use + - * / % ( ) &lt; &gt; &lt;= &gt;= == != &amp;&amp; || ! true false</span></div>
      <div class="chiprow2">${PRE.map((p) => `<button type="button">${esc(p)}</button>`).join("")}</div><div class="exprbox" data-x></div><div class="verdict bad" data-e style="display:none"></div><div class="jpl"></div>`;
    const inp = $("#exIn", host), box = $("[data-x]", host), er = $("[data-e]", host), pl = $(".jpl", host); let player = null;
    function go() {
      if (player) player.stop();
      let steps; try { steps = build(inp.value); er.style.display = "none"; } catch (e) { er.style.display = "block"; er.innerHTML = "<b>Cannot evaluate:</b> " + esc(e.message); return; }
      player = KIOT.player(pl, { steps, auto: 2200, render(i, s) { box.innerHTML = s.expr; } });
    }
    inp.addEventListener("input", go);
    $(".chiprow2", host).addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) { inp.value = b.textContent; go(); } });
    go();
  };

  /* ---------- ++ and -- ---------- */
  D.incdec = (host) => {
    const OPS = { "a++": ["int x = a++;", "post", 1], "++a": ["int x = ++a;", "pre", 1], "a--": ["int x = a--;", "post", -1], "--a": ["int x = --a;", "pre", -1], "a = a++": ["a = a++;", "trap", 1] };
    JV.lab(host, {
      auto: 2300,
      inputs: [{ id: "op", type: "select", label: "Statement", def: "a++", opts: Object.keys(OPS).map((k) => [k, OPS[k][0]]) }],
      code: (v) => ["int a = 5;", OPS[v.op][0], OPS[v.op][1] === "trap" ? 'System.out.println("a = " + a);' : 'System.out.println("a = " + a + ", x = " + x);'],
      make: (v) => {
        const [stmt, kind, d] = OPS[v.op], A = 5, B = A + d, va = (x) => ({ n: "a", t: "int", v: x }), vx = (x) => ({ n: "x", t: "int", v: x }), sign = d > 0 ? "increase" : "decrease", S = [{ label: "a = 5", cap: "<code>a</code> starts as <b>5</b>.", hl: [0], vars: [va(A)] }];
        if (kind === "post") S.push({ label: "remember", cap: `<b>Post</b> (<code>a${d > 0 ? "++" : "--"}</code>): Java first <b>remembers the current value ${A}</b> as the value of the expression.`, hl: [1], vars: [va(A)], chips: [["expression value", A]] }, { label: "then change a", cap: `<b>Then</b> it ${sign}s <code>a</code> to <b>${B}</b>.`, hl: [1], vars: [va(B)], chips: [["expression value", A]] }, { label: "x = " + A, cap: `The remembered value <b>${A}</b> is stored in <code>x</code>.`, hl: [1], vars: [va(B), vx(A)] });
        else if (kind === "pre") S.push({ label: "change a", cap: `<b>Pre</b> (<code>${d > 0 ? "++" : "--"}a</code>): Java <b>first</b> ${sign}s <code>a</code> to <b>${B}</b>.`, hl: [1], vars: [va(B)] }, { label: "use new value", cap: `The value of the expression is the <b>new</b> value, <b>${B}</b>.`, hl: [1], vars: [va(B)], chips: [["expression value", B]] }, { label: "x = " + B, cap: `<b>${B}</b> is stored in <code>x</code>.`, hl: [1], vars: [va(B), vx(B)] });
        else S.push({ label: "remember", cap: "<code>a++</code> remembers the old value <b>5</b> as the value of the expression.", hl: [1], vars: [va(A)], chips: [["expression value", A]] }, { label: "a becomes 6", cap: "Then <code>a</code> is increased to <b>6</b>.", hl: [1], vars: [va(6)], chips: [["expression value", A]] }, { label: "a = 5 again!", cap: "Now the assignment <code>a = …</code> writes the remembered <b>5</b> back into <code>a</code>. The increment is <b>overwritten</b>. This is a classic exam trap.", hl: [1], vars: [va(A)] });
        const last = S[S.length - 1].vars;
        S.push({ label: "Print", cap: "Print the final values.", hl: [2], vars: last, out: kind === "trap" ? `a = ${A}` : `a = ${B}, x = ${kind === "post" ? A : B}` });
        return S;
      },
    });
  };

  /* ---------- bitwise ---------- */
  D.bits = (host) => {
    host.innerHTML = `<div class="ctrls"><label for="btA">a</label><input id="btA" type="number" value="12" min="0" max="255" style="width:84px"><label for="btOp">operator</label><select id="btOp"><option>&amp;</option><option>|</option><option>^</option><option>~</option><option>&lt;&lt;</option><option>&gt;&gt;</option></select><label for="btB" data-bl>b</label><input id="btB" type="number" value="10" min="0" max="255" style="width:84px"><span class="muted">a and b are 0 to 255, shown in 16 bits. For shifts, b is the shift count (0 to 7).</span></div><div class="bits" data-b></div><div class="verdict ok" data-n></div>`;
    const A = $("#btA", host), O = $("#btOp", host), B = $("#btB", host), bx = $("[data-b]", host), nt = $("[data-n]", host), bl = $("[data-bl]", host);
    const bv = (n) => { let s = ""; for (let j = 0; j < 16; j++) { const bit = (n >> (15 - j)) & 1; s += `<i class="${bit ? "one" : ""}${j % 4 === 0 && j > 0 ? " sp" : ""}">${bit}</i>`; } return s; };
    const RULE = { "&": "<b>AND</b>: a result bit is 1 only where <b>both</b> bits are 1. Use it to test or clear bits (mask).", "|": "<b>OR</b>: a result bit is 1 where <b>at least one</b> bit is 1. Use it to set bits.", "^": "<b>XOR</b>: a result bit is 1 where the bits are <b>different</b>. <code>a ^ a</code> is 0.", "~": "<b>NOT</b>: flips every bit. In a 32-bit <code>int</code>, <code>~a</code> equals <code>-(a + 1)</code>, so it is negative.", "<<": "<b>Left shift</b> by n: moves bits left, filling with 0. Same as multiplying by 2<sup>n</sup>.", ">>": "<b>Right shift</b> by n: moves bits right. For positive numbers it divides by 2<sup>n</sup> (drops the remainder)." };
    function run() {
      const a = num(A, 12, 0, 255), op = O.value; let b = num(B, 10, 0, 255), r, one = op === "~", sh = op === "<<" || op === ">>";
      if (sh) b = Math.min(7, b);
      r = op === "&" ? a & b : op === "|" ? a | b : op === "^" ? a ^ b : op === "~" ? ~a : op === "<<" ? a << b : a >> b;
      bl.style.display = B.style.display = one ? "none" : ""; bl.textContent = sh ? "n" : "b";
      const row = (n, v, d, cls) => `<span class="nm">${n}</span><div class="bv">${bv(v)}</div><span class="dec">${d}</span>`;
      bx.innerHTML = row("a", a, a) + (one ? "" : row(sh ? "n" : "b", b, b)) + `<div class="rule"></div><div style="display:contents" class="res">${row(one ? "~a" : sh ? `a ${op} n` : `a ${op} b`, r & 0xffff, r)}</div>`;
      nt.innerHTML = `<code>${one ? "~" + a : a + " " + op + " " + b}</code> = <b>${r}</b>. ${RULE[op]}${one ? " Only the low 16 of 32 bits are drawn." : ""}`;
    }
    host.addEventListener("input", run); host.addEventListener("change", run); run();
  };

  /* ---------- ternary ---------- */
  D.ternary = (host) => {
    const spec = {
      w: 430, h: 330, label: "Ternary operator flowchart",
      nodes: [{ id: "s", t: "start", x: 215, y: 28, txt: "Start" }, { id: "d", t: "dec", x: 215, y: 120, txt: "marks >= 40 ?" }, { id: "A", t: "proc", x: 340, y: 215, txt: 'result = "Pass"', w: 150 }, { id: "B", t: "proc", x: 90, y: 215, txt: 'result = "Fail"', w: 150 }, { id: "e", t: "end", x: 215, y: 300, txt: "print result" }],
      edges: [{ a: "s", b: "d" }, { a: "d", b: "A", f: "r", t: "t", l: "true", lp: [322, 110] }, { a: "d", b: "B", f: "l", t: "t", l: "false", lp: [108, 110] }, { a: "A", b: "e", f: "b", t: "r" }, { a: "B", b: "e", f: "b", t: "l" }],
    };
    JV.lab(host, {
      flow: spec, auto: 2200,
      inputs: [{ id: "m", type: "number", label: "marks", def: 72, min: 0, max: 100 }],
      code: (v) => [`int marks = ${v.m};`, 'String result = (marks >= 40) ? "Pass" : "Fail";', "System.out.println(result);"],
      make: (v) => {
        const ok = v.m >= 40, br = ok ? "A" : "B", res = ok ? '"Pass"' : '"Fail"', vm = { n: "marks", t: "int", v: v.m };
        const p = ["s", "d", br, "e"];
        return [
          { label: "marks", cap: `<code>marks</code> = <b>${v.m}</b>.`, hl: [0], vars: [vm], flow: JV.at(p, 0) },
          { label: "condition", cap: `The ternary operator <code>condition ? valueIfTrue : valueIfFalse</code> first evaluates the <b>condition</b>: <code>${v.m} >= 40</code> is <b>${ok}</b>.`, hl: [1], vars: [vm], flow: JV.at(p, 1) },
          { label: ok ? "true → ?" : "false → :", cap: ok ? "The condition is <b>true</b>, so the value after <code>?</code> is chosen: <code>\"Pass\"</code>." : "The condition is <b>false</b>, so the value after <code>:</code> is chosen: <code>\"Fail\"</code>.", hl: [1], vars: [vm], flow: JV.at(p, 2) },
          { label: "result", cap: `The chosen value ${res} is stored in <code>result</code>. Only <b>one</b> branch was evaluated.`, hl: [1], vars: [vm, { n: "result", t: "String", v: res }], flow: JV.at(p, 3) },
          { label: "print", cap: "Print the result.", hl: [2], vars: [vm, { n: "result", t: "String", v: res }], flow: JV.at(p, 3), out: ok ? "Pass" : "Fail" },
        ];
      },
    });
  };

  /* ---------- short circuit ---------- */
  D.shortc = (host) => {
    JV.lab(host, {
      auto: 2300,
      inputs: [{ id: "a", type: "number", label: "a", def: 3, min: 0, max: 10 }, { id: "op", type: "select", label: "operator", def: "&&", opts: ["&&", "&", "||", "|"] }],
      code: (v) => [`int a = ${v.a}, b = 10;`, `if (a > 5 ${v.op} ++b > 0) { }`, 'System.out.println("b = " + b);'],
      make: (v) => {
        const L = v.a > 5, short = (v.op === "&&" && !L) || (v.op === "||" && L), va = { n: "a", t: "int", v: v.a }, vb = (x) => ({ n: "b", t: "int", v: x }), b = short ? 10 : 11;
        return [
          { label: "start", cap: `<code>a</code> = <b>${v.a}</b>, <code>b</code> = <b>10</b>.`, hl: [0], vars: [va, vb(10)] },
          { label: "left side", cap: `The <b>left</b> side <code>a > 5</code> is <b>${L}</b>.`, hl: [1], vars: [va, vb(10)], chips: [["left", L]] },
          short ? { label: "skip right", cap: `<code>${v.op}</code> already knows the answer (${v.op === "&&" ? "false AND anything is false" : "true OR anything is true"}), so it <b>skips</b> the right side. <code>++b</code> never runs.`, hl: [1], vars: [va, vb(10)], chips: [["left", L], ["right", "skipped"]] }
            : { label: "evaluate right", cap: `${v.op.length === 1 ? `<code>${v.op}</code> is <b>not</b> short-circuit: it always evaluates both sides.` : "The answer is not known yet, so the right side must be evaluated."} <code>++b</code> runs and <code>b</code> becomes <b>11</b>.`, hl: [1], vars: [va, vb(11)], chips: [["left", L], ["right", "evaluated"]] },
          { label: "print", cap: `Final value of <code>b</code>: <b>${b}</b>.`, hl: [2], vars: [va, vb(b)], out: `b = ${b}` },
        ];
      },
    });
  };
})();
