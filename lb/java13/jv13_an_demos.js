/* ===== Day 13 AN demos: overloading, dispatch, @Override, upcasting, final ===== */
(function () {
  "use strict";
  const JV = window.JV, H = JV.h8, esc = JV.esc, D = JV.demos, vr = H.vr, mem = H.mem;
  const ref = (n, v, on) => ({ n, v, on: !!on });
  const obj = (id, t, html, dead) => ({ id, t, html, dead: !!dead });
  const ix = (code, s, from) => code.findIndex((l, i) => i >= (from || 0) && l.includes(s));
  const fl = (k, v, c) => `<div class="fld${c ? " " + c : ""}"><code>${esc(k)}</code>${v === undefined ? "" : ` → <b>${esc(String(v))}</b>`}</div>`;
  const chips = (arr) => `<div style="display:flex;gap:8px;flex-wrap:wrap">` + arr.map(([a, b, on]) => `<div class="cframe${on ? " on" : ""}">${esc(a)}<small>${esc(b)}</small></div>`).join("") + `</div>`;

  /* ---------- 1. overloading: compile-time method choice ---------- */
  const CANDS = [["int", "int"], ["double", "double"], ["int", "int", "int"], ["String", "String"]];
  const RET = ["int", "double", "int", "String"];
  const sigOf = (i) => `${RET[i]} add(${CANDS[i].join(", ")})`;
  const OV = {
    i2: { call: "c.add(2, 3)", types: ["int", "int"], res: "5" },
    id: { call: "c.add(2, 3.5)", types: ["int", "double"], res: "5.5" },
    i3: { call: "c.add(2, 3, 4)", types: ["int", "int", "int"], res: "9" },
    s: { call: 'c.add("Hi", "!")', types: ["String", "String"], res: "Hi!" },
    ch: { call: "c.add('A', 1)", types: ["char", "int"], res: "66" },
    l: { call: "c.add(2L, 3)", types: ["long", "int"], res: "5.0" },
  };
  const RANK = { char: 1, int: 2, long: 3, double: 4 };
  const fit = (a, p) => (a === p ? 0 : RANK[a] && RANK[p] && RANK[a] < RANK[p] ? RANK[p] - RANK[a] : null);
  const ovCode = (v) => ["class Calc {", "    int add(int a, int b) {", "        return a + b;", "    }", "", "    double add(double a, double b) {", "        return a + b;", "    }", "", "    int add(int a, int b, int c) {", "        return a + b + c;", "    }", "", "    String add(String a, String b) {", "        return a + b;", "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", "        Calc c = new Calc();", `        System.out.println(${(OV[v.m] || OV.i2).call});`, "    }", "}"];
  D.overload = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "m", type: "select", label: "Call", def: "id", opts: [["i2", "c.add(2, 3)"], ["id", "c.add(2, 3.5)"], ["i3", "c.add(2, 3, 4)"], ["s", 'c.add("Hi", "!")'], ["ch", "c.add('A', 1)"], ["l", "c.add(2L, 3)"]] }],
    code: ovCode,
    make: (v) => {
      const o = OV[v.m] || OV.i2, cd = ovCode(v), S = [];
      const decl = [ix(cd, "int add(int a, int b) {"), ix(cd, "double add("), ix(cd, "int add(int a, int b, int c) {"), ix(cd, "String add(")];
      const callLine = ix(cd, "System.out.println(c.add");
      const n = o.types.length;
      // evaluate candidates
      const ev = CANDS.map((ps, i) => {
        if (ps.length !== n) return { i, st: "count", why: `needs ${ps.length} argument${ps.length > 1 ? "s" : ""}, call has ${n}` };
        let tot = 0, notes = [];
        for (let k = 0; k < n; k++) { const f = fit(o.types[k], ps[k]); if (f === null) return { i, st: "type", why: `${o.types[k]} cannot become ${ps[k]}` }; tot += f; notes.push(f === 0 ? `${o.types[k]} = ${ps[k]}` : `${o.types[k]} → ${ps[k]} (widening)`); }
        return { i, st: "ok", d: tot, why: notes.join(", ") };
      });
      const ok = ev.filter((e) => e.st === "ok").sort((a, b) => a.d - b.d), pick = ok[0].i;
      const tbl = (mode) => `<div class="jhead">Candidate methods named add (the compiler decides, before the program runs)</div>` + ev.map((e) => {
        let c = "", note = "";
        if (mode >= 1 && e.st === "count") { c = "bad"; note = "✗ " + e.why; }
        if (mode >= 2 && e.st === "type") { c = "bad"; note = "✗ " + e.why; }
        if (mode >= 2 && e.st === "ok") note = "✓ fits: " + e.why;
        if (mode >= 3 && e.st === "ok") { if (e.i === pick) { c = "chg"; note = "★ BEST MATCH: " + e.why; } else { c = "bad"; note = "fits, but needs more widening"; } }
        return `<div class="fld${c ? " " + c : ""}"><code>${esc(sigOf(e.i))}</code> <small style="opacity:.85">${esc(note)}</small></div>`;
      }).join("");
      S.push({ label: "Same name", cap: "<b>Overloading</b>: one class has <b>several methods with the same name</b> but <b>different parameter lists</b> (number, types or order). Four <code>add</code> methods here. Java picks one <b>at compile time</b>, from the call's arguments.", hl: decl, extra: tbl(0) });
      S.push({ label: "The call", phase: "INIT", cap: `The call is <code>${o.call}</code>. The compiler looks at the <b>types of the arguments</b>: <b>(${o.types.join(", ")})</b>. The return type is <b>not</b> used to choose.`, hl: [callLine], extra: tbl(0) });
      S.push({ label: "Count", phase: "CHECK", cap: `Step 1: keep only methods with <b>${n} parameter${n > 1 ? "s" : ""}</b>. The others are out.`, hl: [callLine], extra: tbl(1) });
      S.push({ label: "Types", phase: "CHECK", cap: "Step 2: for each remaining method, can every argument be passed as the parameter's type? <b>Exact</b> match is best; a <b>widening</b> conversion (<code>char→int→long→double</code>) is allowed; anything narrower is not.", hl: [callLine], extra: tbl(2) });
      S.push({ label: "Best match", phase: "CHECK", cap: ok.length > 1 ? `More than one method fits. Java chooses the <b>closest</b>: the one that needs the <b>least widening</b>. Winner: <code>${sigOf(pick)}</code>.` : `Exactly one method fits: <code>${sigOf(pick)}</code>. (An exact match always beats a widening one.)`, hl: [callLine, decl[pick]], extra: tbl(3) });
      S.push({ label: "Run", phase: "EXIT", cap: `The chosen method runs and returns <code>${o.res}</code>, printed by <code>println</code>.${v.m === "l" ? " Note the <b>5.0</b>: the double version was used." : ""}${v.m === "ch" ? " <code>'A'</code> is 65, so 65 + 1 = 66." : ""}`, hl: [callLine, decl[pick], decl[pick] + 1], out: o.res, extra: tbl(3) });
      return S;
    },
  });

  /* ---------- 2. runtime polymorphism: dispatch over an array ---------- */
  const ZN = { D: "Dog", C: "Cat", A: "Animal" }, ZS = { D: "Woof", C: "Meow", A: "Some sound" };
  const zoo = (s) => { const t = String(s || "").toUpperCase().replace(/[^DCA]/g, "").slice(0, 4); return t || "DCA"; };
  const dispCode = (v) => ["class Animal {", "    void sound() {", '        System.out.println("Some sound");', "    }", "}", "", "class Dog extends Animal {", "    @Override", "    void sound() {", '        System.out.println("Woof");', "    }", "}", "", "class Cat extends Animal {", "    @Override", "    void sound() {", '        System.out.println("Meow");', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", `        Animal[] zoo = { ${zoo(v.z).split("").map((c) => "new " + ZN[c] + "()").join(", ")} };`, "        for (Animal a : zoo) {", "            a.sound();", "        }", "    }", "}"];
  D.dispatch = (host) => JV.lab(host, {
    auto: 1400, extra: true,
    inputs: [{ id: "z", type: "text", label: "objects (D=Dog C=Cat A=Animal)", def: "DCA", w: 90, max: 4 }],
    code: dispCode,
    make: (v) => {
      const z = zoo(v.z), cd = dispCode(v), S = [], out = [];
      const sndLine = { D: ix(cd, '"Woof"'), C: ix(cd, '"Meow"'), A: ix(cd, '"Some sound"') };
      const arrLine = ix(cd, "Animal[] zoo"), forLine = ix(cd, "for (Animal a"), callLine = ix(cd, "a.sound()");
      const objs = (cur) => z.split("").map((c, i) => obj("H" + (i + 1), ZN[c] + " object", fl("sound()", ZS[c], cur === i ? "chg" : "")));
      const refs = (cur) => z.split("").map((c, i) => ref(`zoo[${i}]  (Animal)`, "@H" + (i + 1), false)).concat(cur >= 0 ? [ref("a  (Animal)", "@H" + (cur + 1), true)] : []);
      S.push({ label: "Overriding", cap: "<code>Dog</code> and <code>Cat</code> <b>override</b> <code>sound()</code>: same name, same parameters, <b>new body</b>. <code>Animal</code> keeps its own version.", hl: [ix(cd, "void sound()"), ix(cd, "void sound()", 7), ix(cd, "void sound()", 14)], extra: chips([["Animal.sound()", '"Some sound"'], ["Dog.sound()", '"Woof"'], ["Cat.sound()", '"Meow"']]) });
      S.push({ label: "Array", phase: "INIT", cap: `An <code>Animal[]</code> can hold <b>any</b> kind of animal, because a Dog <b>is an</b> Animal. The array holds ${z.length} objects of different classes, but every slot has type <b>Animal</b>.`, hl: [arrLine], vars: [vr("zoo", "Animal[" + z.length + "]")], extra: mem(refs(-1), objs(-1)) });
      z.split("").forEach((c, i) => {
        S.push({ label: `a = zoo[${i}]`, phase: "BODY", cap: `The loop puts slot ${i} into <code>a</code>. The <b>reference type</b> of <code>a</code> is always <b>Animal</b>; the <b>object</b> it points to is a <b>${ZN[c]}</b>.`, hl: [forLine], vars: [vr("a", "@H" + (i + 1), "Animal")], extra: chips([["Reference type", "Animal (known to the compiler)"], ["Object type", ZN[c] + " (known only at run time)", true]]) + mem(refs(i), objs(i)) });
        out.push(ZS[c]);
        S.push({ label: `a.sound()`, phase: "BODY", cap: `<code>a.sound()</code>: the compiler only checked that <b>Animal</b> has a <code>sound()</code>. <b>At run time</b> the JVM looks at the <b>real object</b> (${ZN[c]}) and runs <b>${ZN[c]}'s</b> version: <code>${ZS[c]}</code>. This is <b>dynamic method dispatch</b>.`, hl: [callLine, sndLine[c]], out: out.join("\n"), extra: chips([["Looks at", "the object, not the reference", true], ["Runs", ZN[c] + ".sound()"]]) + mem(refs(i), objs(i)) });
      });
      S[S.length - 1].phase = "EXIT"; S[S.length - 1].cap += " <b>One line, many behaviours</b>: that is <b>polymorphism</b> (many forms).";
      return S;
    },
  });

  /* ---------- 3. @Override: real override vs silent mistakes ---------- */
  const ovrCode = (v) => {
    const m = v.m || "ok";
    const head = ["class Animal {", "    void sound() {", '        System.out.println("Some sound");', "    }", "}", "", "class Dog extends Animal {"];
    const meth = m === "ok" ? ["    @Override", "    void sound() {"] : m === "typo" ? ["    // @Override here would be rejected by javac", "    void Sound() {"] : ["    // @Override here would be rejected by javac", "    void sound(int times) {"];
    return head.concat(meth, ['        System.out.println("Woof");', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", "        Animal a = new Dog();", "        a.sound();", "    }", "}"]);
  };
  D.override = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "m", type: "select", label: "Dog's method", def: "typo", opts: [["ok", "void sound()  with @Override"], ["typo", "void Sound()  (capital S, no @Override)"], ["params", "void sound(int times)  (no @Override)"]] }],
    code: ovrCode,
    make: (v) => {
      const m = v.m || "ok", cd = ovrCode(v), S = [], good = m === "ok";
      const dogDecl = ix(cd, good ? "void sound()" : m === "typo" ? "void Sound()" : "void sound(int times)", 7);
      const table = (hit) => `<div class="jhead">Methods a Dog object can answer to</div>` + (good ? fl("sound()", "Dog's body: Woof", hit ? "chg" : "") + fl("(Animal's sound() is replaced)", undefined, "bad") : m === "typo" ? fl("sound()", "Animal's body: Some sound", hit ? "chg" : "") + fl("Sound()", "Dog's body: Woof (a different name!)", "") : fl("sound()", "Animal's body: Some sound", hit ? "chg" : "") + fl("sound(int)", "Dog's body: Woof (a different signature!)", ""));
      const R = [ref("a  (Animal)", "@H1", true)], O = obj("H1", "Dog object", good ? fl("sound()", "Woof") : fl("sound()", "Some sound") + (m === "typo" ? fl("Sound()", "Woof") : fl("sound(int)", "Woof")));
      S.push({ label: "Parent", cap: "<code>Animal</code> has <code>void sound()</code> that prints <code>Some sound</code>.", hl: [1, 2], extra: table(false).replace(/[\s\S]*/, chips([["Animal.sound()", "no parameters"]])) });
      S.push({ label: "Dog's method", phase: "INIT", cap: good ? "Dog writes <code>sound()</code> with the <b>same name and the same parameter list</b>: this is a real <b>override</b>. <code>@Override</code> asks the compiler to <b>check</b> that it really overrides something." : m === "typo" ? "Dog writes <code>Sound()</code>. Java is <b>case-sensitive</b>, so this is a <b>brand-new method</b>, not an override. It compiles because there is no <code>@Override</code> to complain." : "Dog writes <code>sound(int times)</code>. A <b>different parameter list</b> makes it an <b>overload</b> (a second method), not an override. It compiles because there is no <code>@Override</code> to complain.", hl: [dogDecl - 1, dogDecl], extra: table(false) });
      S.push({ label: "new Dog()", phase: "BODY", cap: "<code>Animal a = new Dog();</code> The reference is an <code>Animal</code> but the object is a <b>Dog</b>.", hl: [ix(cd, "new Dog()")], vars: [vr("a", "@H1", "Animal")], extra: mem(R, [O]) });
      S.push({ label: "a.sound()", phase: "BODY", cap: good ? "The call is <code>sound()</code> with no arguments. The JVM finds <code>sound()</code> in the <b>Dog</b> and runs <b>Dog's</b> body." : `The call is <code>sound()</code> with no arguments. The Dog object's <code>sound()</code> is still <b>Animal's</b>, because Dog never replaced it. The ${m === "typo" ? "<code>Sound()</code>" : "<code>sound(int)</code>"} method is never called.`, hl: [ix(cd, "a.sound()"), good ? dogDecl + 1 : 2], out: good ? "Woof" : "Some sound", extra: table(true) + mem(R, [O]) });
      S.push({ label: good ? "Safety net" : "The fix", phase: "EXIT", cap: good ? "Because of <code>@Override</code>, a typo such as <code>Sound()</code> here would stop the build with <code>error: method does not override or implement a method from a supertype</code>. <b>Always write @Override.</b>" : "A silent bug: no error, wrong output. With <code>@Override</code> above this method the compiler would stop with <code>error: method does not override or implement a method from a supertype</code>. Rename it to <code>void sound()</code> and add <code>@Override</code>.", hl: [dogDecl - 1], out: good ? "Woof" : "Some sound", extra: `<div class="fld ${good ? "chg" : "bad"}"><code>${good ? "✓ checked by the compiler" : "✗ compiles, but behaves wrongly"}</code></div>` });
      return S;
    },
  });

  /* ---------- 4. upcasting, downcasting, instanceof ---------- */
  const upCode = (v) => {
    const head = ["class Animal {", "    void sound() {", '        System.out.println("Some sound");', "    }", "}", "", "class Dog extends Animal {", "    @Override", "    void sound() {", '        System.out.println("Woof");', "    }", "", "    void fetch() {", '        System.out.println("Dog fetches");', "    }", "}", "", "class Cat extends Animal {", "    void purr() {", '        System.out.println("Cat purrs");', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", "        Animal a = new Dog();       // upcasting: automatic", "        a.sound();", "        // a.fetch();              // compile error: cannot find symbol"];
    const act = v.m === "safe" ? ["        if (a instanceof Dog) {", "            Dog d = (Dog) a;", "            d.fetch();", "        }"] : v.m === "guard" ? ["        if (a instanceof Cat) {", "            ((Cat) a).purr();", "        } else {", '            System.out.println("Not a Cat");', "        }"] : ["        ((Dog) a).fetch();          // downcasting: needs a cast"];
    return head.concat(act, ["    }", "}"]);
  };
  D.upcast = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "m", type: "select", label: "Then", def: "down", opts: [["down", "((Dog) a).fetch();"], ["safe", "if (a instanceof Dog) { Dog d = (Dog) a; … }"], ["guard", "if (a instanceof Cat) { … } else { … }"]] }],
    code: upCode,
    make: (v) => {
      const m = v.m || "down", cd = upCode(v), S = [];
      const R = [ref("a  (Animal)", "@H1", true)], O = obj("H1", "Dog object", fl("sound()", "Woof") + fl("fetch()", "Dog fetches"));
      const view = (t, ms, hid) => `<div class="jhead">What the <b>${t}</b> reference lets you call</div>` + chips(ms.map((x) => [x, "callable", true]).concat((hid || []).map((x) => [x, "hidden from this reference", false])));
      S.push({ label: "Upcast", phase: "INIT", cap: "<code>Animal a = new Dog();</code> A Dog <b>is an</b> Animal, so Java converts automatically. This is <b>upcasting</b> (child → parent). The object is still a full <b>Dog</b>; only the <b>reference</b> is of the parent type.", hl: [ix(cd, "Animal a = new Dog()")], vars: [vr("a", "@H1", "Animal")], extra: view("Animal", ["sound()"], ["fetch()"]) + mem(R, [O]) });
      S.push({ label: "a.sound()", phase: "BODY", cap: "<code>sound()</code> exists in Animal, so the call compiles. At run time the <b>Dog's</b> overriding version runs: <code>Woof</code>.", hl: [ix(cd, "a.sound()"), 8, 9], out: "Woof", extra: view("Animal", ["sound()"], ["fetch()"]) + mem(R, [O]) });
      S.push({ label: "a.fetch() ✗", phase: "CHECK", cap: "<code>a.fetch()</code> is <b>commented out</b> because it does not compile: <code>error: cannot find symbol: method fetch() location: variable a of type Animal</code>. The compiler checks the <b>reference type</b> (Animal), and Animal has no <code>fetch()</code>, even though the object really is a Dog.", hl: [ix(cd, "// a.fetch()")], out: "Woof", extra: `<div class="fld bad"><code>✗ compile error</code>: the reference type decides what you may call</div>` + view("Animal", ["sound()"], ["fetch()"]) });
      if (m === "down") {
        S.push({ label: "Downcast", phase: "BODY", cap: "<code>(Dog) a</code> is a <b>cast</b>: you tell the compiler \"trust me, this object is really a Dog\". It is <b>downcasting</b> (parent → child). Java checks it at run time. For the next call the reference is seen as <b>Dog</b>, so <code>fetch()</code> is allowed.", hl: [ix(cd, "((Dog) a).fetch()")], out: "Woof\nDog fetches", extra: view("(Dog) a", ["sound()", "fetch()"]) + mem(R, [O]) });
      } else if (m === "safe") {
        S.push({ label: "instanceof", phase: "CHECK", cap: "<code>a instanceof Dog</code> asks: <b>is the object really a Dog?</b> It is, so the answer is <b>true</b>. Checking first makes the cast <b>safe</b>.", hl: [ix(cd, "a instanceof Dog")], out: "Woof", extra: `<div class="fld chg"><code>a instanceof Dog</code> → <b>true</b></div>` + mem(R, [O]) });
        S.push({ label: "Cast + call", phase: "BODY", cap: "<code>Dog d = (Dog) a;</code> gives a <b>Dog-typed</b> reference to the same object, so <code>d.fetch()</code> is allowed and runs.", hl: [ix(cd, "Dog d = (Dog) a"), ix(cd, "d.fetch()")], vars: [vr("d", "@H1", "Dog")], out: "Woof\nDog fetches", extra: view("Dog", ["sound()", "fetch()"]) + mem([ref("a  (Animal)", "@H1"), ref("d  (Dog)", "@H1", true)], [O]) });
      } else {
        S.push({ label: "instanceof", phase: "CHECK", cap: "<code>a instanceof Cat</code>: is the object really a Cat? <b>No</b>, it is a Dog, so the answer is <b>false</b>. Without this check, <code>(Cat) a</code> would crash at run time with <b>ClassCastException</b>.", hl: [ix(cd, "a instanceof Cat")], out: "Woof", extra: `<div class="fld bad"><code>a instanceof Cat</code> → <b>false</b></div>` + mem(R, [O]) });
        S.push({ label: "else", phase: "BODY", cap: "The guard is false, so the dangerous cast is <b>skipped</b> and the <code>else</code> branch runs.", hl: [ix(cd, '"Not a Cat"')], out: "Woof\nNot a Cat", extra: mem(R, [O]) });
      }
      const fin = S[S.length - 1]; fin.phase = "EXIT";
      fin.cap += " <b>Rule:</b> upcast is automatic and always safe; downcast needs a cast and should be guarded with <code>instanceof</code>.";
      return S;
    },
  });

  /* ---------- 5. final variable / method / class ---------- */
  const finCode = (v) => {
    if (v.m === "method") return ["class Bank {", "    final void rules() {", '        System.out.println("Rules: no overdraft");', "    }", "", "    void greet() {", '        System.out.println("Welcome");', "    }", "}", "", "class SBI extends Bank {", "    // void rules() { }   // compile error: rules() in SBI cannot override rules() in Bank", "    @Override", "    void greet() {", '        System.out.println("Welcome to SBI");', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", "        SBI s = new SBI();", "        s.rules();", "        s.greet();", "    }", "}"];
    if (v.m === "class") return ["final class Config {", '    String mode = "ON";', "}", "", "// class MyConfig extends Config { }   // compile error: cannot inherit from final Config", "", "public class Main {", "    public static void main(String[] args) {", "        Config c = new Config();", "        System.out.println(c.mode);", "    }", "}"];
    return ["public class Main {", "    static final double PI = 3.14;", "", "    public static void main(String[] args) {", "        final int MAX = 100;", '        System.out.println(MAX + " " + PI);', "        // MAX = 200;   // compile error: cannot assign a value to final variable MAX", "    }", "}"];
  };
  D.finalkw = (host) => JV.lab(host, {
    auto: 1600, extra: true,
    inputs: [{ id: "m", type: "select", label: "final on a", def: "var", opts: [["var", "variable"], ["method", "method"], ["class", "class"]] }],
    code: finCode,
    make: (v) => {
      const m = v.m || "var", cd = finCode(v), S = [];
      const bad = (msg) => `<div class="fld bad"><code>✗ ${esc(msg)}</code></div>`;
      if (m === "var") {
        S.push({ label: "final variable", cap: "<code>final</code> on a variable means: <b>assign once, never change</b>. <code>MAX</code> gets 100 and keeps it. <code>static final</code> makes a shared <b>constant</b> such as <code>PI</code> (written in UPPER_CASE by convention).", hl: [ix(cd, "static final"), ix(cd, "final int MAX")], vars: [vr("MAX", 100, "final int")], extra: chips([["MAX", "100 (locked)", true], ["PI", "3.14 (locked, shared)", true]]) });
        S.push({ label: "Use it", phase: "BODY", cap: "Reading a final variable is normal: it prints <code>100 3.14</code>.", hl: [ix(cd, "println")], out: "100 3.14", extra: chips([["MAX", "100 (locked)", true], ["PI", "3.14 (locked, shared)", true]]) });
        S.push({ label: "Change it ✗", phase: "EXIT", cap: "Removing the <code>//</code> from <code>MAX = 200;</code> gives <b>error: cannot assign a value to final variable MAX</b>. The compiler refuses, so the value can <b>never</b> change by accident.", hl: [ix(cd, "// MAX = 200")], out: "100 3.14", extra: bad("cannot assign a value to final variable MAX") });
      } else if (m === "method") {
        S.push({ label: "final method", cap: "<code>final void rules()</code> in <code>Bank</code> means: <b>children may use it but never override it</b>. Use it for rules that must stay the same in every subclass.", hl: [ix(cd, "final void rules()")], extra: chips([["Bank.rules()", "final: locked", true], ["Bank.greet()", "normal: may be overridden"]]) });
        S.push({ label: "Child overrides greet", phase: "BODY", cap: "<code>SBI</code> overrides the normal method <code>greet()</code>. That is allowed.", hl: [ix(cd, "void greet()", 9), ix(cd, "@Override")], extra: chips([["SBI.greet()", "overrides Bank.greet()", true]]) });
        S.push({ label: "Run", phase: "BODY", cap: "<code>s.rules()</code> runs Bank's locked method; <code>s.greet()</code> runs SBI's replacement.", hl: [ix(cd, "s.rules()"), ix(cd, "s.greet()")], out: "Rules: no overdraft\nWelcome to SBI", extra: chips([["s.rules()", "Bank's body"], ["s.greet()", "SBI's body", true]]) });
        S.push({ label: "Override rules ✗", phase: "EXIT", cap: "Removing the <code>//</code> in SBI gives <b>error: rules() in SBI cannot override rules() in Bank — overridden method is final</b>.", hl: [ix(cd, "// void rules()")], out: "Rules: no overdraft\nWelcome to SBI", extra: bad("rules() in SBI cannot override rules() in Bank (overridden method is final)") });
      } else {
        S.push({ label: "final class", cap: "<code>final class Config</code> means: <b>nobody can extend this class</b>. Java's own <code>String</code>, <code>Integer</code> and <code>Math</code> are final classes, so nobody can change how they behave by inheriting.", hl: [0], extra: chips([["Config", "final: cannot be extended", true]]) });
        S.push({ label: "Use it", phase: "BODY", cap: "A final class can still be <b>used</b> normally: create objects and read fields.", hl: [ix(cd, "new Config()"), ix(cd, "c.mode")], out: "ON", extra: chips([["Config object", 'mode = "ON"', true]]) });
        S.push({ label: "Extend it ✗", phase: "EXIT", cap: "Removing the <code>//</code> from <code>class MyConfig extends Config</code> gives <b>error: cannot inherit from final Config</b>.", hl: [ix(cd, "// class MyConfig")], out: "ON", extra: bad("cannot inherit from final Config") });
      }
      return S;
    },
  });
})();
