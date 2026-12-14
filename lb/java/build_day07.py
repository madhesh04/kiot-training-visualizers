"""Build day-07/fn.html (Java Day 1) from day-06/fn.html's shared CSS/JS + Java sources in this folder.
Usage: python3 build_day07.py <repo_root>
Re-runnable: overwrites day-07/fn.html."""
import os, re, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(HERE))
rd = lambda p: open(p, encoding="utf-8").read()
sys.path.insert(0, HERE)
import content

src = rd(f"{ROOT}/day-06/fn.html")
styles = re.findall(r"<style>(.*?)</style>", src, flags=re.S)
scripts = re.findall(r"<script>(.*?)</script>", src, flags=re.S)
shared_css, shared_js = styles[0], scripts[0]
assert "KIOT.player" in shared_js

# ---- patch shared script for Java (inline copy only) ----
def sub1(old, new, s):
    assert old in s, "patch target missing: " + old[:60]
    return s.replace(old, new, 1)
js = shared_js
js = re.sub(r'const KW = new Set\(".*?"\.split\(" "\)\);',
            'const KW = new Set("abstract assert break case catch class const continue default do else enum extends final finally for goto if implements import instanceof interface native new package private protected public return static strictfp super switch synchronized this throw throws transient try volatile while true false null var".split(" "));', js, count=1)
js = re.sub(r'const TY = new Set\(".*?"\.split\(" "\)\);',
            'const TY = new Set("int char float double long short byte boolean void String Scanner System Math Object Integer Double".split(" "));', js, count=1)
js = sub1('if (/^\\s*#/.test(line))', 'if (/^\\s*#/.test(line) && !/^\\s*#\\s*\\w+\\s*:/.test(line) && /^\\s*#(include|define)/.test(line))', js)
js = sub1('<button class="btn sm icon" data-a="reset" title="Restart" aria-label="Restart">⏮</button>', '<button class="btn sm" data-a="reset" title="Back to the first step">⏮ Reset</button>', js)
js = sub1('<button class="btn sm" data-a="prev" title="Previous step (←)">◀ Back</button>', '<button class="btn sm" data-a="prev" title="Previous step (←)">◀ Previous</button>', js)
js = sub1('<button class="btn sm primary" data-a="next" title="Next step (→)">Next ▶</button>', '<button class="btn sm primary" data-a="next" title="Next step (→)">Next Step ▶</button>', js)
js = sub1('<button class="btn sm" data-a="play" title="Auto-play">⏯ Auto-play</button>', '<button class="btn sm" data-a="play" title="Play / pause the animation">▶ Play</button>', js)
js = sub1('function stop() { clearInterval(timer); timer = null; host.querySelector(\'[data-a="play"]\').classList.remove("on"); }',
          'function stop() { clearInterval(timer); timer = null; const pb = host.querySelector(\'[data-a="play"]\'); pb.classList.remove("on"); pb.textContent = "▶ Play"; }', js)
js = sub1('a.classList.add("on");\n        timer', 'a.classList.add("on"); a.textContent = "⏸ Pause";\n        timer', js)
js = sub1("return { go, get i() { return i; } };", "return { go, stop, get i() { return i; } };", js)
js = sub1("/* ---------- C syntax highlighter ---------- */", "/* ---------- Java syntax highlighter (patched for Day 7) ---------- */", js)

page_css = rd(f"{HERE}/page.css")
page_js = "\n".join(rd(f"{HERE}/{f}") for f in ["jv_core.js", "jv_demos1.js", "jv_demos2.js", "jv_demos3.js", "jv_quiz.js"])

toc = "\n".join(f'  <a href="#{i}">{n + 1} · {t.replace("&", "&amp;")}</a>' for n, (i, t) in enumerate(content.TOC))
html_doc = f'''<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Day 7 · FN — Java Fundamentals, Control Flow &amp; Methods | KIOT Training</title>
<style>{shared_css}</style>
<style>
{page_css}
</style>
</head>
<body data-lesson="Day 7 · Forenoon · Java" data-next="../index.html" data-next-title="All days">
<a class="skiplink" href="#main">Skip to lesson</a>
<header class="topbar">
  <a class="brand" href="../index.html"><span class="logo">{{ }}</span><span class="txt">KIOT Visualizers</span></a>
  <span class="crumb">Day 7 · Forenoon · Java Day 1</span>
  <span class="spacer"></span>
  <span class="pill" id="jvProg" title="Topics completed"><b>0</b> / 6 done</span>
  <button class="btn sm viewtoggle" data-view-toggle title="Switch between one topic at a time and all topics on one page"><span class="lbl-one">☰ Show all topics</span><span class="lbl-all">▣ One topic at a time</span></button>
  <button class="btn sm icon" data-theme-toggle title="Light / dark theme" aria-label="Toggle theme">◐</button>
</header>

<div class="layout">
<nav class="toc">
  <h4>Day 7 · Forenoon · Java</h4>
{toc}
  <h4>Jump</h4>
  <a href="../day-06/an.html">← Day 6 · AN — Revision</a>
  <a href="../index.html">All days</a>
</nav>

<main id="main">
{content.MAIN}
</main>
</div>

<script>{js}</script>
<script>
{page_js}
</script>
</body>
</html>
'''
os.makedirs(f"{ROOT}/day-07", exist_ok=True)
open(f"{ROOT}/day-07/fn.html", "w", encoding="utf-8").write(html_doc)

