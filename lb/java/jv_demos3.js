/* ===== Sections 4, 5, 6: decisions, loops, methods ===== */
(function () {
  "use strict";
  const JV = window.JV, esc = JV.esc, $ = JV.$, D = JV.demos;
  const at = JV.at;
  const vr = (n, v, t) => ({ n, t: t || "int", v });

  /* ============ 4. DECISION MAKING ============ */
  D.ifs = (host) => {
    const spec = (v) => ({
      w: 520, h: 400, label: "if statement flowchart",
      nodes: [{ id: "s", t: "start", x: 200, y: 26, txt: "Start" }, { id: "i", t: "proc", x: 200, y: 92, txt: `int age = ${v.age}` }, { id: "d", t: "dec", x: 200, y: 185, txt: "age >= 18 ?" },
        { id: "b", t: "proc", x: 400, y: 185, txt: 'print "Eligible\nto vote"', h: 56 }, { id: "n", t: "proc", x: 200, y: 300, txt: 'print "Done"' }, { id: "e", t: "end", x: 200, y: 370, txt: "End" }],
      edges: [{ a: "s", b: "i" }, { a: "i", b: "d" }, { a: "d", b: "b", f: "r", t: "l", l: "Yes" }, { a: "b", b: "n", f: "b", t: "r", via: [[400, 300]] }, { a: "d", b: "n", l: "No" }, { a: "n", b: "e" }],
    });
    JV.lab(host, {
      flow: spec, auto: 2100,
      inputs: [{ id: "age", type: "number", label: "age", def: 20, min: 0, max: 100 }],
      code: (v) => [`int age = ${v.age};`, "if (age >= 18) {", '    System.out.println("Eligible to vote");', "}", 'System.out.println("Done");'],
      make: (v) => {
        const ok = v.age >= 18, p = ok ? ["s", "i", "d", "b", "n", "e"] : ["s", "i", "d", "n", "e"], va = vr("age", v.age), out = ok ? "Eligible to vote\nDone" : "Done";
        const C = {
          s: ["Start", "The program starts.", []], i: ["age", `Store the age: <code>age = ${v.age}</code>.`, [0]],
          d: ["Condition", `The <code>if</code> evaluates <code>age >= 18</code> → <code>${v.age} >= 18</code> is <b>${ok}</b>.`, [1]],
          b: ["Block runs", "The condition is <b>true</b>, so the block <code>{ ... }</code> runs and prints.", [2]],
          n: ["Next", ok ? "The block is finished. Execution continues with the statement after the <code>if</code>." : "The condition is <b>false</b>, so the block is <b>skipped</b>. Execution continues after the <code>if</code>.", [4]],
          e: ["End", "End of the program.", []],
        };
        return p.map((id, k) => ({ label: C[id][0], cap: C[id][1], hl: C[id][2], vars: k >= 1 ? [va] : [], flow: at(p, k), out: id === "b" ? "Eligible to vote" : id === "n" || id === "e" ? out : "" }));
      },
    });
  };

  D.ifelse = (host) => {
    const spec = (v) => ({
      w: 520, h: 410, label: "if-else flowchart",
      nodes: [{ id: "s", t: "start", x: 260, y: 26, txt: "Start" }, { id: "i", t: "proc", x: 260, y: 92, txt: `int age = ${v.age}` }, { id: "d", t: "dec", x: 260, y: 190, txt: "age >= 18 ?" },
        { id: "A", t: "proc", x: 420, y: 290, txt: 'print "Eligible"', w: 160 }, { id: "B", t: "proc", x: 100, y: 290, txt: 'print "Not eligible"', w: 160 }, { id: "e", t: "end", x: 260, y: 380, txt: "End" }],
      edges: [{ a: "s", b: "i" }, { a: "i", b: "d" }, { a: "d", b: "A", f: "r", t: "t", l: "Yes" }, { a: "d", b: "B", f: "l", t: "t", l: "No" }, { a: "A", b: "e", f: "b", t: "r" }, { a: "B", b: "e", f: "b", t: "l" }],
    });
    JV.lab(host, {
      flow: spec, auto: 2100,
      inputs: [{ id: "age", type: "number", label: "age", def: 16, min: 0, max: 100 }],
      code: (v) => [`int age = ${v.age};`, "if (age >= 18) {", '    System.out.println("Eligible");', "} else {", '    System.out.println("Not eligible");', "}"],
      make: (v) => {
        const ok = v.age >= 18, br = ok ? "A" : "B", p = ["s", "i", "d", br, "e"], va = vr("age", v.age), res = ok ? "Eligible" : "Not eligible";
        return [
          { label: "Start", cap: "The program starts.", flow: at(p, 0) },
          { label: "age", cap: `Store the age: <code>age = ${v.age}</code>.`, hl: [0], vars: [va], flow: at(p, 1) },
          { label: "Condition", cap: `<code>if (age >= 18)</code>: <code>${v.age} >= 18</code> is <b>${ok}</b>. Exactly <b>one</b> of the two branches will run.`, hl: [1], vars: [va], flow: at(p, 2) },
          { label: ok ? "if branch" : "else branch", cap: ok ? "<b>true</b> → the <code>if</code> block runs. The <code>else</code> block is skipped." : "<b>false</b> → the <code>else</code> block runs. The <code>if</code> block is skipped.", hl: [ok ? 2 : 4], vars: [va], flow: at(p, 3), out: res },
          { label: "End", cap: "Both branches meet again and the program ends.", hl: [5], vars: [va], flow: at(p, 4), out: res },
        ];
      },
    });
  };

  D.ladder = (host) => {
    const spec = (v) => ({
      w: 580, h: 650, label: "else-if ladder flowchart",
      nodes: [{ id: "s", t: "start", x: 200, y: 26, txt: "Start" }, { id: "i", t: "proc", x: 200, y: 92, txt: `marks = ${v.m}` },
        { id: "d1", t: "dec", x: 200, y: 185, txt: "marks >= 90 ?" }, { id: "d2", t: "dec", x: 200, y: 290, txt: "marks >= 75 ?" }, { id: "d3", t: "dec", x: 200, y: 395, txt: "marks >= 60 ?" },
        { id: "A", t: "proc", x: 420, y: 185, txt: "grade = 'A'", w: 150 }, { id: "B", t: "proc", x: 420, y: 290, txt: "grade = 'B'", w: 150 }, { id: "C", t: "proc", x: 420, y: 395, txt: "grade = 'C'", w: 150 },
        { id: "F", t: "proc", x: 200, y: 490, txt: "grade = 'F'  (else)", w: 190 }, { id: "P", t: "proc", x: 200, y: 570, txt: "print grade" }, { id: "e", t: "end", x: 200, y: 626, txt: "End" }],
      edges: [{ a: "s", b: "i" }, { a: "i", b: "d1" }, { a: "d1", b: "A", f: "r", t: "l", l: "Yes" }, { a: "d1", b: "d2", l: "No" }, { a: "d2", b: "B", f: "r", t: "l", l: "Yes" }, { a: "d2", b: "d3", l: "No" }, { a: "d3", b: "C", f: "r", t: "l", l: "Yes" }, { a: "d3", b: "F", l: "No" },
        { a: "A", b: "P", f: "r", t: "r", via: [[545, 185], [545, 570]] }, { a: "B", b: "P", f: "r", t: "r", via: [[545, 290], [545, 570]] }, { a: "C", b: "P", f: "r", t: "r", via: [[545, 395], [545, 570]] }, { a: "F", b: "P" }, { a: "P", b: "e" }],
    });
    JV.lab(host, {
      flow: spec, auto: 2000,
      inputs: [{ id: "m", type: "number", label: "marks", def: 72, min: 0, max: 100 }],
      code: (v) => [`int marks = ${v.m};`, "char grade;", "if (marks >= 90) {", "    grade = 'A';", "} else if (marks >= 75) {", "    grade = 'B';", "} else if (marks >= 60) {", "    grade = 'C';", "} else {", "    grade = 'F';", "}", 'System.out.println("Grade " + grade);'],
      make: (v) => {
        const m = v.m, g = m >= 90 ? "A" : m >= 75 ? "B" : m >= 60 ? "C" : "F", conds = [["d1", 90, 2], ["d2", 75, 4], ["d3", 60, 6]], vm = vr("marks", m);
        const p = ["s", "i"]; for (const [d, t] of conds) { p.push(d); if (m >= t) { p.push(g); break; } } if (g === "F") p.push("F"); p.push("P", "e");
        const S = [];
        p.forEach((id, k) => {
          const f = at(p, k), c = conds.find((x) => x[0] === id), line = { A: 3, B: 5, C: 7, F: 9 }[id];
          if (id === "s") S.push({ label: "Start", cap: "The program starts.", flow: f });
          else if (id === "i") S.push({ label: "marks", cap: `<code>marks = ${m}</code>.`, hl: [0, 1], vars: [vm], flow: f });
          else if (c) { const t = m >= c[1]; S.push({ label: `>= ${c[1]} ?`, cap: `Check <code>marks >= ${c[1]}</code> → <code>${m} >= ${c[1]}</code> is <b>${t}</b>. ${t ? "<b>First true wins</b>: this branch runs and every condition below it is skipped." : "False, so go on to the next <code>else if</code>."}`, hl: [c[2]], vars: [vm], flow: f }); }
          else if (id === "P") S.push({ label: "print", cap: "All branches meet here. Print the grade.", hl: [11], vars: [vm, vr("grade", `'${g}'`, "char")], flow: f, out: `Grade ${g}` });
          else if (id === "e") S.push({ label: "End", cap: "End of the program.", vars: [vm, vr("grade", `'${g}'`, "char")], flow: f, out: `Grade ${g}` });
          else S.push({ label: `grade ${id}`, cap: id === "F" ? "No condition was true, so the final <code>else</code> runs: <code>grade = 'F'</code>." : `The branch runs: <code>grade = '${id}'</code>.`, hl: [line], vars: [vm, vr("grade", `'${id}'`, "char")], flow: f });
        });
        return S;
      },
    });
  };

  D.nested = (host) => {
    const spec = {
      w: 580, h: 480, label: "Nested if flowchart",
      nodes: [{ id: "s", t: "start", x: 230, y: 26, txt: "Start" }, { id: "d1", t: "dec", x: 230, y: 115, txt: "hasCard ?" }, { id: "B0", t: "proc", x: 470, y: 115, txt: 'print\n"Insert card"', w: 170, h: 52 },
        { id: "d2", t: "dec", x: 230, y: 225, txt: "pin == 1234 ?" }, { id: "W", t: "proc", x: 340, y: 330, txt: 'print "Welcome"', w: 150 }, { id: "X", t: "proc", x: 120, y: 330, txt: 'print "Wrong PIN"', w: 150 }, { id: "e", t: "end", x: 230, y: 440, txt: "End" }],
      edges: [{ a: "s", b: "d1" }, { a: "d1", b: "B0", f: "r", t: "l", l: "No" }, { a: "B0", b: "e", f: "b", t: "r" }, { a: "d1", b: "d2", l: "Yes" }, { a: "d2", b: "W", f: "r", t: "t", l: "Yes" }, { a: "d2", b: "X", f: "l", t: "t", l: "No" }, { a: "W", b: "e", f: "b", t: "r" }, { a: "X", b: "e", f: "b", t: "l" }],
    };
    JV.lab(host, {
      flow: spec, auto: 2100,
      inputs: [{ id: "card", type: "select", label: "hasCard", def: "true", opts: ["true", "false"] }, { id: "pin", type: "number", label: "pin", def: 1234, min: 0, max: 9999, w: 96 }],
      code: (v) => [`boolean hasCard = ${v.card};`, `int pin = ${v.pin};`, "if (hasCard) {", "    if (pin == 1234) {", '        System.out.println("Welcome");', "    } else {", '        System.out.println("Wrong PIN");', "    }", "} else {", '    System.out.println("Insert card");', "}"],
      make: (v) => {
        const card = v.card === "true", good = v.pin === 1234, p = !card ? ["s", "d1", "B0", "e"] : good ? ["s", "d1", "d2", "W", "e"] : ["s", "d1", "d2", "X", "e"];
        const vs = [{ n: "hasCard", t: "boolean", v: v.card }, vr("pin", v.pin)], res = !card ? "Insert card" : good ? "Welcome" : "Wrong PIN";
        const C = {
          s: ["Start", "The program starts.", [0, 1], false], d1: ["Outer if", `<b>Outer</b> condition <code>hasCard</code> is <b>${card}</b>.${card ? " Go inside and test the inner condition." : " The whole inner block is skipped."}`, [2], false],
          d2: ["Inner if", `<b>Inner</b> condition (only tested because the outer was true): <code>${v.pin} == 1234</code> is <b>${good}</b>.`, [3], false],
          W: ["Welcome", "Inner <code>if</code> branch runs.", [4], true], X: ["Wrong PIN", "Inner <code>else</code> branch runs.", [6], true], B0: ["Insert card", "Outer <code>else</code> branch runs.", [9], true], e: ["End", "End of the program.", [10], true],
        };
        return p.map((id, k) => ({ label: C[id][0], cap: C[id][1], hl: C[id][2], vars: vs, flow: at(p, k), out: C[id][3] ? res : "" }));
      },
    });
  };

  D.switchd = (host) => {
    const spec = (v) => {
      const ft = v.brk === "no", nodes = [{ id: "s", t: "start", x: 150, y: 24, txt: "Start" }, { id: "sw", t: "proc", x: 150, y: 86, txt: "switch (day)" }];
      [["d1", 170, "day == 1 ?"], ["d2", 265, "day == 2 ?"], ["d3", 360, "day == 3 ?"]].forEach((d) => nodes.push({ id: d[0], t: "dec", x: 150, y: d[1], txt: d[2], w: 170, h: 70 }));
      [["B1", 170, 'print "Monday"'], ["B2", 265, 'print "Tuesday"'], ["B3", 360, 'print "Wednesday"']].forEach((b) => nodes.push({ id: b[0], t: "proc", x: 400, y: b[1], txt: b[2] + (ft ? "\n(no break)" : "\n+ break"), w: 170, h: 52 }));
      nodes.push({ id: "DF", t: "proc", x: 150, y: 462, txt: 'default:\nprint "Invalid"', w: 170, h: 52 }, { id: "e", t: "end", x: 150, y: 548, txt: "End" });
      const E = [{ a: "s", b: "sw" }, { a: "sw", b: "d1" }, { a: "d1", b: "d2", l: "No" }, { a: "d2", b: "d3", l: "No" }, { a: "d3", b: "DF", l: "No" }, { a: "d1", b: "B1", f: "r", t: "l", l: "Yes" }, { a: "d2", b: "B2", f: "r", t: "l", l: "Yes" }, { a: "d3", b: "B3", f: "r", t: "l", l: "Yes" }, { a: "DF", b: "e" }];
      if (ft) E.push({ a: "B1", b: "B2" }, { a: "B2", b: "B3" }, { a: "B3", b: "DF", f: "b", t: "r" });
      else [["B1", 170], ["B2", 265], ["B3", 360]].forEach((b) => E.push({ a: b[0], b: "e", f: "r", t: "r", via: [[575, b[1]], [575, 548]] }));
      return { w: 620, h: 580, label: "switch statement flowchart", nodes, edges: E };
    };
    JV.lab(host, {
      flow: spec, auto: 2000,
      inputs: [{ id: "day", type: "number", label: "day", def: 2, min: 1, max: 5 }, { id: "brk", type: "select", label: "break statements", def: "yes", opts: [["yes", "with break"], ["no", "without break"]] }],
      code: (v) => { const b = v.brk === "yes" ? " break;" : ""; return [`int day = ${v.day};`, "switch (day) {", `    case 1: System.out.println("Monday");${b}`, `    case 2: System.out.println("Tuesday");${b}`, `    case 3: System.out.println("Wednesday");${b}`, '    default: System.out.println("Invalid");', "}"]; },
      make: (v) => {
        const ft = v.brk === "no", d = v.day, names = { B1: "Monday", B2: "Tuesday", B3: "Wednesday", DF: "Invalid" }, line = { B1: 2, B2: 3, B3: 4, DF: 5 };
        const p = ["s", "sw"], m = d >= 1 && d <= 3 ? d : 0;
        for (let k = 1; k <= 3; k++) { p.push("d" + k); if (k === m) break; }
        const bodies = m === 0 ? ["DF"] : ft ? ["B" + m, ...["B1", "B2", "B3"].slice(m), "DF"] : ["B" + m];
        p.push(...bodies, "e");
        let out = ""; const vd = vr("day", d), S = [];
        p.forEach((id, k) => {
          const f = at(p, k);
          if (id === "s") S.push({ label: "Start", cap: "The program starts.", hl: [0], vars: [vd], flow: f });
          else if (id === "sw") S.push({ label: "switch", cap: `<code>switch (day)</code> takes the value <b>${d}</b> and looks for a matching <code>case</code> label.`, hl: [1], vars: [vd], flow: f });
          else if (/^d\d$/.test(id)) { const n = +id[1], t = n === m; S.push({ label: `case ${n}`, cap: `Compare: <code>${d} == ${n}</code> is <b>${t}</b>. ${t ? "<b>Match!</b> Jump to this case." : "No match, try the next case."}`, hl: [1 + n], vars: [vd], flow: f }); }
          else if (id === "e") S.push({ label: "End", cap: ft ? "The switch ends when the last statement is reached." : "End of the switch.", hl: [6], vars: [vd], flow: f, out });
          else {
            out += (out ? "\n" : "") + names[id];
            const first = k === p.indexOf(id) && (id === bodies[0]);
            let cap = id === "DF" && m === 0 ? "No case matched, so <code>default</code> runs." : first ? `Run the statement: prints <b>${names[id]}</b>.` : `<b>Fall-through:</b> there was no <code>break</code> above, so this statement runs too, <b>without</b> checking its case. Prints <b>${names[id]}</b>.`;
            if (!ft && first) cap += " Then <code>break</code> jumps out of the switch.";
            S.push({ label: names[id], cap, hl: [line[id]], vars: [vd], flow: f, out });
          }
        });
        return S;
      },
    });
  };

  /* ============ 5. LOOPS ============ */
  function loopLab(host, kind) {
    const isFor = kind === "for", isDo = kind === "do";
    const spec = (v) => {
      const L = isFor ? ["INIT\ni = " + v.st, "CONDITION\ni <= n ?", "BODY\nsum += i", "UPDATE\ni++"] : isDo ? ["INIT\ni = " + v.st + " (before loop)", "CONDITION\ni <= n ?", "BODY\nsum += i", "UPDATE\ni++ (inside body)"] : ["INIT\ni = " + v.st + " (before loop)", "CONDITION\ni <= n ?", "BODY\nsum += i", "UPDATE\ni++ (inside body)"];
      if (!isDo) return {
        w: 480, h: 450, label: kind + " loop flowchart",
        nodes: [{ id: "s", t: "start", x: 190, y: 26, txt: "Start" }, { id: "i", t: "proc", x: 190, y: 98, txt: L[0], h: 52, w: 190 }, { id: "c", t: "dec", x: 190, y: 205, txt: L[1], h: 88 }, { id: "b", t: "proc", x: 190, y: 315, txt: L[2], h: 52 }, { id: "u", t: "proc", x: 190, y: 395, txt: L[3], h: 52, w: 190 }, { id: "p", t: "proc", x: 400, y: 205, txt: 'print\n"Sum = " + sum', w: 130, h: 52 }, { id: "e", t: "end", x: 400, y: 300, txt: "End" }],
        edges: [{ a: "s", b: "i" }, { a: "i", b: "c" }, { a: "c", b: "b", l: "Yes" }, { a: "b", b: "u" }, { a: "u", b: "c", f: "l", t: "l", via: [[60, 395], [60, 205]] }, { a: "c", b: "p", f: "r", t: "l", l: "No" }, { a: "p", b: "e" }],
      };
      return {
        w: 480, h: 590, label: "do-while loop flowchart",
        nodes: [{ id: "s", t: "start", x: 190, y: 26, txt: "Start" }, { id: "i", t: "proc", x: 190, y: 98, txt: L[0], h: 52, w: 200 }, { id: "b", t: "proc", x: 190, y: 190, txt: L[2], h: 52 }, { id: "u", t: "proc", x: 190, y: 275, txt: L[3], h: 52, w: 200 }, { id: "c", t: "dec", x: 190, y: 380, txt: L[1], h: 88 }, { id: "p", t: "proc", x: 190, y: 495, txt: 'print "Sum = " + sum', w: 190 }, { id: "e", t: "end", x: 190, y: 560, txt: "End" }],
        edges: [{ a: "s", b: "i" }, { a: "i", b: "b" }, { a: "b", b: "u" }, { a: "u", b: "c" }, { a: "c", b: "b", f: "r", t: "r", via: [[340, 380], [340, 190]], l: "Yes", lp: [300, 372] }, { a: "c", b: "p", l: "No" }, { a: "p", b: "e" }],
      };
    };
    JV.lab(host, {
      flow: spec, auto: 1500,
      inputs: [{ id: "n", type: "number", label: "n", def: 5, min: 0, max: 6 }, { id: "st", type: "number", label: "start i", def: 1, min: 1, max: 8 }],
      code: (v) => isFor ? [`int n = ${v.n}, sum = 0;`, `for (int i = ${v.st}; i <= n; i++) {`, "    sum += i;", "}", 'System.out.println("Sum = " + sum);']
        : isDo ? [`int n = ${v.n}, sum = 0;`, `int i = ${v.st};`, "do {", "    sum += i;", "    i++;", "} while (i <= n);", 'System.out.println("Sum = " + sum);']
          : [`int n = ${v.n}, sum = 0;`, `int i = ${v.st};`, "while (i <= n) {", "    sum += i;", "    i++;", "}", 'System.out.println("Sum = " + sum);'],
      make: (v) => {
        const H = isFor ? { init: [1], cond: [1], body: [2], upd: [1], out: [4] } : isDo ? { init: [1], cond: [5], body: [3], upd: [4], out: [6] } : { init: [1], cond: [2], body: [3], upd: [4], out: [6] };
        let i = v.st, sum = 0, it = 0; const S = [], vs = () => [vr("n", v.n), vr("sum", sum), vr("i", i)], path = ["s"];
        const push = (id, o) => { path.push(id); S.push(Object.assign({ flow: at(path, path.length - 1, false), vars: vs() }, o)); };
        S.push({ label: "Start", cap: `Program starts: <code>n = ${v.n}</code>, <code>sum = 0</code>.`, hl: [0], vars: [vr("n", v.n), vr("sum", 0)], flow: at(path, 0, false) });
        push("i", { label: "INIT", phase: "INIT", cap: `<b>Initialization</b> runs <b>once</b>: <code>i = ${i}</code>.`, hl: H.init, chips: [["iteration", 0]] });
        const body = () => { it++; const o = i; sum += i; push("b", { label: `body ${it}`, phase: "BODY", cap: `<b>Body</b> (iteration ${it}): <code>sum += i</code> → <code>sum = ${sum - o} + ${o} = ${sum}</code>.`, hl: H.body, chips: [["iteration", it]] }); };
        const upd = () => { i++; push("u", { label: `i++`, phase: "UPDATE", cap: `<b>Update</b>: <code>i++</code> → <code>i = ${i}</code>. ${isFor ? "In a <code>for</code> loop the update sits in the header." : "Here we must write the update ourselves, inside the body."}`, hl: H.upd, chips: [["iteration", it]] }); };
        const cond = (first) => { const t = i <= v.n; push("c", { label: `check ${i} <= ${v.n}`, phase: "CHECK", cap: `<b>Condition</b>: <code>${i} <= ${v.n}</code> is <b>${t}</b>. ${t ? (isDo && first ? "" : "Run the body again.") : "The loop <b>ends</b>."}`, hl: H.cond, chips: [["iteration", it]] }); return t; };
        if (isDo) { do { body(); upd(); } while (cond()); }
        else { while (cond()) { body(); upd(); } }
        if (isDo) S[2].cap += " <b>A do-while always runs the body first</b>, before any check.";
        if (!isDo && it === 0) S[S.length - 1].cap += " The body ran <b>zero times</b>: <code>for</code> and <code>while</code> check <b>before</b> entering.";
        if (isDo && it === 1 && v.st > v.n) S[S.length - 1].cap += " The body ran <b>once</b> even though the condition was false from the start.";
        push("p", { label: "print", phase: "EXIT", cap: "After the loop, execution continues with the next statement.", hl: H.out, out: `Sum = ${sum}`, chips: [["iterations", it]] });
        push("e", { label: "End", cap: "End of the program.", out: `Sum = ${sum}`, chips: [["iterations", it]] });
        return S;
      },
    });
  }
  D.loopFor = (h) => loopLab(h, "for");
  D.loopWhile = (h) => loopLab(h, "while");
  D.loopDo = (h) => loopLab(h, "do");

  D.brk = (host) => {
    JV.lab(host, {
      auto: 1300,
      inputs: [{ id: "m", type: "select", label: "Inside the loop", def: "break", opts: [["none", "no jump (plain loop)"], ["break", "if (i == 3) break;"], ["continue", "if (i == 3) continue;"]] }],
      code: (v) => v.m === "none" ? ["for (int i = 1; i <= 6; i++) {", '    System.out.print(i + " ");', "}", 'System.out.println("Done");'] : ["for (int i = 1; i <= 6; i++) {", `    if (i == 3) ${v.m};`, '    System.out.print(i + " ");', "}", 'System.out.println("Done");'],
      make: (v) => {
        const m = v.m, none = m === "none", L = none ? { f: 0, t: -1, p: 1, d: 3 } : { f: 0, t: 1, p: 2, d: 4 }, S = []; let out = "", i = 1;
        S.push({ label: "INIT", phase: "INIT", cap: "<code>i = 1</code>. Initialization runs once.", hl: [0], vars: [vr("i", 1)] });
        let broke = false;
        for (i = 1; i <= 6 && !broke; i++) {
          S.push({ label: `check i=${i}`, phase: "CHECK", cap: `<code>${i} <= 6</code> is <b>true</b>.`, hl: [0], vars: [vr("i", i)], out });
          if (!none) {
            const t = i === 3; S.push({ label: `i == 3 ?`, phase: "BODY", cap: `<code>i == 3</code> → <code>${i} == 3</code> is <b>${t}</b>.`, hl: [L.t], vars: [vr("i", i)], out });
            if (t && m === "break") { S.push({ label: "break", phase: "EXIT", cap: "<code>break</code> <b>leaves the whole loop at once</b>. The update and the condition are not run again.", hl: [L.t], vars: [vr("i", i)], out }); broke = true; continue; }
            if (t && m === "continue") { S.push({ label: "continue", phase: "SKIP", cap: "<code>continue</code> <b>skips the rest of this iteration</b> (the print) and jumps to the update.", hl: [L.t], vars: [vr("i", i)], out }); S.push({ label: `i++`, phase: "UPDATE", cap: `Update: <code>i = ${i + 1}</code>. The loop carries on.`, hl: [0], vars: [vr("i", i + 1)], out }); continue; }
          }
          out += i + " "; S.push({ label: `print ${i}`, phase: "BODY", cap: `Print <code>${i}</code>.`, hl: [L.p], vars: [vr("i", i)], out });
          S.push({ label: "i++", phase: "UPDATE", cap: `Update: <code>i = ${i + 1}</code>.`, hl: [0], vars: [vr("i", i + 1)], out });
        }
        if (!broke) S.push({ label: "check 7", phase: "CHECK", cap: "<code>7 <= 6</code> is <b>false</b>: the loop ends normally.", hl: [0], vars: [vr("i", 7)], out });
        S.push({ label: "Done", phase: "EXIT", cap: "Execution continues after the loop.", hl: [L.d], vars: [vr("i", broke ? 3 : 7)], out: out + "Done" });
        return S;
      },
    });
  };

  D.nestloop = (host) => {
    JV.lab(host, {
      auto: 800,
      inputs: [{ id: "p", type: "select", label: "Pattern", def: "star", opts: [["star", "Right triangle of *"], ["num", "Number triangle"], ["sq", "Square of *"]] }, { id: "n", type: "number", label: "rows (n)", def: 4, min: 1, max: 5 }],
      code: (v) => [`for (int i = 1; i <= ${v.n}; i++) {          // rows`, `    for (int j = 1; j <= ${v.p === "sq" ? v.n : "i"}; j++) {      // columns`, v.p === "num" ? '        System.out.print(j + " ");' : '        System.out.print("*");', "    }", "    System.out.println();", "}"],
      make: (v) => {
        const S = []; let out = "";
        S.push({ label: "Start", cap: `Outer loop = <b>rows</b> (1 to ${v.n}). Inner loop = <b>columns</b> in that row. Print stays on one line; <code>println()</code> ends the row.`, hl: [0] });
        for (let i = 1; i <= v.n; i++) {
          const lim = v.p === "sq" ? v.n : i;
          S.push({ label: `row ${i}`, phase: "CHECK", cap: `<b>Outer loop</b>: <code>i = ${i}</code> → start row ${i}. The inner loop will run <b>${lim}</b> time${lim > 1 ? "s" : ""}${v.p === "sq" ? "" : " (j goes up to i)"}.`, hl: [0], vars: [vr("i", i)], chips: [["row", i]], out });
          for (let j = 1; j <= lim; j++) { out += v.p === "num" ? j + " " : "*"; S.push({ label: `j=${j}`, phase: "BODY", cap: `<b>Inner loop</b>: <code>j = ${j}</code> ≤ ${v.p === "sq" ? v.n : "i = " + i} → print ${v.p === "num" ? `<code>${j}</code>` : "<code>*</code>"} (no new line).`, hl: [1, 2], vars: [vr("i", i), vr("j", j)], chips: [["row", i], ["col", j]], out }); }
          out = out.replace(/ $/, "") + "\n"; S.push({ label: "newline", phase: "UPDATE", cap: `Inner loop ends (<code>j</code> became ${lim + 1} > ${lim}). <code>println()</code> moves to the next row, then <code>i++</code>.`, hl: [4], vars: [vr("i", i), vr("j", lim + 1)], chips: [["row", i]], out });
        }
        S.push({ label: "Done", phase: "EXIT", cap: `The outer loop ends. The inner loop ran ${v.p === "sq" ? v.n * v.n : (v.n * (v.n + 1)) / 2} times in total.`, hl: [5], out });
        return S;
      },
    });
  };

  /* ============ 6. METHODS ============ */
  D.methodflow = (host) => {
    const spec = {
      w: 510, h: 490, label: "Method declaration, call and return",
      lanes: [{ x: 10, y: 50, w: 230, h: 430, t: "main()" }, { x: 270, y: 50, w: 230, h: 320, t: "add(int a, int b)" }],
      nodes: [{ id: "s", t: "start", x: 125, y: 26, txt: "Start" }, { id: "call", t: "proc", x: 125, y: 115, txt: "int r = add(3, 4);\nCALL", w: 200, h: 52 }, { id: "recv", t: "proc", x: 385, y: 115, txt: "parameters get copies\na = 3, b = 4", w: 200, h: 52 },
        { id: "body", t: "proc", x: 385, y: 205, txt: "int sum = a + b;\nsum = 7", w: 200, h: 52 }, { id: "ret", t: "proc", x: 385, y: 295, txt: "return sum;", w: 200 }, { id: "store", t: "proc", x: 125, y: 295, txt: "r = 7\n(value comes back)", w: 200, h: 52 },
        { id: "pr", t: "proc", x: 125, y: 385, txt: "print r", w: 200 }, { id: "e", t: "end", x: 125, y: 445, txt: "End" }],
      edges: [{ a: "s", b: "call" }, { a: "call", b: "recv", f: "r", t: "l", l: "call", lp: [236, 107] }, { a: "recv", b: "body" }, { a: "body", b: "ret" }, { a: "ret", b: "store", f: "l", t: "r", l: "return 7", lp: [283, 286] }, { a: "store", b: "pr" }, { a: "pr", b: "e" }],
    };
    const p = ["s", "call", "recv", "body", "ret", "store", "pr", "e"];
    JV.lab(host, {
      flow: spec, auto: 2300,
      code: () => ["public class Calc {", "    static int add(int a, int b) {     // declaration", "        int sum = a + b;", "        return sum;", "    }", "    public static void main(String[] args) {", "        int r = add(3, 4);             // call", "        System.out.println(r);", "    }", "}"],
      make: () => [
        { label: "Declare", cap: "<b>Declaration (definition):</b> lines 2 to 5 tell Java <i>what</i> <code>add</code> does. Writing it does <b>not</b> run it. A method runs only when it is <b>called</b>.", hl: [1, 2, 3, 4] },
        { label: "main starts", cap: "The JVM starts <code>main</code>. Everything inside <code>main</code> runs top to bottom.", hl: [5], flow: at(p, 0) },
        { label: "Call", cap: "<b>Method call</b>: <code>add(3, 4)</code>. Control <b>jumps</b> to <code>add</code>. The values <code>3</code> and <code>4</code> are the <b>arguments</b>.", hl: [6], flow: at(p, 1) },
        { label: "Parameters", cap: "Control arrives in <code>add</code>. The <b>parameters</b> <code>a</code> and <code>b</code> receive <b>copies</b> of the arguments.", hl: [1], vars: [vr("a", 3), vr("b", 4)], flow: at(p, 2) },
        { label: "Execute", cap: "The <b>method body</b> runs: <code>sum = 3 + 4 = 7</code>.", hl: [2], vars: [vr("a", 3), vr("b", 4), vr("sum", 7)], flow: at(p, 3) },
        { label: "Return", cap: "<code>return sum;</code> sends the value <b>7</b> back to the caller and ends the method. The type must match the return type <code>int</code>.", hl: [3], vars: [vr("a", 3), vr("b", 4), vr("sum", 7)], flow: at(p, 4) },
        { label: "Back in main", cap: "Control <b>returns to main</b>. The call <code>add(3, 4)</code> is replaced by the value 7, so <code>r = 7</code>. The method's variables are gone.", hl: [6], vars: [vr("r", 7)], flow: at(p, 5) },
        { label: "Print", cap: "Print <code>r</code>.", hl: [7], vars: [vr("r", 7)], flow: at(p, 6), out: "7" },
        { label: "End", cap: "End of <code>main</code>: the program finishes.", hl: [8], vars: [vr("r", 7)], flow: at(p, 7), out: "7" },
      ],
    });
  };

  D.callstack = (host) => {
    const M = (r) => ({ n: "main(String[] args)", rows: [["r", r]] });
    const SOS = (rows) => ({ n: "sumOfSquares(a, b)", rows });
    const SQ = (n, ret) => ({ n: "square(n)", rows: ret === undefined ? [["n", n]] : [["n", n], ["returns", ret]] });
    const ab = [["a", 3], ["b", 4]];
    JV.lab(host, {
      extra: true, auto: 2300,
      code: () => ["public class Calc {", "    static int square(int n) {", "        return n * n;", "    }", "    static int sumOfSquares(int a, int b) {", "        return square(a) + square(b);", "    }", "    public static void main(String[] args) {", "        int r = sumOfSquares(3, 4);", "        System.out.println(r);", "    }", "}"],
      make: () => [
        { label: "Start", cap: "Nothing is running. The <b>call stack</b> is empty. The JVM is about to call <code>main</code>.", hl: [7], stack: [] },
        { label: "main()", cap: "<b>Push</b> a frame for <code>main</code>. Each call gets its own frame holding its own variables.", hl: [7, 8], stack: [M("?")] },
        { label: "call sumOfSquares", cap: "<code>main</code> calls <code>sumOfSquares(3, 4)</code>. A new frame is pushed on top. The arguments are copied into <code>a</code> and <code>b</code>.", hl: [8, 4], stack: [M("?"), SOS(ab)] },
        { label: "call square(3)", cap: "<code>square(a)</code> is called with <code>a</code> = 3. Another frame goes on top. Only the <b>top frame</b> is running.", hl: [5, 1], stack: [M("?"), SOS(ab), SQ(3)] },
        { label: "return 9", cap: "<code>return n * n</code> → <b>9</b>.", hl: [2], stack: [M("?"), SOS(ab), SQ(3, 9)] },
        { label: "pop square", cap: "The frame of <code>square</code> is <b>popped</b> (removed). <code>sumOfSquares</code> is running again, holding the result 9.", hl: [5], stack: [M("?"), SOS([...ab, ["square(a)", 9]])] },
        { label: "call square(4)", cap: "Now <code>square(b)</code> with <code>b</code> = 4: push a new frame.", hl: [5, 1], stack: [M("?"), SOS([...ab, ["square(a)", 9]]), SQ(4)] },
        { label: "return 16", cap: "<code>return n * n</code> → <b>16</b>.", hl: [2], stack: [M("?"), SOS([...ab, ["square(a)", 9]]), SQ(4, 16)] },
        { label: "pop square", cap: "Pop the frame. <code>sumOfSquares</code> now has both results.", hl: [5], stack: [M("?"), SOS([...ab, ["square(a)", 9], ["square(b)", 16]])] },
        { label: "return 25", cap: "<code>9 + 16</code> = <b>25</b> is returned.", hl: [5], stack: [M("?"), SOS([...ab, ["returns", 25]])] },
        { label: "pop sumOfSquares", cap: "Pop <code>sumOfSquares</code>. <code>main</code> receives 25 and stores it in <code>r</code>.", hl: [8], stack: [M(25)] },
        { label: "print", cap: "<code>println(r)</code> prints 25.", hl: [9], stack: [M(25)], out: "25" },
        { label: "End", cap: "<code>main</code> finishes and its frame is popped. The stack is empty again and the program ends.", hl: [10], stack: [], out: "25" },
      ],
    });
  };

  D.passval = (host) => {
    JV.lab(host, {
      extra: true, auto: 2300,
      code: () => ["static void change(int x) {", "    x = x + 10;", '    System.out.println("inside: " + x);', "}", "public static void main(String[] args) {", "    int num = 5;", "    change(num);", '    System.out.println("outside: " + num);', "}"],
      make: () => {
        const M = (n) => ({ n: "main", rows: [["num", n]] }), C = (x) => ({ n: "change(x)", rows: [["x", x]] });
        return [
          { label: "Start", cap: "Question: can a method change the caller's variable? Java <b>always passes a copy of the value</b> (pass by value).", hl: [4], stack: [] },
          { label: "num = 5", cap: "<code>main</code> has its own variable <code>num</code> = 5.", hl: [5], stack: [M(5)] },
          { label: "call change(num)", cap: "<code>change(num)</code>: the <b>value 5 is copied</b> into the parameter <code>x</code>. Now there are <b>two separate boxes</b>.", hl: [6, 0], stack: [M(5), C(5)], chips: [["copy", "5 → x"]] },
          { label: "x = x + 10", cap: "Only the <b>copy</b> changes: <code>x</code> becomes 15. <code>num</code> in <code>main</code> is untouched.", hl: [1], stack: [M(5), C(15)] },
          { label: "print inside", cap: "Inside the method, <code>x</code> is 15.", hl: [2], stack: [M(5), C(15)], out: "inside: 15" },
          { label: "return", cap: "The method ends and its frame (with <code>x</code>) is destroyed.", hl: [3], stack: [M(5)], out: "inside: 15" },
          { label: "print outside", cap: "Back in <code>main</code>, <code>num</code> is still <b>5</b>. The method only ever saw a copy.", hl: [7], stack: [M(5)], out: "inside: 15\noutside: 5" },
        ];
      },
    });
  };

  D.overload = (host) => {
    const WID = { byte: ["short", "int", "long", "float", "double"], short: ["int", "long", "float", "double"], char: ["int", "long", "float", "double"], int: ["long", "float", "double"], long: ["float", "double"], float: ["double"], double: [], String: [], boolean: [] };
    const M = [["int", ["int", "int"]], ["double", ["double", "double"]], ["int", ["int", "int", "int"]], ["String", ["String", "String"]]];
    const sig = (m) => `${m[0]} add(${m[1].join(", ")})`;
    const CALLS = { "add(2, 3)": [["int", "int"], "5"], "add(2.5, 3)": [["double", "int"], "5.5"], "add(1, 2, 3)": [["int", "int", "int"], "6"], 'add("Hi ", "KIOT")': [["String", "String"], "Hi KIOT"], "add('A', 'B')": [["char", "char"], "131"], "add(2L, 3)": [["long", "int"], "5.0"], "add(2, 3, 4, 5)": [["int", "int", "int", "int"], null] };
    const can = (a, p) => a === p || WID[a].includes(p);
    function analyse(args) {
      const rows = M.map((m, k) => {
        if (m[1].length !== args.length) return { k, st: "count", why: `takes ${m[1].length} argument${m[1].length > 1 ? "s" : ""}, call has ${args.length}` };
        const bad = args.findIndex((a, j) => !can(a, m[1][j]));
        if (bad >= 0) return { k, st: "type", why: `${args[bad]} cannot go into ${m[1][bad]}${args[bad] === "double" && m[1][bad] === "int" ? " (narrowing needs a cast)" : ""}` };
        const exact = args.every((a, j) => a === m[1][j]);
        return { k, st: "ok", exact, why: exact ? "exact match" : "needs widening: " + args.map((a, j) => (a === m[1][j] ? null : `${a} → ${m[1][j]}`)).filter(Boolean).join(", ") };
      });
      const ok = rows.filter((r) => r.st === "ok"); let pick = ok.find((r) => r.exact);
      if (!pick) pick = ok.find((x) => ok.every((y) => x === y || M[x.k][1].every((t, j) => can(t, M[y.k][1][j]))));
      return { rows, pick };
    }
    JV.lab(host, {
      extra: true, auto: 2500,
      inputs: [{ id: "c", type: "select", label: "Call", def: "add(2.5, 3)", opts: Object.keys(CALLS) }],
      code: (v) => [...M.map((m) => `static ${sig(m)} { return ...; }`), "", `System.out.println(${v.c});`],
      make: (v) => {
        const [args, res] = CALLS[v.c], A = analyse(args), cand = (stage) => `<div class="jhead">Candidate methods named add</div><div class="cand">${A.rows.map((r) => {
          let cls = "", why = "";
          if (stage >= 1 && r.st === "count") { cls = "no"; why = r.why; }
          if (stage >= 2 && r.st === "type") { cls = "no"; why = r.why; }
          if (stage >= 2 && r.st === "ok") { cls = "ok"; why = r.why; }
          if (stage >= 3 && A.pick && r.k === A.pick.k) { cls = "pick"; why = "chosen: " + (r.exact ? "exact match" : "most specific applicable"); }
          if (stage >= 3 && r.st === "ok" && (!A.pick || r.k !== A.pick.k)) { cls = "no"; why = "applicable, but less specific"; }
          return `<div class="${cls}"><span>${esc(sig(M[r.k]))}</span><small>${esc(why)}</small></div>`;
        }).join("")}</div>`;
        const types = args.map((a) => `<code>${a}</code>`).join(", "), S = [
          { label: "The call", cap: `The call is <code>${esc(v.c)}</code>. Its argument types are (${types}). The compiler now looks for the <b>best matching</b> <code>add</code>. This happens at <b>compile time</b>.`, hl: [5], extra: cand(0) },
          { label: "Count", cap: `<b>Step 1:</b> keep only methods with the same <b>number of parameters</b> (${args.length}).`, hl: [5], extra: cand(1) },
          { label: "Types", cap: "<b>Step 2:</b> can every argument be passed to the parameter, exactly or by <b>widening</b> (int → long → float → double, char → int)?", hl: [5], extra: cand(2) },
        ];
        if (A.pick) S.push({ label: "Choose", cap: `<b>Step 3:</b> choose the <b>most specific</b> candidate: ${A.pick.exact ? "an exact match always wins" : "the one needing the smallest widening"}. Chosen: <code>${esc(sig(M[A.pick.k]))}</code>.`, hl: [A.pick.k], extra: cand(3) }, { label: "Run", cap: `The chosen method runs and returns <b>${esc(res)}</b>.`, hl: [A.pick.k], extra: cand(3), out: res });
        else S.push({ label: "Error", cap: "<b>No method matches.</b> The program does not compile. Overloading cannot invent a 4-argument version.", hl: [5], extra: cand(3), out: "error: no suitable method found for add(int,int,int,int)" });
        return S;
      },
    });
  };

  D.staticd = (host) => {
    const head = ["class Student {", '    String name = "Asha";             // instance: one copy per object', '    static String college = "KIOT";   // static: one copy for the class', '    void show() { System.out.println(name + " - " + college); }', '    static void welcome() { System.out.println("Welcome to " + college); }', "}"];
    JV.lab(host, {
      extra: true, auto: 2500,
      inputs: [{ id: "m", type: "select", label: "main() does", def: "ok", opts: [["ok", "Correct: class name, then object"], ["err", "Mistake: call show() with no object"]] }],
      code: (v) => v.m === "ok" ? [...head, "public class Demo {", "    public static void main(String[] args) {", "        Student.welcome();           // static: class name, no object", "        Student s = new Student();   // object needed for show()", "        s.show();                    // instance: through the object", "    }", "}"] : [...head, "public class Demo {", "    public static void main(String[] args) {", "        Student.show();              // instance method, no object!", "    }", "}"],
      make: (v) => {
        const st = vr("Student.college", '"KIOT"', "static"), loaded = { label: "Class loaded", cap: "When the program starts, <code>Student</code> is loaded. The <b>static</b> variable <code>college</code> is created <b>once</b> and belongs to the class. No object exists yet.", hl: [2], vars: [st] };
        if (v.m === "err") return [loaded,
          { label: "Student.show()", cap: "<code>show()</code> is an <b>instance</b> method: it needs a <code>Student</code> object to know whose <code>name</code> to print. <code>main</code> is static and there is no object, so Java refuses to compile.", hl: [8], vars: [st], out: "error: non-static method show() cannot be referenced from a static context" },
          { label: "Fix", cap: "Fix: create an object first, <code>new Student().show();</code>, or make the method <code>static</code> if it needs no object data.", hl: [8], vars: [st], out: "error: non-static method show() cannot be referenced from a static context" }];
        const obj = [{ a: "0x2F10", v: 'name = "Asha"' }];
        return [loaded,
          { label: "welcome()", cap: "<b>Static method</b>: call it with the <b>class name</b>. No object is needed, which is why <code>main</code> itself is <code>static</code>.", hl: [8, 4], vars: [st], out: "Welcome to KIOT" },
          { label: "new Student()", cap: "<code>new</code> creates an <b>object</b> in the heap. It has its own copy of <code>name</code>. The variable <code>s</code> holds its address.", hl: [9, 1], vars: [st, { n: "s", t: "Student", v: "→ 0x2F10" }], heap: obj, out: "Welcome to KIOT" },
          { label: "s.show()", cap: "<b>Instance method</b>: runs on the object. It reads the object's <code>name</code> and the shared <code>college</code>.", hl: [10, 3], vars: [st, { n: "s", t: "Student", v: "→ 0x2F10" }], heap: obj, out: "Welcome to KIOT\nAsha - KIOT" }];
      },
    });
  };
})();
