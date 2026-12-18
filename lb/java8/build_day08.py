"""Build day-08/fn.html and day-08/an.html (Java arrays) on the Day 7 Java engine (lb/java/jv_core.js).
Usage: python3 build_day08.py <repo_root> [fn|an|all]
Every output shown on the pages (program outputs, quiz answers, solutions) is produced by running real Java at build time."""
import os, re, sys, json, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); JAVA = os.path.join(HERE, "..", "java")
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(HERE))
WHICH = sys.argv[2] if len(sys.argv) > 2 else "all"
sys.path.insert(0, HERE)
rd = lambda p: open(p, encoding="utf-8").read()
import quizjs

src = rd(f"{ROOT}/day-06/fn.html")
shared_css = re.findall(r"<style>(.*?)</style>", src, flags=re.S)[0]
shared_js = re.findall(r"<script>(.*?)</script>", src, flags=re.S)[0]
def sub1(old, new, s):
    assert old in s, "patch target missing: " + old[:60]
    return s.replace(old, new, 1)
def shared_patched():
    js = shared_js
    js = re.sub(r'const KW = new Set\(".*?"\.split\(" "\)\);', 'const KW = new Set("abstract assert break case catch class const continue default do else enum extends final finally for goto if implements import instanceof interface native new package private protected public return static strictfp super switch synchronized this throw throws transient try volatile while true false null var".split(" "));', js, count=1)
    js = re.sub(r'const TY = new Set\(".*?"\.split\(" "\)\);', 'const TY = new Set("int char float double long short byte boolean void String StringBuilder StringBuffer Character Scanner System Math Object Integer Double Arrays List ArrayList".split(" "));', js, count=1)
    js = sub1('if (/^\\s*#/.test(line))', 'if (/^\\s*#/.test(line) && !/^\\s*#\\s*\\w+\\s*:/.test(line) && /^\\s*#(include|define)/.test(line))', js)
    js = sub1('<button class="btn sm icon" data-a="reset" title="Restart" aria-label="Restart">⏮</button>', '<button class="btn sm" data-a="reset" title="Back to the first step">⏮ Reset</button>', js)
    js = sub1('<button class="btn sm" data-a="prev" title="Previous step (←)">◀ Back</button>', '<button class="btn sm" data-a="prev" title="Previous step (←)">◀ Previous</button>', js)
    js = sub1('<button class="btn sm primary" data-a="next" title="Next step (→)">Next ▶</button>', '<button class="btn sm primary" data-a="next" title="Next step (→)">Next Step ▶</button>', js)
    js = sub1('<button class="btn sm" data-a="play" title="Auto-play">⏯ Auto-play</button>', '<button class="btn sm" data-a="play" title="Play / pause the animation">▶ Play</button>', js)
    js = sub1('function stop() { clearInterval(timer); timer = null; host.querySelector(\'[data-a="play"]\').classList.remove("on"); }', 'function stop() { clearInterval(timer); timer = null; const pb = host.querySelector(\'[data-a="play"]\'); pb.classList.remove("on"); pb.textContent = "▶ Play"; }', js)
    js = sub1('a.classList.add("on");\n        timer', 'a.classList.add("on"); a.textContent = "⏸ Pause";\n        timer', js)
    js = sub1("return { go, get i() { return i; } };", "return { go, stop, get i() { return i; } };", js)
    js = sub1("/* ---------- C syntax highlighter ---------- */", "/* ---------- Java syntax highlighter (patched) ---------- */", js)
    return js
def core_patched(keys, plan, ls, session, n):
    j = rd(f"{JAVA}/jv_core.js")
    j = re.sub(r'KEYS: \[[^\]]*\]', "KEYS: " + json.dumps(keys), j, count=1)
    j = re.sub(r"JV\.PLAN = \[.*?\n  \];", "JV.PLAN = " + json.dumps(plan, ensure_ascii=False, indent=1) + ";", j, count=1, flags=re.S)
    j = sub1('const LS = "kiot-j7-done";', f'const LS = "{ls}";', j)
    j = sub1("All six topics complete. Take the logic-building ladder next.", f"All {n} topics complete. Well done: now try the problem ladders again without the hints.", j)
    j = sub1("(plus a 15-minute break in the 9:00–12:15 session)", f"(plus a 15-minute break in the {session} session)", j)
    return j

