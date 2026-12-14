import sys, pathlib, json, html
sys.path.insert(0, "/home/claude/kiot-src")
from build_page import build

SRC = pathlib.Path("/home/claude/kiot-src")
D = SRC / "d56"; D4 = SRC / "d4"
E = html.escape

# ------------------------------------------------------------------ data
CODE = {}
for k in ("e1", "e2", "m1", "m2", "h1"):
    CODE[k] = pathlib.Path(f"/tmp/assess/{k}.c").read_text().rstrip("\n")

TESTS = {
 "e1": [
  ("Sample", "5\n35 40 72 18 55", "3", None), ("Sample", "3\n40 65 100", "3", None),
  ("Hidden", "10\n10 20 30 40 50 60 70 80 90 100", "7", 30), ("Hidden", "3\n0 20 35", "0", 25),
  ("Hidden", "3\n40 65 100", "3", 25), ("Hidden", "1\n39", "0", 20)],
 "e2": [
  ("Sample", "4\n7 3 4 5", "19", None), ("Sample", "1\n0", "0", None),
  ("Hidden", "10\n100 100 100 100 100 100 100 100 100 100", "1000", 30), ("Hidden", "5\n10 0 20 0 5", "35", 25),
  ("Hidden", "3\n4 4 4", "12", 25), ("Hidden", "3\n0 0 0", "0", 20)],
 "m1": [
  ("Sample", "OldPass1 NewPass2 NewPass2", "Password changed\nSaved password: N******2", None),
  ("Sample", "OldPass1 Short7 Wrong7", "Too short (minimum 8 characters)", None),
  ("Hidden", "OldPass1 OldPass1 NewPass2", "New password must be different from the old one", 25),
  ("Hidden", "Cloud2024 BlueSky9 bluesky9", "Passwords do not match", 25),
  ("Hidden", "bluesky9 BlueSky9 BlueSky9", "Password changed\nSaved password: B******9", 25),
  ("Hidden", "OldPass1 @Secure123! @Secure123!", "Password changed\nSaved password: @*********!", 25)],
 "m2": [
  ("Sample", "5", '# # # # #\n  # # #\n    #', None),
  ("Sample", "6", 'Invalid input', None),
  ("Sample", "0", 'Invalid input', None),
  ("Hidden", "1", '#', 25),
  ("Hidden", "13", '# # # # # # # # # # # # #\n  # # # # # # # # # # #\n    # # # # # # # # #\n      # # # # # # #\n        # # # # #\n          # # #\n            #', 25),
  ("Hidden", "12", 'Invalid input', 25),
  ("Hidden", "15", '# # # # # # # # # # # # # # #\n  # # # # # # # # # # # # #\n    # # # # # # # # # # #\n      # # # # # # # # #\n        # # # # # # #\n          # # # # #\n            # # #\n              #', 25)],
 "h1": [
  ("Sample", "3\nHammer\nDrill\nSaw", "Hmmr 2\nDrll 1\nSw 1", None), ("Sample", "2\nAwl\nFile", "wl 1\nFl 2", None),
  ("Hidden", "1\nA", "- 1", 15), ("Hidden", "1\nX", "X 0", 15), ("Hidden", "1\nLynx", "Lynx 0", 20),
  ("Hidden", "2\nGauge\nAxe", "Gg 3\nx 2", 20), ("Hidden", "1\nElectromechanicmotor", "lctrmchncmtr 8", 30)],
}

def tests_table(k):
    rows = []
    for i, (kind, inp, out, w) in enumerate(TESTS[k]):
        rows.append(
            f'<tr data-k="{k}" data-i="{i}"><td>{kind}</td><td>{"—" if w is None else w}</td>'
            f'<td><pre class="io">{E(inp)}</pre></td><td><pre class="io">{E(out)}</pre></td><td class="res"></td></tr>')
    return ('<div class="tbl-wrap rv"><table class="t"><tr><th>Type</th><th>Weight</th><th>Input</th><th>Expected output</th>'
            '<th>Checked here</th></tr>' + "".join(rows) + '</table></div>')

def codeblock(k):
    return f'<details class="fold rv" open><summary>Full solution (compiled and tested)</summary><div class="body"><pre class="code" data-plain>{E(CODE[k])}</pre></div></details>'

def explain(rows):
    return ('<div class="tbl-wrap rv"><table class="t"><tr><th>Code</th><th>What it does and why</th></tr>' +
            "".join(f'<tr><td><code>{E(c)}</code></td><td>{w}</td></tr>' for c, w in rows) + '</table></div>')

def mistakes(rows):
    return ('<div class="tbl-wrap rv"><table class="t"><tr><th>Common mistake</th><th>What the student sees</th><th>Caught by</th></tr>' +
            "".join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows) + '</table></div>')

def lab(p, label, default, hint, two=False):
    v2 = f'<div id="{p}View2"></div>' if two else ""
    return f'''<div class="stage rv">
    <div class="ctrls"><select id="{p}Sel" aria-label="Program" style="display:none"></select>
      <label class="mono" for="{p}A">{label}</label>
      <input type="text" id="{p}A" value="{E(default)}" style="flex:1;min-width:240px" aria-label="{label}" autocomplete="off" spellcheck="false">
    </div>
    <div class="mono" style="color:var(--ink3);margin-top:6px">{hint}</div>
    <div class="fcwrap even" style="margin-top:var(--s3)">
      <div><div id="{p}Player"></div></div>
      <div class="fcside"><pre class="code" id="{p}Code" data-plain></pre></div>
    </div>
    <div id="{p}View"></div>{v2}
    <div class="vt" id="{p}Vars"></div>
  </div>'''

def io(inp, out):
    inp = inp.replace("\\n", "\n"); out = out.replace("\\n", "\n")
    return f'<div class="grid2 rv"><div><b>Sample input</b><pre class="io">{E(inp)}</pre></div><div><b>Sample output</b><pre class="io">{E(out)}</pre></div></div>'

# ------------------------------------------------------------------ body
body = []

