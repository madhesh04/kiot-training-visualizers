/* ===== Day 10 AN demos: constructors, this() chaining, getters/setters, validation ===== */
(function () {
  "use strict";
  const JV = window.JV, H = JV.h8, esc = JV.esc, D = JV.demos, vr = H.vr, mem = H.mem;
  const word = (s, def, max) => { const t = String(s || "").replace(/[^A-Za-z]/g, "").slice(0, max || 8); return t ? t[0].toUpperCase() + t.slice(1).toLowerCase() : def; };
  const cl = (n, lo, hi, def) => { n = parseInt(n, 10); if (!isFinite(n)) n = def; return Math.max(lo, Math.min(hi, n)); };
  const ref = (n, v, on) => ({ n, v, on: !!on });
  const obj = (id, t, html, dead) => ({ id, t, html, dead: !!dead });
  const fl = (pairs) => pairs.map(([k, v, c]) => `<div class="fld${c ? " " + c : ""}"><code>${esc(k)}</code> = <b>${esc(String(v))}</b></div>`).join("");
  const q = (s) => (s === null ? "null" : '"' + s + '"');

  /* ---------- 1. three constructors ---------- */
  D.ctor = (host) => JV.lab(host, {
    auto: 1300, extra: true,
    inputs: [{ id: "o", type: "text", label: "owner", def: "Asha", w: 90, max: 8 }, { id: "b", type: "number", label: "balance", def: 500, min: 0, max: 9999, w: 70 }],
    code: (v) => ["class Account {", "    String owner;", "    int balance;", "", "    Account() {", '        owner = "Unknown";', "        balance = 0;", "    }", "", "    Account(String owner, int balance) {", "        this.owner = owner;", "        this.balance = balance;", "    }", "", "    Account(String owner) {", "        this.owner = owner;", "        balance = 100;", "    }", "", "    void show() {", '        System.out.println(owner + " " + balance);', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", "        Account a1 = new Account();", `        Account a2 = new Account("${word(v.o, "Asha")}", ${cl(v.b, 0, 9999, 500)});`, `        Account a3 = new Account("${word(v.o, "Asha")}");`, "        a1.show();", "        a2.show();", "        a3.show();", "    }", "}"],
    make: (v) => {
      const o = word(v.o, "Asha"), b = cl(v.b, 0, 9999, 500), S = [];
      const A = (id, ow, ba) => obj(id, "Account object", fl([["owner", q(ow)], ["balance", ba]]));
      const objs = []; const R = [];
      S.push({ label: "Start", cap: "A <b>constructor</b> is a special method that runs <b>automatically</b> when you write <code>new</code>. Its job: put the new object into a valid starting state. It has the <b>same name as the class</b> and <b>no return type</b>.", hl: [4, 9, 14], extra: mem([], [], "Three constructors with different parameter lists (<b>constructor overloading</b>).") });
      S.push({ label: "new Account()", phase: "BODY", cap: "No arguments, so Java picks the constructor with <b>no parameters</b> (the one written by us). It sets safe default values.", hl: [26, 4, 5, 6], vars: [vr("a1", "@H1", "Account")], extra: mem([ref("a1  (Account)", "@H1", true)], [A("H1", "Unknown", 0)]) });
      objs.push(A("H1", "Unknown", 0)); R.push(ref("a1  (Account)", "@H1"));
      S.push({ label: "(String, int)", phase: "BODY", cap: `Two arguments (a String and an int) match the <b>parameterised</b> constructor. <code>this.owner = owner</code> copies the parameter into the field.`, hl: [27, 9, 10, 11], vars: [vr("a2", "@H2", "Account")], extra: mem(R.concat([ref("a2  (Account)", "@H2", true)]), objs.concat([A("H2", o, b)])) });
      objs.push(A("H2", o, b)); R.push(ref("a2  (Account)", "@H2"));
      S.push({ label: "(String)", phase: "BODY", cap: "One String argument matches the third constructor. The balance is not given, so the constructor sets a <b>starting balance of 100</b>. Java chooses by the <b>number, type and order</b> of the arguments.", hl: [28, 14, 15, 16], vars: [vr("a3", "@H3", "Account")], extra: mem(R.concat([ref("a3  (Account)", "@H3", true)]), objs.concat([A("H3", o, 100)])) });
      objs.push(A("H3", o, 100)); R.push(ref("a3  (Account)", "@H3"));
      S.push({ label: "show 1", phase: "BODY", cap: "Three objects, three different starting states, one class.", hl: [29], out: "Unknown 0", extra: mem(R, objs) });
      S.push({ label: "show 2", phase: "BODY", cap: "The values passed to the constructor.", hl: [30], out: `Unknown 0\n${o} ${b}`, extra: mem(R, objs) });
      S.push({ label: "show 3", phase: "EXIT", cap: "The one-argument constructor gave balance 100.", hl: [31], out: `Unknown 0\n${o} ${b}\n${o} 100`, extra: mem(R, objs) });
      return S;
    },
  });

  /* ---------- 2. this() chaining and copy constructor ---------- */
  D.chain = (host) => JV.lab(host, {
    auto: 1200, extra: true,
    inputs: [{ id: "m", type: "select", label: "Create with", def: "one", opts: [["none", "new Account()"], ["one", 'new Account("Asha")'], ["copy", "new Account(a)  (copy constructor)"]] }],
    code: (v) => ["class Account {", "    String owner;", "    int balance;", "", "    Account() {", '        this("Unknown", 0);', '        System.out.println("no-arg done");', "    }", "", "    Account(String owner) {", "        this(owner, 100);", '        System.out.println("1-arg done");', "    }", "", "    Account(String owner, int balance) {", "        this.owner = owner;", "        this.balance = balance;", '        System.out.println("2-arg done");', "    }", "", "    Account(Account other) {", "        this(other.owner, other.balance);", '        System.out.println("copy done");', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", '        Account a = new Account("Ravi", 250);', v.m === "none" ? "        Account b = new Account();" : v.m === "one" ? '        Account b = new Account("Asha");' : "        Account b = new Account(a);", '        System.out.println(b.owner + " " + b.balance);', "    }", "}"],
    make: (v) => {
      const mode = v.m, S = [];
      const A = (id, ow, ba, cc) => obj(id, "Account object", fl([["owner", q(ow), cc ? "chg" : ""], ["balance", ba, cc ? "chg" : ""]]));
      const frames = (list, on) => `<div class="jhead">Constructor call stack (top = running)</div><div class="cstack">${list.map((f, i) => `<div class="cframe${i === on ? " on" : ""}">${esc(f[0])}<small>${esc(f[1])}</small></div>`).join("")}</div>`;
      const A0 = A("H1", "Ravi", 250);
      let out = "2-arg done";
      const base = (extra, objs, ra) => frames.apply(null, extra) + mem([ref("a  (Account)", "@H1"), ref("b  (Account)", ra || "—", !!ra)], objs);
      S.push({ label: "a made", phase: "INIT", cap: 'First <code>a = new Account("Ravi", 250)</code>: the 2-arg constructor runs, sets both fields and prints <code>2-arg done</code>.', hl: [28], out, vars: [vr("a", "@H1", "Account")], extra: mem([ref("a  (Account)", "@H1")], [A0]) });
      const bobj = (ow, ba) => A("H2", ow, ba, 1), empty = obj("H2", "Account object", fl([["owner", "null"], ["balance", 0]]));
      let c1, c2, c3, fin, line;
      if (mode === "none") { c1 = ["Account()", "this(\"Unknown\", 0)"]; c2 = ["Account(String, int)", "sets the fields"]; fin = ["Unknown", 0]; line = 29; }
      else if (mode === "one") { c1 = ["Account(String)", "this(owner, 100)"]; c2 = ["Account(String, int)", "sets the fields"]; fin = ["Asha", 100]; line = 29; }
      else { c1 = ["Account(Account other)", "this(other.owner, other.balance)"]; c2 = ["Account(String, int)", "sets the fields"]; fin = ["Ravi", 250]; line = 29; }
      const startLine = mode === "none" ? 4 : mode === "one" ? 9 : 20, thisLine = startLine + 1, after = startLine + 2;
      S.push({ label: "new …", phase: "BODY", cap: `<code>new</code> creates an empty object (all fields default) and calls the matching constructor: <b>${c1[0]}</b>.`, hl: [line, startLine], extra: base([[[c1[0], "starts"]], 0], [A0, empty], "@H2") });
      S.push({ label: "this(…)", phase: "BODY", cap: `The <b>first statement</b> is <code>${c1[1]}</code>. <code>this(...)</code> <b>calls another constructor of the same class</b>, so the field-setting code is written only once.`, hl: [thisLine], extra: base([[[c2[0], c2[1]], [c1[0], "waiting at this(...)"]], 0], [A0, empty], "@H2") });
      S.push({ label: "fields set", phase: "BODY", cap: `The 2-arg constructor does the real work: <code>owner = ${q(fin[0])}</code>, <code>balance = ${fin[1]}</code>, then prints <code>2-arg done</code>.`, hl: [15, 16, 17], out: out + "\n2-arg done", extra: base([[[c2[0], "sets the fields, then returns"], [c1[0], "waiting at this(...)"]], 0], [A0, bobj(fin[0], fin[1])], "@H2") });
      out += "\n2-arg done";
      const lbl = mode === "none" ? "no-arg done" : mode === "one" ? "1-arg done" : "copy done";
      S.push({ label: "back", phase: "BODY", cap: `The inner constructor has finished and returns. The caller resumes <b>after</b> its <code>this(...)</code> line and prints <code>${lbl}</code>. Chains finish from the <b>inside out</b>.`, hl: [after], out: out + "\n" + lbl, extra: base([[[c1[0], "finishes"]], 0], [A0, bobj(fin[0], fin[1])], "@H2") });
      out += "\n" + lbl;
      S.push({ label: "print b", phase: "EXIT", cap: mode === "copy" ? "<b>Copy constructor</b>: a constructor that takes an object of its own class and copies its fields. <code>b</code> is a <b>new, separate</b> object with the same values as <code>a</code> (unlike <code>b = a</code>, which would share one object)." : "Both objects exist, each with its own values.", hl: [30], out: out + `\n${fin[0]} ${fin[1]}`, extra: mem([ref("a  (Account)", "@H1"), ref("b  (Account)", "@H2")], [A0, A("H2", fin[0], fin[1])]) });
      return S;
    },
  });

  /* ---------- 3. private field with getter and setter ---------- */
  D.getset = (host) => JV.lab(host, {
    auto: 1200, extra: true,
    inputs: [{ id: "b", type: "number", label: "deposit", def: 500, min: 0, max: 9999, w: 70 }, { id: "c", type: "number", label: "deposit 2", def: 250, min: 0, max: 9999, w: 70 }],
    code: (v) => ["class Account {", "    private int balance;", "", "    public int getBalance() {", "        return balance;", "    }", "", "    public void deposit(int amt) {", "        balance = balance + amt;", "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", "        Account acc = new Account();", `        acc.deposit(${cl(v.b, 0, 9999, 500)});`, `        acc.deposit(${cl(v.c, 0, 9999, 250)});`, "        System.out.println(acc.getBalance());", "        // acc.balance = 99999;   // compile error: balance has private access", "    }", "}"],
    make: (v) => {
      const b = cl(v.b, 0, 9999, 500), c = cl(v.c, 0, 9999, 250), S = [];
      let bal = 0;
      const lock = (ch) => obj("H1", "Account object", `<div class="fld bad"><code>🔒 private int balance</code> = <b>${bal}</b></div>` + `<div class="fld${ch ? " chg" : ""}"><code>public getBalance()</code> · <code>public deposit(int)</code></div>`);
      const R = [ref("acc  (Account)", "@H1", true)];
      S.push({ label: "Idea", cap: "<b>Encapsulation</b> = keep the data <b>private</b> inside the class and let the outside world use it only through <b>public methods</b>. The class stays in control of its own data.", hl: [1, 3, 7], extra: mem([], [], "Object not created yet.") });
      S.push({ label: "new", phase: "BODY", cap: "The object is created with <code>balance = 0</code>. The field is <b>private</b>: only code inside <code>Account</code> can touch it.", hl: [14], vars: [vr("acc", "@H1", "Account")], extra: mem(R, [lock()]) });
      bal += b; S.push({ label: "deposit", phase: "BODY", cap: `<code>acc.deposit(${b})</code>: <code>main</code> cannot reach <code>balance</code>, so it calls the <b>public method</b>, and the method (inside the class) updates the field: <b>${bal}</b>.`, hl: [15, 7, 8], extra: mem(R, [lock(1)]) });
      bal += c; S.push({ label: "deposit", phase: "BODY", cap: `Second deposit of ${c}: balance <b>${bal}</b>.`, hl: [16, 7, 8], extra: mem(R, [lock(1)]) });
      S.push({ label: "getter", phase: "EXIT", cap: "A <b>getter</b> returns the value so the outside can <b>read</b> it. The caller gets a copy of the number, not access to the field.", hl: [17, 3, 4], out: String(bal), extra: mem(R, [lock()]) });
      return S;
    },
  });

  /* ---------- 4. validation in setters ---------- */
  D.valid = (host) => JV.lab(host, {
    auto: 1100, extra: true,
    inputs: [{ id: "p", type: "select", label: "Bad value is…", def: "reject", opts: [["reject", "rejected with a message"], ["clamp", "clamped into 0–100"]] }, { id: "a", type: "number", label: "try 1", def: 85, min: -999, max: 999, w: 60 }, { id: "b", type: "number", label: "try 2", def: 150, min: -999, max: 999, w: 60 }, { id: "c", type: "number", label: "try 3", def: -5, min: -999, max: 999, w: 60 }],
    code: (v) => {
      const a = cl(v.a, -999, 999, 85), b = cl(v.b, -999, 999, 150), c = cl(v.c, -999, 999, -5);
      const head = ["class Student {", "    private int marks;", "", "    public void setMarks(int m) {"];
      const set = v.p === "clamp" ? ["        marks = Math.max(0, Math.min(100, m));", "    }"] : ["        if (m >= 0 && m <= 100)", "            marks = m;", "        else", '            System.out.println("Invalid: " + m);', "    }"];
      const tail = ["", "    public int getMarks() {", "        return marks;", "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", "        Student s = new Student();", `        s.setMarks(${a});`, `        s.setMarks(${b});`, `        s.setMarks(${c});`, "        System.out.println(s.getMarks());", "    }", "}"];
      return head.concat(set, tail);
    },
    make: (v) => {
      const clamp = v.p === "clamp", vals = [cl(v.a, -999, 999, 85), cl(v.b, -999, 999, 150), cl(v.c, -999, 999, -5)], S = [];
      const off = clamp ? 0 : 3, sBody = clamp ? [4] : null; // reject version has 3 more lines inside setMarks
      const callLine = (k) => 15 + off + k, setHl = clamp ? [3, 4] : [3, 4], getHl = [clamp ? 7 : 10, clamp ? 8 : 11], printLine = 18 + off;
      let marks = 0, out = "";
      const O = (ch, bad) => obj("H1", "Student object", `<div class="fld${bad ? " bad" : ch ? " chg" : ""}"><code>🔒 private int marks</code> = <b>${marks}</b></div>`);
      const R = (m) => [ref("s  (Student)", "@H1", true)].concat(m === undefined ? [] : [ref("m  (parameter)", m, true)]);
      S.push({ label: "Idea", cap: "A <b>setter</b> is the <b>gatekeeper</b> of a private field. Because nobody can write to <code>marks</code> directly, the setter can <b>check every value</b> first, so the object never holds invalid data (marks must be 0 to 100).", hl: [1, 3], extra: mem([], [], "Object not created yet.") });
      S.push({ label: "new", phase: "BODY", cap: "A new <code>Student</code>. <code>marks</code> starts at 0.", hl: [clamp ? 14 : 17], vars: [vr("s", "@H1", "Student")], extra: mem(R(), [O()]) });
      vals.forEach((m, k) => {
        const ok = m >= 0 && m <= 100, nm = clamp ? Math.max(0, Math.min(100, m)) : ok ? m : marks;
        S.push({ label: `set(${m})`, phase: "CHECK", cap: clamp ? `<code>setMarks(${m})</code>: the value is forced into the range with <code>Math.max(0, Math.min(100, m))</code> → <b>${nm}</b>.` : `<code>setMarks(${m})</code>: is <code>${m} &gt;= 0 &amp;&amp; ${m} &lt;= 100</code>? <b>${ok ? "true" : "false"}</b>.`, hl: [callLine(k)].concat(clamp ? [3, 4] : [3, 4]), vars: [vr("m", m)], extra: mem(R(m), [O()]) });
        if (clamp) { marks = nm; S.push({ label: ok ? "kept" : "clamped", phase: "BODY", cap: ok ? `${m} is already inside the range: <code>marks = ${nm}</code>.` : `${m} is outside 0–100, so it is <b>replaced by ${nm}</b>. The object stays valid.`, hl: [4], extra: mem(R(m), [O(1, !ok)]) }); }
        else if (ok) { marks = m; S.push({ label: "accepted", phase: "BODY", cap: `Valid: <code>marks = ${m}</code>.`, hl: [4, 5], extra: mem(R(m), [O(1)]) }); }
        else { out += (out ? "\n" : "") + "Invalid: " + m; S.push({ label: "rejected", phase: "BODY", cap: `Invalid. The <code>else</code> branch prints a message and the field is <b>left unchanged</b> (${marks}). The bad value never enters the object.`, hl: [6, 7], out, extra: mem(R(m), [O(0, 1)]) }); }
      });
      out += (out ? "\n" : "") + marks;
      S.push({ label: "getMarks", phase: "EXIT", cap: `The getter returns the stored value: <b>${marks}</b>. With a <b>public</b> field the three bad assignments would have been accepted silently.`, hl: [printLine].concat(getHl), out, extra: mem(R(), [O()]) });
      return S;
    },
  });
})();