def page(cfg):
    content = importlib.import_module(cfg["content"]); quiz = importlib.import_module(cfg["quiz"])
    keys = [p["k"] for p in cfg["plan"]]
    css_page = rd(f"{JAVA}/page.css") + "\n" + rd(f"{HERE}/page8.css")
    js = [shared_patched()]
    page_js = "\n".join([core_patched(keys, cfg["plan"], cfg["ls"], cfg["session"], len(keys)), rd(f"{HERE}/jv8_common.js")] + [rd(f"{HERE}/{f}") for f in cfg["demos"]] + [quizjs.emit(quiz.Q)])
    toc = "\n".join(f'  <a href="#{i}">{n + 1} · {t.replace("&", "&amp;")}</a>' for n, (i, t) in enumerate(content.TOC))
    jumps = "\n".join(f'  <a href="{h}">{t}</a>' for h, t in cfg["jumps"])
    html_doc = f'''<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{cfg["title"]}</title>
<style>{shared_css}</style>
<style>
{css_page}
</style>
</head>
<body data-lesson="{cfg["lesson"]}" data-next="{cfg["next"]}" data-next-title="{cfg["next_title"]}">
<a class="skiplink" href="#main">Skip to lesson</a>
<header class="topbar">
  <a class="brand" href="../index.html"><span class="logo">{{ }}</span><span class="txt">KIOT Visualizers</span></a>
  <span class="crumb">{cfg["crumb"]}</span>
  <span class="spacer"></span>
  <span class="pill" id="jvProg" title="Topics completed"><b>0</b> / {len(keys)} done</span>
  <button class="btn sm viewtoggle" data-view-toggle title="Switch between one topic at a time and all topics on one page"><span class="lbl-one">☰ Show all topics</span><span class="lbl-all">▣ One topic at a time</span></button>
  <button class="btn sm icon" data-theme-toggle title="Light / dark theme" aria-label="Toggle theme">◐</button>
</header>

<div class="layout">
<nav class="toc">
  <h4>{cfg["toc_title"]}</h4>
{toc}
  <h4>Jump</h4>
{jumps}
</nav>

<main id="main">
{content.MAIN}
</main>
</div>

<script>{js[0]}</script>
<script>
{page_js}
</script>
</body>
</html>
'''
    D = cfg.get("dir", "day-08"); os.makedirs(f"{ROOT}/{D}", exist_ok=True)
    out = f"{ROOT}/{D}/{cfg['file']}"
    open(out, "w", encoding="utf-8").write(html_doc); print("built", out, len(html_doc))

