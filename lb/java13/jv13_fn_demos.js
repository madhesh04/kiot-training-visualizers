/* ===== Day 13 FN demos: abstract classes, constructors in abstract classes, template-style design ===== */
(function () {
  "use strict";
  const JV = window.JV, esc = JV.esc, D = JV.demos;
  const ix = (code, s, from) => code.findIndex((l, i) => i >= (from || 0) && l.includes(s));
  const fld = (k, v, src, c) => `<div class="fld${c ? " " + c : ""}"><code>${esc(k)}</code>${v === undefined ? "" : ` = <b>${esc(String(v))}</b>`}${src ? ` <small style="opacity:.7">· ${esc(src)}</small>` : ""}</div>`;
  const frames = (list, on) => `<div class="jhead">Call stack (top = running)</div><div class="cstack">${list.map((f, i) => `<div class="cframe${i === on ? " on" : ""}">${esc(f[0])}<small>${esc(f[1])}</small></div>`).join("")}</div>`;
  const chipRow = (arr) => `<div style="display:flex;gap:8px;flex-wrap:wrap">` + arr.map(([a, b, on]) => `<div class="cframe${on ? " on" : ""}">${esc(a)}<small>${esc(b)}</small></div>`).join("") + `</div>`;
  const err = (cd, i, col, msg, tail) => `Main.java:${i + 1}: error: ${msg}\n${cd[i]}\n${" ".repeat(col)}^${tail ? "\n" + tail : ""}\n1 error`;
  const word = (s, d) => { s = String(s == null ? "" : s).replace(/[^A-Za-z]/g, "").slice(0, 10); return s || d; };

  /* ---------- 1. abstract class and abstract method ---------- */
  const absCode = (v) => {
    const m = ["ok", "new", "miss"].includes(v.m) ? v.m : "ok";
    const head = ["abstract class Shape {", "    abstract double area();      // no body: only a promise", "", "    void info() {", '        System.out.println("Area = " + area());', "    }", "}", ""];
    const circle = m === "miss" ? ["class Circle extends Shape {", "}"] : ["class Circle extends Shape {", "    int r = 2;", "", "    double area() {", "        return 3 * r * r;", "    }", "}"];
    const main = ["", "public class Main {", "    public static void main(String[] args) {", m === "new" ? "        Shape s = new Shape();" : "        Shape s = new Circle();", "        s.info();", "    }", "}"];
    return head.concat(circle, main);
  };
  D.abstractcls = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "m", type: "select", label: "Try", def: "ok", opts: [["ok", "Circle fills in area() (correct)"], ["new", "new Shape() (create the abstract class)"], ["miss", "Circle forgets area()"]] }],
    code: absCode,
    make: (v) => {
      const m = ["ok", "new", "miss"].includes(v.m) ? v.m : "ok", cd = absCode(v), L = (s, f) => ix(cd, s, f), S = [];
      const tag = (a, b, c) => chipRow([[a, b, c]]);
      S.push({ label: "abstract class", cap: "<code>abstract class Shape</code> is a <b>half-finished</b> class: it describes what every shape <b>has</b> and <b>can do</b>, but some parts are left for the children. You can <b>never</b> create an object of an abstract class.", hl: [L("abstract class Shape")], extra: tag("Shape", "abstract: cannot be instantiated", true) });
      S.push({ label: "abstract method", phase: "INIT", cap: "<code>abstract double area();</code> has <b>no body</b> and ends with a semicolon. It is a <b>promise</b>: \"every real shape will tell you its area\". A shape's area depends on the kind of shape, so the parent cannot write it.", hl: [L("abstract double area()")], extra: tag("area()", "abstract: no body", true) + fld("rule", "a class with an abstract method must itself be abstract") });
      S.push({ label: "concrete method", phase: "INIT", cap: "<code>info()</code> is a <b>normal (concrete) method</b> with a body. An abstract class can mix both: ready-made code <b>and</b> gaps. <code>info()</code> calls <code>area()</code>, which the child will fill in.", hl: [L("void info()"), L('"Area = "')], extra: chipRow([["info()", "concrete: shared code", true], ["area()", "abstract: child supplies", false]]) });
      if (m === "new") {
        const i = L("new Shape()");
        S.push({ label: "new Shape()", phase: "EXIT", cap: "<code>new Shape()</code> would build an object with a <b>missing</b> method: what would <code>area()</code> do? Java refuses at <b>compile time</b>. Nothing runs.", hl: [i], out: err(cd, i, cd[i].indexOf("new Shape"), "Shape is abstract; cannot be instantiated"), extra: tag("Shape", "✗ cannot be instantiated", true) + fld("fix", "create a child: new Circle()") });
        return S;
      }
      if (m === "miss") {
        const i = L("class Circle");
        S.push({ label: "Circle is empty", phase: "EXIT", cap: "<code>Circle extends Shape</code> inherits the <b>promise</b> to implement <code>area()</code> but never does. So <code>Circle</code> is still incomplete, and Java insists it must then be <code>abstract</code> too. The compiler stops.", hl: [i], out: err(cd, i, 0, "Circle is not abstract and does not override abstract method area() in Shape"), extra: chipRow([["Shape.area()", "abstract", false], ["Circle.area()", "✗ missing", true]]) + fld("fix", "write double area() in Circle, or make Circle abstract") });
        return S;
      }
      S.push({ label: "Circle implements", phase: "BODY", cap: "<code>Circle extends Shape</code> <b>implements</b> (fills in) <code>area()</code> with a real body. Now <code>Circle</code> is a <b>complete, concrete</b> class and can be instantiated.", hl: [L("class Circle"), L("double area()", L("class Circle")), L("return 3 * r * r")], extra: chipRow([["Shape.area()", "abstract", false], ["Circle.area()", "3 * r * r", true]]) });
      S.push({ label: "new Circle()", phase: "BODY", cap: "<code>Shape s = new Circle();</code> A <b>Shape reference</b> holds a <b>Circle object</b>. The reference type is the abstract class; the object is a concrete child. This is how abstract classes are used.", hl: [L("Shape s = new Circle()")], vars: [{ n: "s", v: "→ Circle object (r = 2)", t: "Shape" }], extra: fld("reference type", "Shape (abstract)") + fld("object type", "Circle (concrete)", "", "chg") });
      S.push({ label: "s.info()", phase: "BODY", cap: "<code>s.info()</code> runs the <b>inherited, ready-made</b> <code>info()</code> from <code>Shape</code>. It reaches the line that calls <code>area()</code>.", hl: [L("s.info()"), L("void info()"), L('"Area = "')], vars: [{ n: "s", v: "→ Circle object", t: "Shape" }], extra: frames([["main()", "s.info()"], ["Shape.info()", "about to call area()"]], 1) });
      S.push({ label: "area() runs", phase: "BODY", cap: "<code>area()</code> has no body in Shape, so Java uses the <b>object's real class</b>: <code>Circle.area()</code> runs and returns <code>3 * 2 * 2 = 12</code> (as a double, <code>12.0</code>). This is <b>runtime polymorphism</b>.", hl: [L("return 3 * r * r"), L("double area()", L("class Circle"))], extra: frames([["main()", "s.info()"], ["Shape.info()", "waiting for area()"], ["Circle.area()", "returns 12.0"]], 2) });
      S.push({ label: "Output", phase: "EXIT", cap: "<code>info()</code> prints the value it received: <b>Area = 12.0</b>. One shared method (<code>info</code>), one filled-in method (<code>area</code>).", hl: [L('"Area = "')], out: "Area = 12.0", vars: [{ n: "s", v: "→ Circle object", t: "Shape" }], extra: chipRow([["Shape.info()", "shared code", false], ["Circle.area()", "child's part", true]]) });
      return S;
    },
  });

  /* ---------- 2. constructors in an abstract class ---------- */
  const ctorCode = (v) => {
    const nm = word(v.n, "Meena"), m = v.m === "nosuper" ? "nosuper" : "ok";
    return ["abstract class Employee {", "    String name;", "", "    Employee(String name) {", "        this.name = name;", '        System.out.println("Employee ready: " + name);', "    }", "", "    abstract int salary();", "", "    void show() {", '        System.out.println(name + " earns " + salary());', "    }", "}", "", "class Manager extends Employee {", "    Manager(String name) {", m === "ok" ? "        super(name);" : "        // super(name) is missing", '        System.out.println("Manager ready");', "    }", "", "    int salary() {", "        return 90000;", "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", `        Employee e = new Manager("${nm}");`, "        e.show();", "    }", "}"];
  };
  D.absctor = (host) => JV.lab(host, {
    auto: 1500, extra: true,
    inputs: [{ id: "m", type: "select", label: "Manager constructor", def: "ok", opts: [["ok", "calls super(name)"], ["nosuper", "forgets super(name)"]] }, { id: "n", type: "text", label: "name", def: "Meena", w: 110, max: 10 }],
    code: ctorCode,
    make: (v) => {
      const nm = word(v.n, "Meena"), m = v.m === "nosuper" ? "nosuper" : "ok", cd = ctorCode(v), L = (s, f) => ix(cd, s, f), S = [];
      S.push({ label: "Constructor in abstract?", cap: "An abstract class <b>can have constructors</b>, fields and normal methods. You cannot call <code>new Employee(...)</code> yourself, but the constructor <b>still runs</b>, every time a <b>child</b> object is built, to set up the parent's part.", hl: [L("abstract class Employee"), L("Employee(String name)")], extra: chipRow([["Employee", "abstract: has a constructor", true], ["Manager", "concrete child", false]]) });
      S.push({ label: "new Manager", phase: "INIT", cap: `<code>new Manager("${nm}")</code> builds <b>one</b> object that has the Employee part and the Manager part. The Manager constructor starts.`, hl: [L("new Manager("), L("Manager(String name)")], vars: [{ n: "e", v: "(being built)", t: "Employee" }], extra: frames([["main()", "new Manager(...)"], ["Manager(String name)", "starting"]], 1) });
      if (m === "nosuper") {
        const i = L("Manager(String name)");
        S.push({ label: "implicit super()", phase: "EXIT", cap: "With no <code>super(...)</code> written, Java secretly inserts <code>super();</code> (the <b>no-argument</b> parent constructor). But <code>Employee</code> only has <code>Employee(String name)</code>, so there is <b>no match</b> and compilation fails.", hl: [i, L("// super(name) is missing")], out: err(cd, i, cd[i].indexOf("{"), "constructor Employee in class Employee cannot be applied to given types;", "  required: String\n  found:    no arguments\n  reason: actual and formal argument lists differ in length"), extra: fld("Java inserted", "super();", "", "chg") + fld("Employee has", "Employee(String name) only") + fld("fix", "write super(name); as the first line") });
        return S;
      }
      S.push({ label: "super(name)", phase: "BODY", cap: "<code>super(name)</code> is the <b>first line</b>: it runs the <b>Employee</b> constructor, passing the name up. The parent part of the object is built <b>before</b> the child part.", hl: [L("super(name)"), L("Employee(String name)")], extra: frames([["main()", "new Manager(...)"], ["Manager(String name)", "waiting at super(name)"], ["Employee(String name)", "running"]], 2) });
      S.push({ label: "Employee part", phase: "BODY", cap: `The abstract class's constructor stores <code>name = "${nm}"</code> and prints. Even though <code>Employee</code> can never be created on its own, its constructor <b>did run</b>.`, hl: [L("this.name = name"), L('"Employee ready: "')], out: `Employee ready: ${nm}`, vars: [{ n: "e", v: "(being built)", t: "Employee" }], extra: fld("name", `"${nm}"`, "Employee part", "chg") + frames([["main()", "new Manager(...)"], ["Manager(String name)", "waiting at super(name)"], ["Employee(String name)", "finishing"]], 2) });
      S.push({ label: "Manager part", phase: "BODY", cap: "Back in the Manager constructor: the parent part is ready, so the child's own lines run now: <code>Manager ready</code>. <b>Parent first, then child</b>.", hl: [L('"Manager ready"')], out: `Employee ready: ${nm}\nManager ready`, vars: [{ n: "e", v: "→ Manager object", t: "Employee" }], extra: fld("name", `"${nm}"`, "Employee part") + frames([["main()", "e = the new object"], ["Manager(String name)", "finishing"]], 1) });
      S.push({ label: "e.show()", phase: "BODY", cap: "<code>e.show()</code> is the <b>shared</b> method in Employee. It calls <code>salary()</code>, which is abstract there, so Java runs the <b>Manager's</b> version: <code>90000</code>.", hl: [L("e.show()"), L("void show()"), L("return 90000")], out: `Employee ready: ${nm}\nManager ready`, vars: [{ n: "e", v: "→ Manager object", t: "Employee" }], extra: frames([["main()", "e.show()"], ["Employee.show()", "calls salary()"], ["Manager.salary()", "returns 90000"]], 2) });
      S.push({ label: "Output", phase: "EXIT", cap: `Final line: <b>${nm} earns 90000</b>. Remember the order: <b>Employee constructor → Manager constructor → methods</b>. Abstract classes have constructors for exactly this reason: to initialise the shared fields.`, hl: [L('" earns "')], out: `Employee ready: ${nm}\nManager ready\n${nm} earns 90000`, vars: [{ n: "e", v: "→ Manager object", t: "Employee" }], extra: chipRow([["Employee ready", "1st", false], ["Manager ready", "2nd", false], ["show()", "3rd", true]]) });
      return S;
    },
  });

  /* ---------- 3. template-style design ---------- */
  const tplCode = (v) => {
    const k = v.m === "staff" ? "Staff" : "Sales";
    return ["abstract class Report {", "    final void generate() {          // the template: fixed order", "        header();", "        body();", "        footer();", "    }", "", "    void header() {", '        System.out.println("== Report ==");', "    }", "", "    abstract void body();            // the step that changes", "", "    void footer() {", '        System.out.println("== End ==");', "    }", "}", "", "class SalesReport extends Report {", "    void body() {", '        System.out.println("Sales: 500");', "    }", "}", "", "class StaffReport extends Report {", "    void body() {", '        System.out.println("Staff: 12");', "    }", "}", "", "public class Main {", "    public static void main(String[] args) {", `        Report r = new ${k}Report();`, "        r.generate();", "    }", "}"];
  };
  D.template = (host) => JV.lab(host, {
    auto: 1400, extra: true,
    inputs: [{ id: "m", type: "select", label: "Report", def: "sales", opts: [["sales", "new SalesReport()"], ["staff", "new StaffReport()"]] }],
    code: tplCode,
    make: (v) => {
      const staff = v.m === "staff", k = staff ? "Staff" : "Sales", bodyLine = staff ? "Staff: 12" : "Sales: 500", cd = tplCode(v), L = (s, f) => ix(cd, s, f), S = [];
      const skel = (on) => chipRow([["header()", "fixed (in Report)", on === 1], ["body()", `varies (${k}Report)`, on === 2], ["footer()", "fixed (in Report)", on === 3]]);
      S.push({ label: "The idea", cap: "A <b>template method</b> fixes the <b>steps and their order</b> in the abstract parent, and leaves <b>some steps abstract</b> for the children. <code>generate()</code> is the template: header, then body, then footer. It is marked <code>final</code> so no child can change the order.", hl: [L("final void generate()"), L("header();"), L("body();"), L("footer();")], extra: skel(0) });
      S.push({ label: "new " + k + "Report", phase: "INIT", cap: `<code>Report r = new ${k}Report();</code> A <b>Report</b> reference holds a <b>${k}Report</b> object. The child supplies only the one step the parent left open: <code>body()</code>.`, hl: [L("Report r = new")], vars: [{ n: "r", v: `→ ${k}Report object`, t: "Report" }], extra: skel(0) });
      S.push({ label: "r.generate()", phase: "BODY", cap: "<code>r.generate()</code> runs the <b>template</b> defined in <code>Report</code>. The child did not write it; it simply <b>inherits</b> it.", hl: [L("r.generate()"), L("final void generate()")], vars: [{ n: "r", v: `→ ${k}Report object`, t: "Report" }], extra: frames([["main()", "r.generate()"], ["Report.generate()", "step 1: header()"]], 1) });
      S.push({ label: "header()", phase: "BODY", cap: "Step 1: <code>header()</code> is a <b>concrete</b> method in Report: the same for every report.", hl: [L("header();"), L('"== Report =="')], out: "== Report ==", vars: [{ n: "r", v: `→ ${k}Report object`, t: "Report" }], extra: frames([["main()", "r.generate()"], ["Report.generate()", "step 1 of 3"], ["Report.header()", "prints the title"]], 2) + skel(1) });
      S.push({ label: "body()", phase: "BODY", cap: `Step 2: <code>body()</code> is <b>abstract</b> in Report, so the <b>object's real class</b> decides: <code>${k}Report.body()</code> runs and prints <code>${bodyLine}</code>. This is the only part that differs between reports.`, hl: [L("body();"), L("void body()", L(`class ${k}Report`)), L(`"${bodyLine}"`)], out: `== Report ==\n${bodyLine}`, vars: [{ n: "r", v: `→ ${k}Report object`, t: "Report" }], extra: frames([["main()", "r.generate()"], ["Report.generate()", "step 2 of 3"], [`${k}Report.body()`, "child's step"]], 2) + skel(2) });
      S.push({ label: "footer()", phase: "BODY", cap: "Step 3: <code>footer()</code> is concrete again: shared by every report.", hl: [L("footer();"), L('"== End =="')], out: `== Report ==\n${bodyLine}\n== End ==`, vars: [{ n: "r", v: `→ ${k}Report object`, t: "Report" }], extra: frames([["main()", "r.generate()"], ["Report.generate()", "step 3 of 3"], ["Report.footer()", "prints the end line"]], 2) + skel(3) });
      S.push({ label: "Why use it", phase: "EXIT", cap: "<b>Same skeleton, different middle.</b> A new <code>PdfReport</code> needs only a new <code>body()</code>: the header, the footer and the <b>order</b> are guaranteed by the parent. That is the template-style design.", out: `== Report ==\n${bodyLine}\n== End ==`, vars: [{ n: "r", v: `→ ${k}Report object`, t: "Report" }], extra: skel(0) + fld("parent controls", "the order of the steps") + fld("child controls", "the content of the open step") });
      return S;
    },
  });
})();
