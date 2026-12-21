/* ===== Day 10 FN demos: class & object, this, static, stack & heap ===== */
(function () {
  "use strict";
  const JV = window.JV, H = JV.h8, esc = JV.esc, D = JV.demos, vr = H.vr, mem = H.mem;
  const word = (s, def, max) => { const t = String(s || "").replace(/[^A-Za-z]/g, "").slice(0, max || 8); return t ? t[0].toUpperCase() + t.slice(1).toLowerCase() : def; };
  const cl = (n, lo, hi, def) => { n = parseInt(n, 10); if (!isFinite(n)) n = def; return Math.max(lo, Math.min(hi, n)); };
  const ref = (n, v, on) => ({ n, v, on: !!on });
  const obj = (id, t, html, dead) => ({ id, t, html, dead: !!dead });
  const fl = (pairs) => pairs.map(([k, v, c]) => `<div class="fld${c ? " " + c : ""}"><code>${esc(k)}</code> = <b>${esc(String(v))}</b></div>`).join("");

  /* ---------- 1. class and objects ---------- */
  D.objects = (host) => JV.lab(host, {
    auto: 1300, extra: true,
    inputs: [{ id: "n1", type: "text", label: "name 1", def: "Asha", w: 90, max: 8 }, { id: "m1", type: "number", label: "marks 1", def: 80, min: 0, max: 100, w: 60 }, { id: "n2", type: "text", label: "name 2", def: "Ravi", w: 90, max: 8 }, { id: "m2", type: "number", label: "marks 2", def: 65, min: 0, max: 100, w: 60 }],
    code: (v) => ["class Student {", "    String name;", "    int marks;", "    void show() {", "        System.out.println(name + \" \" + marks);", "    }", "}", "public class Main {", "    public static void main(String[] args) {", "        Student s1 = new Student();", `        s1.name = "${word(v.n1, "Asha")}";`, `        s1.marks = ${cl(v.m1, 0, 100, 80)};`, "        Student s2 = new Student();", `        s2.name = "${word(v.n2, "Ravi")}";`, `        s2.marks = ${cl(v.m2, 0, 100, 65)};`, "        s1.show();", "        s2.show();", "    }", "}"],
    make: (v) => {
      const n1 = word(v.n1, "Asha"), m1 = cl(v.m1, 0, 100, 80), n2 = word(v.n2, "Ravi"), m2 = cl(v.m2, 0, 100, 65), S = [];
      const O1 = (nm, mk, c) => obj("H1", "Student object", fl([["name", nm === null ? "null" : '"' + nm + '"', c === "n" ? "chg" : ""], ["marks", mk, c === "m" ? "chg" : ""]]));
      const O2 = (nm, mk, c) => obj("H2", "Student object", fl([["name", nm === null ? "null" : '"' + nm + '"', c === "n" ? "chg" : ""], ["marks", mk, c === "m" ? "chg" : ""]]));
      const R = (a, b, on) => [ref("s1  (Student)", a, on === 1), ref("s2  (Student)", b, on === 2)].filter((r) => r.v);
      S.push({ label: "Class", cap: "A <b>class</b> is a <b>blueprint</b>: it lists the <b>attributes</b> (fields <code>name</code>, <code>marks</code>) and the <b>methods</b> (<code>show</code>). The class itself stores no student. Objects are made from it.", hl: [0, 1, 2, 3], extra: mem([], [], "No object yet: a class is only a plan.") });
      S.push({ label: "new #1", phase: "BODY", cap: "<code>new Student()</code> builds an <b>object</b> in the <b>heap</b>. Its fields get <b>default values</b>: <code>null</code> for a String, <code>0</code> for an int. <code>s1</code> stores the object's address.", hl: [9], vars: [vr("s1", "@H1", "Student")], extra: mem(R("@H1"), [O1(null, 0)]) });
      S.push({ label: "s1.name", phase: "BODY", cap: `The dot <code>.</code> reaches inside the object: <code>s1.name = "${n1}"</code>.`, hl: [10], extra: mem(R("@H1", null, 1), [O1(n1, 0, "n")]) });
      S.push({ label: "s1.marks", phase: "BODY", cap: `<code>s1.marks = ${m1}</code>.`, hl: [11], extra: mem(R("@H1", null, 1), [O1(n1, m1, "m")]) });
      S.push({ label: "new #2", phase: "BODY", cap: "A second <code>new</code> builds a <b>second, separate</b> object. Same blueprint, own copy of every field.", hl: [12], vars: [vr("s2", "@H2", "Student")], extra: mem(R("@H1", "@H2", 2), [O1(n1, m1), O2(null, 0)]) });
      S.push({ label: "s2 fields", phase: "BODY", cap: `<code>s2.name = "${n2}"</code> and <code>s2.marks = ${m2}</code>. Changing <code>s2</code> does <b>not</b> touch <code>s1</code>.`, hl: [13, 14], extra: mem(R("@H1", "@H2", 2), [O1(n1, m1), O2(n2, m2, "m")]) });
      S.push({ label: "s1.show()", phase: "BODY", cap: "Calling a method runs its code <b>on that object</b>. Inside <code>show</code>, <code>name</code> and <code>marks</code> mean <b>s1's</b> fields.", hl: [15, 3, 4], out: `${n1} ${m1}`, extra: mem(R("@H1", "@H2", 1), [O1(n1, m1, ""), O2(n2, m2)]) });
      S.push({ label: "s2.show()", phase: "EXIT", cap: "The same method, now running on <b>s2</b>: it prints s2's values.", hl: [16, 3, 4], out: `${n1} ${m1}\n${n2} ${m2}`, extra: mem(R("@H1", "@H2", 2), [O1(n1, m1), O2(n2, m2)]) });
      return S;
    },
  });

  /* ---------- 2. this keyword ---------- */
  D.thiskw = (host) => JV.lab(host, {
    auto: 1300, extra: true,
    inputs: [{ id: "m", type: "select", label: "set() body", def: "with", opts: [["with", "this.w = w;  (correct)"], ["without", "w = w;  (the shadowing bug)"]] }, { id: "a", type: "number", label: "b1 value", def: 5, min: 0, max: 99, w: 60 }, { id: "b", type: "number", label: "b2 value", def: 9, min: 0, max: 99, w: 60 }],
    code: (v) => ["class Box {", "    int w;", "    void set(int w) {", v.m === "without" ? "        w = w;" : "        this.w = w;", "    }", "    void show() {", "        System.out.println(w);", "    }", "}", "public class Main {", "    public static void main(String[] args) {", "        Box b1 = new Box();", "        Box b2 = new Box();", `        b1.set(${cl(v.a, 0, 99, 5)});`, `        b2.set(${cl(v.b, 0, 99, 9)});`, "        b1.show();", "        b2.show();", "    }", "}"],
    make: (v) => {
      const bad = v.m === "without", a = cl(v.a, 0, 99, 5), b = cl(v.b, 0, 99, 9), S = [];
      let w1 = 0, w2 = 0;
      const B = (id, w, c) => obj(id, "Box object", fl([["w", w, c ? "chg" : ""]]));
      const bs = (th, pw) => [ref("b1  (Box)", "@H1"), ref("b2  (Box)", "@H2")].concat(th ? [ref("this", th, true)] : [], pw === undefined ? [] : [ref("w  (parameter)", pw, true)]);
      S.push({ label: "Start", cap: "Two <code>Box</code> objects each have their own field <code>w</code>. The parameter of <code>set</code> is <b>also</b> called <code>w</code>: the names clash.", hl: [1, 2], extra: mem([], [], "Nothing created yet.") });
      S.push({ label: "2 objects", phase: "BODY", cap: "Both boxes are created. Their <code>w</code> starts at <b>0</b>.", hl: [11, 12], vars: [vr("b1", "@H1", "Box"), vr("b2", "@H2", "Box")], extra: mem(bs(), [B("H1", 0), B("H2", 0)]) });
      const call = (k, val, line, th) => {
        S.push({ label: `b${k}.set(${val})`, phase: "BODY", cap: `Java passes the object's address into the method as a hidden variable named <b><code>this</code></b>. Here <code>this</code> = <b>${th}</b>. The parameter <code>w</code> = ${val}.`, hl: [line, 2], vars: [vr("this", "@" + th, "Box"), vr("w", val)], extra: mem(bs("@" + th, val), [B("H1", w1), B("H2", w2)]) });
        if (bad) S.push({ label: "w = w", phase: "BODY", cap: `Inside the method a plain <code>w</code> means the <b>nearest</b> variable: the <b>parameter</b>. <code>w = w</code> copies the parameter into itself. The field is <b>not</b> touched: it stays ${k === 1 ? w1 : w2}. (A silent bug: it compiles and runs.)`, hl: [3], vars: [vr("w", val)], extra: mem(bs("@" + th, val), [B("H1", w1), B("H2", w2)]) });
        else { if (k === 1) w1 = val; else w2 = val; S.push({ label: "this.w = w", phase: "BODY", cap: `<code>this.w</code> is the <b>field</b> of the object that was called (${th}); plain <code>w</code> is the parameter. The field becomes <b>${val}</b>.`, hl: [3], vars: [vr("w", val)], extra: mem(bs("@" + th, val), [B("H1", w1, k === 1), B("H2", w2, k === 2)]) }); }
      };
      call(1, a, 13, "H1"); call(2, b, 14, "H2");
      S.push({ label: "show", phase: "EXIT", cap: bad ? "<code>show()</code> prints each box's field: both are still <b>0</b>. The values were lost. Fix: write <code>this.w = w;</code>." : `Each box prints its <b>own</b> field: <b>${a}</b> and <b>${b}</b>.`, hl: [15, 16, 6], out: bad ? "0\n0" : `${a}\n${b}`, extra: mem(bs(), [B("H1", w1), B("H2", w2)]) });
      return S;
    },
  });

  /* ---------- 3. static members ---------- */
  D.statics = (host) => JV.lab(host, {
    auto: 1300, extra: true,
    inputs: [{ id: "n1", type: "text", label: "student a", def: "Asha", w: 90, max: 8 }, { id: "n2", type: "text", label: "student b", def: "Ravi", w: 90, max: 8 }],
    code: (v) => ["class Student {", "    static int total = 0;", "    String name;", "    void enroll(String n) {", "        name = n;", "        total++;", "    }", "    static void report() {", "        System.out.println(\"Total: \" + total);", "    }", "}", "public class Main {", "    public static void main(String[] args) {", "        Student a = new Student();", "        Student b = new Student();", `        a.enroll("${word(v.n1, "Asha")}");`, `        b.enroll("${word(v.n2, "Ravi")}");`, "        Student.report();", "        System.out.println(a.name + \" \" + b.name);", "    }", "}"],
    make: (v) => {
      const n1 = word(v.n1, "Asha"), n2 = word(v.n2, "Ravi"), S = []; let tot = 0, nm1 = null, nm2 = null;
      const ST = (c) => obj("", "Class Student (static area)", fl([["total", tot, c ? "chg" : ""]]));
      const A = (c) => obj("H1", "Student object a", fl([["name", nm1 === null ? "null" : '"' + nm1 + '"', c === 1 ? "chg" : ""]]));
      const B = (c) => obj("H2", "Student object b", fl([["name", nm2 === null ? "null" : '"' + nm2 + '"', c === 2 ? "chg" : ""]]));
      const view = (objs, refs, ch) => mem(refs || [], [ST(ch)].concat(objs));
      S.push({ label: "Class loads", phase: "INIT", cap: "When the class is first used, Java loads it and creates its <b>static</b> members <b>once</b>: <code>total = 0</code>. They belong to the <b>class</b>, not to any object.", hl: [0, 1], extra: view([]) });
      S.push({ label: "new a, b", phase: "BODY", cap: "Two objects are created. Each has its <b>own</b> <code>name</code>. Neither object has a <code>total</code>: there is only <b>one</b>, in the class.", hl: [13, 14], vars: [vr("a", "@H1", "Student"), vr("b", "@H2", "Student")], extra: view([A(), B()], [ref("a  (Student)", "@H1"), ref("b  (Student)", "@H2")]) });
      nm1 = n1; tot++;
      S.push({ label: "a.enroll", phase: "BODY", cap: `<code>name = "${n1}"</code> changes <b>a's</b> own field. <code>total++</code> changes the <b>shared</b> static field: <b>${tot}</b>.`, hl: [15, 4, 5], extra: view([A(1), B()], [ref("a  (Student)", "@H1", true), ref("b  (Student)", "@H2")], 1) });
      nm2 = n2; tot++;
      S.push({ label: "b.enroll", phase: "BODY", cap: `<b>b</b> gets its own name, and the <b>same</b> <code>total</code> goes up again: <b>${tot}</b>. One counter shared by every Student.`, hl: [16, 4, 5], extra: view([A(), B(2)], [ref("a  (Student)", "@H1"), ref("b  (Student)", "@H2", true)], 1) });
      S.push({ label: "report()", phase: "BODY", cap: "A <b>static method</b> is called with the <b>class name</b>: <code>Student.report()</code>. No object is needed, so it can use static fields but <b>not</b> <code>name</code> (which belongs to an object).", hl: [17, 7, 8], out: `Total: ${tot}`, extra: view([A(), B()], [ref("a  (Student)", "@H1"), ref("b  (Student)", "@H2")]) });
      S.push({ label: "names", phase: "EXIT", cap: "Instance fields are per object, so each prints its own name.", hl: [18], out: `Total: ${tot}\n${n1} ${n2}`, extra: view([A(), B()], [ref("a  (Student)", "@H1"), ref("b  (Student)", "@H2")]) });
      return S;
    },
  });

  /* ---------- 4. stack, heap, references ---------- */
  D.refs = (host) => JV.lab(host, {
    auto: 1300, extra: true,
    inputs: [{ id: "m", type: "number", label: "start marks", def: 50, min: 0, max: 90, w: 60 }, { id: "d", type: "number", label: "bump by", def: 10, min: 1, max: 20, w: 60 }],
    code: (v) => { const d = cl(v.d, 1, 20, 10); return ["class Student {", "    int marks;", "}", "public class Main {", "    static void bump(int m) {", `        m = m + ${d};`, "    }", "    static void fix(Student s) {", `        s.marks = s.marks + ${d};`, "    }", "    public static void main(String[] args) {", "        Student a = new Student();", `        a.marks = ${cl(v.m, 0, 90, 50)};`, "        Student b = a;", "        bump(a.marks);", "        System.out.println(a.marks);", "        fix(a);", "        System.out.println(a.marks);", "        b.marks = 5;", "        System.out.println(a.marks);", "        a = new Student();", "        System.out.println(b.marks + \" \" + a.marks);", "        b = null;", "    }", "}"]; },
    make: (v) => {
      const M = cl(v.m, 0, 90, 50), d = cl(v.d, 1, 20, 10), S = [];
      let marks1 = 0, marks2 = null, dead1 = false, a = null, b = null, out = "";
      const O = () => [obj("H1", "Student object", fl([["marks", marks1]]), dead1)].concat(marks2 === null ? [] : [obj("H2", "Student object", fl([["marks", marks2]]))]);
      const R = (extra) => [ref("a  (Student)", a === null ? "—" : a, false), ref("b  (Student)", b === null ? (dead1 ? "null" : "—") : b, false)].concat(extra || []);
      S.push({ label: "Start", cap: "Rule to remember: <b>variables live on the stack, objects live on the heap</b>. A variable of a class type holds only an <b>address</b> (reference).", hl: [10], extra: mem([], [], "Heap is empty.") });
      a = "@H1"; S.push({ label: "new", phase: "BODY", cap: "<code>new Student()</code> creates the object in the heap. <code>a</code> (on the stack) holds its address.", hl: [11], extra: mem(R(), O()) });
      marks1 = M; S.push({ label: "a.marks", phase: "BODY", cap: `<code>a.marks = ${M}</code>.`, hl: [12], extra: mem(R(), O()) });
      b = "@H1"; S.push({ label: "b = a", phase: "BODY", cap: "<b>Copying a reference copies the address, not the object.</b> <code>a</code> and <code>b</code> now point to the <b>same</b> object (an <b>alias</b>). There is still only one Student.", hl: [13], extra: mem(R(), O()) });
      S.push({ label: "bump(int)", phase: "BODY", cap: `Java is <b>pass by value</b>. <code>bump</code> receives a <b>copy</b> of the int (<code>m = ${M}</code>). Changing the copy does not change <code>a.marks</code>.`, hl: [14, 4, 5], vars: [vr("m", M + d)], extra: mem(R([ref("m  (int, copy)", M + d, true)]), O()) });
      out = String(M); S.push({ label: "print", phase: "BODY", cap: `The method is over and its copy is gone. <code>a.marks</code> is still <b>${M}</b>.`, hl: [15], out, extra: mem(R(), O()) });
      marks1 = M + d; S.push({ label: "fix(a)", phase: "BODY", cap: `<code>fix</code> receives a <b>copy of the address</b>. The copy still points to the <b>same</b> object, so <code>s.marks = s.marks + ${d}</code> changes the real object: <b>${M + d}</b>.`, hl: [16, 7, 8], extra: mem(R([ref("s  (Student, copy of address)", "@H1", true)]), O()) });
      out += "\n" + (M + d); S.push({ label: "print", phase: "BODY", cap: `<code>a.marks</code> is now <b>${M + d}</b>. Objects can be changed by a method; primitives cannot.`, hl: [17], out, extra: mem(R(), O()) });
      marks1 = 5; S.push({ label: "b.marks = 5", phase: "BODY", cap: "<code>b</code> is an alias of <code>a</code>: changing the object through <code>b</code> is visible through <code>a</code>.", hl: [18], extra: mem(R(), O()) });
      out += "\n5"; S.push({ label: "print", phase: "BODY", cap: "<code>a.marks</code> shows <b>5</b>.", hl: [19], out, extra: mem(R(), O()) });
      marks2 = 0; a = "@H2"; S.push({ label: "a = new", phase: "BODY", cap: "<code>a</code> now points to a <b>new</b> object H2 (marks = 0). <code>b</code> still points to H1. Re-pointing a variable never changes the old object.", hl: [20], extra: mem(R(), O()) });
      out += "\n5 0"; S.push({ label: "print", phase: "BODY", cap: "<code>b.marks</code> = 5 (H1) and <code>a.marks</code> = 0 (H2).", hl: [21], out, extra: mem(R(), O()) });
      b = null; dead1 = true; S.push({ label: "b = null", phase: "EXIT", cap: "<code>b = null</code> removes the last reference to H1. Nobody can reach it, so it is <b>garbage</b>: the JVM's garbage collector frees it automatically. (No <code>free()</code> as in C.)", hl: [22], out, extra: mem(R(), O()) });
      return S;
    },
  });
})();