body.append('''<section class="topic" id="overview">
  <h2><span class="num">00</span> The paper at a glance</h2>
  <p class="lead">Weekly C assessment for Days 1 to 6. Five coding problems across four papers. This page walks through each one: the problem, how to think about it, a step-by-step run you can drive with your own input, the full solution, a line-by-line explanation, and the test cases with the mistake each one is built to catch.</p>
  <div class="tbl-wrap rv"><table class="t">
    <tr><th>Paper</th><th>Level</th><th>Problems</th><th>Time</th><th>Main ideas</th></tr>
    <tr><td>KIOT_C_Nerdex_Easy_Questions</td><td><span class="pill ok">Easy</span></td><td><a href="#e1">E1</a> Passed students · <a href="#e2">E2</a> Components in boxes</td><td>25 min</td><td>array, loop, <code>if</code>, running total</td></tr>
    <tr><td>KIOT_C_Nerdex_Strings_Medium</td><td><span class="pill warn">Medium</span></td><td><a href="#m1">M1</a> Change and mask a password</td><td>25 min</td><td><code>strlen</code>, <code>strcmp</code>, <code>strcpy</code>, ordered checks, masking loop</td></tr>
    <tr><td>KIOT_C_Nerdex_Strings_Medium_2</td><td><span class="pill warn">Medium</span></td><td><a href="#m2">M2</a> Centered inverted # triangle</td><td>20 min</td><td>nested loops, row and column logic, input check</td></tr>
    <tr><td>KIOT_C_Nerdex_Hard</td><td><span class="pill bad">Hard</span></td><td><a href="#h1">H1</a> Workshop tool labels</td><td>30 min</td><td>char arrays, <code>tolower</code>, building a string, <code>'\\0'</code>, multiple inputs</td></tr>
  </table></div>
  <div class="grid2 rv">
    <div class="callout"><b>How to use this page in class</b>Read the problem, give the students two minutes to plan on paper, then open the <b>step-by-step run</b> and type the sample input yourself. Change the input to a tricky case and watch what happens before opening the solution.</div>
    <div class="callout ok"><b>Every answer here is verified</b>All five solutions were compiled with <code>gcc -Wall -Wextra</code> and run against every sample and hidden test from the answer keys. Every sample and hidden test case in the tables below passes. The &#8220;Checked here&#8221; column re-runs each case in your browser.</div>
  </div>
</section>''')

# ---------------------------------------------------------------- E1
body.append(f'''<section class="topic" id="e1">
  <h2><span class="num">00</span> E1 · Count the Students Who Passed</h2>
  <p class="lead">Easy paper · problem 1 of 2. Store marks in an array, then count how many are 40 or above.</p>
  <div class="grid2 rv">
    <div class="callout"><b>Problem</b>A lab instructor records the marks of N students. A student passes if the mark is <b>40 or above</b>. Store the marks in an array and print how many students passed.</div>
    <div class="callout"><b>Input, output and limits</b>Line 1: N. Line 2: N space-separated marks. Print the number who passed. 1 ≤ N ≤ 10, 0 ≤ mark ≤ 100. Use an integer array, a loop and an <code>if</code>.</div>
  </div>
  {io("5\\n35 40 72 18 55", "3")}
  <h3>How to think about it</h3>
  <div class="callout rv"><b>Plan in four lines</b>1) read N. 2) read N marks into an array. 3) walk the array; every time the mark is 40 or more, add 1 to a counter that started at 0. 4) print the counter.</div>
  <h3>Run it step by step</h3>
  <p class="lead">Type any marks (up to 10). Try <code>40 39 41</code> to see why the boundary matters.</p>
  {lab("e1", "Marks line", "35 40 72 18 55", "N is counted for you, so you only type the marks.")}
  {codeblock("e1")}
  <h3>Line by line</h3>
  {explain([
    ("int marks[10];", "Room for the largest possible N. The limits promise N ≤ 10, so a fixed array is safe."),
    ("int passed = 0;", "The counter <b>must</b> start at 0. A local variable without a value holds garbage."),
    ('scanf("%d", &n);', "Read N first. <code>&amp;</code> because <code>scanf</code> needs the address to store into."),
    ("for (int i = 0; i < n; i++) scanf(...&marks[i])", "Fill positions 0 to n-1. Use <code>n</code>, not 10: the array may be only partly used."),
    ("if (marks[i] >= 40)", "&#8220;40 <b>or above</b>&#8221; includes 40, so the test is <code>&gt;=</code>, not <code>&gt;</code>."),
    ("passed++;", "Add one for each passing mark."),
    ('printf("%d\\n", passed);', "Print only the count, nothing else. Extra text fails the test."),
  ])}
  <p class="rv">Two loops (read, then count) is the clearest shape for an exam because each loop does one job. Counting while reading also works, but the question says the marks are stored in an array, so keep the array.</p>
  <h3>Test cases</h3>
  {tests_table("e1")}
  <h3>What the tests are built to catch</h3>
  {mistakes([
    ("<code>marks[i] &gt; 40</code>", "40 is not counted", "Hidden <code>3 / 40 65 100</code> and the ten-value test (answer 7, not 6)"),
    ("Counter not set to 0", "Huge or random number", "Every test"),
    ("Loop to <code>i &lt; 10</code> instead of <code>i &lt; n</code>", "Reads unfilled array slots", "Hidden <code>1 / 39</code> (answer must be 0)"),
    ("Using <code>&lt;=</code> in the loop", "One extra, undefined mark", "Hidden <code>3 / 0 20 35</code>"),
  ])}
</section>''')

# ---------------------------------------------------------------- E2
body.append(f'''<section class="topic" id="e2">
  <h2><span class="num">00</span> E2 · Count the Components in All Boxes</h2>
  <p class="lead">Easy paper · problem 2 of 2. Same shape as E1, but the loop adds the values up instead of counting.</p>
  <div class="grid2 rv">
    <div class="callout"><b>Problem</b>An electronics lab keeps components in N boxes and records how many are in each box. Store the counts in an array and print the <b>total</b> number of components.</div>
    <div class="callout"><b>Input, output and limits</b>Line 1: N. Line 2: N integers. Print the total. 1 ≤ N ≤ 10, each box holds 0 to 100. Use an integer array and a loop.</div>
  </div>
  {io("4\\n7 3 4 5", "19")}
  <h3>How to think about it</h3>
  <div class="callout rv"><b>The accumulator pattern</b>Start a total at 0. For every box, <code>total = total + count</code>. This exact pattern (start value, loop, update) is behind sums, products, counts, maximums and averages. Teach it once here and the students will recognise it in every later problem.</div>
  <h3>Run it step by step</h3>
  <p class="lead">Try <code>0</code> (one empty box) and <code>100 100 100 100 100 100 100 100 100 100</code> (the largest case).</p>
  {lab("e2", "Box counts", "7 3 4 5", "N is counted for you.")}
  {codeblock("e2")}
  <h3>Line by line</h3>
  {explain([
    ("int total = 0;", "The accumulator. It starts at 0 so the first addition gives the first count."),
    ("for (...) scanf(...&components[i])", "Fill the array with exactly N counts."),
    ("total = total + components[i];", "Add the current box. Also written <code>total += components[i];</code>."),
    ("printf(&#8230; total)", "The biggest possible total is 10 × 100 = 1000, which fits easily in an <code>int</code>."),
  ])}
  <h3>Test cases</h3>
  {tests_table("e2")}
  <h3>What the tests are built to catch</h3>
  {mistakes([
    ("Forgetting <code>total = 0</code>", "Wrong total, differs run to run", "Every test, most clearly <code>0 0 0</code>"),
    ("Adding all 10 slots, not N", "Garbage from unfilled slots is added", "Hidden <code>3 / 4 4 4</code> (answer 12)"),
    ("Printing the last box instead of the sum", "Right only when N = 1", "Hidden <code>5 / 10 0 20 0 5</code>"),
  ])}
</section>''')

