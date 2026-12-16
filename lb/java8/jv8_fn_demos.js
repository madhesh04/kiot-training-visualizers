/* ===== Day 8 FN demos: 1D arrays, Arrays class, 2D, jagged ===== */
(function () {
  "use strict";
  const JV = window.JV, H = JV.h8, esc = JV.esc, D = JV.demos, vr = H.vr, arr = H.arr, mem = H.mem, row = H.row;
  const NT = { type: "text", w: 190, max: 30 };

  /* ---------- 1. declare / create / initialise ---------- */
  D.declare = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "st", type: "select", label: "Style", def: "new", opts: [["new", "new int[n] + loop"], ["lit", "initialiser list { }"], ["two", "re-create (new array)"]] }, { id: "n", type: "number", label: "size (n)", def: 4, min: 1, max: 6 }],
    code: (v) => v.st === "new"
      ? ["int[] a;                           // declare: only a reference", `a = new int[${v.n}];                    // create: ${v.n} ints on the heap, all 0`, "for (int i = 0; i < a.length; i++)", "    a[i] = (i + 1) * 10;             // initialise", "System.out.println(a.length);"]
      : v.st === "lit"
        ? [`int[] a = {${[...Array(v.n)].map((_, i) => (i + 1) * 10).join(", ")}};      // declare + create + initialise`, "System.out.println(a.length);", "System.out.println(a[0]);"]
        : ["int[] a;", `a = new int[${v.n}];                    // first array`, "a = new int[]{7, 8, 9};             // a now points to a NEW array", "System.out.println(a.length);"],
    make: (v) => {
      const n = v.n, S = [], zeros = Array(n).fill(0), full = [...Array(n)].map((_, i) => (i + 1) * 10);
      const A1 = (vals, o) => ({ id: "A1", t: `int[${vals.length}]`, html: arr(vals, o) });
      const X = (refs, objs, empty) => mem(refs, objs, empty);
      if (v.st === "new") {
        S.push({ label: "Declare", phase: "BODY", cap: "<b>Declare</b>: <code>int[] a;</code> makes only a <b>reference variable</b>. No array exists yet, so <code>a</code> holds <code>null</code>.", hl: [0], vars: [vr("a", "null", "int[]")], extra: X([{ n: "a  (int[])", v: "null", on: true }], [], "No array yet. a points nowhere.") });
        S.push({ label: "Create", phase: "BODY", cap: `<b>Create</b>: <code>new int[${n}]</code> builds an array of <b>${n}</b> ints on the <b>heap</b>. Java fills every cell with the default value <code>0</code>. Then <code>a</code> stores its address.`, hl: [1], vars: [vr("a", "@A1", "int[]")], chips: [["length", n]], extra: X([{ n: "a  (int[])", v: "@A1 →", on: true }], [A1(zeros, { hit: zeros.map((_, i) => i) })]) });
        const cur = zeros.slice();
        for (let i = 0; i < n; i++) { cur[i] = full[i]; S.push({ label: `a[${i}]`, phase: "BODY", cap: `<code>i = ${i}</code> → <code>a[${i}] = (${i} + 1) * 10 = ${full[i]}</code>. Index starts at <b>0</b> and ends at <b>length − 1</b> = ${n - 1}.`, hl: [2, 3], vars: [vr("a", "@A1", "int[]"), vr("i", i)], chips: [["length", n], ["i", i]], extra: X([{ n: "a  (int[])", v: "@A1 →", on: true }], [A1(cur, { cur: [i] })]) }); }
        S.push({ label: "length", phase: "EXIT", cap: `<code>a.length</code> is the number of cells: <b>${n}</b>. In Java <code>length</code> is a field (no brackets), and it always tells the truth. In C you had to remember the size yourself.`, hl: [4], vars: [vr("a", "@A1", "int[]")], out: String(n), extra: X([{ n: "a  (int[])", v: "@A1 →", on: true }], [A1(cur)]) });
      } else if (v.st === "lit") {
        S.push({ label: "One line", phase: "BODY", cap: `The <b>initialiser list</b> does all three jobs: declares <code>a</code>, creates <b>${n}</b> cells and stores the values. The size is the number of values.`, hl: [0], vars: [vr("a", "@A1", "int[]")], chips: [["length", n]], extra: X([{ n: "a  (int[])", v: "@A1 →", on: true }], [A1(full, { hit: full.map((_, i) => i) })]) });
        S.push({ label: "length", phase: "EXIT", cap: `<code>a.length</code> = <b>${n}</b>.`, hl: [1], vars: [vr("a", "@A1", "int[]")], out: String(n), extra: X([{ n: "a  (int[])", v: "@A1 →", on: true }], [A1(full)]) });
        S.push({ label: "a[0]", phase: "EXIT", cap: "<code>a[0]</code> is the <b>first</b> element. Counting starts at 0.", hl: [2], vars: [vr("a", "@A1", "int[]")], out: n + "\n10", extra: X([{ n: "a  (int[])", v: "@A1 →", on: true }], [A1(full, { cur: [0] })]) });
      } else {
        S.push({ label: "Declare", phase: "BODY", cap: "A reference with no array yet: <code>null</code>.", hl: [0], vars: [vr("a", "null", "int[]")], extra: X([{ n: "a  (int[])", v: "null", on: true }], [], "No array yet.") });
        S.push({ label: "1st array", phase: "BODY", cap: `<code>new int[${n}]</code> creates the first array (<b>A1</b>), all zeros.`, hl: [1], vars: [vr("a", "@A1", "int[]")], extra: X([{ n: "a  (int[])", v: "@A1 →", on: true }], [A1(zeros)]) });
        S.push({ label: "2nd array", phase: "BODY", cap: "<code>new int[]{7, 8, 9}</code> creates a <b>different</b> array (A2). The variable <code>a</code> now points to A2. The size of an array <b>never changes</b>; to \"resize\" you must create a new one. A1 has no reference left, so Java's garbage collector will remove it.", hl: [2], vars: [vr("a", "@A2", "int[]")], extra: X([{ n: "a  (int[])", v: "@A2 →", on: true }], [{ id: "A1", t: `int[${n}]`, html: arr(zeros), dead: true }, { id: "A2", t: "int[3]", html: arr([7, 8, 9], { chg: [0, 1, 2] }) }]) });
        S.push({ label: "length", phase: "EXIT", cap: "<code>a.length</code> reports the <b>new</b> array: 3.", hl: [3], vars: [vr("a", "@A2", "int[]")], out: "3", extra: X([{ n: "a  (int[])", v: "@A2 →", on: true }], [{ id: "A1", t: `int[${n}]`, html: arr(zeros), dead: true }, { id: "A2", t: "int[3]", html: arr([7, 8, 9]) }]) });
      }
      return S;
    },
  });

  /* ---------- 2. index explorer (no steps) ---------- */
  D.idx = (host) => {
    const A = [12, 7, 25, 3, 18];
    host.innerHTML = `<div class="ctrls"><label for="ixI">index i</label><input id="ixI" type="number" value="2" min="-3" max="8" style="width:84px"><span class="muted">a = {12, 7, 25, 3, 18} · a.length = 5 · valid indexes 0 to 4</span></div><div data-a></div><div class="rgrid" data-g style="margin-top:var(--s3)"></div><p class="note" data-n></p>`;
    const I = JV.$("#ixI", host), a = JV.$("[data-a]", host), g = JV.$("[data-g]", host), n = JV.$("[data-n]", host);
    function run() {
      let i = parseInt(I.value, 10); if (!isFinite(i)) i = 2; i = Math.max(-3, Math.min(8, i));
      const ok = i >= 0 && i < 5;
      a.innerHTML = arr(A, ok ? { cur: [i], ptr: { [i]: "a[i]" } } : {});
      g.innerHTML = `<div class="rcell ${ok ? "t" : "f"}"><small>a[${i}]</small><em>${ok ? A[i] : "Exception"}</em></div><div class="rcell"><small>first valid</small><em>0</em></div><div class="rcell"><small>last valid (length − 1)</small><em>4</em></div>`;
      n.innerHTML = ok ? `<code>a[${i}]</code> is inside the array, so Java returns <b>${A[i]}</b>.` : `<b class="warnline">java.lang.ArrayIndexOutOfBoundsException: Index ${i} out of bounds for length 5</b><br>Java <b>checks every index at run time</b> and stops the program with a clear message. <b>Java vs C:</b> C would not complain; it would read or overwrite some other memory and give a garbage value or crash later.`;
    }
    host.addEventListener("input", run); run();
  };

  /* ---------- 3. off-by-one ---------- */
  D.oob = (host) => JV.lab(host, {
    auto: 1100, extra: true,
    inputs: [{ id: "c", type: "select", label: "Loop condition", def: "<", opts: [["<", "i < a.length  (correct)"], ["<=", "i <= a.length  (off by one)"]] }],
    code: (v) => ["int[] a = {4, 8, 15, 16, 23};", `for (int i = 0; i ${v.c} a.length; i++)`, "    System.out.print(a[i] + \" \");"],
    make: (v) => {
      const a = [4, 8, 15, 16, 23], S = []; let out = "";
      S.push({ label: "Start", cap: "An array with <b>5</b> elements: indexes <b>0 to 4</b>.", hl: [0], vars: [vr("a", "@A1", "int[]")], extra: arr(a) });
      const last = v.c === "<" ? 4 : 5;
      for (let i = 0; i <= last; i++) {
        if (i === 5) { S.push({ label: "i=5 💥", phase: "BODY", cap: "<code>5 <= 5</code> is true, so the body runs with <code>i = 5</code>. But <code>a[5]</code> does not exist (the last index is 4). Java throws <b>ArrayIndexOutOfBoundsException</b> and the program stops.", hl: [1, 2], vars: [vr("i", 5)], out: out + "\nException in thread \"main\" java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 5", extra: arr([...a, "?"], { bad: [5], ptr: { 5: "i" } }) + H.exc("Index 5 out of bounds for length 5")}); break; }
        out += a[i] + " ";
        S.push({ label: `i=${i}`, phase: "BODY", cap: `<code>i = ${i}</code>: condition <code>${i} ${v.c} 5</code> is true → print <b>${a[i]}</b>.`, hl: [1, 2], vars: [vr("i", i)], out, extra: arr(a, { cur: [i], ptr: { [i]: "i" } }) });
      }
      if (v.c === "<") S.push({ label: "Done", phase: "EXIT", cap: "<code>i</code> becomes 5; <code>5 &lt; 5</code> is false, so the loop stops. Every element was visited exactly once. Rule: <b>use <code>i &lt; a.length</code></b>.", hl: [1], vars: [vr("i", 5)], out, extra: arr(a, { hit: [0, 1, 2, 3, 4] }) });
      return S;
    },
  });

  /* ---------- 4. read and print ---------- */
  D.arrio = (host) => JV.lab(host, {
    auto: 1100, extra: true,
    inputs: [{ id: "t", type: "text", label: "Input (first number = n)", def: "4 9 2 7 5", w: 190, max: 30 }],
    code: () => ["Scanner sc = new Scanner(System.in);", "int n = sc.nextInt();               // how many numbers", "int[] a = new int[n];", "for (int i = 0; i < n; i++)", "    a[i] = sc.nextInt();            // read one by one", "for (int i = 0; i < n; i++)", "    System.out.print(a[i] + \" \");"],
    make: (v) => {
      const t = H.nums(v.t, 2, 8, [4, 9, 2, 7, 5]), n = Math.max(1, Math.min(t.length - 1, t[0])), toks = t.slice(0, n + 1).map(String), S = [];
      const vals = toks.slice(1).map(Number), cur = Array(n).fill(null);
      const X = (next, a, o, extra) => H.strm(toks, next) + (a ? row("a", arr(a, o)) : "") + (extra || "");
      S.push({ label: "Start", cap: `The user typed <b>${toks.length} numbers</b>. The first is <code>n</code>; the next <b>n</b> fill the array.`, hl: [0], extra: X(0) });
      S.push({ label: "Read n", phase: "BODY", cap: `<code>sc.nextInt()</code> takes the <b>first</b> token, <b>${n}</b>, and stores it in <code>n</code>.`, hl: [1], vars: [vr("n", n)], extra: X(1) });
      S.push({ label: "Create", phase: "BODY", cap: `Now Java knows the size: <code>new int[${n}]</code> → ${n} cells, all 0. <b>Java vs C:</b> the size can be a variable, no fixed limit needed in the code.`, hl: [2], vars: [vr("n", n), vr("a", "@A1", "int[]")], extra: X(1, Array(n).fill(0)) });
      for (let i = 0; i < n; i++) { cur[i] = vals[i]; S.push({ label: `read a[${i}]`, phase: "BODY", cap: `<code>i = ${i}</code>: <code>sc.nextInt()</code> reads <b>${vals[i]}</b> → <code>a[${i}] = ${vals[i]}</code>.`, hl: [3, 4], vars: [vr("n", n), vr("i", i)], extra: X(i + 2, cur.map((x) => (x === null ? 0 : x)), { cur: [i] }) }); }
      let out = "";
      for (let i = 0; i < n; i++) { out += vals[i] + " "; S.push({ label: `print a[${i}]`, phase: "BODY", cap: `Second loop: print <code>a[${i}]</code> = <b>${vals[i]}</b> and a space (<code>print</code>, not <code>println</code>, keeps it on one line).`, hl: [5, 6], vars: [vr("n", n), vr("i", i)], out, extra: X(n + 1, vals, { cur: [i] }) }); }
      S.push({ label: "Done", phase: "EXIT", cap: `Output: <code>${out.trim()}</code>. Two loops: one to <b>fill</b>, one to <b>print</b>.`, hl: [5], out, extra: X(n + 1, vals, { hit: vals.map((_, i) => i) }) });
      return S;
    },
  });

  /* ---------- 5. enhanced for ---------- */
  D.foreach = (host) => JV.lab(host, {
    auto: 1200, extra: true,
    inputs: [{ id: "m", type: "select", label: "Program", def: "print", opts: [["print", "print with for-each"], ["bad", "double with for-each (does not work)"], ["good", "double with classic for (works)"]] }, { id: "t", type: "text", label: "a =", def: "3 8 5 2", w: 160, max: 24 }],
    code: (v) => {
      const hd = "int[] a = {" + H.nums(v.t, 1, 6, [3, 8, 5, 2]).join(", ") + "};";
      if (v.m === "print") return [hd, "for (int x : a)", "    System.out.print(x + \" \");"];
      if (v.m === "bad") return [hd, "for (int x : a)", "    x = x * 2;                     // changes only the copy x", "System.out.println(Arrays.toString(a));"];
      return [hd, "for (int i = 0; i < a.length; i++)", "    a[i] = a[i] * 2;               // changes the real element", "System.out.println(Arrays.toString(a));"];
    },
    make: (v) => {
      const a = H.nums(v.t, 1, 6, [3, 8, 5, 2]), S = [], cur = a.slice(); let out = "";
      S.push({ label: "Start", cap: "The array <code>a</code> on the heap.", hl: [0], vars: [vr("a", "@A1", "int[]")], extra: arr(a) });
      for (let i = 0; i < a.length; i++) {
        if (v.m === "print") { out += a[i] + " "; S.push({ label: `x=${a[i]}`, phase: "BODY", cap: `Round ${i + 1}: <code>x</code> takes a <b>copy</b> of the next element (<code>${a[i]}</code>) and the body prints it. No index, no <code>length</code>, no off-by-one.`, hl: [1, 2], vars: [vr("x", a[i])], out, extra: row("a", arr(a, { cur: [i] })) + row("x", arr([a[i]])) }); }
        else if (v.m === "bad") { S.push({ label: `x=${a[i]}`, phase: "BODY", cap: `Round ${i + 1}: <code>x</code> = copy of <code>a[${i}]</code> = ${a[i]}. <code>x = x * 2</code> makes the <b>copy</b> ${a[i] * 2}. The array cell is <b>untouched</b>; the copy is thrown away next round.`, hl: [1, 2], vars: [vr("x", a[i] * 2)], extra: row("a (real)", arr(a, { cur: [i] })) + row("x (copy)", arr([a[i] * 2], { chg: [0] })) }); }
        else { cur[i] = a[i] * 2; S.push({ label: `a[${i}]`, phase: "BODY", cap: `<code>i = ${i}</code>: <code>a[${i}] = ${a[i]} * 2</code> writes <b>${a[i] * 2}</b> into the real array cell.`, hl: [1, 2], vars: [vr("i", i)], extra: row("a (real)", arr(cur, { chg: [i] })) }); }
      }
      if (v.m === "print") S.push({ label: "Done", phase: "EXIT", cap: "Every element visited once, front to back. Use for-each whenever you only need to <b>read</b> all elements.", hl: [1], out, extra: arr(a, { hit: a.map((_, i) => i) }) });
      else { const res = v.m === "bad" ? a : cur; S.push({ label: "Print", phase: "EXIT", cap: v.m === "bad" ? "The array is <b>unchanged</b>: for-each cannot modify elements of a primitive array. To change elements, use an <b>index</b>." : "Every element is doubled. When you must <b>change</b> elements, use the classic <code>for</code> with an index.", hl: [3], out: "[" + res.join(", ") + "]", extra: arr(res, { hit: v.m === "good" ? res.map((_, i) => i) : [] }) }); }
      return S;
    },
  });

  /* ---------- 6. practice: max / min / sum / reverse ---------- */
  D.arrprac = (host) => JV.lab(host, {
    auto: 1300, extra: true,
    inputs: [{ id: "k", type: "select", label: "Task", def: "max", opts: [["max", "Maximum"], ["min", "Minimum"], ["sum", "Sum"], ["rev", "Reverse in place"]] }, { id: "t", type: "text", label: "a =", def: "4 9 2 7 5", w: 170, max: 26 }],
    code: (v) => {
      const hd = "int[] a = {" + H.nums(v.t, 1, 7, [4, 9, 2, 7, 5]).join(", ") + "};";
      if (v.k === "max") return [hd, "int max = a[0];                      // start with the first", "for (int i = 1; i < a.length; i++)", "    if (a[i] > max)", "        max = a[i];", "System.out.println(max);"];
      if (v.k === "min") return [hd, "int min = a[0];                      // start with the first", "for (int i = 1; i < a.length; i++)", "    if (a[i] < min)", "        min = a[i];", "System.out.println(min);"];
      if (v.k === "sum") return [hd, "int sum = 0;                         // start at zero", "for (int x : a)", "    sum += x;", "System.out.println(sum);"];
      return [hd, "for (int i = 0, j = a.length - 1; i < j; i++, j--) {", "    int t = a[i];", "    a[i] = a[j];", "    a[j] = t;                        // swap the ends, move inwards", "}", "System.out.println(Arrays.toString(a));"];
    },
    make: (v) => {
      const a = H.nums(v.t, 1, 7, [4, 9, 2, 7, 5]), S = [], n = a.length;
      S.push({ label: "Start", cap: `${n} element${n > 1 ? "s" : ""}.`, hl: [0], vars: [vr("a", "@A1", "int[]")], extra: arr(a) });
      if (v.k === "max" || v.k === "min") {
        const mx = v.k === "max", nm = v.k; let best = a[0], bi = 0;
        S.push({ label: `${nm}=a[0]`, phase: "INIT", cap: `Assume the <b>first</b> element is the ${mx ? "largest" : "smallest"} so far: <code>${nm} = ${best}</code>. (Starting with 0 would fail for all-negative / all-large data.)`, hl: [1], vars: [vr(nm, best)], extra: arr(a, { hit: [0], ptr: { 0: nm } }) });
        for (let i = 1; i < n; i++) {
          const better = mx ? a[i] > best : a[i] < best;
          S.push({ label: `i=${i}`, phase: "CHECK", cap: `Compare <code>a[${i}] = ${a[i]}</code> with ${nm} = ${best}: <code>${a[i]} ${mx ? ">" : "<"} ${best}</code> is <b>${better}</b>.`, hl: [2, 3], vars: [vr("i", i), vr(nm, best)], extra: arr(a, { cur: [i], hit: [bi], ptr: { [bi]: nm, [i]: "i" } }) });
          if (better) { best = a[i]; bi = i; S.push({ label: "update", phase: "BODY", cap: `New ${mx ? "largest" : "smallest"}: <code>${nm} = ${best}</code>.`, hl: [4], vars: [vr("i", i), vr(nm, best)], extra: arr(a, { hit: [bi], ptr: { [bi]: nm } }) }); }
        }
        S.push({ label: "Done", phase: "EXIT", cap: `Every element has been compared once. The ${mx ? "maximum" : "minimum"} is <b>${best}</b>, found at index ${bi}. One pass, n − 1 comparisons.`, hl: [5], vars: [vr(nm, best)], out: String(best), extra: arr(a, { hit: [bi], ptr: { [bi]: nm } }) });
      } else if (v.k === "sum") {
        let s = 0; S.push({ label: "sum=0", phase: "INIT", cap: "The accumulator starts at <b>0</b>.", hl: [1], vars: [vr("sum", 0)], extra: arr(a) });
        a.forEach((x, i) => { s += x; S.push({ label: `+${x}`, phase: "BODY", cap: `<code>x = ${x}</code> → <code>sum = ${s - x} + ${x} = ${s}</code>.`, hl: [2, 3], vars: [vr("x", x), vr("sum", s)], extra: arr(a, { cur: [i], hit: a.slice(0, i).map((_, k) => k) }) }); });
        S.push({ label: "Done", phase: "EXIT", cap: `Total = <b>${s}</b>. Average would be <code>(double) sum / a.length</code> = ${(s / n).toFixed(2)}.`, hl: [4], vars: [vr("sum", s)], out: String(s), extra: arr(a, { hit: a.map((_, k) => k) }) });
      } else {
        const b = a.slice();
        for (let i = 0, j = n - 1; i < j; i++, j--) {
          S.push({ label: `i=${i}, j=${j}`, phase: "CHECK", cap: `<code>i = ${i}</code> (left), <code>j = ${j}</code> (right). <code>${i} &lt; ${j}</code> is true → swap the two ends.`, hl: [1], vars: [vr("i", i), vr("j", j)], extra: arr(b, { cur: [i, j], ptr: { [i]: "i", [j]: "j" } }) });
          const t = b[i]; b[i] = b[j]; b[j] = t;
          S.push({ label: "swap", phase: "BODY", cap: `Swap with a temporary: <code>t = ${b[j]}; a[${i}] = ${b[i]}; a[${j}] = ${t}</code>. Only <b>half</b> the loop count is needed.`, hl: [2, 3, 4], vars: [vr("i", i), vr("j", j), vr("t", t)], extra: arr(b, { chg: [i, j], ptr: { [i]: "i", [j]: "j" } }) });
        }
        S.push({ label: "Done", phase: "EXIT", cap: `<code>i</code> and <code>j</code> met or crossed, so the loop stops. The array is reversed <b>in place</b> (no second array).`, hl: [6], out: "[" + b.join(", ") + "]", extra: arr(b, { hit: b.map((_, k) => k) }) });
      }
      return S;
    },
  });

  /* ---------- 7. Arrays class ---------- */
  D.arrcls = (host) => JV.lab(host, {
    auto: 1400, extra: true,
    inputs: [{ id: "m", type: "select", label: "Method", def: "sort", opts: [["sort", "Arrays.sort(a)"], ["fill", "Arrays.fill(a, k)"], ["str", "Arrays.toString(a)"], ["copy", "Arrays.copyOf(a, k)"], ["eq", "Arrays.equals(a, b)"], ["bs", "Arrays.binarySearch(a, k)"]] }, { id: "t", type: "text", label: "a =", def: "9 3 7 1 5", w: 150, max: 24 }, { id: "k", type: "number", label: "k", def: 7, min: 0, max: 12, w: 70 }],
    code: (v) => {
      const hd = "int[] a = {" + H.nums(v.t, 1, 7, [9, 3, 7, 1, 5]).join(", ") + "};";
      return {
        sort: [hd, "Arrays.sort(a);                       // ascending, in place", "System.out.println(Arrays.toString(a));"],
        fill: [hd, `Arrays.fill(a, ${v.k});                      // every cell becomes ${v.k}`, "System.out.println(Arrays.toString(a));"],
        str: [hd, "System.out.println(a);                // prints an address, not the data", "System.out.println(Arrays.toString(a));   // prints the contents"],
        copy: [hd, `int[] b = Arrays.copyOf(a, ${v.k});         // new array of length ${v.k}`, "System.out.println(Arrays.toString(b));"],
        eq: [hd, "int[] b = a.clone();                   // same values, different array", "System.out.println(a == b);", "System.out.println(Arrays.equals(a, b));"],
        bs: [hd, "Arrays.sort(a);                       // binarySearch needs a SORTED array", `int pos = Arrays.binarySearch(a, ${v.k});`, "System.out.println(pos);"],
      }[v.m];
    },
    make: (v) => {
      const a = H.nums(v.t, 1, 7, [9, 3, 7, 1, 5]), S = [], n = a.length, k = v.k, ts = (x) => "[" + x.join(", ") + "]";
      S.push({ label: "Start", cap: "The array <code>a</code>. <code>Arrays</code> lives in <code>java.util</code>, so write <code>import java.util.Arrays;</code> (or <code>java.util.*</code>).", hl: [0], vars: [vr("a", "@A1", "int[]")], extra: arr(a) });
      if (v.m === "sort") {
        const b = a.slice();
        for (let p = 0; p < n - 1; p++) {
          let mi = p; for (let j = p + 1; j < n; j++) if (b[j] < b[mi]) mi = j;
          S.push({ label: `pass ${p + 1}`, phase: "BODY", cap: `Idea (selection style): the smallest of the unsorted part is <b>${b[mi]}</b>; place it at index ${p}. <i>Java's real sort is a faster algorithm, but the result is the same.</i>`, hl: [1], extra: arr(b, { cur: [mi], hit: b.slice(0, p).map((_, i) => i), ptr: { [p]: "next slot", [mi]: mi === p ? "next slot · min" : "min" } }) });
          const t = b[p]; b[p] = b[mi]; b[mi] = t;
        }
        S.push({ label: "Sorted", phase: "BODY", cap: "<code>Arrays.sort(a)</code> sorted the <b>same array</b> in place. It returns nothing, so don't write <code>a = Arrays.sort(a)</code>.", hl: [1], vars: [vr("a", "@A1", "int[]")], extra: arr(b, { hit: b.map((_, i) => i) }) });
        S.push({ label: "Print", phase: "EXIT", cap: "<code>Arrays.toString</code> turns the array into readable text.", hl: [2], out: ts(b), extra: arr(b, { hit: b.map((_, i) => i) }) });
      } else if (v.m === "fill") {
        S.push({ label: "fill", phase: "BODY", cap: `<code>Arrays.fill(a, ${k})</code> writes <b>${k}</b> into every cell. Handy to reset a counter array to a value other than 0.`, hl: [1], extra: arr(Array(n).fill(k), { chg: a.map((_, i) => i) }) });
        S.push({ label: "Print", phase: "EXIT", cap: "Print the contents.", hl: [2], out: ts(Array(n).fill(k)), extra: arr(Array(n).fill(k)) });
      } else if (v.m === "str") {
        S.push({ label: "print(a)", phase: "BODY", cap: "<code>System.out.println(a)</code> does <b>not</b> print the elements. It prints the type and an address such as <code>[I@1b6d3586</code> (the number differs on every run).", hl: [1], out: "[I@1b6d3586", extra: arr(a) + H.exc("[I@1b6d3586   ← type [I = int array, then a hash code")});
        S.push({ label: "toString", phase: "EXIT", cap: "<code>Arrays.toString(a)</code> gives <b>[a0, a1, …]</b>, the format you want when checking your work.", hl: [2], out: "[I@1b6d3586\n" + ts(a), extra: arr(a, { hit: a.map((_, i) => i) }) });
      } else if (v.m === "copy") {
        const b = Array.from({ length: k }, (_, i) => (i < n ? a[i] : 0));
        S.push({ label: "copyOf", phase: "BODY", cap: k > n ? `New length ${k} is <b>longer</b> than ${n}: the extra cells are padded with <b>0</b>.` : k < n ? `New length ${k} is <b>shorter</b> than ${n}: the array is <b>cut</b>.` : "Same length: an exact copy.", hl: [1], extra: row("a", arr(a)) + row("b (new)", arr(b, { chg: b.map((_, i) => i).filter((i) => i >= n) , hit: b.map((_, i) => i).filter((i) => i < n) })) });
        S.push({ label: "Print", phase: "EXIT", cap: "<code>b</code> is a <b>separate</b> array. Changing b does not change a. (Plain <code>b = a</code> would copy only the reference.)", hl: [2], out: ts(b), extra: row("a", arr(a)) + row("b", arr(b)) });
      } else if (v.m === "eq") {
        S.push({ label: "clone", phase: "BODY", cap: "<code>a.clone()</code> makes a second array with the same values. <code>a</code> and <code>b</code> hold <b>different addresses</b>.", hl: [1], extra: mem([{ n: "a", v: "@A1 →", on: true }, { n: "b", v: "@A2 →", on: true }], [{ id: "A1", t: `int[${n}]`, html: arr(a) }, { id: "A2", t: `int[${n}]`, html: arr(a) }]) });
        S.push({ label: "a == b", phase: "BODY", cap: "<code>==</code> compares the <b>references</b> (addresses): @A1 vs @A2 → <b>false</b>.", hl: [2], out: "false", extra: mem([{ n: "a", v: "@A1 →", on: true }, { n: "b", v: "@A2 →", on: true }], [{ id: "A1", t: `int[${n}]`, html: arr(a) }, { id: "A2", t: `int[${n}]`, html: arr(a) }]) });
        S.push({ label: "equals", phase: "EXIT", cap: "<code>Arrays.equals</code> compares <b>length and every element</b> → <b>true</b>. Use this to compare contents.", hl: [3], out: "false\ntrue", extra: row("a", arr(a, { hit: a.map((_, i) => i) })) + row("b", arr(a, { hit: a.map((_, i) => i) })) });
      } else {
        const b = a.slice().sort((x, y) => x - y); let lo = 0, hi = n - 1, found = -1;
        S.push({ label: "sort", phase: "BODY", cap: "<b>Binary search only works on a sorted array</b>, so sort first.", hl: [1], extra: arr(b, { hit: b.map((_, i) => i) }) });
        S.push({ label: "search", phase: "BODY", cap: `Look for <b>${k}</b>. Keep a window [low, high] and halve it.`, hl: [2], extra: arr(b, { ptr: { 0: "low", [n - 1]: "high" } }) });
        while (lo <= hi) {
          const mid = (lo + hi) >> 1;
          if (b[mid] === k) { found = mid; S.push({ label: `mid=${mid}`, phase: "BODY", cap: `mid = ${mid}: <code>${b[mid]} == ${k}</code> → found at index <b>${mid}</b>.`, hl: [2], extra: arr(b, { hit: [mid], ptr: { [lo]: "low", [hi]: "high", [mid]: "mid" } }) }); break; }
          S.push({ label: `mid=${mid}`, phase: "BODY", cap: `mid = ${mid}: <code>${b[mid]}</code> is ${b[mid] < k ? "smaller" : "bigger"} than ${k} → search the ${b[mid] < k ? "right" : "left"} half.`, hl: [2], extra: arr(b, { cur: [mid], dim: b.map((_, i) => i).filter((i) => i < lo || i > hi), ptr: { [lo]: "low", [hi]: "high", [mid]: "mid" } }) });
          if (b[mid] < k) lo = mid + 1; else hi = mid - 1;
        }
        const res = found >= 0 ? found : -(lo) - 1;
        S.push({ label: "Result", phase: "EXIT", cap: found >= 0 ? `Returned the index <b>${found}</b>.` : `Not found. Java returns <code>-(insertion point) - 1</code> = <b>${res}</b>: a <b>negative</b> number means "not present" (it would be inserted at index ${lo}).`, hl: [3], out: String(res), extra: arr(b, found >= 0 ? { hit: [found] } : {}) });
      }
      return S;
    },
  });

  /* ---------- 8. 2D memory ---------- */
  D.twodmem = (host) => JV.lab(host, {
    auto: 1400, extra: true,
    inputs: [{ id: "r", type: "number", label: "rows", def: 3, min: 1, max: 4 }, { id: "c", type: "number", label: "columns", def: 4, min: 1, max: 5 }],
    code: (v) => [`int[][] m = new int[${v.r}][${v.c}];`, `m[${v.r - 1}][${v.c - 1}] = 9;                    // last row, last column`, "System.out.println(m.length);             // number of rows", "System.out.println(m[0].length);          // columns in row 0"],
    make: (v) => {
      const r = v.r, c = v.c, S = [], grid = () => Array.from({ length: r }, () => Array(c).fill(0));
      const picture = (g, o) => {
        const refs = [{ n: "m  (int[][])", v: "@M →", on: true }];
        const objs = [{ id: "M", t: `int[${r}]  (array of rows)`, html: '<div class="arr">' + g.map((_, i) => `<div class="ac"><span class="p"></span><em>→ R${i}</em><small>[${i}]</small></div>`).join("") + "</div>" }];
        g.forEach((rw, i) => objs.push({ id: "R" + i, t: `int[${c}]  (row ${i})`, html: arr(rw, o && o.r === i ? o.o : {}) }));
        return mem(refs, objs);
      };
      const g = grid();
      S.push({ label: "Create", phase: "BODY", cap: `<code>new int[${r}][${c}]</code> builds <b>${r + 1} arrays</b>: one <b>outer</b> array with ${r} references, and <b>${r}</b> row arrays of ${c} ints each (all 0). A 2D array in Java is an <b>array of arrays</b>.`, hl: [0], vars: [vr("m", "@M", "int[][]")], chips: [["rows", r], ["cols", c]], extra: picture(g) });
      g[r - 1][c - 1] = 9;
      S.push({ label: "Set", phase: "BODY", cap: `<code>m[${r - 1}][${c - 1}] = 9</code>: first index picks the <b>row</b> array, second picks the <b>cell</b> inside it.`, hl: [1], vars: [vr("m", "@M", "int[][]")], extra: picture(g, { r: r - 1, o: { chg: [c - 1] } }) });
      S.push({ label: "m.length", phase: "EXIT", cap: `<code>m.length</code> is the length of the <b>outer</b> array = number of <b>rows</b> = ${r}.`, hl: [2], out: String(r), extra: picture(g) });
      S.push({ label: "m[0].length", phase: "EXIT", cap: `<code>m[0].length</code> is the length of <b>row 0</b> = number of <b>columns</b> = ${c}.`, hl: [3], out: r + "\n" + c, extra: picture(g, { r: 0, o: { hit: g[0].map((_, i) => i) } }) });
      return S;
    },
  });

  /* ---------- 9. 2D input and print ---------- */
  D.twodio = (host) => JV.lab(host, {
    auto: 650, extra: true,
    inputs: [{ id: "r", type: "number", label: "rows", def: 2, min: 1, max: 3 }, { id: "c", type: "number", label: "columns", def: 3, min: 1, max: 4 }, { id: "o", type: "select", label: "Print order", def: "row", opts: [["row", "row by row (normal)"], ["col", "column by column"]] }],
    code: (v) => ["Scanner sc = new Scanner(System.in);", "int r = sc.nextInt(), c = sc.nextInt();", "int[][] m = new int[r][c];", "for (int i = 0; i < r; i++)", "    for (int j = 0; j < c; j++)", "        m[i][j] = sc.nextInt();", ...(v.o === "row"
      ? ["for (int i = 0; i < r; i++) {", "    for (int j = 0; j < c; j++)", "        System.out.print(m[i][j] + \" \");", "    System.out.println();", "}"]
      : ["for (int j = 0; j < c; j++) {", "    for (int i = 0; i < r; i++)", "        System.out.print(m[i][j] + \" \");", "    System.out.println();", "}"])],
    make: (v) => {
      const r = v.r, c = v.c, S = [], vals = Array.from({ length: r * c }, (_, k) => k + 1), toks = [r, c, ...vals].map(String);
      const g = Array.from({ length: r }, () => Array(c).fill(0));
      const G = (o, nx) => H.strm(toks, nx) + g.map((rw, i) => H.row("row " + i, arr(rw, o && o.r === i ? o.o : {}))).join("");
      S.push({ label: "Start", cap: `Typed input: <b>${r} ${c}</b> then ${r * c} numbers. Rows first, then the values <b>row by row</b>.`, hl: [0], extra: G(null, 0) });
      S.push({ label: "r, c", phase: "BODY", cap: `<code>r = ${r}</code>, <code>c = ${c}</code>.`, hl: [1], vars: [vr("r", r), vr("c", c)], extra: G(null, 2) });
      S.push({ label: "Create", phase: "BODY", cap: `Create the ${r}×${c} grid of zeros.`, hl: [2], vars: [vr("r", r), vr("c", c)], extra: G(null, 2) });
      let k = 0;
      for (let i = 0; i < r; i++) for (let j = 0; j < c; j++) { g[i][j] = vals[k]; k++; S.push({ label: `m[${i}][${j}]`, phase: "BODY", cap: `<code>i = ${i}, j = ${j}</code>: read <b>${vals[k - 1]}</b> → <code>m[${i}][${j}]</code>. The <b>inner</b> loop (j) runs fastest: the row fills left to right, then the next row starts.`, hl: [3, 4, 5], vars: [vr("i", i), vr("j", j)], extra: G({ r: i, o: { cur: [j] } }, k + 2) }); }
      let out = "";
      if (v.o === "row") {
        for (let i = 0; i < r; i++) { for (let j = 0; j < c; j++) { out += g[i][j] + " "; S.push({ label: `p[${i}][${j}]`, phase: "BODY", cap: `Print <code>m[${i}][${j}]</code> = <b>${g[i][j]}</b>, no new line.`, hl: [7, 8], vars: [vr("i", i), vr("j", j)], out, extra: G({ r: i, o: { cur: [j] } }, toks.length) }); } out = out.replace(/ $/, "") + "\n"; S.push({ label: `row ${i} ✔`, phase: "UPDATE", cap: `Inner loop finished: <code>println()</code> ends row ${i}.`, hl: [9], vars: [vr("i", i)], out, extra: G({ r: i, o: { hit: g[i].map((_, q) => q) } }, toks.length) }); }
      } else {
        for (let j = 0; j < c; j++) { for (let i = 0; i < r; i++) { out += g[i][j] + " "; S.push({ label: `p[${i}][${j}]`, phase: "BODY", cap: `Loops swapped: now <code>i</code> (rows) is the inner loop. Print <code>m[${i}][${j}]</code> = <b>${g[i][j]}</b>.`, hl: [7, 8], vars: [vr("j", j), vr("i", i)], out, extra: G({ r: i, o: { cur: [j] } }, toks.length) }); } out = out.replace(/ $/, "") + "\n"; S.push({ label: `col ${j} ✔`, phase: "UPDATE", cap: `Column ${j} printed down the page. Swapping the two loops walks the grid <b>column by column</b>.`, hl: [9], vars: [vr("j", j)], out, extra: G(null, toks.length) }); }
      }
      S.push({ label: "Done", phase: "EXIT", cap: v.o === "row" ? "Normal print: outer loop = rows, inner loop = columns, <code>println()</code> after each row." : "Same data, different walk. Which loop is outer decides the order.", hl: [5], out: out.trim(), extra: G(null, toks.length) });
      return S;
    },
  });

  /* ---------- 10. jagged ---------- */
  D.jagged = (host) => JV.lab(host, {
    auto: 800, extra: true,
    inputs: [{ id: "t", type: "text", label: "row lengths", def: "1 2 3", w: 120, max: 12 }],
    code: (v) => { const L = H.nums(v.t, 1, 4, [1, 2, 3]).map((x) => Math.max(1, Math.min(5, x))); return [`int[][] j = new int[${L.length}][];            // only the outer array`, ...L.map((x, i) => `j[${i}] = new int[${x}];                      // row ${i}: ${x} column${x > 1 ? "s" : ""}`), "int cnt = 1;", "for (int i = 0; i < j.length; i++)", "    for (int k = 0; k < j[i].length; k++)", "        j[i][k] = cnt++;", "for (int i = 0; i < j.length; i++) {", "    for (int k = 0; k < j[i].length; k++)", "        System.out.print(j[i][k] + \" \");", "    System.out.println();", "}"]; },
    make: (v) => {
      const L = H.nums(v.t, 1, 4, [1, 2, 3]).map((x) => Math.max(1, Math.min(5, x))), R = L.length, S = [], base = R + 1;
      const rows = L.map((x) => null);
      const pic = (o) => mem([{ n: "j  (int[][])", v: "@J →", on: true }], [{ id: "J", t: `int[${R}]  (array of rows)`, html: '<div class="arr">' + rows.map((r, i) => `<div class="ac"><span class="p"></span><em>${r ? "→ R" + i : "null"}</em><small>[${i}]</small></div>`).join("") + "</div>" }, ...rows.map((r, i) => (r ? { id: "R" + i, t: `int[${L[i]}]  (row ${i})`, html: arr(r, o && o.r === i ? o.o : {}) } : { id: "", t: `row ${i}`, html: '<span class="muted">not created yet (null)</span>', nul: true }))]);
      S.push({ label: "Outer", phase: "BODY", cap: `<code>new int[${R}][]</code> creates only the <b>outer</b> array of ${R} references. Every row is <code>null</code> for now, and the row lengths are <b>not fixed yet</b>.`, hl: [0], vars: [vr("j", "@J", "int[][]")], extra: pic() });
      L.forEach((x, i) => { rows[i] = Array(x).fill(0); S.push({ label: `row ${i}`, phase: "BODY", cap: `<code>j[${i}] = new int[${x}]</code> → row ${i} gets <b>${x}</b> column${x > 1 ? "s" : ""}. Rows can have <b>different lengths</b>: that is a <b>jagged array</b>.`, hl: [1 + i], vars: [vr("j", "@J", "int[][]")], extra: pic({ r: i, o: { chg: rows[i].map((_, q) => q) } }) }); });
      let cnt = 1; S.push({ label: "cnt=1", phase: "INIT", cap: "A counter to fill the cells with 1, 2, 3, …", hl: [base], vars: [vr("cnt", 1)], extra: pic() });
      for (let i = 0; i < R; i++) for (let k = 0; k < L[i]; k++) { rows[i][k] = cnt; S.push({ label: `j[${i}][${k}]`, phase: "BODY", cap: `<code>j[${i}][${k}] = ${cnt}</code>. The inner loop uses <b><code>j[${i}].length</code> = ${L[i]}</b>, not a fixed column count.`, hl: [base + 1, base + 2, base + 3], vars: [vr("i", i), vr("k", k), vr("cnt", cnt + 1)], extra: pic({ r: i, o: { cur: [k] } }) }); cnt++; }
      let out = "";
      for (let i = 0; i < R; i++) { for (let k = 0; k < L[i]; k++) { out += rows[i][k] + " "; S.push({ label: `p[${i}][${k}]`, phase: "BODY", cap: `Print <code>j[${i}][${k}]</code> = <b>${rows[i][k]}</b>.`, hl: [base + 4, base + 5, base + 6], vars: [vr("i", i), vr("k", k)], out, extra: pic({ r: i, o: { cur: [k] } }) }); } out = out.replace(/ $/, "") + "\n"; S.push({ label: `row ${i} ✔`, phase: "UPDATE", cap: `Row ${i} done (${L[i]} value${L[i] > 1 ? "s" : ""}). <code>println()</code> starts a new line.`, hl: [base + 7], vars: [vr("i", i)], out, extra: pic({ r: i, o: { hit: rows[i].map((_, q) => q) } }) }); }
      S.push({ label: "Done", phase: "EXIT", cap: "The printed shape follows the <b>row lengths</b>. Always loop to <code>j[i].length</code> for jagged arrays; using one fixed column count would crash with <code>ArrayIndexOutOfBoundsException</code>.", hl: [base + 4], out: out.trim(), extra: pic() });
      return S;
    },
  });
})();