FN = dict(file="fn.html", content="content8_fn", quiz="quiz8_fn", ls="kiot-j8fn-done", session="9:00–12:15",
 title="Day 8 · FN — Arrays in Java: 1D, Arrays class, 2D &amp; Jagged | KIOT Training",
 lesson="Day 8 · Forenoon · Java Arrays", next="../index.html", next_title="All days",
 crumb="Day 8 · Forenoon · Java Arrays", toc_title="Day 8 · Forenoon · Arrays",
 jumps=[("../day-07/fn.html", "← Day 7 · FN — Java Fundamentals"), ("an.html", "Day 8 · AN — Two pointers, prefix sum ▶"), ("../index.html", "All days")],
 demos=["jv8_fn_demos.js"],
 plan=[
  dict(k="decl", t="Declare, create, initialise", sub=["Declare a reference, create with new", "Default values and length", "Initialiser list", "Index and ArrayIndexOutOfBoundsException"], obj="Create an array three ways and explain what sits on the stack and on the heap.", m=25, pr="Print first and last · fix the off-by-one"),
  dict(k="io", t="Reading and printing arrays", sub=["Read n, create the array, fill it", "Print with a loop", "Arrays.toString preview"], obj="Read n numbers into an array and print them in forward and reverse order.", m=25, pr="Read and print · print only even numbers"),
  dict(k="foreach", t="Enhanced for loop", sub=["for (int x : a) syntax", "x is a copy", "for-each vs classic for"], obj="Choose between for-each and the indexed loop and predict why x = x * 2 changes nothing.", m=20, pr="Sum and count evens with for-each"),
  dict(k="practice", t="Max · min · sum · reverse", sub=["Maximum and minimum in one pass", "Sum and average", "Reverse in place with two indexes", "Problem ladder (6 problems)"], obj="Write the four core array patterns from memory and trace them on paper.", m=35, pr="Max+min · reverse · second largest · rotate"),
  dict(k="arrays", t="The Arrays class", sub=["sort · fill · toString", "copyOf · equals · binarySearch", "== versus Arrays.equals"], obj="Use Arrays methods correctly and avoid sorting and printing mistakes.", m=25, pr="Sort and print · descending order"),
  dict(k="twod", t="2D arrays: input and printing", sub=["Array of arrays in memory", "Rows and columns: m.length, m[0].length", "Nested loops for input and output", "Row sum, column sum, diagonal, transpose"], obj="Read and print a matrix and compute row and column totals.", m=30, pr="Sum of all · row sums · transpose"),
  dict(k="jagged", t="Jagged arrays: input and printing", sub=["new int[3][] then create each row", "Row lengths that differ", "Looping with j[i].length"], obj="Build and print a jagged array and avoid the NullPointerException.", m=20, pr="Number triangle · read rows of different lengths"),
 ])

AN = dict(file="an.html", content="content8_an", quiz="quiz8_an", ls="kiot-j8an-done", session="1:15–4:30",
 title="Day 8 · AN — Two Pointers, Prefix Sum &amp; Frequency | KIOT Training",
 lesson="Day 8 · Afternoon · Array Problem Solving", next="../index.html", next_title="All days",
 crumb="Day 8 · Afternoon · Problem Solving", toc_title="Day 8 · Afternoon · Problem solving",
 jumps=[("fn.html", "← Day 8 · FN — Arrays in Java"), ("../index.html", "All days")],
 demos=["jv8_an_demos.js"],
 plan=[
  dict(k="twoptr", t="Two pointers: concept and dry run", sub=["A pointer is an index variable", "Opposite ends vs slow / fast", "Dry run step by step"], obj="Explain why two pointers turn O(n²) into O(n) and dry-run both patterns.", m=30, pr="Palindrome check · count unique in sorted array"),
  dict(k="pairs", t="Pair sum · move zeros · reverse", sub=["Pair with target sum on sorted data", "Move zeros with pos and i", "Reverse an array or a word", "Problem ladder (5 problems)"], obj="Write the pair-sum, move-zeros and reverse loops from memory.", m=45, pr="Pair sum · move zeros · remove duplicates · squares"),
  dict(k="prefix", t="Prefix sum", sub=["Build pre[n + 1]", "Range sum pre[r+1] - pre[l]", "Equilibrium index", "Problem ladder (5 problems)"], obj="Answer range-sum queries in O(1) and find an equilibrium index.", m=35, pr="Range queries · even count · k consecutive"),
  dict(k="freq", t="Frequency counting", sub=["cnt[x]++ for digits", "cnt[ch - 'a']++ for letters", "Most frequent, anagram, duplicate", "Problem ladder (5 problems)"], obj="Count digits and letters with a counter array and use it to solve anagram and duplicate problems.", m=40, pr="Most frequent · first non-repeating · anagram"),
  dict(k="choose", t="Choosing the technique", sub=["Clue words and the matching pattern", "Complexity comparison", "Mixed practice"], obj="Pick the right technique for a new problem and justify it with its time complexity.", m=30, pr="Which technique? · count pairs · squares"),
 ])

if __name__ == "__main__":
    if WHICH in ("fn", "all"): page(FN)
    if WHICH in ("an", "all"): page(AN)