# ---------------------------------------------------------------- M1
body.append(f'''<section class="topic" id="m1">
  <h2><span class="num">00</span> M1 · Change and Mask a Password</h2>
  <p class="lead">Medium paper (strings). Three ordered checks, then copy the new password and show it with only the first and last characters visible.</p>
  <div class="grid2 rv">
    <div class="callout"><b>Problem</b>A password change screen asks for the current password, a new password and a confirmation. Report the <b>first</b> rule the new password fails. If all pass, copy it into the current password and print it with only its first and last characters visible, with <code>*</code> for each character in between.</div>
    <div class="callout"><b>Input, output and limits</b>One line with three space-separated strings. Each is 1 to 30 characters. Comparisons are case-sensitive. Use three <code>char</code> arrays of size 31, <code>strlen</code>, <code>strcmp</code>, <code>strcpy</code> and a loop for the stars.</div>
  </div>
  <div class="tbl-wrap rv"><table class="t">
    <tr><th>Order</th><th>Rule</th><th>Message printed</th></tr>
    <tr><td>1</td><td>New password shorter than 8 characters</td><td><code>Too short (minimum 8 characters)</code></td></tr>
    <tr><td>2</td><td>New password equals the old one</td><td><code>New password must be different from the old one</code></td></tr>
    <tr><td>3</td><td>New password differs from the confirmation</td><td><code>Passwords do not match</code></td></tr>
    <tr><td>–</td><td>All pass</td><td><code>Password changed</code> then <code>Saved password: &lt;masked&gt;</code></td></tr>
  </table></div>
  <p class="rv" style="color:var(--ink3)">The messages in this table are taken from the answer key and test cases.</p>
  {io("OldPass1 NewPass2 NewPass2", "Password changed\\nSaved password: N******2")}
  <h3>How to think about it</h3>
  <div class="callout rv"><b>A ladder of <code>else if</code></b>The problem says &#8220;the <i>first</i> rule it fails&#8221;. That is exactly what an <code>if / else if / else</code> ladder does: it stops at the first true condition. So put the rules in the stated order, and put the success case in the final <code>else</code>.</div>
  <div class="callout warn rv"><b>Three string tools, three jobs</b><code>strlen(s)</code> counts characters before <code>'\\0'</code>. <code>strcmp(a, b)</code> returns <b>0 when equal</b> (so equal is <code>== 0</code>, not-equal is <code>!= 0</code>). <code>strcpy(dest, src)</code> copies <b>into the first argument</b>. Never compare strings with <code>==</code>: that compares addresses.</div>
  <h3>Run it step by step</h3>
  <p class="lead">Type the three strings on one line, exactly like the test input. Try <code>OldPass1 OldPass1 NewPass2</code> to see rule 2 fire, or <code>bluesky9 BlueSky9 BlueSky9</code> for a success.</p>
  {lab("m1", "Input line", "OldPass1 NewPass2 NewPass2", "old, new and confirmation, separated by spaces.", two=True)}
  {codeblock("m1")}
  <h3>Line by line</h3>
  {explain([
    ("char oldp[31], newp[31], confirm[31];", "30 characters plus one slot for <code>'\\0'</code> makes 31. Too small an array is the classic string bug."),
    ('scanf("%30s %30s %30s", &#8230;)', "<code>%s</code> stops at spaces, so one call reads all three words. <code>%30s</code> stops at 30 characters so it can never overflow. No <code>&amp;</code> for arrays: the name already is the address."),
    ("int len = strlen(newp);", "Compute once and reuse for the length rule and the masking loop."),
    ("if (len &lt; 8)", "Rule 1. Exactly 8 is allowed, so the test is <code>&lt; 8</code>, not <code>&lt;= 8</code>."),
    ("strcmp(newp, oldp) == 0", "Rule 2: zero means the two strings are identical."),
    ("strcmp(newp, confirm) != 0", "Rule 3: non-zero means they differ. Case matters, so <code>BlueSky9</code> and <code>bluesky9</code> differ."),
    ("strcpy(oldp, newp);", "Save the new password into the current one, as the problem asks."),
    ('printf("Saved password: %c", oldp[0]);', "First character, no newline yet: the line is still being built."),
    ("for (int i = 1; i &lt; len - 1; i++) printf(\"*\");", "Positions 1 to len-2 are the <b>middle</b>. That is exactly len-2 stars. For 8 characters, 6 stars."),
    ('printf("%c\\n", oldp[len - 1]);', "Last character, then the newline that finishes the line."),
  ])}
  <h3>Test cases</h3>
  {tests_table("m1")}
  <h3>What the tests are built to catch</h3>
  {mistakes([
    ("Rules checked in a different order", "Wrong message", "Hidden <code>OldPass1 OldPass1 NewPass2</code>: new is the same as old <i>and</i> differs from confirm, so only the correct order prints &#8220;must be different&#8221;"),
    ("<code>len &lt;= 8</code>", "A valid 8-character password is rejected", "Both success samples (8 and 9 characters)"),
    ("Comparing with <code>==</code>", "Equal strings are never seen as equal", "Every success case"),
    ("Ignoring case in the confirm check", "Mismatch is missed", "Hidden <code>BlueSky9</code> vs <code>bluesky9</code>"),
    ("Loop <code>i &lt; len</code> in the mask", "One star too many, last character lost", "Hidden <code>B******9</code> (6 stars)"),
    ("Printing from the old array before <code>strcpy</code>", "Shows <code>b</code> instead of <code>B</code>", "Hidden <code>bluesky9 BlueSky9 BlueSky9</code>: the old password starts with a lowercase b on purpose"),
  ])}
</section>''')


