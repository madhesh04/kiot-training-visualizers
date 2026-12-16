/* ===== Day 8 AN demos: two pointers, prefix sum, frequency counting ===== */
(function () {
  "use strict";
  const JV = window.JV, H = JV.h8, D = JV.demos, vr = H.vr, arr = H.arr, row = H.row;
  const ts = (x) => "[" + x.join(", ") + "]";
  const A = (a) => "{" + a.join(", ") + "}";

  /* ---------- 1. concept: two patterns ---------- */
  D.tpconcept = (host) => JV.lab(host, {
    auto: 1200, extra: true,
    inputs: [{ id: "p", type: "select", label: "Pattern", def: "opp", opts: [["opp", "Opposite ends: is it a palindrome?"], ["fast", "Slow / fast: remove duplicates (sorted)"]] }, { id: "t", type: "text", label: "a =", def: "1 2 3 2 1", w: 170, max: 24 }],
    code: (v) => {
      const a = H.nums(v.t, 1, 8, [1, 2, 3, 2, 1]);
      if (v.p === "opp") return [`int[] a = ${A(a)};`, "int i = 0, j = a.length - 1;      // both ends", "boolean pal = true;", "while (i < j) {", "    if (a[i] != a[j]) { pal = false; break; }", "    i++; j--;                     // move towards the middle", "}", "System.out.println(pal);"];
      const s = a.slice().sort((x, y) => x - y);
      return [`int[] a = ${A(s)};        // sorted`, "int slow = 0;                       // last unique position", "for (int fast = 1; fast < a.length; fast++)", "    if (a[fast] != a[slow])", "        a[++slow] = a[fast];          // keep it", "System.out.println(slow + 1);", "System.out.println(Arrays.toString(Arrays.copyOf(a, slow + 1)));"];
    },
    make: (v) => {
      const S = [];
      if (v.p === "opp") {
        const a = H.nums(v.t, 1, 8, [1, 2, 3, 2, 1]); let i = 0, j = a.length - 1, pal = true;
        S.push({ label: "Start", cap: "Two pointers = two index variables. For a palindrome, the <b>first</b> and <b>last</b> must match, then the second and second-last, and so on.", hl: [0], extra: arr(a) });
        S.push({ label: "Place", phase: "INIT", cap: "<code>i</code> starts at the <b>left</b> end, <code>j</code> at the <b>right</b> end.", hl: [1, 2], vars: [vr("i", i), vr("j", j)], extra: arr(a, { ptr: { [i]: "i", [j]: "j" } }) });
        while (i < j) {
          const eq = a[i] === a[j];
          S.push({ label: `a[${i}] vs a[${j}]`, phase: "CHECK", cap: `<code>${i} &lt; ${j}</code> is true. Compare <code>a[${i}] = ${a[i]}</code> with <code>a[${j}] = ${a[j]}</code>: ${eq ? "<b>equal</b>" : "<b>different</b>"}.`, hl: [3, 4], vars: [vr("i", i), vr("j", j)], extra: arr(a, { cur: [i, j], ptr: { [i]: "i", [j]: "j" } }) });
          if (!eq) { pal = false; S.push({ label: "mismatch", phase: "EXIT", cap: "A mismatch means it is <b>not</b> a palindrome. <code>break</code>: no need to look further.", hl: [4], vars: [vr("pal", false, "boolean")], extra: arr(a, { bad: [i, j] }) }); break; }
          i++; j--;
          S.push({ label: "move", phase: "UPDATE", cap: `Move inwards: <code>i = ${i}</code>, <code>j = ${j}</code>.`, hl: [5], vars: [vr("i", i), vr("j", j)], extra: arr(a, { dim: a.map((_, k) => k).filter((k) => k < i || k > j), ptr: { [i]: "i", [j]: "j" } }) });
        }
        if (pal) S.push({ label: "i ≥ j", phase: "EXIT", cap: `<code>${i} &lt; ${j}</code> is false: the pointers met or crossed, every pair matched.`, hl: [3], vars: [vr("pal", true, "boolean")], extra: arr(a, { hit: a.map((_, k) => k) }) });
        S.push({ label: "Print", phase: "EXIT", cap: `Result: <b>${pal}</b>. Only <b>n/2</b> comparisons, one pass.`, hl: [7], out: String(pal), extra: arr(a, pal ? { hit: a.map((_, k) => k) } : { bad: [i, j] }) });
      } else {
        const a = H.nums(v.t, 1, 8, [1, 2, 3, 2, 1]).sort((x, y) => x - y), b = a.slice(); let slow = 0;
        S.push({ label: "Start", cap: "Sorted array: duplicates sit <b>next to each other</b>. <code>slow</code> marks the end of the unique part; <code>fast</code> scans ahead.", hl: [0], extra: arr(b) });
        S.push({ label: "slow=0", phase: "INIT", cap: "<code>a[0]</code> is always unique, so <code>slow = 0</code>.", hl: [1], vars: [vr("slow", 0)], extra: arr(b, { hit: [0], ptr: { 0: "slow" } }) });
        for (let f = 1; f < b.length; f++) {
          const diff = b[f] !== b[slow];
          S.push({ label: `fast=${f}`, phase: "CHECK", cap: `<code>fast = ${f}</code>: <code>a[${f}] = ${b[f]}</code> vs <code>a[slow] = ${b[slow]}</code> → ${diff ? "<b>new value</b>" : "<b>duplicate</b>, skip it"}.`, hl: [2, 3], vars: [vr("slow", slow), vr("fast", f)], extra: arr(b, { cur: [f], hit: Array.from({ length: slow + 1 }, (_, k) => k), ptr: { [slow]: "slow", [f]: slow === f ? "slow, fast" : "fast" } }) });
          if (diff) { slow++; b[slow] = b[f]; S.push({ label: "keep", phase: "BODY", cap: `<code>slow</code> moves to ${slow} and <code>a[${slow}] = ${b[f]}</code>: the unique part grows by one.`, hl: [4], vars: [vr("slow", slow), vr("fast", f)], extra: arr(b, { chg: [slow], hit: Array.from({ length: slow }, (_, k) => k), ptr: { [slow]: "slow", [f]: slow === f ? "slow, fast" : "fast" } }) }); }
        }
        const u = b.slice(0, slow + 1);
        S.push({ label: "Done", phase: "EXIT", cap: `The first <b>${slow + 1}</b> cells hold the unique values in order. One pass, no extra array.`, hl: [5, 6], out: slow + 1 + "\n" + ts(u), extra: arr(b, { hit: u.map((_, k) => k), dim: b.map((_, k) => k).filter((k) => k > slow) }) });
      }
      return S;
    },
  });

  /* ---------- 2. pair with target sum ---------- */
  D.pairsum = (host) => JV.lab(host, {
    auto: 1300, extra: true,
    inputs: [{ id: "t", type: "text", label: "sorted a =", def: "2 4 7 11 15 20", w: 190, max: 28 }, { id: "k", type: "number", label: "target", def: 18, min: 0, max: 60, w: 74 }],
    code: (v) => { const a = H.nums(v.t, 2, 8, [2, 4, 7, 11, 15, 20]).sort((x, y) => x - y); return [`int[] a = ${A(a)};      // sorted`, `int target = ${v.k};`, "int i = 0, j = a.length - 1;", "while (i < j) {", "    int s = a[i] + a[j];", "    if (s == target) {", "        System.out.println(a[i] + \" + \" + a[j] + \" = \" + target);", "        break;", "    } else if (s < target)", "        i++;                          // need a bigger sum", "    else", "        j--;                          // need a smaller sum", "}", "if (i >= j) System.out.println(\"No pair\");"]; },
    make: (v) => {
      const a = H.nums(v.t, 2, 8, [2, 4, 7, 11, 15, 20]).sort((x, y) => x - y), n = a.length, T = v.k, S = []; let i = 0, j = n - 1, cmp = 0;
      S.push({ label: "Start", cap: `Find two numbers that add up to <b>${T}</b>. Because the array is <b>sorted</b>, we never need to try every pair.`, hl: [0, 1], extra: arr(a), chips: [["n", n]] });
      S.push({ label: "Place", phase: "INIT", cap: "<code>i</code> at the smallest, <code>j</code> at the largest.", hl: [2], vars: [vr("i", i), vr("j", j)], extra: arr(a, { ptr: { [i]: "i", [j]: "j" } }) });
      let found = false;
      while (i < j) {
        const s = a[i] + a[j]; cmp++;
        S.push({ label: `sum=${s}`, phase: "CHECK", cap: `<code>s = a[${i}] + a[${j}] = ${a[i]} + ${a[j]} = ${s}</code>. Compare with the target ${T}: ${s === T ? "<b>equal</b>" : s < T ? "<b>too small</b>" : "<b>too big</b>"}.`, hl: [3, 4, 5], vars: [vr("i", i), vr("j", j), vr("s", s)], chips: [["checks", cmp]], extra: arr(a, { cur: [i, j], ptr: { [i]: "i", [j]: "j" } }) });
        if (s === T) { found = true; S.push({ label: "Found", phase: "EXIT", cap: `<b>Found:</b> ${a[i]} + ${a[j]} = ${T}. Done after only <b>${cmp}</b> check${cmp > 1 ? "s" : ""}; trying all pairs would need up to ${(n * (n - 1)) / 2}.`, hl: [6, 7], out: `${a[i]} + ${a[j]} = ${T}`, chips: [["checks", cmp]], extra: arr(a, { hit: [i, j], ptr: { [i]: "i", [j]: "j" } }) }); break; }
        if (s < T) { i++; S.push({ label: "i++", phase: "UPDATE", cap: `${s} is too small. The only way to get <b>bigger</b> is a larger left number: <code>i++</code> (the smaller number at <code>a[${i - 1}]</code> can never work).`, hl: [8, 9], vars: [vr("i", i), vr("j", j)], chips: [["checks", cmp]], extra: arr(a, { dim: a.map((_, k) => k).filter((k) => k < i || k > j), ptr: { [i]: "i", [j]: "j" } }) }); }
        else { j--; S.push({ label: "j--", phase: "UPDATE", cap: `${s} is too big. Take a <b>smaller</b> right number: <code>j--</code> (the value ${a[j + 1]} can never work).`, hl: [10, 11], vars: [vr("i", i), vr("j", j)], chips: [["checks", cmp]], extra: arr(a, { dim: a.map((_, k) => k).filter((k) => k < i || k > j), ptr: { [i]: "i", [j]: "j" } }) }); }
      }
      if (!found) { S.push({ label: "i ≥ j", phase: "EXIT", cap: "The pointers met: every candidate was ruled out.", hl: [3], vars: [vr("i", i), vr("j", j)], extra: arr(a, { bad: [Math.min(i, n - 1)] }) }); S.push({ label: "No pair", phase: "EXIT", cap: "<code>i &gt;= j</code> → print <b>No pair</b>.", hl: [13], out: "No pair", extra: arr(a) }); }
      return S;
    },
  });

  /* ---------- 3. move zeros ---------- */
  D.movezeros = (host) => JV.lab(host, {
    auto: 1100, extra: true,
    inputs: [{ id: "t", type: "text", label: "a =", def: "0 1 0 3 12", w: 170, max: 24 }],
    code: (v) => [`int[] a = ${A(H.nums(v.t, 2, 8, [0, 1, 0, 3, 12]))};`, "int pos = 0;                         // next place for a non-zero", "for (int i = 0; i < a.length; i++) {", "    if (a[i] != 0) {", "        int t = a[i]; a[i] = a[pos]; a[pos] = t;", "        pos++;", "    }", "}", "System.out.println(Arrays.toString(a));"],
    make: (v) => {
      const a = H.nums(v.t, 2, 8, [0, 1, 0, 3, 12]), S = []; let pos = 0;
      S.push({ label: "Start", cap: "Goal: move all zeros to the end and keep the <b>order</b> of the other numbers, <b>in place</b>.", hl: [0], extra: arr(a) });
      S.push({ label: "pos=0", phase: "INIT", cap: "<code>pos</code> = where the next non-zero value belongs. Everything left of <code>pos</code> is already done.", hl: [1], vars: [vr("pos", 0)], extra: arr(a, { ptr: { 0: "pos" } }) });
      for (let i = 0; i < a.length; i++) {
        const nz = a[i] !== 0;
        S.push({ label: `i=${i}`, phase: "CHECK", cap: `<code>a[${i}] = ${a[i]}</code> is ${nz ? "<b>not zero</b>: it must go to <code>pos</code>." : "<b>zero</b>: skip it."}`, hl: [2, 3], vars: [vr("i", i), vr("pos", pos)], extra: arr(a, { cur: [i], hit: Array.from({ length: pos }, (_, k) => k), ptr: { [pos]: "pos", [i]: i === pos ? "pos, i" : "i" } }) });
        if (nz) { const t = a[i]; a[i] = a[pos]; a[pos] = t; S.push({ label: "swap", phase: "BODY", cap: i === pos ? `<code>i == pos</code>: swapping with itself changes nothing; <code>pos</code> moves on.` : `Swap <code>a[${i}]</code> with <code>a[${pos}]</code>: the non-zero value moves to the front, the zero goes behind.`, hl: [4, 5], vars: [vr("i", i), vr("pos", pos + 1)], extra: arr(a, { chg: i === pos ? [pos] : [i, pos], hit: Array.from({ length: pos }, (_, k) => k), ptr: { [pos + 1]: "pos", [i]: i === pos + 1 ? "pos, i" : "i" } }) }); pos++; }
      }
      S.push({ label: "Done", phase: "EXIT", cap: "One pass, no second array: <b>O(n)</b> time, <b>O(1)</b> extra space.", hl: [8], out: ts(a), extra: arr(a, { hit: a.map((_, k) => k).filter((k) => a[k] !== 0), dim: a.map((_, k) => k).filter((k) => a[k] === 0) }) });
      return S;
    },
  });

  /* ---------- 4. reverse (array / word) ---------- */
  D.tprev = (host) => JV.lab(host, {
    auto: 1100, extra: true,
    inputs: [{ id: "m", type: "select", label: "Reverse", def: "arr", opts: [["arr", "an int array"], ["str", "a word (char array)"]] }, { id: "t", type: "text", label: "a =", def: "1 2 3 4 5 6", w: 160, max: 24 }, { id: "w", type: "text", label: "word", def: "KIOT", w: 100, max: 8 }],
    code: (v) => v.m === "arr"
      ? [`int[] a = ${A(H.nums(v.t, 2, 8, [1, 2, 3, 4, 5, 6]))};`, "int i = 0, j = a.length - 1;", "while (i < j) {", "    int t = a[i]; a[i] = a[j]; a[j] = t;", "    i++; j--;", "}", "System.out.println(Arrays.toString(a));"]
      : [`char[] c = "${(v.w.replace(/[^A-Za-z0-9]/g, "") || "KIOT").slice(0, 8)}".toCharArray();`, "int i = 0, j = c.length - 1;", "while (i < j) {", "    char t = c[i]; c[i] = c[j]; c[j] = t;", "    i++; j--;", "}", "System.out.println(new String(c));"],
    make: (v) => {
      const a = v.m === "arr" ? H.nums(v.t, 2, 8, [1, 2, 3, 4, 5, 6]) : [...((v.w.replace(/[^A-Za-z0-9]/g, "") || "KIOT").slice(0, 8))], S = []; let i = 0, j = a.length - 1;
      S.push({ label: "Start", cap: `${a.length} ${v.m === "arr" ? "numbers" : "characters"}. The same two-pointer swap reverses an array or a word.`, hl: [0], extra: arr(a) });
      S.push({ label: "Place", phase: "INIT", cap: "Pointers at both ends.", hl: [1], vars: [vr("i", i), vr("j", j)], extra: arr(a, { ptr: { [i]: "i", [j]: "j" } }) });
      while (i < j) {
        S.push({ label: `swap ${i},${j}`, phase: "BODY", cap: `<code>${i} &lt; ${j}</code> → swap <code>${a[i]}</code> and <code>${a[j]}</code>.`, hl: [2, 3], vars: [vr("i", i), vr("j", j)], extra: arr(a, { cur: [i, j], ptr: { [i]: "i", [j]: "j" } }) });
        const t = a[i]; a[i] = a[j]; a[j] = t;
        S.push({ label: "move", phase: "UPDATE", cap: `After the swap: <code>i++</code>, <code>j--</code> → <code>i = ${i + 1}</code>, <code>j = ${j - 1}</code>.`, hl: [4], vars: [vr("i", i + 1), vr("j", j - 1)], extra: arr(a, { chg: [i, j], ptr: { [i + 1]: "i", [j - 1]: i + 1 === j - 1 ? "i, j" : "j" } }) });
        i++; j--;
      }
      S.push({ label: "Done", phase: "EXIT", cap: `<code>${i} &lt; ${j}</code> is false → stop. ${a.length % 2 ? "The middle element stays where it is." : "All elements were swapped in pairs."}`, hl: [5, 6], out: v.m === "arr" ? ts(a) : a.join(""), extra: arr(a, { hit: a.map((_, k) => k) }) });
      return S;
    },
  });

  /* ---------- 5. prefix sum ---------- */
  D.prefix = (host) => JV.lab(host, {
    auto: 1000, extra: true,
    inputs: [{ id: "t", type: "text", label: "a =", def: "3 1 4 1 5 9 2 6", w: 190, max: 28 }, { id: "l", type: "number", label: "l", def: 2, min: 0, max: 7, w: 62 }, { id: "r", type: "number", label: "r", def: 5, min: 0, max: 7, w: 62 }],
    code: (v) => { const a = H.nums(v.t, 2, 8, [3, 1, 4, 1, 5, 9, 2, 6]), n = a.length, r = Math.min(v.r, n - 1), l = Math.min(v.l, r); return [`int[] a = ${A(a)};`, "int[] pre = new int[a.length + 1];      // pre[0] = 0", "for (int i = 0; i < a.length; i++)", "    pre[i + 1] = pre[i] + a[i];", `int l = ${l}, r = ${r};`, "int rangeSum = pre[r + 1] - pre[l];", "System.out.println(rangeSum);"]; },
    make: (v) => {
      const a = H.nums(v.t, 2, 8, [3, 1, 4, 1, 5, 9, 2, 6]), n = a.length, r = Math.min(v.r, n - 1), l = Math.min(v.l, r), pre = Array(n + 1).fill(null), S = [];
      const X = (o, p2) => row("a", arr(a, o)) + row("pre", arr(pre.map((x) => (x === null ? 0 : x)), p2 || {}));
      pre[0] = 0;
      S.push({ label: "Start", cap: "Many questions like \"sum of elements from index l to r\" are asked again and again. Add them up each time is slow; <b>precompute</b> once.", hl: [0], extra: X() });
      S.push({ label: "pre[0]=0", phase: "INIT", cap: `<code>pre</code> has <b>n + 1</b> cells. <code>pre[k]</code> = sum of the <b>first k</b> elements. <code>pre[0] = 0</code> (nothing added yet).`, hl: [1], extra: X({}, { hit: [0] }) });
      for (let i = 0; i < n; i++) { pre[i + 1] = pre[i] + a[i]; S.push({ label: `pre[${i + 1}]`, phase: "BODY", cap: `<code>pre[${i + 1}] = pre[${i}] + a[${i}] = ${pre[i]} + ${a[i]} = ${pre[i + 1]}</code>. Each cell = previous total + the new element.`, hl: [2, 3], vars: [vr("i", i)], extra: X({ cur: [i] }, { chg: [i + 1], hit: Array.from({ length: i + 1 }, (_, k) => k) }) }); }
      S.push({ label: "Query", phase: "INIT", cap: `Question: sum of <code>a[${l}..${r}]</code>.`, hl: [4], vars: [vr("l", l), vr("r", r)], extra: X({ hit: Array.from({ length: r - l + 1 }, (_, k) => k + l) }) });
      const sum = pre[r + 1] - pre[l];
      S.push({ label: "Subtract", phase: "BODY", cap: `<code>pre[r + 1] - pre[l] = pre[${r + 1}] - pre[${l}] = ${pre[r + 1]} - ${pre[l]} = ${sum}</code>. The first ${l} elements cancel out, leaving exactly <code>a[${l}..${r}]</code>. <b>One subtraction</b>, however long the range.`, hl: [5], vars: [vr("rangeSum", sum)], extra: X({ hit: Array.from({ length: r - l + 1 }, (_, k) => k + l) }, { cur: [l, r + 1] }) });
      S.push({ label: "Print", phase: "EXIT", cap: `Check by hand: ${a.slice(l, r + 1).join(" + ")} = <b>${sum}</b>. ✔`, hl: [6], out: String(sum), extra: X({ hit: Array.from({ length: r - l + 1 }, (_, k) => k + l) }, { hit: [l, r + 1] }) });
      return S;
    },
  });

  /* ---------- 6. equilibrium index ---------- */
  D.equil = (host) => JV.lab(host, {
    auto: 1300, extra: true,
    inputs: [{ id: "t", type: "text", label: "a =", def: "1 7 3 6 5 6", w: 190, max: 28 }],
    code: (v) => [`int[] a = ${A(H.nums(v.t, 2, 8, [1, 7, 3, 6, 5, 6]))};`, "int total = 0;", "for (int x : a) total += x;", "int left = 0, ans = -1;", "for (int i = 0; i < a.length; i++) {", "    int right = total - left - a[i];", "    if (left == right) { ans = i; break; }", "    left += a[i];", "}", "System.out.println(ans);"],
    make: (v) => {
      const a = H.nums(v.t, 2, 8, [1, 7, 3, 6, 5, 6]), n = a.length, S = [], total = a.reduce((s, x) => s + x, 0); let left = 0, ans = -1;
      const split = (i) => arr(a, { hit: Array.from({ length: i }, (_, k) => k), cur: [i], chg: Array.from({ length: n - i - 1 }, (_, k) => k + i + 1), ptr: { [i]: "pivot" } });
      S.push({ label: "Start", cap: "<b>Equilibrium index</b>: an index where the sum of everything to its <b>left</b> equals the sum of everything to its <b>right</b> (the element itself is not counted).", hl: [0], extra: arr(a) });
      S.push({ label: "total", phase: "INIT", cap: `One pass to get the total: <b>${total}</b>. With it, the right sum is never recomputed: <code>right = total - left - a[i]</code>.`, hl: [1, 2], vars: [vr("total", total)], extra: arr(a) });
      S.push({ label: "left=0", phase: "INIT", cap: "Nothing is to the left of index 0, so <code>left = 0</code>. <code>ans = -1</code> means \"none found yet\".", hl: [3], vars: [vr("total", total), vr("left", 0), vr("ans", -1)], extra: arr(a) });
      for (let i = 0; i < n; i++) {
        const right = total - left - a[i], eq = left === right;
        S.push({ label: `i=${i}`, phase: "CHECK", cap: `<code>i = ${i}</code>: left = ${left}, <code>a[${i}] = ${a[i]}</code>, right = ${total} − ${left} − ${a[i]} = <b>${right}</b>. ${eq ? "<b>left == right</b> ✔" : `${left} ≠ ${right}`}`, hl: [4, 5, 6], vars: [vr("i", i), vr("left", left), vr("right", right)], extra: split(i) });
        if (eq) { ans = i; S.push({ label: "Found", phase: "EXIT", cap: `Equilibrium index = <b>${i}</b>. Green cells (left) add to ${left}; amber cells (right) add to ${right}.`, hl: [6], vars: [vr("ans", i)], extra: split(i) }); break; }
        left += a[i]; S.push({ label: "left+=", phase: "UPDATE", cap: `Not balanced. Move the pivot: <code>left += a[${i}]</code> → left = ${left}.`, hl: [7], vars: [vr("i", i), vr("left", left)], extra: arr(a, { hit: Array.from({ length: i + 1 }, (_, k) => k) }) });
      }
      S.push({ label: "Print", phase: "EXIT", cap: ans >= 0 ? `Prints <b>${ans}</b>.` : "The loop ended without a balance, so <code>ans</code> is still <b>-1</b> (no equilibrium index).", hl: [9], out: String(ans), extra: ans >= 0 ? split(ans) : arr(a) });
      return S;
    },
  });

  /* ---------- 7. frequency counting ---------- */
  D.freq = (host) => JV.lab(host, {
    auto: 900, extra: true,
    inputs: [{ id: "m", type: "select", label: "Count", def: "digits", opts: [["digits", "digits 0–9 in an int array"], ["letters", "letters in a word"]] }, { id: "t", type: "text", label: "numbers (0–9)", def: "3 1 3 2 1 3 9", w: 150, max: 24 }, { id: "w", type: "text", label: "word (a–z)", def: "banana", w: 110, max: 10 }],
    code: (v) => v.m === "digits"
      ? [`int[] a = ${A(H.nums(v.t, 1, 10, [3, 1, 3, 2, 1, 3, 9]).map((x) => ((x % 10) + 10) % 10))};`, "int[] cnt = new int[10];              // one counter per digit 0..9", "for (int x : a)", "    cnt[x]++;                         // the VALUE is the index", "for (int d = 0; d < 10; d++)", "    if (cnt[d] > 0)", "        System.out.println(d + \" -> \" + cnt[d]);"]
      : [`String s = "${(v.w.toLowerCase().replace(/[^a-z]/g, "") || "banana").slice(0, 10)}";`, "int[] cnt = new int[26];              // a..z", "for (char ch : s.toCharArray())", "    cnt[ch - 'a']++;                  // 'a' -> 0, 'b' -> 1 ...", "for (int k = 0; k < 26; k++)", "    if (cnt[k] > 0)", "        System.out.println((char) ('a' + k) + \" -> \" + cnt[k]);"],
    make: (v) => {
      const dig = v.m === "digits", S = [];
      const items = dig ? H.nums(v.t, 1, 10, [3, 1, 3, 2, 1, 3, 9]).map((x) => ((x % 10) + 10) % 10) : [...(v.w.toLowerCase().replace(/[^a-z]/g, "") || "banana").slice(0, 10)];
      const size = dig ? 10 : 26, labs = dig ? [...Array(10).keys()].map(String) : [..."abcdefghijklmnopqrstuvwxyz"], cnt = Array(size).fill(0), idx = (x) => (dig ? x : x.charCodeAt(0) - 97);
      const C = (o) => row("cnt", arr(cnt, Object.assign({ lab: labs, sm: !dig }, o || {}))), I = (cur) => row(dig ? "a" : "s", arr(items, { cur: cur === undefined ? [] : [cur], hit: cur === undefined ? [] : [], lab: items.map((_, k) => k) }));
      S.push({ label: "Start", cap: dig ? "Count how many times each digit appears. Idea: a <b>counter array</b> where the <b>value itself is the index</b>." : "Count how many times each letter appears. There are 26 letters, so use 26 counters; the letter decides the index.", hl: [0], extra: I() });
      S.push({ label: "Counters", phase: "INIT", cap: `<code>new int[${size}]</code>: ${size} counters, all 0. <code>cnt[${dig ? "d" : "k"}]</code> will hold how many times ${dig ? "digit d" : "letter " + "'a'+k"} was seen.`, hl: [1], extra: I() + C() });
      items.forEach((x, k) => { const q = idx(x); cnt[q]++; S.push({ label: `${x}`, phase: "BODY", cap: dig ? `Element <code>${x}</code> → <code>cnt[${x}]++</code> → <b>${cnt[q]}</b>. No searching: the value <b>jumps straight</b> to its counter.` : `Letter <code>'${x}'</code> → <code>'${x}' - 'a' = ${q}</code> → <code>cnt[${q}]++</code> → <b>${cnt[q]}</b>. (Characters are numbers: 'a' is 97, so <code>'${x}' - 'a'</code> = ${q}.)`, hl: [2, 3], vars: [vr(dig ? "x" : "ch", dig ? x : "'" + x + "'", dig ? "int" : "char"), vr("cnt[" + q + "]", cnt[q])], extra: I(k) + C({ cur: [q] }) }); });
      let out = "";
      for (let q = 0; q < size; q++) if (cnt[q] > 0) { out += (dig ? q : labs[q]) + " -> " + cnt[q] + "\n"; S.push({ label: `${labs[q]}→${cnt[q]}`, phase: "BODY", cap: `Print every counter that is <b>above 0</b>: <code>${labs[q]} -> ${cnt[q]}</code>.`, hl: [4, 5, 6], out: out.trim(), extra: C({ hit: [q] }) }); }
      const mx = Math.max(...cnt), mi = cnt.indexOf(mx);
      S.push({ label: "Done", phase: "EXIT", cap: `Counting done in <b>one pass</b> over the data. Most frequent: <b>${labs[mi]}</b> (${mx} time${mx > 1 ? "s" : ""}). The cost is O(n), against O(n²) if you counted each value with a nested loop.`, hl: [4], out: out.trim(), extra: C({ hit: [mi] }) });
      return S;
    },
  });
})();
