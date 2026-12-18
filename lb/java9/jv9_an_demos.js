/* ===== Day 9 AN demos: Character methods, frequency arrays, StringBuilder manipulation, sliding window ===== */
(function () {
  "use strict";
  const JV = window.JV, H = JV.h8, esc = JV.esc, D = JV.demos, vr = H.vr, arr = H.arr, row = H.row;
  const LET = "abcdefghijklmnopqrstuvwxyz".split("");
  const word = (s, def, max) => { const t = String(s || "").toLowerCase().replace(/[^a-z]/g, "").slice(0, max || 8); return t || def; };
  const txt = (s, def, max) => { const t = String(s || "").replace(/[^\x20-\x7e]/g, "").replace(/["\\]/g, "").slice(0, max || 12); return t.length ? t : def; };
  const sent = (s, def) => { const t = String(s || "").replace(/[^A-Za-z ]/g, "").trim().replace(/ +/g, " ").slice(0, 28).trim(); return t || def; };
  const cl = (n, lo, hi, def) => { n = parseInt(n, 10); if (!isFinite(n)) n = def; return Math.max(lo, Math.min(hi, n)); };
  const cells = (s) => [...s].map((c) => (c === " " ? "␣" : c));
  const isV = (c) => "aeiou".indexOf(c) >= 0;

  /* ---------- 1. Character class methods ---------- */
  D.charclass = (host) => JV.lab(host, {
    auto: 900, extra: true,
    inputs: [{ id: "t", type: "text", label: "text", def: "Java 21!", w: 150, max: 12 }],
    code: (v) => [`String s = "${txt(v.t, "Java 21!", 12)}";`, "int up = 0, low = 0, dig = 0, sp = 0, oth = 0;", "for (int i = 0; i < s.length(); i++) {", "    char ch = s.charAt(i);", "    if (Character.isUpperCase(ch)) up++;", "    else if (Character.isLowerCase(ch)) low++;", "    else if (Character.isDigit(ch)) dig++;", "    else if (Character.isWhitespace(ch)) sp++;", "    else oth++;", "}", 'System.out.println("U=" + up + " L=" + low + " D=" + dig + " S=" + sp + " O=" + oth);'],
    make: (v) => {
      const s = txt(v.t, "Java 21!", 12), S = [], c = { up: 0, low: 0, dig: 0, sp: 0, oth: 0 };
      const V = (i) => [vr("i", i), vr("ch", i < s.length ? "'" + s[i] + "'" : "", "char"), vr("up", c.up), vr("low", c.low), vr("dig", c.dig), vr("sp", c.sp), vr("oth", c.oth)];
      const view = (cur, kind) => row("s", arr(cells(s), { cur: cur === undefined ? [] : [cur], lab: [...s].map((_, k) => k) })) + row("count", `<div class="chips">${[["upper", c.up], ["lower", c.low], ["digit", c.dig], ["space", c.sp], ["other", c.oth]].map(([n, x]) => `<span class="chip${kind === n ? " on" : ""}">${n} ${x}</span>`).join("")}</div>`);
      S.push({ label: "Start", cap: "The <code>Character</code> class has ready-made tests for one <code>char</code>: <code>isUpperCase</code>, <code>isLowerCase</code>, <code>isDigit</code>, <code>isLetter</code>, <code>isWhitespace</code>. We sort every character into one of five groups.", hl: [0], extra: view() });
      S.push({ label: "Counters", phase: "INIT", cap: "Five counters, all 0.", hl: [1], vars: V(0), extra: view() });
      for (let i = 0; i < s.length; i++) {
        const ch = s[i]; let kind, line, fn;
        if (ch >= "A" && ch <= "Z") { c.up++; kind = "upper"; line = 4; fn = "isUpperCase"; }
        else if (ch >= "a" && ch <= "z") { c.low++; kind = "lower"; line = 5; fn = "isLowerCase"; }
        else if (ch >= "0" && ch <= "9") { c.dig++; kind = "digit"; line = 6; fn = "isDigit"; }
        else if (ch === " ") { c.sp++; kind = "space"; line = 7; fn = "isWhitespace"; }
        else { c.oth++; kind = "other"; line = 8; fn = "else"; }
        S.push({ label: `'${ch === " " ? "␣" : ch}'`, phase: "BODY", cap: `<code>ch = '${esc(ch)}'</code>. ${fn === "else" ? "No test matched, so it is <b>other</b> (punctuation or a symbol)." : `<code>Character.${fn}(ch)</code> is <b>true</b>`} → <b>${kind}</b> counter goes up.`, hl: [3, line], vars: V(i), extra: view(i, kind) });
      }
      S.push({ label: "Print", phase: "EXIT", cap: `One pass over the text sorted every character. Note: <code>isLetter</code> would be true for upper <b>and</b> lower case together.`, hl: [10], vars: V(s.length), out: `U=${c.up} L=${c.low} D=${c.dig} S=${c.sp} O=${c.oth}`, extra: view() });
      return S;
    },
  });

  /* ---------- 2. char arithmetic and Caesar shift ---------- */
  D.charmath = (host) => JV.lab(host, {
    auto: 1100, extra: true,
    inputs: [{ id: "w", type: "text", label: "word (a–z)", def: "xyz", w: 110, max: 8 }, { id: "k", type: "number", label: "shift k", def: 3, min: 0, max: 25, w: 60 }],
    code: (v) => [`String s = "${word(v.w, "xyz")}";`, `int k = ${cl(v.k, 0, 25, 3)};`, 'String r = "";', "for (int i = 0; i < s.length(); i++) {", "    char ch = s.charAt(i);", "    int idx = ch - 'a';                         // 'a'→0 … 'z'→25", "    char e = (char) ('a' + (idx + k) % 26);     // wrap around", "    r += e;", "}", "System.out.println(r);"],
    make: (v) => {
      const s = word(v.w, "xyz"), k = cl(v.k, 0, 25, 3), S = []; let r = "";
      const view = (cur) => row("s", arr(cells(s), { cur: cur === undefined ? [] : [cur] })) + row("r", arr(cells(r), { hit: [...r].map((_, i) => i) }));
      S.push({ label: "Start", cap: "A <code>char</code> is a number (its Unicode code). <code>'a'</code> is 97, <code>'b'</code> is 98 and so on. So <code>ch - 'a'</code> turns a letter into a position <b>0–25</b>, and <code>'a' + n</code> turns it back.", hl: [0], extra: view() });
      S.push({ label: "k", phase: "INIT", cap: `Shift every letter by <b>${k}</b> places (Caesar cipher). <code>r</code> starts as an empty String.`, hl: [1, 2], vars: [vr("k", k), vr("r", '""', "String")], extra: view() });
      for (let i = 0; i < s.length; i++) {
        const idx = s.charCodeAt(i) - 97, ne = (idx + k) % 26, e = LET[ne];
        S.push({ label: `'${s[i]}'`, phase: "BODY", cap: `<code>'${s[i]}' - 'a'</code> = <b>${idx}</b>. <code>(${idx} + ${k}) % 26</code> = <b>${ne}</b>${idx + k >= 26 ? " (the <code>% 26</code> <b>wraps around</b> past z)" : ""}. <code>'a' + ${ne}</code> = <b>'${e}'</b>.`, hl: [4, 5, 6], vars: [vr("ch", "'" + s[i] + "'", "char"), vr("idx", idx), vr("e", "'" + e + "'", "char")], extra: view(i) });
        r += e;
        S.push({ label: "r +=", phase: "UPDATE", cap: `Append: <code>r = "${r}"</code>.`, hl: [7], vars: [vr("r", '"' + r + '"', "String")], extra: view(i) });
      }
      S.push({ label: "Print", phase: "EXIT", cap: `Encoded word: <b>${r}</b>. To decode, shift by <code>26 - k</code>.`, hl: [9], out: r, extra: view() });
      return S;
    },
  });

  /* ---------- 3. anagram (+1 / -1 counters) ---------- */
  D.anagram = (host) => JV.lab(host, {
    auto: 800, extra: true,
    inputs: [{ id: "a", type: "text", label: "word 1", def: "listen", w: 100, max: 8 }, { id: "b", type: "text", label: "word 2", def: "silent", w: 100, max: 8 }],
    code: (v) => [`String a = "${word(v.a, "listen")}", b = "${word(v.b, "silent")}";`, "int[] cnt = new int[26];", "for (char ch : a.toCharArray()) cnt[ch - 'a']++;", "for (char ch : b.toCharArray()) cnt[ch - 'a']--;", "boolean ok = true;", "for (int c : cnt) if (c != 0) ok = false;", "System.out.println(ok);"],
    make: (v) => {
      const a = word(v.a, "listen"), b = word(v.b, "silent"), S = [], cnt = Array(26).fill(0);
      const C = (o) => row("cnt", arr(cnt, Object.assign({ lab: LET, sm: true }, o || {})));
      S.push({ label: "Start", cap: "Two words are <b>anagrams</b> when they use exactly the same letters the same number of times. Plan: <b>add 1</b> for each letter of word 1, <b>subtract 1</b> for each letter of word 2. If all counters end at 0, they match.", hl: [0], extra: row("a", arr(cells(a))) + row("b", arr(cells(b))) });
      S.push({ label: "cnt", phase: "INIT", cap: "26 counters, one per letter, all 0.", hl: [1], extra: C() });
      [...a].forEach((ch, k) => { const q = ch.charCodeAt(0) - 97; cnt[q]++; S.push({ label: `+${ch}`, phase: "BODY", cap: `Word 1, letter <code>'${ch}'</code> → <code>cnt[${q}]++</code> → <b>${cnt[q]}</b>.`, hl: [2], vars: [vr("ch", "'" + ch + "'", "char")], extra: row("a", arr(cells(a), { cur: [k] })) + C({ chg: [q] }) }); });
      [...b].forEach((ch, k) => { const q = ch.charCodeAt(0) - 97; cnt[q]--; S.push({ label: `−${ch}`, phase: "BODY", cap: `Word 2, letter <code>'${ch}'</code> → <code>cnt[${q}]--</code> → <b>${cnt[q]}</b>.`, hl: [3], vars: [vr("ch", "'" + ch + "'", "char")], extra: row("b", arr(cells(b), { cur: [k] })) + C({ chg: [q] }) }); });
      const bad = cnt.map((x, i) => (x !== 0 ? i : -1)).filter((i) => i >= 0), ok = bad.length === 0;
      S.push({ label: "Check", phase: "CHECK", cap: ok ? "Every counter is <b>0</b>: each letter was added and removed the same number of times." : `Counter${bad.length > 1 ? "s" : ""} <b>${bad.map((i) => LET[i]).join(", ")}</b> not 0: the words use different letters or different counts.`, hl: [4, 5], vars: [vr("ok", ok, "boolean")], extra: C(ok ? { hit: cnt.map((_, i) => i) } : { bad }) });
      S.push({ label: "Print", phase: "EXIT", cap: `Result: <b>${ok}</b>. Cost: one pass over each word, O(n). (Sorting both words also works but costs O(n log n).)`, hl: [6], out: String(ok), extra: C(ok ? { hit: cnt.map((_, i) => i) } : { bad }) });
      return S;
    },
  });

  /* ---------- 4. first non-repeating character ---------- */
  D.firstuniq = (host) => JV.lab(host, {
    auto: 800, extra: true,
    inputs: [{ id: "w", type: "text", label: "word", def: "swiss", w: 120, max: 10 }],
    code: (v) => [`String s = "${word(v.w, "swiss", 10)}";`, "int[] cnt = new int[26];", "for (char ch : s.toCharArray()) cnt[ch - 'a']++;", "char ans = '-';", "for (char ch : s.toCharArray())", "    if (cnt[ch - 'a'] == 1) { ans = ch; break; }", "System.out.println(ans);"],
    make: (v) => {
      const s = word(v.w, "swiss", 10), S = [], cnt = Array(26).fill(0);
      const C = (o) => row("cnt", arr(cnt, Object.assign({ lab: LET, sm: true }, o || {})));
      S.push({ label: "Start", cap: "Find the <b>first</b> character that appears <b>only once</b>. Counting first tells us each letter's total; then a second pass in the <b>original order</b> finds the first one with count 1.", hl: [0], extra: row("s", arr(cells(s))) });
      S.push({ label: "cnt", phase: "INIT", cap: "26 counters, all 0.", hl: [1], extra: C() });
      [...s].forEach((ch, k) => { const q = ch.charCodeAt(0) - 97; cnt[q]++; S.push({ label: `+${ch}`, phase: "BODY", cap: `Pass 1: <code>cnt['${ch}' - 'a']++</code> → <b>${cnt[q]}</b>.`, hl: [2], extra: row("s", arr(cells(s), { cur: [k] })) + C({ chg: [q] }) }); });
      S.push({ label: "ans", phase: "INIT", cap: "Counting is done. <code>ans</code> starts as <code>'-'</code> (meaning: none found).", hl: [3], vars: [vr("ans", "'-'", "char")], extra: row("s", arr(cells(s))) + C() });
      let ans = "-";
      for (let k = 0; k < s.length; k++) {
        const ch = s[k], q = ch.charCodeAt(0) - 97, one = cnt[q] === 1;
        S.push({ label: `look ${ch}`, phase: "CHECK", cap: `Pass 2: <code>cnt['${ch}' - 'a']</code> is <b>${cnt[q]}</b> → ${one ? "<b>exactly 1</b>: this is the first non-repeating character." : "more than once, skip it."}`, hl: [4, 5], vars: [vr("ans", "'" + ans + "'", "char")], extra: row("s", arr(cells(s), { cur: [k], bad: one ? [] : [k], hit: one ? [k] : [] })) + C({ chg: [q] }) });
        if (one) { ans = ch; break; }
      }
      S.push({ label: "Print", phase: "EXIT", cap: ans === "-" ? "Every letter repeats: prints <b>-</b>." : `Answer: <b>${ans}</b>. Scanning the <b>word</b> (not the counter array) keeps the original order.`, hl: [6], out: ans, extra: row("s", arr(cells(s))) + C() });
      return S;
    },
  });

  /* ---------- 5. reverse the words with StringBuilder ---------- */
  D.revwords = (host) => JV.lab(host, {
    auto: 1000, extra: true,
    inputs: [{ id: "t", type: "text", label: "sentence", def: "I love Java", w: 190, max: 28 }],
    code: (v) => [`String s = "${sent(v.t, "I love Java")}";`, 'String[] w = s.split(" ");', "StringBuilder sb = new StringBuilder();", "for (int i = w.length - 1; i >= 0; i--) {", "    sb.append(w[i]);", '    if (i > 0) sb.append(" ");', "}", "System.out.println(sb);"],
    make: (v) => {
      const s = sent(v.t, "I love Java"), w = s.split(" "), S = []; let sb = "";
      const W = (cur) => row("w", arr(w, { cur: cur === undefined ? [] : [cur], lab: w.map((_, k) => k) }));
      const B = () => row("sb", `<div class="chips"><span class="chip on">"${esc(sb)}"</span></div>`);
      S.push({ label: "Start", cap: "Reverse the <b>order of the words</b> (not the letters). Plan: split into words, then add them to a <code>StringBuilder</code> from the last word to the first.", hl: [0], extra: row("s", `<div class="chips"><span class="chip">"${esc(s)}"</span></div>`) });
      S.push({ label: "split", phase: "BODY", cap: `<code>split(" ")</code> cuts the text at every space and returns a <b>String array</b> with <b>${w.length}</b> word${w.length > 1 ? "s" : ""}.`, hl: [1], vars: [vr("w.length", w.length)], extra: W() });
      S.push({ label: "sb", phase: "INIT", cap: "An empty <code>StringBuilder</code>: appending to it does <b>not</b> create a new String each time.", hl: [2], extra: W() + B() });
      for (let i = w.length - 1; i >= 0; i--) {
        sb += w[i];
        S.push({ label: `append ${w[i]}`, phase: "BODY", cap: `<code>i = ${i}</code>: append <code>w[${i}] = "${w[i]}"</code>.`, hl: [3, 4], vars: [vr("i", i)], extra: W(i) + B() });
        if (i > 0) { sb += " "; S.push({ label: "append ␣", phase: "UPDATE", cap: "Not the last word we add, so put a <b>space</b> between words (<code>i &gt; 0</code>).", hl: [5], vars: [vr("i", i)], extra: W(i) + B() }); }
      }
      S.push({ label: "Print", phase: "EXIT", cap: `Result: <b>${esc(sb)}</b>. Printing <code>sb</code> calls <code>toString()</code> for us.`, hl: [7], out: sb, extra: W() + B() });
      return S;
    },
  });

  /* ---------- 6. run-length encoding ---------- */
  D.rle = (host) => JV.lab(host, {
    auto: 1000, extra: true,
    inputs: [{ id: "w", type: "text", label: "word (a–z)", def: "aaabbc", w: 120, max: 10 }],
    code: (v) => [`String s = "${word(v.w, "aaabbc", 10)}";`, "StringBuilder sb = new StringBuilder();", "int i = 0;", "while (i < s.length()) {", "    char ch = s.charAt(i);", "    int j = i;", "    while (j < s.length() && s.charAt(j) == ch) j++;", "    sb.append(ch).append(j - i);", "    i = j;", "}", "System.out.println(sb);"],
    make: (v) => {
      const s = word(v.w, "aaabbc", 10), S = []; let sb = "", i = 0;
      const V = (ex) => row("s", arr(cells(s), ex)) + row("sb", `<div class="chips"><span class="chip on">"${esc(sb)}"</span></div>`);
      S.push({ label: "Start", cap: "<b>Run-length encoding</b> shortens repeated letters: <code>aaabbc</code> becomes <code>a3b2c1</code>. Walk along the word, measure each <b>run</b> of equal letters, then append the letter and its length.", hl: [0], extra: V() });
      S.push({ label: "init", phase: "INIT", cap: "<code>i</code> is where the current run starts.", hl: [1, 2], vars: [vr("i", 0)], extra: V({ ptr: { 0: "i" } }) });
      while (i < s.length) {
        const ch = s[i]; let j = i;
        S.push({ label: `run '${ch}'`, phase: "BODY", cap: `A new run starts at <code>i = ${i}</code>, letter <code>'${ch}'</code>. Set <code>j = i</code>.`, hl: [3, 4, 5], vars: [vr("i", i), vr("j", j), vr("ch", "'" + ch + "'", "char")], extra: V({ cur: [i], ptr: { [i]: "i" } }) });
        while (j < s.length && s[j] === ch) j++;
        const run = Array.from({ length: j - i }, (_, k) => i + k);
        S.push({ label: `j=${j}`, phase: "CHECK", cap: `Move <code>j</code> right while the letter is still <code>'${ch}'</code>. It stops at <code>j = ${j}</code>${j < s.length ? ` (letter <code>'${s[j]}'</code>)` : " (end of the word)"}. Run length = <code>j - i</code> = <b>${j - i}</b>.`, hl: [6], vars: [vr("i", i), vr("j", j)], extra: V({ hit: run, ptr: Object.assign({ [i]: "i" }, j < s.length ? { [j]: "j" } : {}) }) });
        sb += ch + (j - i);
        S.push({ label: "append", phase: "BODY", cap: `<code>sb.append('${ch}').append(${j - i})</code> → <b>${sb}</b>. Then <code>i = j</code>: jump to the next run.`, hl: [7, 8], vars: [vr("i", j)], extra: V({ dim: run }) });
        i = j;
      }
      S.push({ label: "Print", phase: "EXIT", cap: `Encoded: <b>${sb}</b> (${s.length} letters → ${sb.length} characters).${sb.length >= s.length ? " Here it is not shorter: RLE only helps when letters repeat." : ""}`, hl: [10], out: sb, extra: V() });
      return S;
    },
  });

  /* ---------- 7. fixed sliding window ---------- */
  D.window = (host) => JV.lab(host, {
    auto: 1000, extra: true,
    inputs: [{ id: "m", type: "select", label: "Problem", def: "sum", opts: [["sum", "Maximum sum of k numbers in a row"], ["vow", "Most vowels in k letters in a row"]] }, { id: "t", type: "text", label: "data", def: "2 1 5 1 3 2", w: 150, max: 24 }, { id: "w", type: "text", label: "word", def: "abciiidef", w: 110, max: 10 }, { id: "k", type: "number", label: "k", def: 3, min: 1, max: 6, w: 60 }],
    code: (v) => {
      if (v.m === "sum") { const a = H.nums(v.t, 2, 8, [2, 1, 5, 1, 3, 2]), k = cl(v.k, 1, a.length, 3); return [`int[] a = {${a.join(", ")}};`, `int k = ${k};`, "int sum = 0;", "for (int i = 0; i < k; i++) sum += a[i];     // first window", "int best = sum;", "for (int i = k; i < a.length; i++) {", "    sum += a[i] - a[i - k];                  // slide: add new, drop old", "    best = Math.max(best, sum);", "}", "System.out.println(best);"]; }
      const s = word(v.w, "abciiidef", 10), k = cl(v.k, 1, s.length, 3);
      return [`String s = "${s}";`, `int k = ${k}, cnt = 0;`, "for (int i = 0; i < k; i++)", '    if ("aeiou".indexOf(s.charAt(i)) >= 0) cnt++;   // first window', "int best = cnt;", "for (int i = k; i < s.length(); i++) {", '    if ("aeiou".indexOf(s.charAt(i)) >= 0) cnt++;   // letter entering', '    if ("aeiou".indexOf(s.charAt(i - k)) >= 0) cnt--; // letter leaving', "    best = Math.max(best, cnt);", "}", "System.out.println(best);"];
    },
    make: (v) => {
      const S = [], sum = v.m === "sum";
      const items = sum ? H.nums(v.t, 2, 8, [2, 1, 5, 1, 3, 2]) : cells(word(v.w, "abciiidef", 10));
      const raw = sum ? items : [...word(v.w, "abciiidef", 10)], n = items.length, k = cl(v.k, 1, n, 3);
      const val = (x) => (sum ? x : isV(x) ? 1 : 0), L = sum ? ["sum", "best"] : ["cnt", "best"];
      const win = (a, b) => Array.from({ length: b - a + 1 }, (_, q) => a + q);
      const V = (lo, hi, extra) => row(sum ? "a" : "s", arr(items, Object.assign({ cur: win(lo, hi), lab: raw.map((_, q) => q), ptr: { [lo]: "left", [hi]: lo === hi ? "left,right" : "right" } }, extra || {})));
      S.push({ label: "Start", cap: `Look at <b>every block of ${k}</b> neighbours. Recomputing each block from scratch costs about n × k steps. A <b>sliding window</b> keeps the answer for the current block and, when it moves one step right, <b>adds the new item and drops the old one</b>: O(1) per move.`, hl: [0], extra: row(sum ? "a" : "s", arr(items, { lab: raw.map((_, q) => q) })) });
      let cur = 0; for (let i = 0; i < k; i++) cur += val(raw[i]);
      S.push({ label: "1st window", phase: "INIT", cap: `Compute the first window (positions 0..${k - 1}) with a normal loop: <b>${L[0]} = ${cur}</b>.`, hl: sum ? [2, 3] : [1, 2, 3], vars: [vr(L[0], cur)], extra: V(0, k - 1, { hit: win(0, k - 1) }) });
      let best = cur;
      S.push({ label: "best", phase: "INIT", cap: `The best so far is the first window: <code>best = ${best}</code>.`, hl: [4], vars: [vr(L[0], cur), vr("best", best)], extra: V(0, k - 1, { hit: win(0, k - 1) }) });
      for (let i = k; i < n; i++) {
        const addv = val(raw[i]), dropv = val(raw[i - k]);
        cur += addv - dropv; const up = cur > best; best = Math.max(best, cur);
        S.push({ label: `slide→${i}`, phase: "BODY", cap: sum ? `Window moves one step right. <b>Add</b> <code>a[${i}] = ${raw[i]}</code>, <b>drop</b> <code>a[${i - k}] = ${raw[i - k]}</code>: sum changes by ${addv - dropv >= 0 ? "+" : ""}${addv - dropv} → <b>${cur}</b>. Only <b>two</b> items touched, not ${k}.` : `Window moves right. Letter <code>'${raw[i]}'</code> ${addv ? "is a vowel: <b>+1</b>" : "is not a vowel: +0"}; letter <code>'${raw[i - k]}'</code> leaves${dropv ? " and is a vowel: <b>−1</b>" : ": −0"}. <b>cnt = ${cur}</b>.`, hl: sum ? [5, 6] : [5, 6, 7], vars: [vr("i", i), vr(L[0], cur)], extra: V(i - k + 1, i, { chg: [i], bad: [i - k], dim: [i - k] }) });
        S.push({ label: up ? "new best" : "best", phase: "CHECK", cap: up ? `<code>Math.max</code>: ${cur} beats the old best → <b>best = ${best}</b>.` : `${cur} does not beat <b>${best}</b>, so best stays <b>${best}</b>.`, hl: sum ? [7] : [8], vars: [vr(L[0], cur), vr("best", best)], extra: V(i - k + 1, i, up ? { hit: win(i - k + 1, i) } : {}) });
      }
      S.push({ label: "Print", phase: "EXIT", cap: `Answer: <b>${best}</b>. The window slid across the data in <b>one pass</b>: O(n).`, hl: [sum ? 9 : 10], out: String(best), extra: row(sum ? "a" : "s", arr(items, { lab: raw.map((_, q) => q) })) });
      return S;
    },
  });

  /* ---------- 8. variable sliding window ---------- */
  D.varwin = (host) => JV.lab(host, {
    auto: 900, extra: true,
    inputs: [{ id: "w", type: "text", label: "word (a–z)", def: "abcabcbb", w: 120, max: 10 }],
    code: (v) => [`String s = "${word(v.w, "abcabcbb", 10)}";`, "boolean[] seen = new boolean[26];", "int left = 0, best = 0;", "for (int right = 0; right < s.length(); right++) {", "    while (seen[s.charAt(right) - 'a']) {      // repeat found", "        seen[s.charAt(left) - 'a'] = false;   // shrink from the left", "        left++;", "    }", "    seen[s.charAt(right) - 'a'] = true;", "    best = Math.max(best, right - left + 1);", "}", "System.out.println(best);"],
    make: (v) => {
      const s = word(v.w, "abcabcbb", 10), S = [], seen = new Set(); let left = 0, best = 0;
      const win = (a, b) => Array.from({ length: Math.max(0, b - a + 1) }, (_, q) => a + q);
      const V = (right, extra) => row("s", arr(cells(s), Object.assign({ lab: [...s].map((_, q) => q), ptr: Object.assign({ [left]: "left" }, right !== undefined ? { [right]: right === left ? "left,right" : "right" } : {}), hit: right === undefined ? [] : win(left, right) }, extra || {}))) + row("seen", `<div class="chips">${[...seen].map((c) => `<span class="chip on">${c}</span>`).join("") || '<span class="chip">empty</span>'}</div>`);
      S.push({ label: "Start", cap: "A window does not have to keep a fixed size. Here it <b>grows</b> on the right and <b>shrinks</b> from the left, so that it never holds a repeated letter. Goal: the <b>longest substring without repeating letters</b>.", hl: [0], extra: V() });
      S.push({ label: "init", phase: "INIT", cap: "<code>seen</code> remembers which letters are inside the window. <code>left</code> is the window's start.", hl: [1, 2], vars: [vr("left", 0), vr("best", 0)], extra: V() });
      for (let right = 0; right < s.length; right++) {
        const ch = s[right];
        S.push({ label: `right=${right}`, phase: "CHECK", cap: `Try to add <code>'${ch}'</code>. ${seen.has(ch) ? "It is <b>already in the window</b>: we must shrink first." : "It is <b>not</b> in the window, so it fits."}`, hl: [3, 4], vars: [vr("left", left), vr("right", right)], extra: V(right, { cur: [right] }) });
        while (seen.has(ch)) {
          const lc = s[left]; seen.delete(lc); left++;
          S.push({ label: `drop ${lc}`, phase: "UPDATE", cap: `Remove <code>'${lc}'</code> from the left and move <code>left</code> to ${left}. ${seen.has(ch) ? `<code>'${ch}'</code> is still inside, shrink again.` : `Now <code>'${ch}'</code> is gone from the window: stop shrinking.`}`, hl: [5, 6], vars: [vr("left", left), vr("right", right)], extra: V(right, { bad: [left - 1] }) });
        }
        seen.add(ch); const len = right - left + 1, up = len > best; best = Math.max(best, len);
        S.push({ label: up ? "new best" : `len ${len}`, phase: "BODY", cap: `Add <code>'${ch}'</code>. Window length = <code>right - left + 1</code> = <b>${len}</b>${up ? ` → new <b>best = ${best}</b>` : `, best stays ${best}`}.`, hl: [8, 9], vars: [vr("left", left), vr("right", right), vr("best", best)], extra: V(right, { chg: [right] }) });
      }
      S.push({ label: "Print", phase: "EXIT", cap: `Longest substring without a repeat has length <b>${best}</b>. Each letter enters the window once and leaves once: <b>O(n)</b>, even though there is a <code>while</code> inside the <code>for</code>.`, hl: [11], out: String(best), extra: V() });
      return S;
    },
  });
})();