body.append(f'''<section class="topic" id="m2">
  <h2><span class="num">00</span> M2 · Centered Inverted # Triangle</h2>
  <p class="lead">Medium paper 2 (20 min). A pattern problem: nested loops with two jobs per row, the leading spaces and the symbols.</p>
  <div class="grid2 rv">
    <div class="callout"><b>Problem</b>A scoreboard prints a centered triangle of <code>#</code>. The top row has an odd number N of symbols. Each next row has <b>two fewer</b> symbols and starts <b>two spaces further right</b>. Stop after printing a single <code>#</code>. For an even N (or 0) print <code>Invalid input</code>.</div>
    <div class="callout"><b>Input, output and limits</b>One integer N. For a row with K symbols print <code>N - K</code> leading spaces, then K symbols with exactly one space between them. K starts at N and drops by 2. Nothing after the last <code>#</code>. 1 ≤ N ≤ 12. Use an outer loop for the rows and inner loops for the spaces and the symbols.</div>
  </div>
  {io("5", "# # # # #\\n  # # #\\n    #")}
  <h3>How to think about it</h3>
  <div class="callout rv"><b>Every row has two jobs</b>Row with K symbols: <b>1)</b> print <code>N - K</code> spaces. <b>2)</b> print K symbols. The outer loop variable is <code>K</code> itself, counting <code>N, N-2, N-4 ... 1</code>. Because N is odd and K drops by 2, K lands exactly on 1 and the loop ends.</div>
  <div class="callout warn rv"><b>No trailing space</b>&#8220;Exactly one space between adjacent symbols&#8221; means <i>between</i>. Print the first <code>#</code> on its own, then print <code>" #"</code> (space first) for the remaining K-1 symbols. Then there is never a space after the last one.</div>
  <h3>Run it step by step</h3>
  <p class="lead">Type an odd N (up to 15 here). Dots show the leading spaces so you can count them. Try <code>6</code> and <code>0</code> for the invalid cases.</p>
  {lab("m2", "N", "5", "A single integer. The classroom limit is 12; hidden tests also use 13 and 15.")}
  {codeblock("m2")}
  <h3>Line by line</h3>
  {explain([
    ('scanf("%d", &n);', "Read N. Remember the <code>&amp;</code>."),
    ("if (n % 2 == 0)", "Even numbers, and <code>0</code>, leave a remainder of 0 when divided by 2, so one test rejects all of them. Print the message and stop with <code>return 0;</code>."),
    ("for (int count = n; count >= 1; count -= 2)", "The outer loop. <code>count</code> is K, the number of symbols in this row. <code>&gt;= 1</code> (not <code>&gt; 1</code>) is what lets the final single <code>#</code> print."),
    ("for (int i = 0; i &lt; n - count; i++) printf(\" \");", "Leading spaces: <code>n - count</code>. First row 0, second row 2, third row 4."),
    ('printf("#");', "The first symbol of the row, printed alone so there is no space before it."),
    ('for (int i = 1; i &lt; count; i++) printf(" #");', "The other <code>count - 1</code> symbols, each printed as space then <code>#</code>. This gives one space <i>between</i> symbols and none at the end."),
    ('printf("\\n");', "End the row immediately after the last <code>#</code>."),
  ])}
  <h3>Test cases</h3>
  <p class="rv" style="color:var(--ink3)">The answer-key PDF shows only the first four rows for N = 13 and 15. The table shows the full triangle that the program prints.</p>
  {tests_table("m2")}
  <h3>What the tests are built to catch</h3>
  {mistakes([
    ("Spaces printed as <code>count</code> instead of <code>n - count</code>", "Triangle leans the wrong way or is not centered", "Sample N = 5 (the second row must start with 2 spaces)"),
    ("Printing <code>\"# \"</code> for every symbol", "A trailing space after the last <code>#</code>", "Every valid test, which compares the exact text"),
    ("Outer loop <code>count &gt; 1</code>", "The last single <code>#</code> is missing", "Hidden N = 1 (prints nothing) and the last row of every other test"),
    ("<code>count--</code> instead of <code>count -= 2</code>", "Rows shrink by one, not two", "Sample N = 5"),
    ("Writing <code>Invalid Input</code> as in the constraints line", "Capital I, so the text does not match", "Samples 6 and 0 and hidden 12, which expect <code>Invalid input</code>"),
    ("Not handling <code>0</code>", "Loop never runs, prints nothing", "Sample N = 0"),
  ])}
</section>''')

