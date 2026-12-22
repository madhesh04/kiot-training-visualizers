/* ===== Day 12 FN demos: extends, super, constructor order, why no multiple inheritance ===== */
(function () {
  "use strict";
  const JV = window.JV, H = JV.h8, esc = JV.esc, D = JV.demos, vr = H.vr, mem = H.mem;
  const word = (s, def, max) => { const t = String(s || "").replace(/[^A-Za-z]/g, "").slice(0, max || 8); return t ? t[0].toUpperCase() + t.slice(1).toLowerCase() : def; };
  const cl = (n, lo, hi, def) => { n = parseInt(n, 10); if (!isFinite(n)) n = def; return Math.max(lo, Math.min(hi, n)); };
  const ref = (n, v, on) => ({ n, v, on: !!on });
  const obj = (id, t, html, dead) => ({ id, t, html, dead: !!dead });
  const ix = (code, s, from) => code.findIndex((l, i) => i >= (from || 0) && l.includes(s));
  const q = (s) => (s === null ? "null" : '"' + s + '"');
  const fld = (k, v, src, c) => `<div class="fld${c ? " " + c : ""}"><code>${esc(k)}</code> = <b>${esc(String(v))}</b>${src ? ` <small style="opacity:.65">· ${esc(src)}</small>` : ""}</div>`;
  const part = (cls, inner) => `<div class="jhead" style="margin:6px 0 2px">${esc(cls)} part</div>${inner}`;
  const tree = (levels, on) => `<div class="jhead">Class hierarchy (arrow points to the parent)</div>` + levels.map((row, i) => (i ? `<div style="text-align:center;opacity:.7;font-size:.8rem">▲ extends</div>` : "") + `<div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap">` + row.map(([n, m]) => `<div class="cframe${(on || []).includes(n) ? " on" : ""}" style="min-width:130px">${esc(n)}<small>${esc(m)}</small></div>`).join("") + `</div>`).join("");
  const frames = (list, on) => `<div class="jhead">Call stack (top = running)</div><div class="cstack">${list.map((f, i) => `<div class="cframe${i === on ? " on" : ""}">${esc(f[0])}<small>${esc(f[1])}</small></div>`).join("")}</div>`;
  const look = (path) => `<div class="jhead">Method lookup: start in the object's own class, then go up</div><div class="cstack" style="flex-direction:row;flex-wrap:wrap;align-items:center">` + path.map((c, i) => `<div class="cframe${i === path.length - 1 ? " on" : ""}">${esc(c)}<small>${i === path.length - 1 ? "found ✓" : "not here"}</small></div>${i < path.length - 1 ? '<span style="opacity:.6">→</span>' : ""}`).join("") + `</div>`;

  /* ---------- 1. extends: single / multilevel / hierarchical ---------- */
  const inhCode = (v) => {
    const nm = word(v.n, "Tommy"), m = v.m;
    const base = ["class Animal {", "    String name;", "", "    void eat() {", '        System.out.println(name + " eats");', "    }", "}", "", "class Dog extends Animal {", "    void bark() {", '        System.out.println(name + " barks");', "    }", "}", ""];
    if (m === "single") return base.concat(["public class Main {", "    public static void main(String[] args) {", "        Dog d = new Dog();", `        d.name = "${nm}";`, "        d.eat();", "        d.bark();", "    }", "}"]);
    if (m === "hier") return base.concat(["class Cat extends Animal {", "    void meow() {", '        System.out.println(name + " meows");', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", "        Dog d = new Dog();", `        d.name = "${nm}";`, "        Cat c = new Cat();", '        c.name = "Kitty";', "        d.eat();", "        c.eat();", "        d.bark();", "        c.meow();", "    }", "}"]);
    return base.concat(["class Puppy extends Dog {", "    void weep() {", '        System.out.println(name + " weeps");', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", "        Puppy p = new Puppy();", `        p.name = "${nm}";`, "        p.eat();", "        p.bark();", "        p.weep();", "    }", "}"]);
  };
  D.inherit = (host) => JV.lab(host, {
    auto: 1300, extra: true,
    inputs: [{ id: "m", type: "select", label: "Hierarchy", def: "multi", opts: [["single", "Single: Dog extends Animal"], ["multi", "Multilevel: Puppy → Dog → Animal"], ["hier", "Hierarchical: Dog and Cat extend Animal"]] }, { id: "n", type: "text", label: "name", def: "Tommy", w: 90, max: 8 }],
    code: inhCode,
    make: (v) => {
      const nm = word(v.n, "Tommy"), m = v.m, S = [], cd = inhCode(v);
      const mainAt = ix(cd, "class Main"), L = (s) => ix(cd, s, mainAt), Ld = (s) => ix(cd, s);
      const own = { Animal: "name, eat()", Dog: "bark()", Puppy: "weep()", Cat: "meow()" };
      const lv = m === "single" ? [[["Animal", own.Animal]], [["Dog", own.Dog]]] : m === "multi" ? [[["Animal", own.Animal]], [["Dog", own.Dog]], [["Puppy", own.Puppy]]] : [[["Animal", own.Animal]], [["Dog", own.Dog], ["Cat", own.Cat]]];
      const leaf = m === "multi" ? "Puppy" : "Dog", var1 = m === "multi" ? "p" : "d";
      const chainOf = (c) => (c === "Puppy" ? ["Animal", "Dog", "Puppy"] : c === "Dog" ? ["Animal", "Dog"] : ["Animal", "Cat"]);
      const objHtml = (c, name, chg) => chainOf(c).map((k) => part(k, k === "Animal" ? fld("name", q(name), "declared in Animal", chg) : fld("(no new fields)", "—", ""))).join("");
      const H1 = (name, chg) => obj("H1", leaf + " object", objHtml(leaf, name, chg));
      S.push({ label: "Parent", cap: "<code>Animal</code> is the <b>parent</b> (super) class. It holds what <b>every animal</b> has: the field <code>name</code> and the method <code>eat()</code>. Written <b>once</b>.", hl: [Ld("class Animal"), 1, 3], extra: tree([[["Animal", own.Animal]]], ["Animal"]) });
      const hlExt = [Ld("class Dog")].concat(m === "multi" ? [Ld("class Puppy")] : m === "hier" ? [Ld("class Cat")] : []);
      S.push({ label: "extends", phase: "INIT", cap: m === "hier" ? "<code>Dog extends Animal</code> and <code>Cat extends Animal</code>: <b>hierarchical</b> inheritance, one parent with <b>many</b> children. Each child <b>is-an</b> Animal and gets <code>name</code> and <code>eat()</code> for free." : m === "multi" ? "<code>Dog extends Animal</code>, <code>Puppy extends Dog</code>: <b>multilevel</b> inheritance. A Puppy <b>is-a</b> Dog and a Dog <b>is-an</b> Animal, so a Puppy has everything above it." : "<code>class Dog extends Animal</code>: <b>single</b> inheritance. A Dog <b>is-an</b> Animal, so it <b>inherits</b> <code>name</code> and <code>eat()</code> and adds its own <code>bark()</code>.", hl: hlExt, extra: tree(lv, lv.flat().map((r) => r[0])) });
      S.push({ label: "new " + leaf, phase: "BODY", cap: `<code>new ${leaf}()</code> builds <b>one</b> object that holds the fields of <b>every class above it</b>. The inherited <code>name</code> (declared in Animal) lives inside the ${leaf} object, default <code>null</code>.`, hl: [L("new " + leaf)], vars: [vr(var1, "@H1", leaf)], extra: mem([ref(`${var1}  (${leaf})`, "@H1", true)], [H1(null)]) });
      S.push({ label: "name", phase: "BODY", cap: `<code>${var1}.name = "${nm}"</code>. A child object uses the parent's field exactly like its own.`, hl: [L(".name = ")], extra: mem([ref(`${var1}  (${leaf})`, "@H1", true)], [H1(nm, true)]) });
      const out = [];
      const call = (o, mth, path, what, who, withCat) => {
        out.push(what);
        const objs = withCat ? [H1(nm), obj("H2", "Cat object", objHtml("Cat", "Kitty"))] : [H1(nm)];
        const refs = withCat ? [ref("d  (Dog)", "@H1", o === "d"), ref("c  (Cat)", "@H2", o === "c")] : [ref(who, "@H1", true)];
        S.push({ label: `${o}.${mth}()`, phase: "BODY", cap: path.length > 1 ? `<code>${o}.${mth}()</code>: the JVM looks in <b>${path[0]}</b> first. ${path.slice(0, -1).map((c) => `<b>${c}</b> has no <code>${mth}()</code>`).join(", ")}, so it goes <b>up</b> to <b>${path[path.length - 1]}</b>, finds it there and runs it. <code>name</code> is this object's own.` : `<code>${o}.${mth}()</code> is declared in <b>${path[0]}</b> itself: found at once.`, hl: [L(`${o}.${mth}()`), Ld(`void ${mth}()`)], out: out.join("\n"), extra: look(path) + mem(refs, objs) });
      };
      if (m === "single") { call("d", "eat", ["Dog", "Animal"], `${nm} eats`, "d  (Dog)"); call("d", "bark", ["Dog"], `${nm} barks`, "d  (Dog)"); }
      else if (m === "multi") { call("p", "eat", ["Puppy", "Dog", "Animal"], `${nm} eats`, "p  (Puppy)"); call("p", "bark", ["Puppy", "Dog"], `${nm} barks`, "p  (Puppy)"); call("p", "weep", ["Puppy"], `${nm} weeps`, "p  (Puppy)"); }
      else {
        S.push({ label: "2nd child", phase: "BODY", cap: "A <code>Cat</code> is a <b>separate</b> object with its own <code>name</code>. Dog and Cat share the <b>code</b> of Animal but never the <b>data</b>.", hl: [L("Cat c = new Cat()"), L('c.name = "Kitty"')], vars: [vr("c", "@H2", "Cat")], extra: mem([ref("d  (Dog)", "@H1"), ref("c  (Cat)", "@H2", true)], [H1(nm), obj("H2", "Cat object", objHtml("Cat", "Kitty", true))]) });
        call("d", "eat", ["Dog", "Animal"], `${nm} eats`, "", true); call("c", "eat", ["Cat", "Animal"], "Kitty eats", "", true); call("d", "bark", ["Dog"], `${nm} barks`, "", true); call("c", "meow", ["Cat"], "Kitty meows", "", true);
      }
      const last = S[S.length - 1]; last.phase = "EXIT"; last.cap += " <b>Reuse:</b> <code>eat()</code> was written once, in Animal, and every descendant can use it.";
      return S;
    },
  });

  /* ---------- 2. super: constructor, method, field ---------- */
  const supCode = (v) => {
    const calls = v.s !== "replace", sp = cl(v.sp, 1, 300, 120);
    return ["class Vehicle {", '    String type = "Vehicle";', "    int speed;", "", "    Vehicle(int speed) {", "        this.speed = speed;", '        System.out.println("Vehicle ready");', "    }", "", "    void info() {", '        System.out.println("Speed " + speed);', "    }", "}", "", "class Car extends Vehicle {", '    String type = "Car";', "", "    Car(int speed) {", "        super(speed);", '        System.out.println("Car ready");', "    }", "", "    void info() {"].concat(calls ? ["        super.info();"] : []).concat(['        System.out.println(type + " / " + super.type);', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", `        Car c = new Car(${sp});`, "        c.info();", "    }", "}"]);
  };
  D.superkw = (host) => JV.lab(host, {
    auto: 1400, extra: true,
    inputs: [{ id: "s", type: "select", label: "Car.info()", def: "calls", opts: [["calls", "calls super.info() first"], ["replace", "replaces the parent's info() completely"]] }, { id: "sp", type: "number", label: "speed", def: 120, min: 1, max: 300, w: 80 }],
    code: supCode,
    make: (v) => {
      const calls = v.s !== "replace", sp = cl(v.sp, 1, 300, 120), cd = supCode(v), S = [];
      const mainAt = ix(cd, "class Main"), L = (s) => ix(cd, s);
      const car = (vt, spd, ct, chg) => obj("H1", "Car object", part("Vehicle", fld("type", q(vt), "Vehicle.type", chg === "v" ? "chg" : "") + fld("speed", spd, "Vehicle.speed", chg === "s" ? "chg" : "")) + part("Car", fld("type", q(ct), "Car.type (hides the parent's)", chg === "c" ? "chg" : "")));
      const R = [ref("c  (Car)", "@H1", true)];
      let out = "";
      S.push({ label: "Idea", cap: "<code>super</code> means <b>the parent part of this object</b>. Three uses today: <code>super(...)</code> calls the parent <b>constructor</b>, <code>super.method()</code> calls the parent's <b>method</b>, <code>super.field</code> reads the parent's <b>field</b> when the child has one with the same name.", hl: [L("class Car"), L("super(speed)"), L("super.type")].concat(calls ? [L("super.info()")] : []), extra: tree([[["Vehicle", "type, speed, info()"]], [["Car", "type, info()"]]], ["Vehicle", "Car"]) });
      S.push({ label: "new Car", phase: "INIT", cap: `<code>new Car(${sp})</code> allocates <b>one</b> object with <b>both</b> classes' fields, all at default values. Notice <b>two fields called <code>type</code></b>: the child's <code>type</code> <b>hides</b> the parent's, but the parent's still exists.`, hl: [L("new Car(")], vars: [vr("c", "@H1", "Car")], extra: frames([["Car(int speed)", "starts"]], 0) + mem(R, [car(null, 0, null)]) });
      S.push({ label: "super(speed)", phase: "BODY", cap: "The <b>first line</b> of the Car constructor is <code>super(speed)</code>: it runs the <b>Vehicle</b> constructor first, passing the speed up. The parent part must be built before the child part.", hl: [L("super(speed)"), L("Vehicle(int speed)")], extra: frames([["Vehicle(int speed)", "starts"], ["Car(int speed)", "waiting at super(speed)"]], 0) + mem(R, [car(null, 0, null)]) });
      out = "Vehicle ready";
      S.push({ label: "Vehicle part", phase: "BODY", cap: `The Vehicle part is built: its initializer sets <code>type = "Vehicle"</code>, the constructor stores <code>speed = ${sp}</code> and prints <code>Vehicle ready</code>.`, hl: [L('String type = "Vehicle"'), L("this.speed = speed"), L('"Vehicle ready"')], out, extra: frames([["Vehicle(int speed)", "sets type and speed"], ["Car(int speed)", "waiting at super(speed)"]], 0) + mem(R, [car("Vehicle", sp, null, "v")]) });
      out += "\nCar ready";
      S.push({ label: "Car part", phase: "BODY", cap: `Back in the Car constructor: now the Car part is built (<code>type = "Car"</code>), then <code>Car ready</code> prints. <b>Order: parent first, child second.</b>`, hl: [L('String type = "Car"'), L('"Car ready"')], out, extra: frames([["Car(int speed)", "sets its own part"]], 0) + mem(R, [car("Vehicle", sp, "Car", "c")]) });
      S.push({ label: "c.info()", phase: "BODY", cap: "<code>c.info()</code> runs <b>Car's</b> <code>info()</code>: the child <b>overrides</b> (replaces) the parent's version.", hl: [L("c.info()"), L("void info()", L("class Car"))], extra: frames([["Car.info()", calls ? "about to call super.info()" : "has no super.info() call"], ["main", ""]], 0) + mem(R, [car("Vehicle", sp, "Car")]) });
      if (calls) {
        out += `\nSpeed ${sp}`;
        S.push({ label: "super.info()", phase: "BODY", cap: `<code>super.info()</code> runs the <b>parent's</b> version of the method on this same object, so the parent's work is <b>reused</b>, not repeated: it prints <code>Speed ${sp}</code>.`, hl: [L("super.info()"), L("void info()")], out, extra: frames([["Vehicle.info()", "prints the speed"], ["Car.info()", "waiting at super.info()"]], 0) + mem(R, [car("Vehicle", sp, "Car")]) });
      }
      out += "\nCar / Vehicle";
      S.push({ label: "super.type", phase: "EXIT", cap: `In Car, plain <code>type</code> is <b>Car's</b> field (<code>"Car"</code>); <code>super.type</code> reaches the <b>hidden parent</b> field (<code>"Vehicle"</code>). Prints <code>Car / Vehicle</code>.${calls ? "" : " Because <code>super.info()</code> was not called, <code>Speed</code> never printed: the child fully replaced the parent's method."}`, hl: [L('type + " / " + super.type')], out, extra: mem(R, [car("Vehicle", sp, "Car")]) });
      return S;
    },
  });

  /* ---------- 3. constructor execution order ---------- */
  const ordCode = (v) => {
    const k = ["A", "B", "C"].includes(v.m) ? v.m : "C";
    return ["class A {", "    A() {", '        System.out.println("A constructor");', "    }", "}", "", "class B extends A {", "    B() {", '        System.out.println("B constructor");', "    }", "}", "", "class C extends B {", "    C() {", '        System.out.println("C constructor");', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", `        ${k} obj = new ${k}();`, '        System.out.println("Object ready");', "    }", "}"];
  };
  D.ctorder = (host) => JV.lab(host, {
    auto: 1300, extra: true,
    inputs: [{ id: "m", type: "select", label: "Create", def: "C", opts: [["C", "new C()   (C extends B extends A)"], ["B", "new B()   (B extends A)"], ["A", "new A()"]] }],
    code: ordCode,
    make: (v) => {
      const k = ["A", "B", "C"].includes(v.m) ? v.m : "C", cd = ordCode(v), S = [];
      const chain = ["A", "B", "C"].slice(0, "ABC".indexOf(k) + 1);   // bottom (A) .. top-level class created
      const hdr = (c) => ix(cd, `${c}() {`), pr = (c) => ix(cd, `"${c} constructor"`), mainNew = ix(cd, `new ${k}()`);
      const objh = (done) => obj("H1", `${k} object`, chain.map((c) => part(c, fld("state", done.includes(c) ? "built ✓" : "not built yet", "", done.includes(c) && done[done.length - 1] === c ? "chg" : ""))).join(""));
      const R = [ref(`obj  (${k})`, "@H1", true)];
      let out = [], done = [];
      const stack = (running, waiting) => frames([[running[0], running[1]]].concat(waiting.map((w) => [w + "()", "waiting at super()"])), 0);
      S.push({ label: "Rule", cap: "<b>Rule:</b> the <b>first thing</b> every constructor does is call its <b>parent's</b> constructor. If you do not write <code>super();</code>, the compiler adds it for you. So parents are always built <b>before</b> children.", hl: [mainNew], extra: tree(chain.map((c) => [[c, c === "A" ? "extends Object" : "extends " + String.fromCharCode(c.charCodeAt(0) - 1)]]), chain) });
      const callers = [];   // classes whose constructor is waiting
      S.push({ label: `new ${k}()`, phase: "INIT", cap: `<code>new ${k}()</code> allocates the object with default values and starts the <b>${k}()</b> constructor.`, hl: [mainNew, hdr(k)], vars: [vr("obj", "@H1", k)], extra: stack([`${k}()`, "starts"], []) + mem(R, [objh([])]) });
      for (let i = chain.length - 1; i >= 1; i--) {
        const c = chain[i], p = chain[i - 1];
        callers.push(c);
        S.push({ label: `${c} → ${p}`, phase: "BODY", cap: `<b>${c}()</b> begins with an <b>invisible</b> <code>super();</code> (added by the compiler). It <b>pauses</b> and the parent constructor <b>${p}()</b> runs first.`, hl: [hdr(c)], extra: stack([`${p}()`, "starts"], callers.slice().reverse()) + mem(R, [objh(done)]) });
      }
      for (let i = 0; i < chain.length; i++) {
        const c = chain[i];
        out.push(`${c} constructor`); done = done.concat(c);
        const waiting = chain.slice(i + 1).reverse();
        S.push({ label: `${c} body`, phase: "BODY", cap: i === 0 ? `<b>A()</b> is at the top of the family (its parent is <code>Object</code>), so nothing is above it. Its body runs first: <code>A constructor</code>.` : `<b>${c}()</b> resumes after its (invisible) <code>super()</code> and runs its own body: <code>${c} constructor</code>. The parent part is already complete.`, hl: [pr(c)], out: out.join("\n"), extra: stack([`${c}()`, "runs its body"], waiting) + mem(R, [objh(done)]) });
      }
      out.push("Object ready");
      S.push({ label: "Done", phase: "EXIT", cap: `The object is fully built. Output order: <b>${chain.join(" → ")}</b>, parent first. Constructors finish from the top of the family downwards.`, hl: [ix(cd, '"Object ready"')], out: out.join("\n"), extra: mem(R, [objh(chain)]) });
      return S;
    },
  });

  /* ---------- 4. why no multiple inheritance of classes ---------- */
  const dmCode = (v) => v.m === "chain"
    ? ["class Father {", "    void skill() {", '        System.out.println("Father: driving");', "    }", "}", "", "class Child extends Father {", "    void cook() {", '        System.out.println("Child: cooking");', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", "        Child c = new Child();", "        c.skill();", "        c.cook();", "    }", "}"]
    : ["class Father {", "    void skill() {", '        System.out.println("Father: driving");', "    }", "}", "", "class Mother {", "    void skill() {", '        System.out.println("Mother: cooking");', "    }", "}", "", "class Child extends Father, Mother {   // NOT allowed", "}", "", "public class Main {", "    public static void main(String[] args) {", "        Child c = new Child();", "        c.skill();   // which skill()?", "    }", "}"];
  D.diamond = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "m", type: "select", label: "Try", def: "two", opts: [["two", "class Child extends Father, Mother"], ["chain", "class Child extends Father  (one parent)"]] }],
    code: dmCode,
    make: (v) => {
      const cd = dmCode(v), S = [], L = (s, f) => ix(cd, s, f);
      if (v.m === "chain") {
        S.push({ label: "One parent", cap: "A Java class may extend <b>exactly one</b> class. <code>Child extends Father</code> is fine: <code>Child</code> inherits <code>skill()</code> and adds its own <code>cook()</code>.", hl: [L("class Father"), L("class Child")], extra: tree([[["Father", "skill()"]], [["Child", "cook()"]]], ["Father", "Child"]) });
        S.push({ label: "c.skill()", phase: "BODY", cap: "There is only <b>one path upwards</b>, so the lookup is <b>unambiguous</b>: Child has no <code>skill()</code>, Father has it.", hl: [L("c.skill()"), L("void skill()")], out: "Father: driving", extra: look(["Child", "Father"]) });
        S.push({ label: "c.cook()", phase: "BODY", cap: "<code>cook()</code> belongs to Child itself.", hl: [L("c.cook()"), L("void cook()")], out: "Father: driving\nChild: cooking", extra: look(["Child"]) });
        S.push({ label: "Need more?", phase: "EXIT", cap: "A chain is allowed: <code>C extends B extends A</code> (multilevel). What is <b>not</b> allowed is <b>two parents at the same level</b>. To get abilities from several sources Java uses <b>interfaces</b>: a class can <code>implement</code> many of them (Abstraction &amp; Interface topic).", hl: [L("class Child")], out: "Father: driving\nChild: cooking", extra: tree([[["Father", "skill()"]], [["Child", "cook()"]]], ["Child"]) });
        return S;
      }
      S.push({ label: "Two parents", cap: "Imagine <code>Father</code> and <code>Mother</code>: <b>both</b> have a method <code>skill()</code>, with <b>different</b> bodies.", hl: [L("class Father"), L("class Mother")], extra: `<div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap"><div class="cframe">Father<small>skill() → "driving"</small></div><div class="cframe">Mother<small>skill() → "cooking"</small></div></div>` });
      S.push({ label: "Want both", phase: "INIT", cap: "Suppose Java allowed <code>class Child extends Father, Mother</code>. The child would receive <b>two</b> versions of <code>skill()</code>.", hl: [L("class Child")], extra: `<div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap"><div class="cframe">Father<small>skill() → "driving"</small></div><div class="cframe">Mother<small>skill() → "cooking"</small></div></div><div style="text-align:center;opacity:.7;font-size:.8rem">▲ extends &nbsp; ▲ extends</div><div style="display:flex;justify-content:center"><div class="cframe on">Child<small>inherits skill() twice?</small></div></div>` });
      S.push({ label: "c.skill()", phase: "BODY", cap: "<code>c.skill()</code>: which one runs, Father's or Mother's? There is <b>no sensible answer</b>. This is the <b>ambiguity</b> (the diamond problem when both parents extend a common grandparent). C++ lets programmers handle it by hand; Java <b>removes the problem</b> by allowing only one class parent.", hl: [L("c.skill()")], extra: look(["Child", "Father  or  Mother ?"]) });
      S.push({ label: "javac says no", phase: "EXIT", cap: "The compiler refuses at the <b>extends</b> line, before the program can run. The fix: pick <b>one</b> class as parent, and use an <b>interface</b> for the other ability.", hl: [L("class Child")], out: "Main.java:13: error: '{' expected\nclass Child extends Father, Mother {   // NOT allowed\n                          ^", extra: `<div class="fld bad"><code>✗ compile error</code>: only one class can follow <b>extends</b></div>` });
      return S;
    },
  });
})();
