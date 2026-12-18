/* ===== Day 9 FN demos: String pool, immutability, methods, StringBuilder / StringBuffer ===== */
(function () {
  "use strict";
  const JV = window.JV, H = JV.h8, esc = JV.esc, D = JV.demos, vr = H.vr, arr = H.arr, mem = H.mem, row = H.row;
  const cs = (s) => [...s].map((c) => (c === " " ? "␣" : c));
  const word = (s, def, max) => { const t = String(s || "").toLowerCase().replace(/[^a-z]/g, "").slice(0, max || 8); return t || def; };
  const sp = (s, def, max) => { const t = String(s || "").replace(/[^A-Za-z ]/g, "").slice(0, max || 20); return t.trim() ? t : def; };
  const cl = (n, lo, hi, def) => { n = parseInt(n, 10); if (!isFinite(n)) n = def; return Math.max(lo, Math.min(hi, n)); };
  const q = (s) => '<code>"' + esc(s) + '"</code>';
  const ST = (n, v, on) => ({ n: n + "  (String)", v: v, on: !!on });

  /* ---------- 1. String pool ---------- */
  D.pool = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "w", type: "text", label: "word", def: "java", w: 110, max: 8 }],
    code: (v) => { const w = word(v.w, "java"); return [`String a = "${w}";`, `String b = "${w}";`, `String c = new String("${w}");`, "System.out.println(a == b);", "System.out.println(a == c);", "System.out.println(a.equals(c));", "String d = c.intern();", "System.out.println(a == d);"]; },
    make: (v) => {
      const w = word(v.w, "java"), S = [], P1 = { id: "P1", t: "String pool", html: q(w) }, H1 = { id: "H1", t: "String (normal heap)", html: q(w) };
      const refs = (vals, on) => ["a", "b", "c", "d"].filter((k) => vals[k]).map((k) => ST(k, vals[k] + " →", (on || "").includes(k)));
      S.push({ label: "Start", cap: "Inside the heap, the JVM keeps a special area called the <b>String pool</b>. String <b>literals</b> (text in double quotes) go there, and identical literals are <b>shared</b> to save memory.", hl: [0], extra: mem([], [], "Pool and heap are empty.") });
      S.push({ label: "a", phase: "BODY", cap: `<code>"${w}"</code> is a literal. Java looks in the pool: not found, so it <b>creates</b> the object <b>P1</b> there. <code>a</code> stores its address.`, hl: [0], vars: [vr("a", "@P1", "String")], extra: mem(refs({ a: "@P1" }, "a"), [P1]) });
      S.push({ label: "b", phase: "BODY", cap: `The same literal again. The pool already has it, so Java <b>reuses P1</b>. <b>No new object</b> is created: <code>b</code> and <code>a</code> point to the <b>same</b> object.`, hl: [1], vars: [vr("a", "@P1", "String"), vr("b", "@P1", "String")], extra: mem(refs({ a: "@P1", b: "@P1" }, "b"), [P1]) });
      S.push({ label: "c = new", phase: "BODY", cap: `<code>new String("${w}")</code> <b>always</b> builds a new object in the normal heap, even though the same text is in the pool. <code>c</code> points to <b>H1</b>.`, hl: [2], vars: [vr("a", "@P1", "String"), vr("b", "@P1", "String"), vr("c", "@H1", "String")], extra: mem(refs({ a: "@P1", b: "@P1", c: "@H1" }, "c"), [P1, H1]) });
      const V = { a: "@P1", b: "@P1", c: "@H1" };
      S.push({ label: "a == b", phase: "CHECK", cap: "<code>==</code> compares the <b>references</b> (addresses): P1 and P1 are the same object → <b>true</b>.", hl: [3], vars: [vr("a", "@P1", "String"), vr("b", "@P1", "String")], out: "true", extra: mem(refs(V, "ab"), [P1, H1]) });
      S.push({ label: "a == c", phase: "CHECK", cap: "P1 and H1 are <b>different objects</b> (different addresses) → <b>false</b>, although both hold the same characters.", hl: [4], vars: [vr("a", "@P1", "String"), vr("c", "@H1", "String")], out: "true\nfalse", extra: mem(refs(V, "ac"), [P1, H1]) });
      S.push({ label: "equals", phase: "CHECK", cap: "<code>equals</code> compares the <b>characters</b>, not the addresses → <b>true</b>. To compare text, always use <code>equals</code>.", hl: [5], out: "true\nfalse\ntrue", extra: mem(refs(V, "ac"), [P1, H1]) });
      S.push({ label: "intern()", phase: "BODY", cap: "<code>intern()</code> asks the pool for the object with this text and returns <b>its</b> address: P1. So <code>d</code> points into the pool, not to H1.", hl: [6], vars: [vr("d", "@P1", "String")], out: "true\nfalse\ntrue", extra: mem(refs({ a: "@P1", b: "@P1", c: "@H1", d: "@P1" }, "d"), [P1, H1]) });
      S.push({ label: "a == d", phase: "EXIT", cap: "Both point to P1 → <b>true</b>.", hl: [7], out: "true\nfalse\ntrue\ntrue", extra: mem(refs({ a: "@P1", b: "@P1", c: "@H1", d: "@P1" }, "ad"), [P1, H1]) });
      return S;
    },
  });

  /* ---------- 2. immutability ---------- */
  D.immut = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "w", type: "text", label: "word (lowercase)", def: "java", w: 110, max: 8 }],
    code: (v) => { const w = word(v.w, "java"); return [`String s = "${w}";`, "s.toUpperCase();                  // result thrown away", "System.out.println(s);", "s = s.toUpperCase();            // result stored", "System.out.println(s);", "s = s.concat(\"!\");", "System.out.println(s);"]; },
    make: (v) => {
      const w = word(v.w, "java"), U = w.toUpperCase(), S = [];
      const O = (id, t, text, dead) => ({ id, t, html: q(text), dead: !!dead });
      const P1 = O("P1", "String pool", w), H1 = O("H1", "String (heap)", U), H2 = O("H2", "String (heap)", U), H3 = O("H3", "String (heap)", U + "!");
      const R = (ref) => [{ n: "s  (String)", v: ref + " →", on: true }];
      S.push({ label: "s = " + w, phase: "BODY", cap: `The literal goes to the String pool (object <b>P1</b>) and <code>s</code> points to it.`, hl: [0], vars: [vr("s", "@P1", "String")], extra: mem(R("@P1"), [P1]) });
      S.push({ label: "toUpperCase()", phase: "BODY", cap: `A String can <b>never be changed</b>. <code>toUpperCase()</code> builds a <b>new</b> object <b>H1</b> = "${U}". Nothing stores it, so it is garbage at once. <code>s</code> still points to P1.`, hl: [1], vars: [vr("s", "@P1", "String")], extra: mem(R("@P1"), [P1, { ...H1, dead: true }]) });
      S.push({ label: "print s", phase: "EXIT", cap: `Still <b>"${w}"</b>. This is the classic beginner mistake: calling a String method and ignoring the returned value.`, hl: [2], out: w, extra: mem(R("@P1"), [P1, { ...H1, dead: true }]) });
      S.push({ label: "s = …", phase: "BODY", cap: `Now the result is <b>stored</b>: a new object <b>H2</b> = "${U}" is created and <code>s</code> is changed to point to it. The old object P1 is not modified.`, hl: [3], vars: [vr("s", "@H2", "String")], extra: mem(R("@H2"), [P1, { ...H1, dead: true }, H2]) });
      S.push({ label: "print s", phase: "EXIT", cap: `<b>"${U}"</b>.`, hl: [4], out: w + "\n" + U, extra: mem(R("@H2"), [P1, { ...H1, dead: true }, H2]) });
      S.push({ label: "concat", phase: "BODY", cap: `<code>concat("!")</code> also returns a <b>new</b> String: H3 = "${U}!". H2 is no longer used, so it becomes garbage. Strings are <b>immutable</b>: every "change" makes a new object.`, hl: [5], vars: [vr("s", "@H3", "String")], extra: mem(R("@H3"), [P1, { ...H1, dead: true }, { ...H2, dead: true }, H3]) });
      S.push({ label: "print s", phase: "EXIT", cap: `Prints <b>${U}!</b>.`, hl: [6], out: w + "\n" + U + "\n" + U + "!", extra: mem(R("@H3"), [P1, { ...H1, dead: true }, { ...H2, dead: true }, H3]) });
      return S;
    },
  });

  /* ---------- 3. access methods ---------- */
  D.access = (host) => JV.lab(host, {
    auto: 1300, extra: true,
    inputs: [{ id: "w", type: "text", label: "word", def: "programming", w: 120, max: 12 }, { id: "i", type: "number", label: "i", def: 3, min: 0, max: 11, w: 60 }, { id: "b", type: "number", label: "b", def: 3, min: 0, max: 11, w: 60 }, { id: "e", type: "number", label: "e", def: 7, min: 1, max: 12, w: 60 }, { id: "c", type: "text", label: "char", def: "g", w: 50, max: 1 }, { id: "t", type: "text", label: "contains", def: "gram", w: 80, max: 6 }],
    code: (v) => { const P = P9(v); return [`String s = "${P.w}";`, "System.out.println(s.length());", `System.out.println(s.charAt(${P.i}));`, `System.out.println(s.substring(${P.b}, ${P.e}));`, `System.out.println(s.indexOf('${P.c}'));`, `System.out.println(s.lastIndexOf('${P.c}'));`, `System.out.println(s.contains("${P.t}"));`]; },
    make: (v) => {
      const P = P9(v), w = P.w, n = w.length, A = (o) => arr(cs(w), o), S = [], O = [];
      const all = [...Array(n)].map((_, k) => k);
      S.push({ label: "Start", cap: `A String is a sequence of characters, numbered from <b>0</b>. The word has <b>${n}</b> characters, so the valid indexes are 0 to ${n - 1}.`, hl: [0], extra: A() });
      O.push(String(n));
      S.push({ label: "length()", phase: "BODY", cap: `<code>length()</code> counts the characters: <b>${n}</b>. For Strings it is a <b>method</b> (with brackets). For arrays it was a field, <code>a.length</code>.`, hl: [1], out: O.join("\n"), chips: [["length", n]], extra: A({ hit: all }) });
      O.push(w[P.i]);
      S.push({ label: `charAt(${P.i})`, phase: "BODY", cap: `<code>charAt(${P.i})</code> returns the character at index ${P.i}: <b>'${w[P.i]}'</b>. An index of ${n} or more would throw <code>StringIndexOutOfBoundsException</code>.`, hl: [2], out: O.join("\n"), extra: A({ cur: [P.i], ptr: { [P.i]: "i" } }) });
      const sub = w.substring(P.b, P.e); O.push(sub);
      S.push({ label: `substring(${P.b},${P.e})`, phase: "BODY", cap: `<code>substring(${P.b}, ${P.e})</code> takes the characters from index <b>${P.b}</b> up to <b>${P.e - 1}</b>. The end index is <b>excluded</b>. Result: <b>"${sub}"</b> (${P.e - P.b} characters).`, hl: [3], out: O.join("\n"), extra: A({ hit: all.slice(P.b, P.e), ptr: { [P.b]: "b", ...(P.e < n ? { [P.e]: "e (excluded)" } : {}) } }) });
      const fi = w.indexOf(P.c); O.push(String(fi));
      S.push({ label: `indexOf('${P.c}')`, phase: "BODY", cap: fi >= 0 ? `<code>indexOf('${P.c}')</code> scans from the left and returns the <b>first</b> position: <b>${fi}</b>.` : `<code>indexOf('${P.c}')</code> finds nothing, so it returns <b>-1</b>. (-1 is the "not found" signal.)`, hl: [4], out: O.join("\n"), extra: A(fi >= 0 ? { hit: [fi], dim: all.slice(0, fi) } : { dim: all }) });
      const li = w.lastIndexOf(P.c); O.push(String(li));
      S.push({ label: `lastIndexOf('${P.c}')`, phase: "BODY", cap: li >= 0 ? `<code>lastIndexOf</code> scans from the <b>right</b>: the last position is <b>${li}</b>${li === fi ? " (the character occurs only once, so first and last are equal)" : ""}.` : "Not found: <b>-1</b>.", hl: [5], out: O.join("\n"), extra: A(li >= 0 ? { hit: [li], dim: all.slice(li + 1) } : { dim: all }) });
      const ci = w.indexOf(P.t); O.push(String(ci >= 0));
      S.push({ label: `contains("${P.t}")`, phase: "EXIT", cap: ci >= 0 ? `<code>contains("${P.t}")</code>: the text appears at index ${ci} → <b>true</b>.` : `<code>contains("${P.t}")</code>: the text does not appear → <b>false</b>.`, hl: [6], out: O.join("\n"), extra: A(ci >= 0 ? { hit: all.slice(ci, ci + P.t.length) } : {}) });
      return S;
    },
  });
  function P9(v) {
    const w0 = word(v.w, "programming", 12), w = w0.length < 3 ? "programming" : w0, n = w.length;
    const i = cl(v.i, 0, n - 1, 3), b = cl(v.b, 0, n - 1, 3), e = cl(v.e, b + 1, n, Math.min(n, b + 4));
    return { w, i, b, e, c: word(v.c, "g", 1), t: word(v.t, "gram", 6) };
  }

  /* ---------- 4. equals / compareTo ---------- */
  D.cmp = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "a", type: "text", label: "a", def: "Apple", w: 100, max: 8 }, { id: "b", type: "text", label: "b", def: "apple", w: 100, max: 8 }],
    code: (v) => { const a = lw(v.a, "Apple"), b = lw(v.b, "apple"); return [`String a = "${a}", b = "${b}";`, "System.out.println(a.equals(b));", "System.out.println(a.equalsIgnoreCase(b));", "System.out.println(a.compareTo(b));", "System.out.println(b.compareTo(a));", "System.out.println(a.compareToIgnoreCase(b));"]; },
    make: (v) => {
      const a = lw(v.a, "Apple"), b = lw(v.b, "apple"), S = [], O = [];
      const cmp = (x, y) => { const m = Math.min(x.length, y.length); for (let k = 0; k < m; k++) if (x[k] !== y[k]) return { val: x.charCodeAt(k) - y.charCodeAt(k), at: k }; return { val: x.length - y.length, at: -1 }; };
      const V = (x, y, at) => row("a", arr(cs(x), at >= 0 ? { bad: [at] } : {})) + row("b", arr(cs(y), at >= 0 ? { bad: [at] } : {}));
      const how = (x, y, r) => r.at >= 0 ? `The first difference is at index <b>${r.at}</b>: '${x[r.at]}' (${x.charCodeAt(r.at)}) and '${y[r.at]}' (${y.charCodeAt(r.at)}). Result = ${x.charCodeAt(r.at)} − ${y.charCodeAt(r.at)} = <b>${r.val}</b>.` : (r.val === 0 ? "Every character matches and the lengths are equal → <b>0</b>." : `All the shared characters match, so the <b>length difference</b> decides: ${x.length} − ${y.length} = <b>${r.val}</b>.`);
      const same = a === b, r1 = cmp(a, b), r2 = cmp(b, a), ic = a.toLowerCase() === b.toLowerCase(), r3 = cmp(a.toLowerCase(), b.toLowerCase());
      S.push({ label: "Start", cap: "Two Strings. Strings are objects, so never compare them with <code>==</code>: use <code>equals</code> (same text?) or <code>compareTo</code> (which comes first?).", hl: [0], extra: V(a, b, -1) });
      O.push(String(same));
      S.push({ label: "equals", phase: "CHECK", cap: same ? "Same characters, same case → <b>true</b>." : `Different somewhere (case counts!) → <b>false</b>.`, hl: [1], out: O.join("\n"), extra: V(a, b, same ? -1 : (r1.at >= 0 ? r1.at : Math.min(a.length, b.length))) });
      O.push(String(ic));
      S.push({ label: "equalsIgnoreCase", phase: "CHECK", cap: ic ? "Ignoring upper/lower case, the text is the same → <b>true</b>." : "Even ignoring case the text differs → <b>false</b>.", hl: [2], out: O.join("\n"), extra: V(a, b, -1) });
      O.push(String(r1.val));
      S.push({ label: "a.compareTo(b)", phase: "CHECK", cap: how(a, b, r1) + (r1.val < 0 ? " Negative: <b>a</b> comes before <b>b</b>." : r1.val > 0 ? " Positive: <b>a</b> comes after <b>b</b>." : ""), hl: [3], out: O.join("\n"), extra: V(a, b, r1.at) });
      O.push(String(r2.val));
      S.push({ label: "b.compareTo(a)", phase: "CHECK", cap: "Swapping the strings flips the sign: " + how(b, a, r2), hl: [4], out: O.join("\n"), extra: V(b, a, r2.at) });
      O.push(String(r3.val));
      S.push({ label: "ignoreCase", phase: "EXIT", cap: "<code>compareToIgnoreCase</code> first treats upper and lower case as equal. " + how(a.toLowerCase(), b.toLowerCase(), r3), hl: [5], out: O.join("\n"), extra: V(a.toLowerCase(), b.toLowerCase(), r3.at) });
      return S;
    },
  });
  function lw(s, def) { const t = String(s || "").replace(/[^A-Za-z]/g, "").slice(0, 8); return t || def; }

  /* ---------- 5. trim / case / replace / split / join ---------- */
  D.transform = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "s", type: "text", label: "text", def: "  Java is fun  ", w: 190, max: 20 }, { id: "f", type: "text", label: "replace", def: "a", w: 44, max: 1 }, { id: "r", type: "text", label: "with", def: "o", w: 44, max: 1 }],
    code: (v) => { const P = T9(v); return [`String s = "${P.s}";`, "String t = s.trim();", 'System.out.println("[" + t + "]");', "System.out.println(t.toUpperCase());", `System.out.println(t.replace('${P.f}', '${P.r}'));`, 'String[] w = t.split(" ");', "System.out.println(w.length);", "System.out.println(Arrays.toString(w));", 'System.out.println(String.join("-", w));']; },
    make: (v) => {
      const P = T9(v), s = P.s, t = s.trim(), S = [], O = [];
      const L = (x, o) => arr(cs(x), o), idx = (x) => [...Array(x.length)].map((_, k) => k);
      const parts = t === "" ? [""] : t.split(" ");
      const cells = (ps, o) => arr(ps.map((x) => (x === "" ? '""' : x)), Object.assign({ lab: ps.map((_, k) => "w[" + k + "]") }, o));
      const lead = s.length - s.trimStart().length, trail = s.length - s.trimEnd().length, dimIdx = [...idx(s).slice(0, lead), ...idx(s).slice(s.length - trail)];
      S.push({ label: "Start", cap: "<code>␣</code> marks a space. Strings often arrive with extra spaces or in the wrong case; these methods clean them. Remember: each one <b>returns a new String</b>, <code>s</code> itself never changes.", hl: [0], chips: [["length", s.length]], extra: L(s) });
      S.push({ label: "trim()", phase: "BODY", cap: `<code>trim()</code> removes the spaces at the <b>start and end</b> (not in the middle): ${s.length} → ${t.length} characters.`, hl: [1], chips: [["before", s.length], ["after", t.length]], extra: row("s", L(s, { dim: dimIdx })) + row("t", L(t, { hit: idx(t) })) });
      O.push("[" + t + "]");
      S.push({ label: "print [t]", phase: "BODY", cap: "The brackets in the print statement make leading and trailing spaces visible.", hl: [2], out: O.join("\n"), extra: L(t) });
      const up = t.toUpperCase(); O.push(up);
      S.push({ label: "toUpperCase()", phase: "BODY", cap: "Every letter becomes a capital. Spaces, digits and symbols stay the same. <code>toLowerCase()</code> is the opposite.", hl: [3], out: O.join("\n"), extra: L(up, { chg: idx(up).filter((k) => up[k] !== t[k]) }) });
      const rp = t.split(P.f).join(P.r); O.push(rp);
      S.push({ label: "replace", phase: "BODY", cap: `<code>replace('${P.f}', '${P.r}')</code> changes <b>every</b> '${P.f}' to '${P.r}'. It is case sensitive: 'A' is not 'a'.`, hl: [4], out: O.join("\n"), extra: L(rp, { chg: idx(t).filter((k) => t[k] === P.f && P.f !== P.r) }) });
      S.push({ label: "split(\" \")", phase: "BODY", cap: `<code>split(" ")</code> cuts the text at every space and returns a <b>String array</b> with <b>${parts.length}</b> piece${parts.length > 1 ? "s" : ""}.${parts.includes("") && t !== "" ? " Two spaces in a row give an empty piece." : ""}`, hl: [5], chips: [["pieces", parts.length]], extra: cells(parts) });
      O.push(String(parts.length));
      S.push({ label: "w.length", phase: "BODY", cap: "The array has its own <code>length</code> (a field).", hl: [6], out: O.join("\n"), extra: cells(parts, { hit: parts.map((_, k) => k) }) });
      O.push("[" + parts.join(", ") + "]");
      S.push({ label: "toString", phase: "BODY", cap: "<code>Arrays.toString</code> prints the pieces in square brackets.", hl: [7], out: O.join("\n"), extra: cells(parts) });
      O.push(parts.join("-"));
      S.push({ label: "join", phase: "EXIT", cap: "<code>String.join(\"-\", w)</code> glues the pieces back together with a separator. It is the opposite of <code>split</code>.", hl: [8], out: O.join("\n"), extra: cells(parts, { hit: parts.map((_, k) => k) }) });
      return S;
    },
  });
  function T9(v) { return { s: sp(v.s, "  Java is fun  ", 20), f: word(v.f, "a", 1), r: word(v.r, "o", 1) }; }

  /* ---------- 6. StringBuilder ---------- */
  D.sbuild = (host) => JV.lab(host, {
    auto: 1400, extra: true,
    inputs: [{ id: "k", type: "select", label: "Class", def: "StringBuilder", opts: [["StringBuilder", "StringBuilder"], ["StringBuffer", "StringBuffer"]] }, { id: "w", type: "text", label: "start", def: "Java", w: 90, max: 8 }, { id: "x", type: "text", label: "append", def: " Rocks", w: 100, max: 8 }],
    code: (v) => { const P = B9(v); return [`${P.k} sb = new ${P.k}("${P.w}");`, `sb.append("${P.x}");`, 'sb.insert(0, ">> ");', "sb.setCharAt(3, '*');", "sb.deleteCharAt(sb.length() - 1);", "sb.reverse();", "System.out.println(sb);", "System.out.println(sb.length());"]; },
    make: (v) => {
      const P = B9(v), S = []; let s = P.w;
      const idx = (x) => [...Array(x.length)].map((_, k) => k);
      const M = (str, o) => mem([{ n: "sb  (" + P.k + ")", v: "@S1 →", on: true }], [{ id: "S1", t: P.k + (P.k === "StringBuffer" ? " (mutable, thread-safe)" : " (mutable)"), html: arr(cs(str), o) }]);
      S.push({ label: "new", phase: "BODY", cap: `A <b>${P.k}</b> holds text you can <b>change in place</b>. One object (<b>S1</b>) is created and stays the same object for the whole program.`, hl: [0], vars: [vr("sb", "@S1", P.k)], chips: [["length", s.length]], extra: M(s) });
      const n0 = s.length; s += P.x;
      S.push({ label: "append", phase: "BODY", cap: `<code>append("${P.x}")</code> adds the text at the <b>end</b> of the same object. No new object is created.`, hl: [1], chips: [["length", s.length]], extra: M(s, { chg: idx(s).slice(n0) }) });
      s = ">> " + s;
      S.push({ label: "insert", phase: "BODY", cap: "<code>insert(0, \">> \")</code> puts text at index 0 and <b>shifts</b> everything else to the right.", hl: [2], chips: [["length", s.length]], extra: M(s, { chg: [0, 1, 2] }) });
      const old3 = s[3]; s = s.slice(0, 3) + "*" + s.slice(4);
      S.push({ label: "setCharAt", phase: "BODY", cap: `<code>setCharAt(3, '*')</code> replaces the character at index 3 ('${old3 === " " ? "␣" : old3}') with '*'. A plain String has no such method.`, hl: [3], chips: [["length", s.length]], extra: M(s, { chg: [3] }) });
      const gone = s[s.length - 1]; s = s.slice(0, -1);
      S.push({ label: "deleteCharAt", phase: "BODY", cap: `<code>deleteCharAt(sb.length() - 1)</code> removes the <b>last</b> character ('${gone === " " ? "␣" : gone}'). The length is now ${s.length}.`, hl: [4], chips: [["length", s.length]], extra: M(s, { dim: [] }) });
      s = [...s].reverse().join("");
      S.push({ label: "reverse", phase: "BODY", cap: "<code>reverse()</code> turns the whole content around <b>in place</b> and returns the same object.", hl: [5], chips: [["length", s.length]], extra: M(s, { chg: idx(s) }) });
      S.push({ label: "print", phase: "BODY", cap: "<code>println(sb)</code> prints the text inside.", hl: [6], out: s, extra: M(s, { hit: idx(s) }) });
      S.push({ label: "length", phase: "EXIT", cap: `<code>length()</code> = <b>${s.length}</b>.${P.k === "StringBuffer" ? " StringBuffer has exactly the same methods; its methods are <b>synchronized</b>, which makes it safe when several threads share one object, but a little slower." : ""}`, hl: [7], out: s + "\n" + s.length, extra: M(s) });
      return S;
    },
  });
  function B9(v) { return { k: v.k === "StringBuffer" ? "StringBuffer" : "StringBuilder", w: (String(v.w || "").replace(/[^A-Za-z]/g, "").slice(0, 8) || "Java"), x: " " + (String(v.x || "").replace(/[^A-Za-z]/g, "").slice(0, 8) || "Rocks") }; }

  /* ---------- 7. cost of + in a loop ---------- */
  D.concatcost = (host) => JV.lab(host, {
    auto: 1100, extra: true,
    inputs: [{ id: "m", type: "select", label: "Approach", def: "str", opts: [["str", "String  s += i"], ["sb", "StringBuilder  append"], ["sbf", "StringBuffer  append"]] }, { id: "n", type: "number", label: "n", def: 4, min: 1, max: 6, w: 60 }],
    code: (v) => { const n = cl(v.n, 1, 6, 4), k = v.m === "sbf" ? "StringBuffer" : "StringBuilder"; return v.m === "str" ? ['String s = "";', `for (int i = 1; i <= ${n}; i++)`, "    s += i;", "System.out.println(s);"] : [`${k} s = new ${k}();`, `for (int i = 1; i <= ${n}; i++)`, "    s.append(i);", "System.out.println(s);"]; },
    make: (v) => {
      const n = cl(v.n, 1, 6, 4), S = [], str = v.m === "str", k = v.m === "sbf" ? "StringBuffer" : "StringBuilder";
      let text = ""; const objs = [];
      const R = (id) => [{ n: "s", v: id + " →", on: true }];
      if (str) {
        objs.push({ id: "S0", t: "String (pool)", html: q("") });
        S.push({ label: "s = \"\"", phase: "BODY", cap: "An empty String object <b>S0</b>.", hl: [0], chips: [["objects", 1]], extra: mem(R("@S0"), objs.slice()) });
        for (let i = 1; i <= n; i++) {
          text += i; objs[objs.length - 1] = { ...objs[objs.length - 1], dead: true };
          objs.push({ id: "S" + i, t: "String (heap)", html: q(text) });
          S.push({ label: "i=" + i, phase: "BODY", cap: `<code>s += ${i}</code> cannot change the old String. Java builds a <b>new</b> String <b>S${i}</b> = "${text}", copies all ${text.length - 1} old characters into it, and the old one becomes garbage.`, hl: [1, 2], vars: [vr("i", i), vr("s", "@S" + i, "String")], chips: [["objects created", i + 1], ["chars copied", text.length - 1]], extra: mem(R("@S" + i), objs.map((o) => ({ ...o }))) });
        }
        S.push({ label: "print", phase: "EXIT", cap: `Printed <b>${text}</b>. We created <b>${n + 1}</b> String objects to build one result. For a loop of 10 000 rounds that is 10 000 objects and a lot of copying.`, hl: [3], out: text, chips: [["objects created", n + 1]], extra: mem(R("@S" + n), objs.map((o) => ({ ...o }))) });
      } else {
        const O = (t) => [{ id: "S1", t: k + " (mutable)", html: arr(cs(t), { chg: t ? [t.length - 1] : [] }) }];
        S.push({ label: "new", phase: "BODY", cap: `One <b>${k}</b> object (<b>S1</b>) with room to grow.`, hl: [0], chips: [["objects", 1]], extra: mem(R("@S1"), O("")) });
        for (let i = 1; i <= n; i++) {
          text += i;
          S.push({ label: "i=" + i, phase: "BODY", cap: `<code>append(${i})</code> adds the digit at the end of the <b>same</b> object. ${k === "StringBuffer" ? "Each call first takes a lock on the object and releases it afterwards (synchronized)." : "No new object, no copying of the old text."}`, hl: [1, 2], vars: [vr("i", i)], chips: [["objects created", 1], ["chars appended", text.length]], extra: mem(R("@S1"), O(text)) });
        }
        S.push({ label: "print", phase: "EXIT", cap: `Printed <b>${text}</b> using <b>one</b> object, however large n is.`, hl: [3], out: text, chips: [["objects created", 1]], extra: mem(R("@S1"), O(text)) });
      }
      return S;
    },
  });
})();