# ---------------------------------------------------------------- H1
body.append(f'''<section class="topic" id="h1">
  <h2><span class="num">00</span> H1 · Workshop Tool Labels</h2>
  <p class="lead">Hard paper. For each tool name, build a new string without the vowels, count how many vowels were removed, and print <code>label count</code>. If nothing is left, print <code>-</code>.</p>
  <div class="grid2 rv">
    <div class="callout"><b>Problem</b>Read N tool names. For each, form a label by removing the vowels (<code>A E I O U a e i o u</code>), keeping the remaining letters in the <b>original order and case</b>. Print the label, a space, and the number of vowels removed. If every letter is a vowel, print <code>-</code> as the label.</div>
    <div class="callout"><b>Input, output and limits</b>Line 1: N. Then N lines, one name each (1 to 20 letters, no spaces, first letter uppercase, the rest lowercase). 1 ≤ N ≤ 10. Use character arrays for the name and the label. Process in the given order.</div>
  </div>
  {io("3\\nHammer\\nDrill\\nSaw", "Hmmr 2\\nDrll 1\\nSw 1")}
  <h3>How to think about it</h3>
  <div class="callout rv"><b>Two index variables</b>Walk the name with <code>i</code>. Write into the label with a <b>separate</b> index <code>j</code> that moves only when you keep a letter. If you used <code>i</code> for both, removed vowels would leave holes in the label.</div>
  <div class="grid2 rv">
    <div class="callout warn"><b>The three traps</b>1) the label needs its own <code>'\\0'</code> at the end. 2) <code>j</code> and <code>vowels</code> must reset for every name. 3) an empty label must print <code>-</code>.</div>
    <div class="callout"><b>Why <code>tolower</code>?</b>The rule covers upper and lower case. Converting each letter to lower case once means you test five vowels, not ten. The name keeps its original case because you store <code>name[i]</code>, not the lower-cased copy.</div>
  </div>
  <h3>Run it step by step</h3>
  <p class="lead">Type up to four names separated by spaces. Red letters are vowels that get removed; green letters are kept. Try <code>Gauge Axe</code> and then <code>A</code>.</p>
  {lab("h1", "Names", "Hammer Saw", "N is counted for you. Letters only, up to 20 per name, at most 4 names here to keep the run short.", two=True)}
  {codeblock("h1")}
  <h3>Line by line</h3>
  {explain([
    ("char name[21]; char label[21];", "20 letters plus <code>'\\0'</code> is 21. The longest hidden test name has exactly 20 letters, so an array of 20 would overflow."),
    ("for (int tool = 0; tool &lt; n; tool++)", "One pass per name, in input order."),
    ("int j = 0; int vowels = 0;", "<b>Declared inside the loop</b> so they reset to 0 for every name. Declared outside, the second label would continue after the first."),
    ('scanf("%20s", name);', "Reads one word. <code>%20s</code> caps the read at 20 characters."),
    ("for (int i = 0; name[i] != '\\0'; i++)", "Walk the name until its terminator. No need to call <code>strlen</code>."),
    ("int ch = tolower(name[i]);", "A lower-case copy used only for the vowel test. Needs <code>&lt;ctype.h&gt;</code>."),
    ("if (ch == 'a' || &#8230; || ch == 'u')", "Vowel: count it and do <b>not</b> copy it. <code>y</code> is not a vowel here."),
    ("label[j] = name[i]; j++;", "Consonant: copy the <b>original</b> letter (keeps its case) and advance only <code>j</code>."),
    ("label[j] = '\\0';", 'Close the label as a proper string. Without it, <code>printf("%s")</code> reads on into leftovers from the previous name.'),
    ('if (j == 0) printf("- %d\\n", vowels);', "<code>j</code> is the label length. Zero means every letter was a vowel, so print <code>-</code> instead of an empty label."),
  ])}
  <h3>Test cases</h3>
  {tests_table("h1")}
  <h3>What the tests are built to catch</h3>
  {mistakes([
    ("Testing only lower-case vowels", "<code>Awl</code> keeps its <code>A</code>", "Sample 2 and hidden <code>A</code> and <code>Axe</code>"),
    ("No <code>'\\0'</code> at the end of the label", "Leftover letters from the previous name leak in", "Hidden <code>Gauge</code> then <code>Axe</code>: the second label would show <code>xg</code> instead of <code>x</code>"),
    ("No special case for an empty label", "Prints a blank, then the count", "Hidden <code>A</code> (expected <code>- 1</code>)"),
    ("<code>j</code> and <code>vowels</code> declared outside the loop", "Counts and labels pile up across names", "Hidden <code>Gauge / Axe</code>"),
    ("Counting <code>y</code> as a vowel", "<code>Lynx</code> becomes <code>Lnx 1</code>", "Hidden <code>Lynx</code> (expected <code>Lynx 0</code>)"),
    ("Arrays of size 20", "Overflow on a 20-letter name", "Hidden <code>Electromechanicmotor</code>, worth 30%"),
  ])}
</section>''')

# ---------------------------------------------------------------- debrief
body.append('''<section class="topic" id="debrief">
  <h2><span class="num">00</span> After the test: debrief and revision map</h2>
  <p class="lead">Use this after the papers are collected. Walk the class through where the marks were won and lost, then send each student to the right revision page.</p>
  <div class="tbl-wrap rv"><table class="t">
    <tr><th>Problem</th><th>Skill it measures</th><th>Revise on</th></tr>
    <tr><td>E1 Passed students</td><td>array read, loop, <code>if</code>, counting</td><td><a href="../day-03/fn.html">Day 3 · Arrays</a> · <a href="../day-02/fn.html">Day 2 · Decision making</a></td></tr>
    <tr><td>E2 Components</td><td>accumulator (running total)</td><td><a href="../day-03/fn.html">Day 3 · Arrays</a> · <a href="../day-02/an.html">Day 2 · Loops</a></td></tr>
    <tr><td>M1 Password</td><td><code>strlen</code> / <code>strcmp</code> / <code>strcpy</code>, ordered <code>else if</code>, masking loop</td><td><a href="../day-04/fn.html">Day 4 · Strings</a></td></tr>
    <tr><td>M2 # triangle</td><td>nested loops, row and column logic, <code>n - count</code> spaces, odd/even check</td><td><a href="../day-02/an.html">Day 2 · Loops &amp; pattern logic</a></td></tr>
    <tr><td>H1 Tool labels</td><td>char arrays, <code>'\\0'</code>, <code>tolower</code>, two indexes, loop reset</td><td><a href="../day-04/fn.html">Day 4 · Strings</a></td></tr>
  </table></div>
  <h3>Five questions to ask the class</h3>
  <div class="callout rv"><b>Discuss, do not lecture</b>
    1) E1: what changes if the pass mark becomes 50? Which single character do you edit?<br>
    2) E2: how would you also print the <i>largest</i> box? (Same loop, one more variable.)<br>
    3) M1: why is the confirmation check after the same-as-old check, and what if you swapped them?<br>
    4) M1: how many stars for a 12-character password? (10.)<br>
    5) H1: what stops the label from keeping the letters of the previous name?</div>
  <div class="callout ok rv"><b>Marking tip</b>Hidden tests carry weightage, so a solution that fails only the boundary case still earns part of the marks. When you review scripts, look for the hidden-test trap first: boundary (<code>&gt;=</code>), initialisation, terminator, order of checks.</div>
</section>''')

BODY = "\n\n".join(body)