# ---- Logic Building (Java flavour of the shared lb/ system) ----
spec = importlib.util.spec_from_file_location("add_logic", f"{ROOT}/lb/add_logic.py")
al = importlib.util.module_from_spec(spec); spec.loader.exec_module(al)
J = al.JS
REPL = [
    ('"int c;","scanf(\\"%d\\", &c);","int f = c * 9 / 5 + 32;","printf(\\"%d\\", f);"', '"Scanner sc = new Scanner(System.in);","int c = sc.nextInt();","int f = c * 9 / 5 + 32;","System.out.println(f);"'),
    ('"    printf(\\"leap\\");"', '"    System.out.println(\\"leap\\");"'),
    ('default: printf(\\"Invalid\\");', 'default: System.out.println(\\"Invalid\\");'),
    ('"        printf(\\"*\\");","    printf(\\"\\\\n\\");"', '"        System.out.print(\\"*\\");","    System.out.println();"'),
    ('then <code>\\\\n</code> starts a new line', 'then <code>println()</code> starts a new line'),
    ('"    printf(\\"%d \\", a);"', '"    System.out.print(a + \\" \\");"'),
    ('"int prime = 1;"', '"boolean prime = true;"'),
    ('{ prime = 0; break; }', '{ prime = false; break; }'),
    ('let prime=1;', 'let prime=true;'),
    ('{prime=0;o.push', '{prime=false;o.push'),
    ('Assume prime (flag = 1)', 'Assume prime (flag = true)'),
    ('<code>prime = 0</code> and', '<code>prime = false</code> and'),
    ('{leap:leap?1:0}', '{leap:String(leap)}'),
]
for a, b in REPL:
    assert a in J, "logic.js target missing: " + a
    J = J.replace(a, b)
al.JS = J
al.METHOD = [(a, b.replace("no C yet", "no Java yet")) for a, b in al.METHOD]
al.D["07/fn"] = dict(keys=["formula", "swap", "expr", "ladder", "leap", "calc", "sumloop", "prime", "triangle"],
 lead="Java changed the <b>syntax</b>, not the <b>thinking</b>. The same six steps and the same patterns you used in C solve today's problems; only the input and output lines change to <code>Scanner</code> and <code>System.out</code>.",
 wp="Read a year and say whether it is a leap year.",
 work=["“Read a year. Print leap or not leap.” Given: a year. Asked: one of two words.",
  "Input: `y` (int, from `sc.nextInt()`). Output: a String.",
  "2024 → divisible by 4, not by 100 → leap. 1900 → divisible by 100, not by 400 → not leap. 2000 → divisible by 400 → leap.",
  "<b>Compound condition</b>: two rules joined with `&&` and `||`.",
  "If (divisible by 4 and not by 100) or divisible by 400, print leap; otherwise print not leap.",
  "Code: `if ((y % 4 == 0 && y % 100 != 0) || y % 400 == 0)`. Dry-run 2024, 1900, 2000, 2023."],
 probs=[
 ("Read two integers and print their sum, difference, product and quotient.", "Input → process → output", ["Two `sc.nextInt()` calls.", "Put each result in brackets inside `println`.", "`a / b` is integer division: print `(double) a / b` too."], 'Scanner sc = new Scanner(System.in);\nint a = sc.nextInt(), b = sc.nextInt();\nSystem.out.println("Sum = " + (a + b));\nSystem.out.println("Diff = " + (a - b));\nSystem.out.println("Product = " + (a * b));\nSystem.out.println("Quotient = " + (double) a / b);'),
 ("Swap two numbers, then swap them again without a third variable.", "Swap", ["First with `int t`.", "Then with `a = a + b; b = a - b; a = a - b;`.", "Print after each swap to check."], "int t = a; a = b; b = t;\na = a + b; b = a - b; a = a - b;"),
 ("Read marks (0 to 100) and print the grade A, B, C or F. Print Invalid outside 0 to 100.", "Else-if ladder", ["Check Invalid first.", "Then from the highest range down.", "Test 100, 90, 89, 0, 101."], 'if (m < 0 || m > 100) System.out.println("Invalid");\nelse if (m >= 90) System.out.println("A");\nelse if (m >= 75) System.out.println("B");\nelse if (m >= 60) System.out.println("C");\nelse System.out.println("F");'),
 ("Menu calculator: read a, b and an operator character, use switch.", "switch on a choice", ["Read the char with `sc.next().charAt(0)`.", "One `case` per operator, each with `break`.", "Guard division by zero inside `case '/'`."], "char op = sc.next().charAt(0);\nswitch (op) {\n    case '+': System.out.println(a + b); break;\n    case '-': System.out.println(a - b); break;\n    case '*': System.out.println(a * b); break;\n    case '/': System.out.println(b != 0 ? a / b : \"Divide by zero\"); break;\n    default:  System.out.println(\"Invalid\");\n}"),
 ("Write `static boolean isPrime(int n)` and print all primes from 2 to 50.", "Flag + break (prime check)", ["Inside the method: assume true, look for a divisor.", "Loop only up to `i * i <= n`.", "In main, loop 2 to 50 and call the method."], "static boolean isPrime(int n) {\n    if (n < 2) return false;\n    for (int i = 2; i * i <= n; i++)\n        if (n % i == 0) return false;\n    return true;\n}\n// main:\nfor (int k = 2; k <= 50; k++)\n    if (isPrime(k)) System.out.print(k + \" \");"),
 ("Print a number pyramid for n rows (row i shows 1 to i), using a method `printRow(int i)`.", "Nested loops (rows and columns)", ["Outer loop in main: rows.", "The method holds the inner loop.", "End each row with `System.out.println()`."], "static void printRow(int i) {\n    for (int j = 1; j <= i; j++)\n        System.out.print(j + \" \");\n    System.out.println();\n}\n// main:\nfor (int i = 1; i <= n; i++) printRow(i);"),
])
al.ROOT = ROOT
al.process("07", "fn")
print("built", f"{ROOT}/day-07/fn.html")
