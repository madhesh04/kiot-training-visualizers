/* ===== Day 13 AN demos: interface & implements, multiple inheritance via interfaces, default & static, abstract class vs interface ===== */
(function () {
  "use strict";
  const JV = window.JV, esc = JV.esc, D = JV.demos;
  const ix = (code, s, from) => code.findIndex((l, i) => i >= (from || 0) && l.includes(s));
  const fld = (k, v, src, c) => `<div class="fld${c ? " " + c : ""}"><code>${esc(k)}</code>${v === undefined ? "" : ` = <b>${esc(String(v))}</b>`}${src ? ` <small style="opacity:.7">· ${esc(src)}</small>` : ""}</div>`;
  const chipRow = (arr) => `<div style="display:flex;gap:8px;flex-wrap:wrap">` + arr.map(([a, b, on]) => `<div class="cframe${on ? " on" : ""}">${esc(a)}<small>${esc(b)}</small></div>`).join("") + `</div>`;
  const head = (t) => `<div class="jhead" style="margin:6px 0 4px">${esc(t)}</div>`;
  const err = (cd, i, col, msg, tail) => `Main.java:${i + 1}: error: ${msg}\n${cd[i]}\n${" ".repeat(col)}^${tail ? "\n" + tail : ""}\n1 error`;

  /* ---------- 1. interface and implements ---------- */
  const ifCode = (v) => {
    const m = ["ok", "weak", "miss", "new"].includes(v.m) ? v.m : "ok";
    const a = ["interface Payment {", "    void pay(int amount);        // implicitly public abstract", "}", ""];
    const upi = ["class Upi implements Payment {", m === "weak" ? "    void pay(int amount) {" : "    public void pay(int amount) {", '        System.out.println("UPI paid " + amount);', "    }", "}", ""];
    const card = m === "miss" ? ["class Card implements Payment {", "}", ""] : ["class Card implements Payment {", "    public void pay(int amount) {", '        System.out.println("Card paid " + amount);', "    }", "}", ""];
    const main = m === "new" ? ["public class Main {", "    public static void main(String[] args) {", "        Payment p = new Payment();", "        p.pay(500);", "    }", "}"]
      : ["public class Main {", "    public static void main(String[] args) {", "        Payment[] list = { new Upi(), new Card() };", "        for (Payment p : list) {", "            p.pay(500);", "        }", "    }", "}"];
    return a.concat(upi, card, main);
  };
  D.iface = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "m", type: "select", label: "Try", def: "ok", opts: [["ok", "Both classes implement pay() correctly"], ["weak", "Upi forgets public on pay()"], ["miss", "Card forgets pay()"], ["new", "new Payment() (create the interface)"]] }],
    code: ifCode,
    make: (v) => {
      const m = ["ok", "weak", "miss", "new"].includes(v.m) ? v.m : "ok", cd = ifCode(v), L = (s, f) => ix(cd, s, f), S = [];
      S.push({ label: "interface", cap: "An <b>interface</b> is a pure <b>contract</b>: it lists <b>what</b> a class must be able to do (method signatures) and nothing about <b>how</b>. <code>pay(int)</code> has no body; it is automatically <code>public abstract</code>.", hl: [L("interface Payment"), L("void pay(int amount)")], extra: chipRow([["Payment", "interface: the contract", true]]) + fld("pay(int)", "public abstract", "implicit") });
      if (m === "new") {
        const i = L("new Payment()");
        S.push({ label: "new Payment()", phase: "EXIT", cap: "An interface has <b>no code</b> for <code>pay</code>, so there is nothing to run. Like an abstract class, an interface <b>cannot be instantiated</b>. The compiler stops.", hl: [i], out: err(cd, i, cd[i].indexOf("new Payment"), "Payment is abstract; cannot be instantiated"), extra: chipRow([["Payment", "✗ cannot be instantiated", true]]) + fld("fix", "new Upi() or new Card()", "a class that implements it") });
        return S;
      }
      if (m === "weak") {
        const i = L("void pay(int amount) {", L("class Upi"));
        S.push({ label: "implements", phase: "INIT", cap: "<code>class Upi implements Payment</code> signs the contract: Upi promises to provide <code>pay(int)</code>.", hl: [L("class Upi implements")], extra: chipRow([["Upi", "implements Payment", true]]) });
        S.push({ label: "weaker access", phase: "EXIT", cap: "The interface method is <b>public</b>. Upi wrote <code>void pay(...)</code> with <b>no modifier</b> (package-private), which is <b>weaker</b>. An implementing method may never reduce access, so the compiler refuses.", hl: [i], out: err(cd, i, cd[i].indexOf("pay"), "pay(int) in Upi cannot implement pay(int) in Payment", "  attempting to assign weaker access privileges; was public"), extra: fld("contract says", "public void pay(int)") + fld("Upi wrote", "void pay(int)", "not public", "chg") + fld("fix", "write public void pay(int amount)") });
        return S;
      }
      if (m === "miss") {
        const i = L("class Card implements");
        S.push({ label: "implements", phase: "INIT", cap: "<code>implements</code> is how a class <b>signs</b> an interface. After signing, it must supply <b>every</b> abstract method.", hl: [L("class Upi implements")], extra: chipRow([["Upi", "implements Payment", true]]) });
        S.push({ label: "Card is empty", phase: "EXIT", cap: "<code>Card</code> signed the contract but <b>never wrote <code>pay</code></b>. A class that does not keep every promise must be <code>abstract</code>. The compiler stops.", hl: [i], out: err(cd, i, 0, "Card is not abstract and does not override abstract method pay(int) in Payment"), extra: chipRow([["Payment.pay(int)", "promised", false], ["Card.pay(int)", "✗ missing", true]]) + fld("fix", "write public void pay(int amount) in Card") });
        return S;
      }
      S.push({ label: "Upi implements", phase: "INIT", cap: "<code>class Upi implements Payment</code> signs the contract and provides a body for <code>pay(int)</code>. It must be <b>public</b>, because the interface method is public.", hl: [L("class Upi implements"), L("public void pay(int amount)"), L('"UPI paid "')], extra: chipRow([["Upi", "implements Payment", true], ["Card", "", false]]) });
      S.push({ label: "Card implements", phase: "INIT", cap: "<code>Card</code> signs the <b>same</b> contract with its <b>own</b> body. The two classes are <b>unrelated</b> (no common parent), yet both are <b>Payments</b>.", hl: [L("class Card implements"), L("public void pay(int amount)", L("class Card")), L('"Card paid "')], extra: chipRow([["Upi", "implements Payment", false], ["Card", "implements Payment", true]]) });
      S.push({ label: "Payment[]", phase: "BODY", cap: "An array of the <b>interface type</b> can hold objects of <b>any class that implements it</b>. Interface references work exactly like abstract-class references.", hl: [L("Payment[] list")], vars: [{ n: "list", v: "[ Upi, Card ]", t: "Payment[]" }], extra: fld("list[0]", "Upi object") + fld("list[1]", "Card object") });
      S.push({ label: "p = Upi", phase: "CHECK", cap: "Loop, first turn: <code>p</code> refers to the <b>Upi</b> object. Through <code>p</code> you can call only what the <b>interface</b> offers: <code>pay(int)</code>.", hl: [L("for (Payment p : list)")], vars: [{ n: "p", v: "→ Upi object", t: "Payment" }], extra: chipRow([["reference", "Payment", false], ["object", "Upi", true]]) });
      S.push({ label: "p.pay(500)", phase: "BODY", cap: "The <b>real object</b> decides which body runs: <code>Upi.pay</code> prints <code>UPI paid 500</code>.", hl: [L("p.pay(500)"), L('"UPI paid "')], out: "UPI paid 500", vars: [{ n: "p", v: "→ Upi object", t: "Payment" }], extra: chipRow([["reference", "Payment", false], ["object", "Upi", true]]) });
      S.push({ label: "p = Card", phase: "UPDATE", cap: "Second turn: the <b>same line</b> <code>p.pay(500)</code> now meets a <b>Card</b> object.", hl: [L("for (Payment p : list)")], out: "UPI paid 500", vars: [{ n: "p", v: "→ Card object", t: "Payment" }], extra: chipRow([["reference", "Payment", false], ["object", "Card", true]]) });
      S.push({ label: "p.pay(500)", phase: "BODY", cap: "<code>Card.pay</code> runs: <code>Card paid 500</code>. One call, many behaviours: <b>polymorphism through an interface</b>.", hl: [L("p.pay(500)"), L('"Card paid "')], out: "UPI paid 500\nCard paid 500", vars: [{ n: "p", v: "→ Card object", t: "Payment" }], extra: chipRow([["reference", "Payment", false], ["object", "Card", true]]) });
      S.push({ label: "Done", phase: "EXIT", cap: "The loop ends. The code in <code>main</code> never mentions <code>Upi</code> or <code>Card</code> inside the loop: adding a <code>Wallet</code> class later needs <b>no change</b> there.", out: "UPI paid 500\nCard paid 500", extra: chipRow([["Payment", "the contract", true], ["Upi", "plug-in 1", false], ["Card", "plug-in 2", false]]) });
      return S;
    },
  });

  /* ---------- 2. multiple inheritance via interfaces ---------- */
  const mulCode = (v) => {
    const m = ["both", "narrow", "mix"].includes(v.m) ? v.m : "both";
    const dev = m === "mix" ? ["class Device {", "    void charge() {", '        System.out.println("Charging");', "    }", "}", ""] : [];
    const ifs = ["interface Camera {", "    void shoot();", "}", "", "interface Player {", "    void play();", "}", ""];
    const ph = [m === "mix" ? "class Phone extends Device implements Camera, Player {" : "class Phone implements Camera, Player {", "    public void shoot() {", '        System.out.println("Click");', "    }", "", "    public void play() {", '        System.out.println("Playing");', "    }", "}", ""];
    let main;
    if (m === "mix") main = ["public class Main {", "    public static void main(String[] args) {", "        Phone p = new Phone();", "        p.charge();", "        p.shoot();", "        p.play();", "    }", "}"];
    else main = ["public class Main {", "    public static void main(String[] args) {", "        Phone p = new Phone();", "        Camera c = p;", "        Player pl = p;", "        c.shoot();", m === "narrow" ? "        c.play();" : "        pl.play();", "    }", "}"];
    return dev.concat(ifs, ph, main);
  };
  D.multi = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "m", type: "select", label: "Example", def: "both", opts: [["both", "One class, two interfaces"], ["narrow", "Call play() through a Camera reference"], ["mix", "extends a class AND implements two interfaces"]] }],
    code: mulCode,
    make: (v) => {
      const m = ["both", "narrow", "mix"].includes(v.m) ? v.m : "both", cd = mulCode(v), L = (s, f) => ix(cd, s, f), S = [];
      S.push({ label: "The problem", cap: "A class can have <b>only one parent class</b> (<code>extends</code>), yesterday's rule. But a class can <b>implement any number of interfaces</b>. That is how Java gives you the <b>benefit</b> of multiple inheritance (many abilities) without the <b>danger</b> (two parents with clashing code).", hl: [L("class Phone")], extra: chipRow([["extends", "one class only", false], ["implements", "as many interfaces as you like", true]]) });
      S.push({ label: "Two contracts", phase: "INIT", cap: "<code>Camera</code> and <code>Player</code> are two <b>independent</b> abilities, each a list of method signatures only: there is no code to clash.", hl: [L("interface Camera"), L("interface Player")], extra: chipRow([["Camera", "shoot()", true], ["Player", "play()", true]]) });
      S.push({ label: "implements A, B", phase: "INIT", cap: m === "mix" ? "<code>Phone extends Device implements Camera, Player</code>: <b>one parent class</b> for what it <b>is</b> (a Device, with <code>charge()</code>) and <b>any number of interfaces</b> for what it <b>can do</b>. <code>extends</code> comes first, then <code>implements</code>." : "<code>class Phone implements Camera, Player</code> separates the interfaces with a <b>comma</b>. Phone must now supply <b>both</b> <code>shoot()</code> and <code>play()</code>.", hl: [L("class Phone"), L("public void shoot()"), L("public void play()")], extra: chipRow(m === "mix" ? [["Device", "parent class", true], ["Camera", "interface", true], ["Player", "interface", true]] : [["Phone", "is a Camera", true], ["Phone", "is a Player", true]]) });
      if (m === "mix") {
        S.push({ label: "new Phone()", phase: "BODY", cap: "One object of the class <code>Phone</code>. Through it you can use the <b>inherited</b> method (<code>charge</code>) and the <b>implemented</b> ones (<code>shoot</code>, <code>play</code>).", hl: [L("Phone p = new Phone()")], vars: [{ n: "p", v: "→ Phone object", t: "Phone" }], extra: chipRow([["Device part", "charge()", false], ["Phone part", "shoot(), play()", true]]) });
        S.push({ label: "p.charge()", phase: "BODY", cap: "<code>charge()</code> comes from the parent <b>class</b> <code>Device</code>.", hl: [L("p.charge()"), L("void charge()")], out: "Charging", vars: [{ n: "p", v: "→ Phone object", t: "Phone" }], extra: chipRow([["Device.charge()", "inherited", true]]) });
        S.push({ label: "p.shoot()", phase: "BODY", cap: "<code>shoot()</code> implements the <b>Camera</b> contract.", hl: [L("p.shoot()"), L('"Click"')], out: "Charging\nClick", vars: [{ n: "p", v: "→ Phone object", t: "Phone" }], extra: chipRow([["Camera.shoot()", "implemented in Phone", true]]) });
        S.push({ label: "p.play()", phase: "EXIT", cap: "<code>play()</code> implements the <b>Player</b> contract. One object, <b>three roles</b>: Device, Camera, Player.", hl: [L("p.play()"), L('"Playing"')], out: "Charging\nClick\nPlaying", vars: [{ n: "p", v: "→ Phone object", t: "Phone" }], extra: chipRow([["Device", "charge()", false], ["Camera", "shoot()", false], ["Player", "play()", true]]) });
        return S;
      }
      S.push({ label: "new Phone()", phase: "BODY", cap: "One <b>Phone</b> object is created and stored in <code>p</code>.", hl: [L("Phone p = new Phone()")], vars: [{ n: "p", v: "→ Phone object", t: "Phone" }], extra: chipRow([["Phone object", "shoot() and play()", true]]) });
      S.push({ label: "Two views", phase: "BODY", cap: "The <b>same object</b> is now seen through two <b>narrower</b> references: <code>c</code> (a Camera) and <code>pl</code> (a Player). A reference of an interface type shows <b>only that interface's methods</b>.", hl: [L("Camera c = p"), L("Player pl = p")], vars: [{ n: "p", v: "→ Phone object", t: "Phone" }, { n: "c", v: "→ same object", t: "Camera" }, { n: "pl", v: "→ same object", t: "Player" }], extra: chipRow([["c (Camera)", "can call shoot()", true], ["pl (Player)", "can call play()", true]]) });
      S.push({ label: "c.shoot()", phase: "BODY", cap: "<code>shoot()</code> is in the Camera contract: allowed. Phone's body runs.", hl: [L("c.shoot()"), L('"Click"')], out: "Click", vars: [{ n: "c", v: "→ Phone object", t: "Camera" }], extra: chipRow([["c (Camera)", "shoot() ✓", true]]) });
      if (m === "narrow") {
        const i = L("c.play()");
        S.push({ label: "c.play()", phase: "EXIT", cap: "<code>c</code> is a <b>Camera</b> reference, and Camera has no <code>play()</code>. The object does have one, but through <code>c</code> the compiler <b>cannot see it</b>. Fix: use <code>pl.play()</code>, or cast.", hl: [i], out: err(cd, i, cd[i].indexOf("."), "cannot find symbol", "  symbol:   method play()\n  location: variable c of type Camera"), extra: chipRow([["c (Camera)", "play() ✗", true]]) + fld("the object has", "shoot() and play()") + fld("the reference shows", "shoot() only") });
        return S;
      }
      S.push({ label: "pl.play()", phase: "EXIT", cap: "<code>pl.play()</code> is in the Player contract: allowed. Both abilities of <b>one object</b>, each through its own interface.", hl: [L("pl.play()"), L('"Playing"')], out: "Click\nPlaying", vars: [{ n: "pl", v: "→ Phone object", t: "Player" }], extra: chipRow([["c (Camera)", "shoot() ✓", false], ["pl (Player)", "play() ✓", true]]) });
      return S;
    },
  });

  /* ---------- 3. default and static methods ---------- */
  const dsCode = (v) => {
    const m = ["run", "viaobj", "clash", "fix"].includes(v.m) ? v.m : "run";
    if (m === "clash" || m === "fix") {
      return ["interface Camera {", "    default void start() {", '        System.out.println("Camera on");', "    }", "}", "", "interface Player {", "    default void start() {", '        System.out.println("Player on");', "    }", "}", "", "class Phone implements Camera, Player {"]
        .concat(m === "fix" ? ["    public void start() {", "        Camera.super.start();", "        Player.super.start();", "    }"] : [])
        .concat(["}", "", "public class Main {", "    public static void main(String[] args) {", "        new Phone().start();", "    }", "}"]);
    }
    return ["interface Vehicle {", "    int wheels();", "", "    default void describe() {", '        System.out.println("I have " + wheels() + " wheels");', "    }", "", "    static void rules() {", '        System.out.println("Drive safe");', "    }", "}", "", "class Bike implements Vehicle {", "    public int wheels() {", "        return 2;", "    }", "}", "", "class Car implements Vehicle {", "    public int wheels() {", "        return 4;", "    }", "", "    public void describe() {", '        System.out.println("Car: " + wheels() + " wheels");', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {"]
      .concat(m === "viaobj" ? ["        Vehicle v = new Bike();", "        v.rules();"] : ["        new Bike().describe();", "        new Car().describe();", "        Vehicle.rules();"]).concat(["    }", "}"]);
  };
  D.defstat = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "m", type: "select", label: "Example", def: "run", opts: [["run", "default (inherited and overridden) and static"], ["viaobj", "calling a static method through an object"], ["clash", "two interfaces with the same default"], ["fix", "...fixed by overriding and choosing"]] }],
    code: dsCode,
    make: (v) => {
      const m = ["run", "viaobj", "clash", "fix"].includes(v.m) ? v.m : "run", cd = dsCode(v), L = (s, f) => ix(cd, s, f), S = [];
      if (m === "clash" || m === "fix") {
        S.push({ label: "Two defaults", cap: "Since Java 8 an interface method may have a body if it is marked <code>default</code>. Here <b>both</b> interfaces give <code>start()</code> a default body.", hl: [L("interface Camera"), L("interface Player"), L("default void start()"), L("default void start()", L("interface Player"))], extra: chipRow([["Camera.start()", "default: Camera on", true], ["Player.start()", "default: Player on", true]]) });
        S.push({ label: "implements both", phase: "INIT", cap: "<code>Phone implements Camera, Player</code>. If <code>Phone</code> does not say which <code>start()</code> it wants, Java cannot guess: <b>this is the diamond problem</b>.", hl: [L("class Phone")], extra: chipRow([["Phone", "inherits two start()", true]]) });
        if (m === "clash") {
          const i = L("class Phone");
          S.push({ label: "javac says no", phase: "EXIT", cap: "The compiler refuses: Phone <b>inherits unrelated defaults</b> for <code>start()</code>. The rule: when two defaults clash, the class <b>must override</b> the method itself.", hl: [i], out: err(cd, i, 0, "types Camera and Player are incompatible;", "  class Phone inherits unrelated defaults for start() from types Camera and Player"), extra: chipRow([["Camera.start()", "Camera on", false], ["Player.start()", "Player on", false], ["Phone.start()", "✗ must be written", true]]) + fld("fix", "override start() in Phone") });
          return S;
        }
        S.push({ label: "Phone overrides", phase: "BODY", cap: "<code>Phone</code> <b>overrides</b> <code>start()</code>, so there is no ambiguity any more. Its own version wins. Inside it, <code>Interface.super.start()</code> can still call a particular interface's default.", hl: [L("public void start()"), L("Camera.super.start()"), L("Player.super.start()")], extra: chipRow([["Phone.start()", "the version that wins", true]]) });
        S.push({ label: "new Phone().start()", phase: "BODY", cap: "<code>Phone.start()</code> runs. It first calls <code>Camera.super.start()</code> (prints <code>Camera on</code>)...", hl: [L("new Phone().start()"), L("Camera.super.start()")], out: "Camera on", extra: chipRow([["Camera.super.start()", "Camera on", true], ["Player.super.start()", "next", false]]) });
        S.push({ label: "Player.super", phase: "EXIT", cap: "...then <code>Player.super.start()</code> (prints <code>Player on</code>). The class stays in control and reuses <b>both</b> defaults.", hl: [L("Player.super.start()")], out: "Camera on\nPlayer on", extra: chipRow([["Camera.super.start()", "Camera on", false], ["Player.super.start()", "Player on", true]]) });
        return S;
      }
      S.push({ label: "Three kinds", cap: "An interface can contain: an <b>abstract</b> method (no body: <code>wheels()</code>), a <b>default</b> method (has a body, inherited by implementers: <code>describe()</code>) and a <b>static</b> method (has a body, belongs to the interface itself: <code>rules()</code>).", hl: [L("int wheels()"), L("default void describe()"), L("static void rules()")], extra: chipRow([["wheels()", "abstract: must implement", true], ["describe()", "default: inherited", true], ["rules()", "static: on the interface", true]]) });
      if (m === "viaobj") {
        const i = L("v.rules()");
        S.push({ label: "Vehicle v", phase: "INIT", cap: "A <code>Vehicle</code> reference holds a <code>Bike</code> object.", hl: [L("Vehicle v = new Bike()")], vars: [{ n: "v", v: "→ Bike object", t: "Vehicle" }], extra: chipRow([["reference", "Vehicle", false], ["object", "Bike", true]]) });
        S.push({ label: "v.rules()", phase: "EXIT", cap: "A <b>static</b> interface method belongs to the <b>interface</b>, not to objects, and it is <b>not inherited</b> by implementing classes. It must be called as <code>Vehicle.rules()</code>. Calling it through <code>v</code> is an error.", hl: [i], out: err(cd, i, cd[i].indexOf("(", cd[i].indexOf("rules")), "illegal static interface method call", "  the receiver expression should be replaced with the type qualifier 'Vehicle'"), extra: fld("correct call", "Vehicle.rules()") + fld("wrong", "v.rules()  /  Bike.rules()", "static interface methods are not inherited", "chg") });
        return S;
      }
      S.push({ label: "Bike implements", phase: "INIT", cap: "<code>Bike</code> implements the only abstract method <code>wheels()</code> and writes <b>nothing</b> about <code>describe()</code>: it will <b>inherit the default</b>.", hl: [L("class Bike"), L("return 2")], extra: chipRow([["Bike.wheels()", "2", true], ["Bike.describe()", "not written: inherits default", false]]) });
      S.push({ label: "Bike.describe()", phase: "BODY", cap: "<code>new Bike().describe()</code>: Bike has no <code>describe</code>, so Java uses the <b>default</b> from <code>Vehicle</code>. That default calls <code>wheels()</code>, which resolves to <b>Bike's</b> version (2).", hl: [L("new Bike().describe()"), L("default void describe()"), L('"I have "')], out: "I have 2 wheels", extra: chipRow([["Vehicle.describe()", "default used", true], ["Bike.wheels()", "2", false]]) });
      S.push({ label: "Car overrides", phase: "INIT", cap: "<code>Car</code> is not happy with the default and <b>overrides</b> <code>describe()</code> with its own body (it must be <code>public</code>).", hl: [L("class Car"), L("public void describe()")], extra: chipRow([["Car.describe()", "own version", true], ["Vehicle.describe()", "default: not used for Car", false]]) });
      S.push({ label: "Car.describe()", phase: "BODY", cap: "<code>new Car().describe()</code> runs <b>Car's</b> version: the class always beats the interface default.", hl: [L("new Car().describe()"), L('"Car: "')], out: "I have 2 wheels\nCar: 4 wheels", extra: chipRow([["Car.describe()", "wins", true]]) });
      S.push({ label: "Vehicle.rules()", phase: "EXIT", cap: "<code>static</code> methods are called on the <b>interface name</b>: <code>Vehicle.rules()</code>. No object is needed. They are good for helper code that belongs with the interface.", hl: [L("Vehicle.rules()"), L('"Drive safe"')], out: "I have 2 wheels\nCar: 4 wheels\nDrive safe", extra: chipRow([["Vehicle.rules()", "called on the interface", true]]) });
      return S;
    },
  });

  /* ---------- 4. abstract class or interface? ---------- */
  const SC = {
    emp: { title: "Employees with a name, an ID and a different pay formula", q: [["Shared fields (state)?", "yes: name, id", true], ["Needs a constructor?", "yes", true], ["More than one parent?", "no", false]], pick: "abstract class", why: "Employees share <b>fields and a constructor</b>. Only an abstract class can hold them.", code: ["abstract class Employee {", "    String name;", "    int id;", "", "    Employee(String name, int id) {", "        this.name = name;", "        this.id = id;", "    }", "", "    abstract int pay();", "}"], hl: [[1, 2], [4], [], [0, 9]] },
    fly: { title: "Birds and planes can both fly (they are unrelated)", q: [["Shared fields (state)?", "no", false], ["Needs a constructor?", "no", false], ["More than one parent?", "may need to: a Bird is also an Animal", true]], pick: "interface", why: "<b>Unrelated</b> classes sharing one <b>ability</b>: an interface can be added to any class, even one that already has a parent.", code: ["interface Flyable {", "    void fly();", "}", "", "class Bird extends Animal implements Flyable {", "    public void fly() { }", "}", "", "class Plane implements Flyable {", "    public void fly() { }", "}"], hl: [[], [], [4], [0, 1]] },
    two: { title: "A phone must act as both a Camera and a Player", q: [["Shared fields (state)?", "no", false], ["Needs a constructor?", "no", false], ["More than one parent?", "yes: two abilities", true]], pick: "interfaces", why: "A class can <code>extend</code> only <b>one</b> class but <code>implement</code> <b>many</b> interfaces.", code: ["interface Camera {", "    void shoot();", "}", "", "interface Player {", "    void play();", "}", "", "class Phone implements Camera, Player {", "    public void shoot() { }", "    public void play() { }", "}"], hl: [[], [], [8], [0, 4]] },
    tpl: { title: "A fixed algorithm where only some steps change", q: [["Shared fields (state)?", "maybe", false], ["Needs a constructor?", "maybe", false], ["Ready-made code with gaps?", "yes: the fixed steps", true]], pick: "abstract class", why: "A <b>template method</b> needs a <b>concrete</b> method that calls abstract steps, with full freedom over its access and its state.", code: ["abstract class Report {", "    final void generate() {", "        header();", "        body();", "    }", "", "    void header() { }", "    abstract void body();", "}"], hl: [[], [], [1, 2, 3], [1, 7]] },
    api: { title: "Add a new method to an old interface without breaking the classes that already implement it", q: [["Shared fields (state)?", "no", false], ["Needs a constructor?", "no", false], ["Add code without breaking implementers?", "yes", true]], pick: "interface with a default method", why: "A <code>default</code> method gives every existing implementer a working version at once; nobody has to change.", code: ["interface Logger {", "    void log(String msg);", "", "    default void warn(String msg) {", '        log("WARN " + msg);', "    }", "}"], hl: [[], [], [3, 4], [3]] },
  };
  D.vs = (host) => JV.lab(host, {
    auto: 2000, extra: true,
    inputs: [{ id: "s", type: "select", label: "Situation", def: "emp", opts: [["emp", "Employees with name, id and pay"], ["fly", "Bird and Plane can fly"], ["two", "Phone is Camera and Player"], ["tpl", "Fixed algorithm, open steps"], ["api", "Add a method to an old interface"]] }],
    code: (v) => (SC[v.s] || SC.emp).code,
    make: (v) => {
      const s = SC[v.s] || SC.emp, S = [];
      const board = (n) => head("Questions to ask") + s.q.slice(0, n).map((x) => fld(x[0], x[1], "", x[2] ? "chg" : "")).join("");
      S.push({ label: "The situation", cap: `<b>${s.title}</b>. Should the shared type be an <b>abstract class</b> or an <b>interface</b>? Ask three questions.`, extra: head("Situation") + `<div class="callout"><b>${s.title}</b></div>` });
      s.q.forEach((x, i) => S.push({ label: `Question ${i + 1}`, phase: "CHECK", cap: `<b>${x[0]}</b> Answer here: <b>${x[1]}</b>.`, hl: s.hl[i], extra: board(i + 1) }));
      S.push({ label: "Decision", phase: "EXIT", cap: `Use an <b>${s.pick}</b>. ${s.why}`, hl: s.hl[3], extra: board(3) + head("Decision") + chipRow([[s.pick, "the better fit", true]]) });
      return S;
    },
  });
})();