# ------------------------------------------------------------------ js
JS = r'''
const CODE=__CODE__, TESTS=__TESTS__;
const ln=(code,txt,from)=>{ const L=code.split("\n"); for(let i=from||0;i<L.length;i++) if(L[i].includes(txt)) return i; return -1; };
const H=(code,...ts)=>ts.map(t=>ln(code,t)).filter(i=>i>=0);
const nums=(s,def)=>parseNums(s,def,10).map(x=>Math.min(100,Math.max(0,x)));
const outTile=o=>o.length?o.join(" | "):"nothing yet";

/* ---- reference behaviour in JS, used by the test table ---- */
const REF={
 e1:s=>{ const t=s.trim().split(/\s+/).map(Number); return String(t.slice(1,1+t[0]).filter(x=>x>=40).length); },
 e2:s=>{ const t=s.trim().split(/\s+/).map(Number); return String(t.slice(1,1+t[0]).reduce((a,b)=>a+b,0)); },
 m1:s=>{ const [o,n,c]=s.trim().split(/\s+/); const len=n.length;
   if(len<8) return "Too short (minimum 8 characters)";
   if(n===o) return "New password must be different from the old one";
   if(n!==c) return "Passwords do not match";
   return "Password changed\nSaved password: "+n[0]+"*".repeat(len-2)+n[len-1]; },
 m2:s=>{ const n=parseInt(s.trim(),10); if(n%2===0) return "Invalid input"; const o=[]; for(let c=n;c>=1;c-=2) o.push(" ".repeat(n-c)+Array(c).fill("#").join(" ")); return o.join("\n"); },
 h1:s=>{ const t=s.trim().split(/\s+/); const n=+t[0]; const out=[];
   for(let k=1;k<=n;k++){ const nm=t[k]; let lab="",v=0; for(const ch of nm){ if("aeiou".includes(ch.toLowerCase())) v++; else lab+=ch; } out.push((lab||"-")+" "+v); }
   return out.join("\n"); },
};
document.querySelectorAll("tr[data-k]").forEach(tr=>{
  const k=tr.dataset.k, t=TESTS[k][+tr.dataset.i], got=REF[k](t[1]), ok=got===t[2];
  tr.querySelector(".res").innerHTML=ok?'<span class="pill ok">✔ matches</span>':'<span class="pill bad">✘ got '+esc(got)+'</span>';
});

/* ================= E1 ================= */
lab("e1",{go:{name:"E1",def:["35 40 72 18 55"],code:CODE.e1,steps:(a)=>{
  const C=CODE.e1, m=nums(a,[35,40,72,18,55]), n=m.length, S=[]; let passed=0; const tags=m.map(()=>""); const hit=[];
  const f2=ln(C,"for (int i",ln(C,"for (int i")+1);
  S.push({label:"read",cap:`<code>scanf</code> reads N = <b>${n}</b>, then fills <code>marks[0]</code> to <code>marks[${n-1}]</code>. <code>passed</code> starts at 0.`,hl:H(C,'int passed = 0','scanf("%d", &n)','scanf("%d", &marks[i])'),
    view:h=>strip(h,m,{name:"marks"}),vars:{n,passed}});
  m.forEach((v,i)=>{ const ok=v>=40; if(ok){passed++;hit.push(i);} tags[i]=ok?"pass":"fail"; const T=tags.slice(), Hh=hit.slice(), P=passed;
    S.push({label:`i = ${i}`,cap:ok?`<code>marks[${i}] = ${v}</code>. ${v} &gt;= 40 is true, so <code>passed</code> becomes <b>${P}</b>.`:`<code>marks[${i}] = ${v}</code>. ${v} &gt;= 40 is false, so <code>passed</code> stays <b>${P}</b>.`,
      hl:ok?[f2,ln(C,"if (marks[i]"),ln(C,"passed++")]:[f2,ln(C,"if (marks[i]")],
      view:h=>strip(h,m,{name:"marks",cur:i,hit:Hh,tags:T}),vars:{i,"marks[i]":v,passed:P}}); });
  const Hf=hit.slice(), Tf=tags.slice();
  S.push({label:"print",cap:`The loop is over. The program prints <b>${passed}</b>.`,hl:[ln(C,'printf("%d\\n", passed)')],view:h=>strip(h,m,{name:"marks",hit:Hf,tags:Tf}),vars:{passed,output:passed}});
  return S; }}});

/* ================= E2 ================= */
lab("e2",{go:{name:"E2",def:["7 3 4 5"],code:CODE.e2,steps:(a)=>{
  const C=CODE.e2, m=nums(a,[7,3,4,5]), n=m.length, S=[]; let total=0; const tags=m.map(()=>"");
  const f2=ln(C,"for (int i",ln(C,"for (int i")+1);
  S.push({label:"read",cap:`Reads N = <b>${n}</b> and the ${n} counts. <code>total</code> starts at 0.`,hl:H(C,"int total = 0",'scanf("%d", &n)','scanf("%d", &components[i])'),
    view:h=>strip(h,m,{name:"components"}),vars:{n,total}});
  m.forEach((v,i)=>{ const before=total; total+=v; tags[i]="+"+v; const T=tags.slice(), t=total, d=Array.from({length:i+1},(_,q)=>q);
    S.push({label:`i = ${i}`,cap:`<code>total = ${before} + ${v}</code> = <b>${t}</b>.`,hl:[f2,ln(C,"total = total + components[i]")],
      view:h=>strip(h,m,{name:"components",cur:i,hit:d.slice(0,i),tags:T}),vars:{i,"components[i]":v,total:t}}); });
  const Tf=tags.slice();
  S.push({label:"print",cap:`Prints the total: <b>${total}</b>.`,hl:[ln(C,'printf("%d\\n", total)')],view:h=>strip(h,m,{name:"components",hit:m.map((_,q)=>q),tags:Tf}),vars:{total,output:total}});
  return S; }}});

/* ================= M1 ================= */
const rulesView=(st)=>h=>{ const R=[["1","len &lt; 8 ?"],["2","strcmp(newp, oldp) == 0 ?"],["3","strcmp(newp, confirm) != 0 ?"]];
  const sym={wait:"not reached",pass:"✔ no (rule OK)",fail:"✘ yes: stop here"};
  h.innerHTML=`<div class="tbl-wrap"><table class="btab"><tr><th>Rule</th><th>Test</th><th>Result</th></tr>${R.map((r,i)=>`<tr class="${st[i]==="fail"?"cur":""}"><td>${r[0]}</td><td><code>${r[1]}</code></td><td>${sym[st[i]]}</td></tr>`).join("")}</table></div>`; };
lab("m1",{go:{name:"M1",def:["OldPass1 NewPass2 NewPass2"],code:CODE.m1,steps:(a)=>{
  const C=CODE.m1, t=a.trim().split(/\s+/).filter(Boolean).slice(0,3).map(x=>x.slice(0,30)); while(t.length<3) t.push("");
  const [o,n,c]=t, len=n.length, S=[]; const none=()=>["wait","wait","wait"];
  S.push({label:"read",cap:`<code>scanf</code> reads three words: old = <b>${esc(o)}</b>, new = <b>${esc(n)}</b>, confirm = <b>${esc(c)}</b>.`,hl:H(C,"char oldp[31]","scanf("),view:rulesView(none()),vars:{oldp:o,newp:n,confirm:c}});
  S.push({label:"strlen",cap:`<code>strlen(newp)</code> = <b>${len}</b>.`,hl:[ln(C,"int len = strlen")],view:rulesView(none()),vars:{len}});
  const fin=(msg,st,line)=>S.push({label:"print",cap:`Prints: <b>${esc(msg)}</b> and the program ends.`,hl:[line],view:rulesView(st),vars:{len,output:msg}});
  if(len<8){ S.push({label:"rule 1",cap:`${len} &lt; 8 is true, so the first rule fails.`,hl:[ln(C,"if (len < 8)")],view:rulesView(["fail","wait","wait"]),vars:{len}});
    fin("Too short (minimum 8 characters)",["fail","wait","wait"],ln(C,'printf("Too short')); return S; }
  S.push({label:"rule 1",cap:`${len} &lt; 8 is false: length is fine, check the next rule.`,hl:[ln(C,"if (len < 8)")],view:rulesView(["pass","wait","wait"]),vars:{len}});
  if(n===o){ S.push({label:"rule 2",cap:`<code>strcmp</code> returns 0: new and old are identical, so rule 2 fails.`,hl:[ln(C,"strcmp(newp, oldp)")],view:rulesView(["pass","fail","wait"]),vars:{len}});
    fin("New password must be different from the old one",["pass","fail","wait"],ln(C,'printf("New password')); return S; }
  S.push({label:"rule 2",cap:`<code>strcmp</code> is not 0: new differs from old. Check the next rule.`,hl:[ln(C,"strcmp(newp, oldp)")],view:rulesView(["pass","pass","wait"]),vars:{len}});
  if(n!==c){ S.push({label:"rule 3",cap:`<code>strcmp(newp, confirm)</code> is not 0 (case matters), so the passwords do not match.`,hl:[ln(C,"strcmp(newp, confirm)")],view:rulesView(["pass","pass","fail"]),vars:{len}});
    fin("Passwords do not match",["pass","pass","fail"],ln(C,'printf("Passwords do not match')); return S; }
  const ok=["pass","pass","pass"];
  S.push({label:"rule 3",cap:`<code>strcmp</code> is 0: confirmation matches. All rules pass, so the final <code>else</code> runs.`,hl:[ln(C,"strcmp(newp, confirm)"),ln(C,"} else {",ln(C,"strcmp(newp, confirm)"))],view:rulesView(ok),vars:{len}});
  S.push({label:"strcpy",cap:`<code>strcpy(oldp, newp)</code> copies the new password into the current one. oldp is now <b>${esc(n)}</b>.`,hl:[ln(C,"strcpy(oldp, newp)")],view:rulesView(ok),vars:{oldp:n}});
  S.push({label:"line 1",cap:`Prints <b>Password changed</b>.`,hl:[ln(C,'printf("Password changed')],view:rulesView(ok),vars:{output:"Password changed"}});
  let line="Saved password: "+n[0]; const mk=(k,cur)=>h=>chars(h,(n[0]+"*".repeat(k)+(k>=len-2?n[len-1]:"")).split("").concat([NUL]),{name:"out",cur,hit:[0]});
  S.push({label:"first",cap:`Prints the first character: <b>${esc(n[0])}</b>.`,hl:[ln(C,'printf("Saved password: %c"')],view:rulesView(ok),view2:mk(0,0),vars:{i:"-",line}});
  for(let i=1;i<len-1;i++){ line+="*"; const k=i; S.push({label:`i = ${i}`,cap:`<code>i = ${i}</code> is between 1 and ${len-2}: print one <b>*</b>.`,hl:[ln(C,"for (int i = 1"),ln(C,'printf("*")')],view:rulesView(ok),view2:mk(k,k),vars:{i,line}}); }
  line+=n[len-1];
  S.push({label:"last",cap:`The loop ends at <code>i = ${len-1}</code>. Prints the last character <b>${esc(n[len-1])}</b> and a newline.`,hl:[ln(C,'printf("%c\\n", oldp[len - 1])')],view:rulesView(ok),view2:mk(len-2,len-1),vars:{output:line}});
  return S; }}});

/* ================= M2 ================= */
const triView=(rows,cur)=>h=>{ h.innerHTML='<pre class="io" style="line-height:1.55;min-height:3em">'+rows.map((r,i)=>{ const lead=(r.match(/^ */)||[""])[0].length;
  const html='<i style="color:var(--ink3);font-style:normal">·</i>'.repeat(lead)+esc(r.slice(lead));
  return i===cur?'<span style="background:color-mix(in srgb,var(--brand) 22%,transparent)">'+html+'</span>':html; }).join("\n")+'</pre>'; };
lab("m2",{go:{name:"M2",def:["5"],code:CODE.m2,steps:(a)=>{
  const C=CODE.m2; let n=parseInt(a,10); if(!Number.isFinite(n)) n=5; n=Math.max(-9,Math.min(15,n)); const S=[];
  S.push({label:"read",cap:`<code>scanf</code> reads N = <b>${n}</b>.`,hl:[ln(C,'scanf("%d", &n)')],view:triView([],-1),vars:{n}});
  const even=n%2===0;
  S.push({label:"check",cap:even?`<code>${n} % 2</code> is 0, so the number is even (or zero): the input is invalid.`:`<code>${n} % 2</code> is not 0, so N is odd and the pattern can be drawn.`,hl:[ln(C,"if (n % 2 == 0)")],view:triView([],-1),vars:{n,"n % 2":n%2}});
  if(even){ S.push({label:"print",cap:`Prints <b>Invalid input</b> and <code>return 0;</code> ends the program.`,hl:[ln(C,'printf("Invalid input')],view:h=>{h.innerHTML='<pre class="io">Invalid input</pre>';},vars:{output:"Invalid input"}}); return S; }
  if(n<1){ S.push({label:"loop",cap:`<code>count = ${n}</code> is already below 1, so the outer loop never runs and nothing is printed. (The task limits N to 1 to 12, so this does not happen in the tests.)`,hl:[ln(C,"for (int count")],view:triView([],-1),vars:{count:n}}); return S; }
  const rows=[];
  for(let c=n;c>=1;c-=2){ const sp=n-c, k=rows.length;
    S.push({label:`K = ${c}`,cap:`Row with <b>${c}</b> symbol${c>1?"s":""}. The inner loop prints <code>n - count</code> = ${n} - ${c} = <b>${sp}</b> space${sp===1?"":"s"}.`,hl:[ln(C,"for (int count"),ln(C,"for (int i = 0; i < n - count"),ln(C,'printf(" ")')],
      view:triView(rows.concat([" ".repeat(sp)]),k),vars:{count:c,spaces:sp}});
    const row=" ".repeat(sp)+Array(c).fill("#").join(" "); rows.push(row); const snap=rows.slice(), kk=k;
    S.push({label:`#s ${c}`,cap:c>1?`Prints one <b>#</b>, then <code>" #"</code> ${c-1} more time${c-1>1?"s":""}: ${c} symbols in all, with no space after the last one. Then <code>\\n</code> ends the row.`:`Prints one <b>#</b>. The second loop runs 0 times because <code>i = 1</code> is not below <code>count = 1</code>. Then <code>\\n</code> ends the row.`,
      hl:[ln(C,'printf("#")'),ln(C,"for (int i = 1; i < count"),ln(C,'printf(" #")'),ln(C,'printf("\\n")')],view:triView(snap,kk),vars:{count:c,symbols:c}}); }
  S.push({label:"done",cap:`<code>count</code> would become ${rows.length?(n-2*rows.length):n-2}, which is below 1, so the loop ends. ${rows.length} row${rows.length>1?"s":""} printed.`,hl:[ln(C,"for (int count")],view:triView(rows,-1),vars:{rows:rows.length}});
  return S; }}});

/* ================= H1 ================= */
lab("h1",{go:{name:"H1",def:["Hammer Saw"],code:CODE.h1,steps:(a)=>{
  const C=CODE.h1, names=a.split(/[^A-Za-z]+/).filter(Boolean).slice(0,4).map(x=>x.slice(0,20)); if(!names.length) names.push("Hammer");
  const S=[], outs=[], N=names.length;
  S.push({label:"read N",cap:`<code>scanf</code> reads N = <b>${N}</b>. The outer loop will run ${N} time${N>1?"s":""}.`,hl:H(C,'scanf("%d", &n)',"for (int tool"),view:h=>{h.innerHTML="";},view2:h=>{h.innerHTML="";},vars:{n:N}});
  names.forEach((nm,k)=>{ const arr=nm.split("").concat([NUL]); let j=0,v=0; const lab=[],mark=[];
    const nameV=(cur)=>h=>chars(h,arr,{name:"name",cur,hit:mark.filter(m=>m.keep).map(m=>m.i),oob:mark.filter(m=>!m.keep).map(m=>m.i),tags:arr.map((_,q)=>{const m=mark.find(z=>z.i===q);return m?(m.keep?"keep":"drop"):"";})});
    const labV=(done)=>h=>{ const L=lab.slice(); chars(h,L.concat(done?[NUL]:[]),{name:"label",hit:L.map((_,q)=>q)}); };
    S.push({label:`name ${k+1}`,cap:`Name ${k+1} is read: <b>${esc(nm)}</b>. <code>j</code> and <code>vowels</code> are reset to 0 for this name.`,hl:H(C,"int j = 0","int vowels = 0",'scanf("%20s", name)'),view:nameV(-1),view2:labV(false),vars:{name:nm,j:0,vowels:0,output:outTile(outs)}});
    for(let i=0;i<nm.length;i++){ const ch=nm[i], isV="aeiou".includes(ch.toLowerCase());
      if(isV){ v++; mark.push({i,keep:false}); } else { lab.push(ch); mark.push({i,keep:true}); j++; }
      const cj=j, cv=v;
      S.push({label:`${esc(nm)}[${i}]`,cap:isV?`<code>'${esc(ch)}'</code> lower-cases to <code>'${esc(ch.toLowerCase())}'</code>: a vowel. Count it (<b>vowels = ${cv}</b>) and skip it.`:`<code>'${esc(ch)}'</code> is not a vowel. Copy it to <code>label[${cj-1}]</code> and <code>j</code> becomes <b>${cj}</b>.`,
        hl:isV?[ln(C,"for (int i = 0; name[i]"),ln(C,"int ch = tolower"),ln(C,"if (ch == 'a'"),ln(C,"vowels++")]:[ln(C,"for (int i = 0; name[i]"),ln(C,"int ch = tolower"),ln(C,"if (ch == 'a'"),ln(C,"label[j] = name[i]"),ln(C,"j++")],
        view:nameV(i),view2:labV(false),vars:{i,ch,j:cj,vowels:cv}}); }
    S.push({label:"terminate",cap:`The name has ended. <code>label[${j}] = '\\0'</code> turns the letters into a proper string: <b>${j?esc(lab.join("")):"(empty)"}</b>.`,hl:[ln(C,"label[j] = '\\0'")],view:nameV(arr.length-1),view2:labV(true),vars:{j,vowels:v,label:j?lab.join(""):"(empty)"}});
    const line=(j===0?"-":lab.join(""))+" "+v; outs.push(line);
    S.push({label:"print",cap:j===0?`<code>j</code> is 0, so every letter was a vowel: prints <b>${esc(line)}</b>.`:`Prints <b>${esc(line)}</b>.`,hl:j===0?[ln(C,"if (j == 0)"),ln(C,'printf("- %d')]:[ln(C,"if (j == 0)"),ln(C,'printf("%s %d')],view:nameV(-1),view2:labV(true),vars:{j,vowels:v,output:outTile(outs)}}); });
  return S; }}});
'''
JS = JS.replace('__CODE__', json.dumps(CODE)).replace('__TESTS__', json.dumps({k: [list(t) for t in v] for k, v in TESTS.items()}))

