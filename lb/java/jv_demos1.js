/* ===== Section 1 (Introduction) and Section 2 (Types, variables, Scanner) demos ===== */
(function () {
  "use strict";
  const JV = window.JV, esc = JV.esc, $ = JV.$, $$ = JV.$$;
  const D = JV.demos;

  /* ---------- 1. compile and run flowchart ---------- */
  D.howjava = (host) => {
    const spec = {
      w: 520, h: 820, label: "Java compile and run flowchart",
      nodes: [
        { id: "s", t: "start", x: 190, y: 28, txt: "Start" },
        { id: "src", t: "io", x: 190, y: 100, txt: "Hello.java\n(source code)" },
        { id: "jc", t: "proc", x: 190, y: 185, txt: "javac (compiler)\nchecks syntax & types", w: 200 },
        { id: "er", t: "dec", x: 190, y: 285, txt: "Compile\nerrors?" },
        { id: "fx", t: "proc", x: 420, y: 285, txt: "Fix the errors\nin Hello.java", w: 150 },
        { id: "cl", t: "io", x: 190, y: 385, txt: "Hello.class\n(bytecode)" },
        { id: "ld", t: "proc", x: 190, y: 465, txt: "JVM: Class Loader\nloads Hello.class", w: 200 },
        { id: "vf", t: "proc", x: 190, y: 545, txt: "Bytecode Verifier\nchecks it is safe", w: 200 },
        { id: "ex", t: "proc", x: 190, y: 630, txt: "Execution Engine\ninterpreter + JIT\n→ machine code", w: 210, h: 62 },
        { id: "ou", t: "io", x: 190, y: 725, txt: "Output on screen" },
        { id: "e", t: "end", x: 190, y: 790, txt: "End" },
      ],
      edges: [
        { a: "s", b: "src" }, { a: "src", b: "jc" }, { a: "jc", b: "er" },
        { a: "er", b: "fx", f: "r", t: "l", l: "Yes" }, { a: "fx", b: "src", f: "t", t: "r", via: [[420, 100]] },
        { a: "er", b: "cl", l: "No" }, { a: "cl", b: "ld" }, { a: "ld", b: "vf" }, { a: "vf", b: "ex" }, { a: "ex", b: "ou" }, { a: "ou", b: "e" },
      ],
    };
    const C = {
      s: ["Start", "Start: open an editor (VS Code, IntelliJ, Notepad) and write the program.", []],
      src: ["Source", "Save it as <code>Hello.java</code>. A <b>public</b> class must have the same name as the file.", []],
      jc: ["javac", "<code>javac Hello.java</code> starts the <b>compiler</b>. It reads the source and checks the grammar (syntax) and the types.", [0]],
      er0: ["Errors?", "Decision: did the compiler find an error? Here nothing is wrong, so the answer is <b>No</b>.", [0]],
      er1: ["Errors?", "The compiler found an error: a missing semicolon. The answer is <b>Yes</b>, so no <code>.class</code> file is produced.", [0]],
      fx: ["Fix", "Read the message (file, line, problem), fix the source and compile again.", [0]],
      cl: ["Bytecode", "Compilation succeeded. <code>javac</code> writes <code>Hello.class</code>: <b>bytecode</b>, not machine code. It is the same on every operating system.", [0]],
      ld: ["Load", "<code>java Hello</code> starts the <b>JVM</b>. Its <b>Class Loader</b> finds Hello.class and loads it into memory.", [1]],
      vf: ["Verify", "The <b>Bytecode Verifier</b> checks that the bytecode is valid and safe before anything runs.", [1]],
      ex: ["Execute", "The <b>Execution Engine</b> runs the bytecode. The interpreter starts at once; the <b>JIT compiler</b> turns often-used code into fast machine code.", [1]],
      ou: ["Output", "The program prints <code>Hello KIOT</code> on the screen.", [1]],
      e: ["End", "Done. To run the same <code>.class</code> on another OS you only need a JVM there. <b>Nothing is recompiled.</b>", [1]],
    };
    JV.lab(host, {
      flow: spec, auto: 2300,
      inputs: [{ id: "m", type: "select", label: "Scenario", def: "ok", opts: [["ok", "Program compiles"], ["err", "Syntax error first"]] }],
      code: () => ["$ javac Hello.java      // 1. compile", "$ java Hello            // 2. run on the JVM"],
      make: (v) => {
        const path = v.m === "ok" ? ["s", "src", "jc", "er", "cl", "ld", "vf", "ex", "ou", "e"] : ["s", "src", "jc", "er", "fx", "src", "jc", "er", "cl", "ld", "vf", "ex", "ou", "e"];
        let errSeen = 0;
        return path.map((id, i) => {
          let key = id; if (id === "er") key = v.m === "err" && errSeen++ === 0 ? "er1" : "er0";
          const c = C[key];
          return { label: c[0], cap: c[1], hl: c[2], flow: JV.at(path, i, false), out: id === "ou" || id === "e" ? "Hello KIOT" : key === "er1" ? "Hello.java:3: error: ';' expected" : "" };
        });
      },
    });
  };

  /* ---------- 2. bytecode and operand stack ---------- */
  D.bytecode = (host) => {
    const SRC = ["int a = 5;", "int b = 6;", "int c = a + b;"];
    const BC = [[0, "iconst_5", "push the constant 5", 0], [1, "istore_1", "pop the top into local slot 1 (a)", 0], [2, "bipush 6", "push the constant 6", 1], [4, "istore_2", "pop the top into local slot 2 (b)", 1],
      [5, "iload_1", "push local slot 1 (a)", 2], [6, "iload_2", "push local slot 2 (b)", 2], [7, "iadd", "pop two values, add, push the sum", 2], [8, "istore_3", "pop the sum into local slot 3 (c)", 2], [9, "return", "leave main()", -1]];
    let stack = [], loc = ["args", null, null, null];
    const states = [{ stack: [], loc: loc.slice() }];
    BC.forEach((b) => {
      const op = b[1];
      if (op === "iconst_5") stack.push(5); else if (op.startsWith("bipush")) stack.push(6);
      else if (op === "istore_1") loc[1] = stack.pop(); else if (op === "istore_2") loc[2] = stack.pop(); else if (op === "istore_3") loc[3] = stack.pop();
      else if (op === "iload_1") stack.push(loc[1]); else if (op === "iload_2") stack.push(loc[2]);
      else if (op === "iadd") { const y = stack.pop(), x = stack.pop(); stack.push(x + y); }
      states.push({ stack: stack.slice(), loc: loc.slice() });
    });
    host.innerHTML = `<div class="jgrid3"><div><div class="jhead">Java source</div><pre class="code" data-plain></pre></div>
      <div><div class="jhead">Bytecode (what javac produced)</div><div class="bclist">${BC.map((b) => `<div><i>${b[0]}:</i><span>${b[1]}</span><small>${b[2]}</small></div>`).join("")}</div></div>
      <div><div class="jhead">JVM: operand stack</div><div class="opstack"></div><div class="sub">Local variables</div><div class="locals"></div></div></div><div class="jpl"></div>`;
    const pre = $("pre.code", host); pre.textContent = SRC.join("\n"); KIOT.highlight(pre); pre.classList.add("nums");
    const rows = $$(".bclist > div", host), stackEl = $(".opstack", host), locEl = $(".locals", host);
    const names = ["args", "a", "b", "c"]; let prevLoc = states[0].loc.slice();
    const steps = [{ label: "Start", cap: "<code>javac</code> turned the three statements into <b>9 bytecode instructions</b>. The JVM runs them using an <b>operand stack</b> (a scratch pad) and <b>local variable slots</b>. Slot 0 holds <code>args</code>.", hl: [] }]
      .concat(BC.map((b, i) => ({ label: b[1].split(" ")[0], cap: `Instruction ${b[0]}: <code>${b[1]}</code> — ${b[2]}.`, hl: b[3] >= 0 ? [b[3]] : [] })));
    KIOT.player($(".jpl", host), {
      code: pre, steps, auto: 1700,
      render(i) {
        const st = states[i];
        rows.forEach((r, k) => { r.classList.toggle("on", k === i - 1); r.classList.toggle("done", k < i - 1); });
        stackEl.innerHTML = st.stack.slice().map((x) => `<div>${x}</div>`).join("");
        locEl.innerHTML = st.loc.map((x, k) => `<div class="${prevLoc[k] !== x && i > 0 && st.loc[k] !== null ? "chg" : ""}"><small>slot ${k} · ${names[k]}</small>${x === null ? "·" : x}</div>`).join("");
        prevLoc = st.loc.slice();
      },
    });
  };

  /* ---------- 3. JDK / JRE / JVM nested diagram ---------- */
  D.jdk = (host) => {
    const INFO = {
      jdk: ["<b>JDK (Java Development Kit)</b> = JRE + development tools. You need it to <b>write and compile</b> Java: <code>javac</code> (compiler), <code>java</code> (launcher), <code>jar</code>, <code>javadoc</code>, <code>javap</code>, <code>jdb</code>. Developers install the JDK.", "ok"],
      jre: ["<b>JRE (Java Runtime Environment)</b> = JVM + the core class libraries (<code>java.lang</code>, <code>java.util</code>, <code>java.io</code> …). It is what a program needs to <b>run</b>. Modern installers ship the JDK (which includes everything), but the idea still matters.", "warn"],
      jvm: ["<b>JVM (Java Virtual Machine)</b> = the engine that <b>executes bytecode</b>: class loader, bytecode verifier, interpreter + JIT compiler, garbage collector and the runtime memory areas (heap, stack, method area). It is <b>platform specific</b>: one JVM per operating system.", "bad"],
    };
    host.innerHTML = `<div class="chiprow2"><button data-l="jdk">JDK</button><button data-l="jre">JRE</button><button data-l="jvm">JVM</button><span class="muted" style="align-self:center">Click a layer to see what it holds</span></div>
      <div class="nest" data-n="jdk"><span class="tag">JDK · develop</span><ul class="parts"><li>javac</li><li>java</li><li>jar</li><li>javadoc</li><li>javap</li><li>jdb (debugger)</li></ul>
        <div class="nest" data-n="jre"><span class="tag">JRE · run</span><ul class="parts"><li>java.lang</li><li>java.util</li><li>java.io</li><li>core class libraries</li></ul>
          <div class="nest" data-n="jvm"><span class="tag">JVM · execute bytecode</span><ul class="parts"><li>Class Loader</li><li>Bytecode Verifier</li><li>Interpreter + JIT</li><li>Garbage Collector</li><li>Heap · Stack · Method area</li></ul></div></div></div>
      <div class="verdict ok" data-info></div>`;
    const info = $("[data-info]", host);
    function sel(k) {
      $$(".nest", host).forEach((n) => n.classList.toggle("sel", n.dataset.n === k));
      $$(".chiprow2 button", host).forEach((b) => b.classList.toggle("on", b.dataset.l === k));
      info.className = "verdict " + INFO[k][1]; info.innerHTML = INFO[k][0];
    }
    host.addEventListener("click", (e) => { const b = e.target.closest("[data-l]"); if (b) return sel(b.dataset.l); const n = e.target.closest(".nest"); if (n) { e.stopPropagation(); sel(n.dataset.n); } });
    sel("jdk");
  };

  /* ---------- 4. anatomy of a Java program ---------- */
  D.anatomy = (host) => {
    const T = (g, c, t) => `<span class="tk" data-g="${g}"><span class="tk-${c}">${t}</span></span>`;
    host.innerHTML = `<pre class="anat">${T("cpub", "kw", "public")} ${T("ccls", "kw", "class")} ${T("cname", "ty", "Hello")} {
    ${T("mpub", "kw", "public")} ${T("mstat", "kw", "static")} ${T("mvoid", "ty", "void")} ${T("mmain", "fn", "main")}(${T("margs", "ty", "String[] args")}) {
        ${T("psys", "ty", "System")}.${T("pout", "fn", "out")}.${T("pprint", "fn", "println")}(<span class="tk-str">"Hello KIOT"</span>);
    }
}</pre><div class="jpl"></div>`;
    const S = [
      ["class", ["cpub", "ccls", "cname"], "<b>Class declaration.</b> <code>class Hello</code> creates a blueprint named <code>Hello</code>. All Java code lives inside a class. A <code>public</code> class must be saved in a file with the same name: <code>Hello.java</code>."],
      ["main()", ["mpub", "mstat", "mvoid", "mmain", "margs"], "<b>The main method</b> is the <b>entry point</b>. When you run <code>java Hello</code>, the JVM looks for this method and starts executing here."],
      ["public", ["mpub"], "<code>public</code> is an <b>access modifier</b>. The JVM is outside your class, so <code>main</code> must be visible to it."],
      ["static", ["mstat"], "<code>static</code> means the method belongs to the class, not to an object. The JVM can call <code>main</code> <b>before any object exists</b>."],
      ["void", ["mvoid"], "<code>void</code> is the <b>return type</b>: <code>main</code> returns nothing to the JVM."],
      ["String[] args", ["margs"], "<code>String[] args</code> is an array of <b>command-line arguments</b>. Running <code>java Hello a b</code> gives <code>args[0]</code> = <code>\"a\"</code> and <code>args[1]</code> = <code>\"b\"</code>. The name <code>args</code> is only a convention."],
      ["println", ["psys", "pout", "pprint"], "<code>System</code> is a class, <code>out</code> is its <b>PrintStream</b> object (the console) and <code>println</code> is a method that prints the text, then moves to the next line."],
    ];
    const toks = $$(".tk", host);
    KIOT.player($(".jpl", host), { steps: S.map((s) => ({ label: s[0], cap: s[2], g: s[1] })), auto: 2600, render(i, s) { toks.forEach((t) => t.classList.toggle("on", s.g.includes(t.dataset.g))); } });
  };

  /* ---------- 5. variable name checker ---------- */
  D.names = (host) => {
    const KW = new Set("abstract assert boolean break byte case catch char class const continue default do double else enum extends final finally float for goto if implements import instanceof int interface long native new package private protected public return short static strictfp super switch synchronized this throw throws transient try void volatile while true false null _".split(" "));
    host.innerHTML = `<div class="ctrls"><label for="nmIn">Try a variable name</label><input id="nmIn" type="text" value="studentName" maxlength="30" style="width:210px" autocomplete="off" spellcheck="false"></div>
      <div class="chiprow2">${["age", "total_marks", "2ndYear", "my name", "class", "$price", "studentName", "MAX_SIZE", "Count", "int"].map((x) => `<button type="button">${esc(x)}</button>`).join("")}</div>
      <div class="verdict" data-r></div>`;
    const inp = $("#nmIn", host), r = $("[data-r]", host);
    function check() {
      const s = inp.value;
      let cls, msg;
      if (!s) { cls = "warn"; msg = "Type a name to test it."; }
      else if (/\s/.test(s)) { cls = "bad"; msg = "<b>Invalid.</b> Spaces are not allowed in a name."; }
      else if (/^\d/.test(s)) { cls = "bad"; msg = "<b>Invalid.</b> A name cannot start with a digit."; }
      else if (/[^A-Za-z0-9_$]/.test(s)) { cls = "bad"; msg = `<b>Invalid.</b> Only letters, digits, <code>_</code> and <code>$</code> are allowed (found <code>${esc(s.match(/[^A-Za-z0-9_$]/)[0])}</code>).`; }
      else if (KW.has(s)) { cls = "bad"; msg = `<b>Invalid.</b> <code>${esc(s)}</code> is a reserved word (keyword). Java uses it for itself.`; }
      else if (/^[A-Z0-9_]+$/.test(s) && /[A-Z]/.test(s)) { cls = "ok"; msg = "<b>Valid.</b> ALL_CAPS is the convention for <b>constants</b> (<code>final</code> variables)."; }
      else if (/^[A-Z]/.test(s)) { cls = "warn"; msg = "<b>Valid, but</b> by convention a variable starts with a <b>lowercase</b> letter. Capitalised names are for classes."; }
      else if (/_/.test(s)) { cls = "warn"; msg = "<b>Valid, but</b> Java style is <b>camelCase</b> (<code>totalMarks</code>), not snake_case."; }
      else { cls = "ok"; msg = "<b>Valid</b> and follows the Java naming convention (camelCase)."; }
      r.className = "verdict " + cls; r.innerHTML = msg;
    }
    inp.addEventListener("input", check);
    $(".chiprow2", host).addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) { inp.value = b.textContent; check(); } });
    check();
  };

  /* ---------- 6. memory boxes ---------- */
  D.memory = (host) => {
    const code = ["int age = 25;", "double price = 99.5;", "char grade = 'A';", "boolean passed = true;", 'String name = "Asha";', "age = 26;"];
    const V = [
      { n: "age", t: "int", s: "4 B", v: "25" }, { n: "price", t: "double", s: "8 B", v: "99.5" }, { n: "grade", t: "char", s: "2 B", v: "'A'" },
      { n: "passed", t: "boolean", s: "true/false", v: "true" }, { n: "name", t: "String", s: "reference", v: "→ 0x1A2B" },
    ];
    const caps = [
      "Nothing declared yet. Each variable is a <b>named box</b> in memory with a <b>type</b> that decides its size and what it may hold.",
      "<code>int</code> needs <b>4 bytes</b>. Java reserves a box named <code>age</code> and stores <b>25</b> in it.",
      "<code>double</code> holds decimal numbers and needs <b>8 bytes</b>: a bigger box.",
      "<code>char</code> holds <b>one character</b> (2 bytes, Unicode). Single quotes: <code>'A'</code>.",
      "<code>boolean</code> holds only <code>true</code> or <code>false</code>. It is used in every condition.",
      "<code>String</code> is <b>not primitive</b>. The box <code>name</code> holds a <b>reference</b> (an address). The text lives in the <b>heap</b>.",
      "Assignment replaces the value in the <b>same box</b>. <code>age</code> was 25, now it is <b>26</b>. The type never changes.",
    ];
    JV.lab(host, {
      code, auto: 2100,
      make: () => caps.map((c, i) => {
        const vars = V.slice(0, Math.min(i, 5)).map((x) => ({ ...x }));
        if (i === 6) vars[0].v = "26";
        return { label: i === 0 ? "Start" : i === 6 ? "Reassign" : V[i - 1].t, cap: c, hl: i === 0 ? [] : [i - 1], vars, heap: i >= 5 ? [{ a: "0x1A2B", v: '"Asha"' }] : [] };
      }),
    });
  };

  /* ---------- 7. cast lab ---------- */
  D.cast = (host) => {
    const TYPES = ["byte", "short", "char", "int", "long", "float", "double"], BITS = { byte: 8, short: 16, char: 16, int: 32, long: 64 };
    const WIDEN = { byte: ["short", "int", "long", "float", "double"], short: ["int", "long", "float", "double"], char: ["int", "long", "float", "double"], int: ["long", "float", "double"], long: ["float", "double"], float: ["double"], double: [] };
    const isInt = (t) => t in BITS;
    function parse(str, src) {
      str = String(str).trim();
      if (isInt(src)) {
        if (!/^-?\d+$/.test(str)) throw new Error(`${src} needs a whole number`);
        const x = BigInt(str), lo = src === "char" ? 0n : -(1n << BigInt(BITS[src] - 1)), hi = src === "char" ? 65535n : (1n << BigInt(BITS[src] - 1)) - 1n;
        if (x < lo || x > hi) throw new Error(`${str} does not fit in ${src} (${lo} to ${hi})`);
        return x;
      }
      if (!/^-?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(str)) throw new Error("type a number such as 9.99 or 3.99e10");
      const f = parseFloat(str); return src === "float" ? Math.fround(f) : f;
    }
    function conv(x, src, dst) {
      const wrap = (b) => (dst === "char" ? BigInt.asUintN(16, b) : BigInt.asIntN(BITS[dst], b));
      if (isInt(src) && isInt(dst)) return wrap(x);
      if (isInt(src)) { const n = Number(x); return dst === "float" ? Math.fround(n) : n; }
      if (isInt(dst)) {
        if (Number.isNaN(x)) return 0n;
        const tl = dst === "long", hi = tl ? 2n ** 63n - 1n : 2n ** 31n - 1n, lo = tl ? -(2n ** 63n) : -(2n ** 31n), t = Math.trunc(x);
        const b = t >= Number(hi) ? hi : t <= Number(lo) ? lo : BigInt(t);
        return tl || dst === "int" ? b : wrap(b);
      }
      return dst === "float" ? Math.fround(x) : x;
    }
    function jd(n, fl) {
      if (Number.isNaN(n)) return "NaN"; if (!isFinite(n)) return n > 0 ? "Infinity" : "-Infinity"; if (n === 0) return 1 / n < 0 ? "-0.0" : "0.0";
      const rt = fl ? (s) => Math.fround(parseFloat(s)) : parseFloat; let e, p = 1;
      for (; p <= 17; p++) { e = n.toExponential(p - 1); if (rt(e) === n) break; }
      const [m, ex] = e.split("e"), x = parseInt(ex, 10), a = Math.abs(n), neg = n < 0 ? "-" : "", dg = m.replace("-", "").replace(".", "");
      if (a >= 1e-3 && a < 1e7) { if (x >= 0) { const ip = dg.slice(0, x + 1).padEnd(x + 1, "0"); return neg + ip + "." + (dg.slice(x + 1) || "0"); } return neg + "0." + "0".repeat(-x - 1) + dg; }
      return neg + (dg.length === 1 ? dg + ".0" : dg[0] + "." + dg.slice(1)) + "E" + x;
    }
    const show = (r, t) => (t === "char" ? `'${String.fromCharCode(Number(r))}'  (code ${r})` : isInt(t) ? String(r) : jd(r, t === "float"));
    host.innerHTML = `<div class="ctrls"><label for="cvIn">Value</label><input id="cvIn" type="text" value="9.99" maxlength="22" style="width:150px" autocomplete="off">
      <label for="cvSrc">stored as</label><select id="cvSrc">${TYPES.map((t) => `<option${t === "double" ? " selected" : ""}>${t}</option>`).join("")}</select>
      <label for="cvDst">convert to</label><select id="cvDst">${TYPES.map((t) => `<option${t === "int" ? " selected" : ""}>${t}</option>`).join("")}</select></div>
      <div class="chiprow2" data-presets></div><div data-out></div>`;
    const P = [["(int) 9.99", "9.99", "double", "int"], ["(byte) 130", "130", "int", "byte"], ["(char) 66", "66", "int", "char"], ["int → double", "10", "int", "double"], ["(int) 3.99e10", "3.99e10", "double", "int"], ["int → float", "16777217", "int", "float"], ["(float) 3.14159265358979", "3.14159265358979", "double", "float"]];
    $("[data-presets]", host).innerHTML = P.map((p, i) => `<button type="button" data-i="${i}">${esc(p[0])}</button>`).join("");
    const v = $("#cvIn", host), a = $("#cvSrc", host), b = $("#cvDst", host), o = $("[data-out]", host);
    function run() {
      let x; try { x = parse(v.value, a.value); } catch (err) { o.innerHTML = `<div class="verdict bad"><b>Check the input:</b> ${esc(err.message)}</div>`; return; }
      const src = a.value, dst = b.value, r = conv(x, src, dst), same = src === dst, wid = WIDEN[src].includes(dst);
      let lost = false, why = "";
      if (!same) {
        if (isInt(src) && isInt(dst)) { lost = BigInt(r) !== x; if (lost) why = "the value does not fit, so only the lowest bits are kept"; }
        else if (isInt(src)) { lost = Number.isFinite(r) && BigInt(Math.trunc(r)) !== x; if (lost) why = "float/double cannot store every digit of a big integer"; }
        else if (isInt(dst)) { const t = Math.trunc(x); lost = !(Number(r) === x); if (lost) why = Number(r) !== t ? "the number is outside the range, so it is clamped to the largest/smallest value" : "the fractional part is cut off (truncated, not rounded)"; }
        else { lost = r !== x; if (lost) why = "float keeps only about 7 significant digits"; }
      }
      const bitsLine = isInt(src) && isInt(dst) && !same && (BITS[dst] < BITS[src] || (dst === "char" && src !== "char")) ? `<div><small>Bits kept (${BITS[dst]})</small><b>${BigInt.asUintN(BITS[dst], x).toString(2).padStart(BITS[dst], "0").replace(/(.{4})(?=.)/g, "$1 ")}</b></div>` : "";
      const kind = same ? "Same type" : wid ? "Widening" : "Narrowing", line = same ? `${dst} y = x;` : wid ? `${dst} y = x;        // implicit` : `${dst} y = (${dst}) x;   // explicit cast`;
      const verdict = same ? ["ok", "Same type: nothing to convert."] : wid ? lost ? ["warn", `<b>Widening</b> is automatic, but here some precision is lost: ${why}.`] : ["ok", "<b>Widening</b>: a smaller type goes into a bigger one. Automatic and safe, no cast needed."]
        : lost ? ["bad", `<b>Narrowing</b> needs an explicit cast and <b>data was lost</b>: ${why}.`] : ["warn", "<b>Narrowing</b> needs an explicit cast. Here the value happened to fit, so nothing was lost."];
      o.innerHTML = `<div class="castres" style="margin-top:var(--s3)"><div><small>Original (${src})</small><b>${show(x, src)}</b></div><div class="${lost ? "badb" : "good"}"><small>Result (${dst})</small><b>${show(r, dst)}</b></div><div><small>Kind</small><b>${kind}</b></div>${bitsLine}</div>
        <pre class="code" data-plain style="margin:var(--s3) 0 0">${esc(line)}</pre><div class="verdict ${verdict[0]}" style="margin-top:var(--s3)">${verdict[1]}</div>`;
      const pc = $("pre.code", o); KIOT.highlight(pc);
    }
    host.addEventListener("input", run); host.addEventListener("change", run);
    $("[data-presets]", host).addEventListener("click", (e) => { const t = e.target.closest("button"); if (!t) return; const p = P[+t.dataset.i]; v.value = p[1]; a.value = p[2]; b.value = p[3]; run(); });
    run();
  };

  /* ---------- 8. Scanner: keyboard buffer ---------- */
  D.scanner = (host) => {
    const disp = (c) => (c === "\n" ? "⏎" : c === " " ? "␣" : c);
    const kb = (chars, ptr, rd) => `<div class="jhead">Keyboard buffer (what you typed)</div><div class="kb">${chars.map((c, i) => `<span class="${i < ptr && !(rd && i >= rd[0] && i < rd[1]) ? "gone" : ""}${rd && i >= rd[0] && i < rd[1] ? " rd" : ""}${i === ptr ? " ptr" : ""}${c === "\n" ? " nl" : ""}">${esc(disp(c))}</span>`).join("")}</div><p class="note" style="margin-top:8px">Green = just read · underline = pointer (next character to read) · faded = already consumed</p>`;
    const A = ["2", "5", "\n", "A", "s", "h", "a", " ", "R", "a", "j", "\n"], M = ["7", " ", "3", ".", "5", " ", "H", "e", "l", "l", "o", "\n"];
    const mk = (ch, o) => ({ label: o.label, cap: o.cap, hl: o.hl || [], vars: o.vars || [], out: o.out || "", extra: kb(ch, o.ptr, o.rd) });
    const age = (v) => ({ n: "age", t: "int", v }), name = (v) => ({ n: "name", t: "String", v: `"${v}"` });
    const SC = {
      pit: {
        code: ["Scanner sc = new Scanner(System.in);", 'System.out.print("Age: ");', "int age = sc.nextInt();", 'System.out.print("Name: ");', "String name = sc.nextLine();", 'System.out.println("[" + name + "]");'],
        steps: [
          mk(A, { label: "Typed", cap: "You type <code>25</code>, Enter, <code>Asha Raj</code>, Enter. The buffer holds <b>everything</b>, including both Enter keys (⏎). Nothing has been read yet.", ptr: 0 }),
          mk(A, { label: "Scanner", cap: "<code>new Scanner(System.in)</code> connects the program to the keyboard. The pointer starts at the first character.", hl: [0], ptr: 0 }),
          mk(A, { label: "Prompt", cap: "Prints the prompt. Prompts never read anything.", hl: [1], ptr: 0, out: "Age: " }),
          mk(A, { label: "nextInt()", cap: "<code>nextInt()</code> reads the token <b>25</b> and stops <b>right before</b> the Enter key. The ⏎ is left behind.", hl: [2], ptr: 2, rd: [0, 2], vars: [age(25)], out: "Age: 25" }),
          mk(A, { label: "Prompt", cap: "Prints the second prompt.", hl: [3], ptr: 2, vars: [age(25)], out: "Age: 25\nName: " }),
          mk(A, { label: "nextLine()", cap: "<code>nextLine()</code> reads from the pointer up to the <b>next Enter</b>. The pointer is already <b>on</b> that Enter, so it returns an <b>empty string</b>.", hl: [4], ptr: 3, rd: [2, 3], vars: [age(25), name("")] }),
          mk(A, { label: "Bug!", cap: "<b>The bug:</b> <code>name</code> is empty and <code>Asha Raj</code> is still unread in the buffer. Fix: read the leftover Enter with an extra <code>sc.nextLine()</code> first (see the next scenario).", hl: [5], ptr: 3, vars: [age(25), name("")], out: "Age: 25\nName: \n[]" }),
        ],
      },
      fix: {
        code: ["Scanner sc = new Scanner(System.in);", 'System.out.print("Age: ");', "int age = sc.nextInt();", "sc.nextLine();   // eat the leftover Enter", 'System.out.print("Name: ");', "String name = sc.nextLine();", 'System.out.println("[" + name + "]");'],
        steps: [
          mk(A, { label: "Typed", cap: "Same input: <code>25</code> ⏎ <code>Asha Raj</code> ⏎.", ptr: 0 }),
          mk(A, { label: "nextInt()", cap: "<code>nextInt()</code> reads <b>25</b> and leaves the Enter behind.", hl: [2], ptr: 2, rd: [0, 2], vars: [age(25)], out: "Age: 25" }),
          mk(A, { label: "Eat ⏎", cap: "The extra <code>sc.nextLine()</code> reads the rest of line 1 (just the Enter) and throws it away. The pointer now sits at the start of line 2.", hl: [3], ptr: 3, rd: [2, 3], vars: [age(25)], out: "Age: 25" }),
          mk(A, { label: "Prompt", cap: "Prints the second prompt.", hl: [4], ptr: 3, vars: [age(25)], out: "Age: 25\nName: " }),
          mk(A, { label: "nextLine()", cap: "<code>nextLine()</code> now reads the whole line <b>Asha Raj</b> (spaces included) and consumes the Enter.", hl: [5], ptr: 12, rd: [3, 11], vars: [age(25), name("Asha Raj")] }),
          mk(A, { label: "Print", cap: "Correct result.", hl: [6], ptr: 12, vars: [age(25), name("Asha Raj")], out: "Age: 25\nName: Asha Raj\n[Asha Raj]" }),
        ],
      },
      mix: {
        code: ["Scanner sc = new Scanner(System.in);", "int a = sc.nextInt();", "double d = sc.nextDouble();", "String w = sc.next();", 'System.out.println(a + " " + d + " " + w);'],
        steps: [
          mk(M, { label: "Typed", cap: "You type <code>7 3.5 Hello</code> and press Enter. <code>nextInt</code>, <code>nextDouble</code> and <code>next</code> read <b>tokens</b> separated by whitespace.", ptr: 0 }),
          mk(M, { label: "nextInt()", cap: "Reads the token <b>7</b> as an <code>int</code>.", hl: [1], ptr: 1, rd: [0, 1], vars: [{ n: "a", t: "int", v: 7 }] }),
          mk(M, { label: "nextDouble()", cap: "Skips the space, reads <b>3.5</b> as a <code>double</code>.", hl: [2], ptr: 5, rd: [2, 5], vars: [{ n: "a", t: "int", v: 7 }, { n: "d", t: "double", v: 3.5 }] }),
          mk(M, { label: "next()", cap: "Skips the space, reads the word <b>Hello</b> (one token, stops at whitespace).", hl: [3], ptr: 11, rd: [6, 11], vars: [{ n: "a", t: "int", v: 7 }, { n: "d", t: "double", v: 3.5 }, { n: "w", t: "String", v: '"Hello"' }] }),
          mk(M, { label: "Print", cap: "Prints all three values. A single character would be <code>sc.next().charAt(0)</code>.", hl: [4], ptr: 11, vars: [{ n: "a", t: "int", v: 7 }, { n: "d", t: "double", v: 3.5 }, { n: "w", t: "String", v: '"Hello"' }], out: "7 3.5 Hello" }),
        ],
      },
    };
    JV.lab(host, {
      extra: true, auto: 2500,
      inputs: [{ id: "sc", type: "select", label: "Scenario", def: "pit", opts: [["pit", "Pitfall: nextInt() then nextLine()"], ["fix", "Fixed with an extra nextLine()"], ["mix", "int, double, String on one line"]] }],
      code: (v) => SC[v.sc].code, make: (v) => SC[v.sc].steps,
    });
  };
})();