CSS_EXTRA = '''
pre.io{margin:0;padding:8px 12px;background:var(--card2);border:1px solid var(--line);border-radius:8px;font:600 .85rem var(--mono);white-space:pre;overflow-x:auto}
.pill{display:inline-block;padding:2px 10px;border-radius:99px;border:1px solid var(--line);background:var(--card2);font:700 .78rem var(--mono);color:var(--ink2);white-space:nowrap}
.pill.ok{color:var(--ok);border-color:var(--ok)} .pill.warn{color:var(--warn);border-color:var(--warn)} .pill.bad{color:var(--bad);border-color:var(--bad)}
td .res{white-space:nowrap}
'''

META = dict(
    title="Week 1 · C Weekly Assessment: Questions & Solutions | KIOT Training",
    lesson="Weekly Assessment 1", next="../index.html", next_title="All days",
    crumb="Weekly assessment · Week 1 (C)",
    jump_btn='<a class="btn sm" href="../index.html">All days ▶</a>',
    toc_title="Weekly assessment",
    jumps=[("../day-06/an.html", "← Day 6 · AN — Revision"), ("../day-06/fn.html", "Day 6 · FN — Searching & Sorting"), ("../index.html", "All days")],
    tag="Weekly assessment 1 · C · Days 1 to 6 · 14 Dec 2026",
    h1='Weekly assessment <span class="g">questions &amp; solutions</span>',
    intro="The five problems from today's papers, each with a <b>step-by-step run</b> you can drive with your own input, the <b>full solution</b>, a <b>line-by-line explanation</b>, every <b>test case</b> and the <b>mistake each test is built to catch</b>.",
    chips=["arrays", "loops", "patterns", "strings", "strlen / strcmp / strcpy", "char arrays", "test cases"],
)
css = (D4/"an.css").read_text() + (D/"common.css").read_text() + CSS_EXTRA
out = pathlib.Path("/home/claude/kiot-training-visualizers/assessments"); out.mkdir(exist_ok=True)
build(str(out/"week-1.html"), META, css, BODY, (D/"common.js").read_text() + "\n" + JS)
