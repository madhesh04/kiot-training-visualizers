from h8 import *
S = []

S.append(section("plan", 1, "Learning planner", "This afternoon you learn <b>three patterns</b> that turn slow nested loops into one pass: <b>two pointers</b>, <b>prefix sum</b> and <b>frequency counting</b>. Five topics; each has an animated visualizer, a problem ladder and a knowledge check. Tick a topic when you finish its check.", [
  '<div class="stage rv" data-planner></div>',
  '<div class="grid2 rv"><div class="callout"><b>The big idea</b>A beginner solves most array problems with a loop inside a loop: about <b>n × n</b> steps. These three patterns use one extra index, one extra array or one counter array to finish in about <b>n</b> steps.</div>'
  '<div class="callout ok"><b>Before you start</b>You need loops, 1D arrays and <code>Scanner</code> from this morning. Run each visualizer step by step and watch the pointers, the arrays and the counters change.</div></div>',
]))

# ------------------------------------------------------------------ two pointers: concept
S.append(section("twoptr", 2, "Two-pointer technique: concept and dry run", "A <b>pointer</b> here is just an <b>index variable</b> (<code>i</code>, <code>j</code>). With <b>two</b> of them walking over the same array, one pass can replace a nested loop.", [
  defs([("Pointer (index)", "An <code>int</code> that holds a position in the array: <code>a[i]</code>."),
        ("Opposite ends", "<code>i</code> starts at 0, <code>j</code> at <code>length - 1</code>. They move towards each other until they meet."),
        ("Slow / fast", "Both start on the left. <code>fast</code> scans every element; <code>slow</code> marks the end of the part already finished."),
        ("Dry run", "Executing the code by hand, writing down the values of the variables after each step.")]),
  real("shoes", "Checking two shoes of a row: you look at the leftmost and the rightmost together, then step inwards. You never compare every shoe with every other shoe."),
  table(["Pattern", "Pointers start", "Moves", "Typical problems"], [
    ["Opposite ends", "<code>i = 0</code>, <code>j = n - 1</code>", "Towards each other; stop when <code>i &gt;= j</code>", "Palindrome, reverse, pair with target sum (sorted), squares of a sorted array"],
    ["Slow / fast", "<code>slow = 0</code>, <code>fast = 1</code> (or 0)", "<code>fast</code> always moves; <code>slow</code> moves when something is kept", "Remove duplicates, move zeros, partition"],
  ]),
  jprog("Opposite ends: palindrome check", '''
int[] a = {1, 2, 3, 2, 1};
int i = 0, j = a.length - 1;
boolean pal = true;
while (i < j) {
    if (a[i] != a[j]) { pal = false; break; }
    i++;
    j--;
}
System.out.println(pal);''', [("2", "Two pointers: one at each end."), ("4", "Keep going while they have not met."), ("5", "A mismatch ends the search at once."), ("6–7", "Both pointers step inwards.")]),
  demo("tpconcept", "Dry run both patterns: choose the pattern and change the array"),
  table(["Nested loops", "Two pointers"], [
    ["Check every pair <code>(i, j)</code>", "Use order or symmetry to skip pairs that cannot work"],
    ["About n × n steps", "About n steps"],
    ["n = 100 000 → 10 billion steps", "n = 100 000 → 100 thousand steps"],
  ]),
  mistakes([
    ["<code>while (i &lt;= j)</code> in a palindrome check", "Compares the middle element with itself: harmless, but wasteful; in swaps it can cause confusion", "<code>while (i &lt; j)</code>"],
    ["Forgetting <code>i++</code> or <code>j--</code>", "Infinite loop", "Every path through the loop must move a pointer"],
    ["Using opposite-ends pair-sum on <b>unsorted</b> data", "Wrong answers: the sorted order is what justifies each move", "Sort first, or use another method"],
    ["Starting <code>j</code> at <code>a.length</code>", "<code>ArrayIndexOutOfBoundsException</code>", "<code>j = a.length - 1</code>"],
  ]),
  jpredict("What is the output?", "int[] a = {1, 2, 3, 2, 1};\nint i = 0, j = a.length - 1, steps = 0;\nwhile (i < j) {\n    steps++;\n    i++;\n    j--;\n}\nSystem.out.println(steps);", ["5", "2", "3", "1"], 1, "Positions (0,4) and (1,3) are visited. Then <code>i = 2</code>, <code>j = 2</code> and <code>2 &lt; 2</code> is false: 2 rounds."),
  kc("twoptr"),
]))

# ------------------------------------------------------------------ pairs / zeros / reverse
S.append(section("pairs", 3, "Pair with target sum, move zeros, reverse", "Three classic two-pointer problems. One uses <b>opposite ends</b> on sorted data, one uses <b>slow / fast</b>, one is the <b>swap</b> you already know, now seen as a two-pointer.", [
  '<h3><span class="lbl ex">Problem 1</span> Pair with a target sum (sorted array)</h3>',
  '<p>Find two numbers whose sum is <b>target</b>. Brute force tries all pairs. With a sorted array we use the <b>size of the sum</b> to decide which pointer moves.</p>',
  syntax("i = 0; j = n - 1;\nwhile (i < j) {\n    s = a[i] + a[j];\n    if (s == target)  → found\n    else if (s < target) i++;   // need bigger\n    else                 j--;   // need smaller\n}"),
  jprog("Pair with target sum", '''
int[] a = {2, 4, 7, 11, 15, 20};
int target = 18;
int i = 0, j = a.length - 1;
boolean found = false;
while (i < j) {
    int s = a[i] + a[j];
    if (s == target) {
        System.out.println(a[i] + " + " + a[j] + " = " + target);
        found = true;
        break;
    } else if (s < target)
        i++;
    else
        j--;
}
if (!found) System.out.println("No pair");''', [("3", "Smallest and largest numbers."), ("6", "Their sum decides the move."), ("12–13", "Sum too small → only a bigger left number can help."), ("14–15", "Sum too big → only a smaller right number can help.")]),
  demo("pairsum", "Pair sum: watch the pointers close in (try a target with no pair)", "Explore"),
  '<h3><span class="lbl ex">Problem 2</span> Move zeros to the end</h3>',
  '<p>Keep the order of the non-zero numbers. <code>pos</code> is the place where the next non-zero value belongs; <code>i</code> scans the array.</p>',
  jprog("Move zeros (slow / fast)", '''
int[] a = {0, 1, 0, 3, 12};
int pos = 0;
for (int i = 0; i < a.length; i++) {
    if (a[i] != 0) {
        int t = a[i]; a[i] = a[pos]; a[pos] = t;
        pos++;
    }
}
System.out.println(Arrays.toString(a));''', [("2", "<code>pos</code> = next slot for a non-zero value."), ("5", "Swap the non-zero into place; the zero moves back."), ("6", "The finished part grows by one.")]),
  demo("movezeros", "Move zeros: pos and i"),
  '<h3><span class="lbl ex">Problem 3</span> Reverse an array or a string</h3>',
  jprog("Reverse a word with two pointers", '''
char[] c = "KIOT".toCharArray();
int i = 0, j = c.length - 1;
while (i < j) {
    char t = c[i]; c[i] = c[j]; c[j] = t;
    i++;
    j--;
}
System.out.println(new String(c));''', [("1", "A <code>String</code> cannot be changed, so copy it into a <code>char[]</code>."), ("4", "Swap the two ends."), ("7", "<code>new String(c)</code> builds a String back.")]),
  demo("tprev", "Reverse an int array or a word", "Explore"),
  '<h3><span class="lbl ex">Problem ladder</span> Easy to hard: try before opening the solution</h3>',
  ladder([
    ("Read a sorted array and a target. Print the two numbers of a pair that adds up to the target, or `No pair`.", "Opposite ends", ["`i = 0`, `j = n - 1`.", "Sum too small → `i++`. Sum too big → `j--`.", "Stop when `i >= j`."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int k = 0; k < n; k++)\n    a[k] = sc.nextInt();\nint target = sc.nextInt();\nint i = 0, j = n - 1;\nboolean found = false;\nwhile (i < j) {\n    int s = a[i] + a[j];\n    if (s == target) {\n        System.out.println(a[i] + \" \" + a[j]);\n        found = true;\n        break;\n    } else if (s < target)\n        i++;\n    else\n        j--;\n}\nif (!found)\n    System.out.println(\"No pair\");", "6\n1 3 4 6 9 11\n10"),
    ("Move all zeros to the end, keeping the order of the other numbers. Print the array.", "Slow / fast with swap", ["`pos` = where the next non-zero goes.", "If `a[i] != 0`, swap `a[i]` and `a[pos]`, then `pos++`."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int k = 0; k < n; k++)\n    a[k] = sc.nextInt();\nint pos = 0;\nfor (int i = 0; i < n; i++)\n    if (a[i] != 0) {\n        int t = a[i];\n        a[i] = a[pos];\n        a[pos] = t;\n        pos++;\n    }\nSystem.out.println(Arrays.toString(a));", "7\n0 4 0 0 5 6 0"),
    ("Remove duplicates from a sorted array. Print the new length and the unique elements.", "Slow / fast", ["`slow` marks the last unique element.", "When `a[fast] != a[slow]`: `slow++`, then copy.", "Length = `slow + 1`."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int k = 0; k < n; k++)\n    a[k] = sc.nextInt();\nint slow = 0;\nfor (int fast = 1; fast < n; fast++)\n    if (a[fast] != a[slow])\n        a[++slow] = a[fast];\nSystem.out.println(slow + 1);\nSystem.out.println(Arrays.toString(Arrays.copyOf(a, slow + 1)));", "8\n1 1 2 2 2 3 4 4"),
    ("Check whether a word is a palindrome (ignore nothing: exact letters).", "Opposite ends on a String", ["Use `s.charAt(i)` and `s.charAt(j)`.", "No need to copy into an array for reading."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint i = 0, j = s.length() - 1;\nboolean pal = true;\nwhile (i < j) {\n    if (s.charAt(i) != s.charAt(j)) {\n        pal = false;\n        break;\n    }\n    i++;\n    j--;\n}\nSystem.out.println(pal ? \"Palindrome\" : \"Not palindrome\");", "level"),
    ("Given a sorted array that may contain negatives, print the squares in sorted order.", "Opposite ends, fill from the back", ["The largest square is at one of the two ends.", "Compare `abs(a[i])` and `abs(a[j])`; place the bigger square at the back of the result and move that pointer."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int k = 0; k < n; k++)\n    a[k] = sc.nextInt();\nint[] r = new int[n];\nint i = 0, j = n - 1;\nfor (int p = n - 1; p >= 0; p--) {\n    if (Math.abs(a[i]) > Math.abs(a[j]))\n        r[p] = a[i] * a[i++];\n    else\n        r[p] = a[j] * a[j--];\n}\nSystem.out.println(Arrays.toString(r));", "5\n-4 -1 0 3 10"),
  ]),
  mistakes([
    ["Pair-sum when the array is not sorted", "Pointer moves are not justified: pairs get skipped", "Sort first with <code>Arrays.sort(a)</code>"],
    ["Move zeros by shifting every element left for each zero", "Works, but O(n²)", "One pass with <code>pos</code>"],
    ["Trying <code>s[i] = ...</code> on a <code>String</code>", "Compile error: strings are immutable", "<code>char[] c = s.toCharArray();</code>"],
    ["Swapping without a temporary variable", "Both cells end with the same value", "<code>int t = a[i]; a[i] = a[j]; a[j] = t;</code>"],
  ]),
  jpredict("What is the output?", "int[] a = {1, 3, 4, 6, 9};\nint i = 0, j = a.length - 1, target = 12;\nwhile (i < j) {\n    int s = a[i] + a[j];\n    if (s == target) break;\n    if (s < target) i++;\n    else j--;\n}\nSystem.out.println(a[i] + \" \" + a[j]);", ["1 9", "3 9", "4 6", "6 9"], 1, "1 + 9 = 10 is small → <code>i++</code>. Then 3 + 9 = 12 → found."),
  kc("pairs"),
]))

# ------------------------------------------------------------------ prefix sum
S.append(section("prefix", 4, "Prefix sum: range sum queries and equilibrium index", "When you must answer <b>many</b> questions like \"what is the sum from index <code>l</code> to <code>r</code>?\", add up the array <b>once</b> and keep the running totals. Every question then needs <b>one subtraction</b>.", [
  defs([("Prefix sum", "<code>pre[k]</code> = sum of the first <code>k</code> elements."),
        ("Range sum", "The sum of <code>a[l..r]</code>, both ends included."),
        ("Equilibrium index", "An index where the sum on its left equals the sum on its right.")]),
  real("odometer", "A car's odometer: to know how far you drove between two points, you do not re-drive the road. You subtract the first reading from the second."),
  syntax("int[] pre = new int[n + 1];           // pre[0] = 0\nfor (int i = 0; i < n; i++)\n    pre[i + 1] = pre[i] + a[i];\n\nsum of a[l..r]  =  pre[r + 1] - pre[l]"),
  jprog("Build and query a prefix array", '''
int[] a = {3, 1, 4, 1, 5, 9, 2, 6};
int[] pre = new int[a.length + 1];
for (int i = 0; i < a.length; i++)
    pre[i + 1] = pre[i] + a[i];
System.out.println(Arrays.toString(pre));
int l = 2, r = 5;
System.out.println(pre[r + 1] - pre[l]);''', [("2", "One extra cell so that <code>pre[0] = 0</code>."), ("4", "Running total: previous total + new element."), ("7", "Range sum in O(1): 4 + 1 + 5 + 9 = 19.")]),
  demo("prefix", "Build the prefix array, then answer a range query (change l and r)", "Explore"),
  table(["", "Loop every time", "Prefix sum"], [
    ["One query", "O(n)", "O(1)"],
    ["q queries", "O(n × q)", "O(n + q)"],
    ["Extra memory", "None", "One array of n + 1 numbers"],
    ["Worth it when", "Only one or two queries", "Many queries on the same array"],
  ]),
  '<h3><span class="lbl ex">Equilibrium index</span> left sum = right sum</h3>',
  '<p>For index <code>i</code>: <code>right = total − left − a[i]</code>. Keep a running <code>left</code> total and you do not even need the full prefix array.</p>',
  jprog("Equilibrium index", '''
int[] a = {1, 7, 3, 6, 5, 6};
int total = 0;
for (int x : a) total += x;
int left = 0, ans = -1;
for (int i = 0; i < a.length; i++) {
    int right = total - left - a[i];
    if (left == right) { ans = i; break; }
    left += a[i];
}
System.out.println(ans);''', [("2–3", "Total of all elements, once."), ("6", "Everything that is neither on the left nor the element itself is on the right."), ("8", "Move the pivot: this element now belongs to the left side.")]),
  demo("equil", "Equilibrium index: left, pivot and right", "Explore"),
  '<h3><span class="lbl ex">Problem ladder</span> Easy to hard: try before opening the solution</h3>',
  ladder([
    ("Print the running total after each element (the prefix sums, without the leading 0).", "Build the prefix array", ["Each total = previous total + current element.", "Print as you go, or store in an array."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint sum = 0;\nfor (int i = 0; i < n; i++) {\n    sum += sc.nextInt();\n    System.out.print(sum + \" \");\n}", "5\n2 5 1 4 3"),
    ("Answer q range-sum queries on an array (0-based, inclusive).", "pre[r+1] - pre[l]", ["Build `pre` once.", "Each query is one subtraction."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] pre = new int[n + 1];\nfor (int i = 0; i < n; i++)\n    pre[i + 1] = pre[i] + sc.nextInt();\nint q = sc.nextInt();\nwhile (q-- > 0) {\n    int l = sc.nextInt(), r = sc.nextInt();\n    System.out.println(pre[r + 1] - pre[l]);\n}", "6\n3 1 4 1 5 9\n3\n0 2\n1 4\n0 5"),
    ("Count the **even** numbers in a range, for many queries (prefix of counts).", "Prefix on a 0/1 flag", ["`pre[i + 1] = pre[i] + (a[i] % 2 == 0 ? 1 : 0)`.", "Same subtraction formula."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] pre = new int[n + 1];\nfor (int i = 0; i < n; i++) {\n    int x = sc.nextInt();\n    pre[i + 1] = pre[i] + (x % 2 == 0 ? 1 : 0);\n}\nint q = sc.nextInt();\nwhile (q-- > 0) {\n    int l = sc.nextInt(), r = sc.nextInt();\n    System.out.println(pre[r + 1] - pre[l]);\n}", "6\n1 2 3 4 6 7\n2\n0 5\n2 4"),
    ("Print the first equilibrium index, or -1.", "total − left − a[i]", ["Compute the total first.", "Keep `left` running; compute `right` each round."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nint total = 0;\nfor (int i = 0; i < n; i++) {\n    a[i] = sc.nextInt();\n    total += a[i];\n}\nint left = 0, ans = -1;\nfor (int i = 0; i < n; i++) {\n    int right = total - left - a[i];\n    if (left == right) {\n        ans = i;\n        break;\n    }\n    left += a[i];\n}\nSystem.out.println(ans);", "7\n-7 1 5 2 -4 3 0"),
    ("Find the maximum sum of **k consecutive** elements.", "Prefix sum (or sliding window)", ["Every window of size k is `pre[i + k] - pre[i]`.", "Try i from 0 to n - k and keep the maximum."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] pre = new int[n + 1];\nfor (int i = 0; i < n; i++)\n    pre[i + 1] = pre[i] + sc.nextInt();\nint k = sc.nextInt();\nint best = Integer.MIN_VALUE;\nfor (int i = 0; i + k <= n; i++)\n    best = Math.max(best, pre[i + k] - pre[i]);\nSystem.out.println(best);", "8\n2 1 5 1 3 2 9 1\n3"),
  ]),
  mistakes([
    ["<code>new int[n]</code> for the prefix array", "<code>pre[r + 1]</code> goes out of bounds for <code>r = n - 1</code>", "<code>new int[n + 1]</code>"],
    ["<code>pre[r] - pre[l]</code>", "Leaves out <code>a[r]</code>", "<code>pre[r + 1] - pre[l]</code>"],
    ["Looping from <code>l</code> to <code>r</code> for every query", "Works but O(n) each time: too slow for big inputs", "Build <code>pre</code> once"],
    ["Counting <code>a[i]</code> on both sides of the equilibrium", "Wrong balance", "<code>right = total - left - a[i]</code>"],
  ]),
  jpredict("What is the output?", "int[] a = {3, 1, 4, 1, 5};\nint[] pre = new int[6];\nfor (int i = 0; i < 5; i++)\n    pre[i + 1] = pre[i] + a[i];\nSystem.out.println(pre[4] - pre[1]);", ["9", "6", "8", "5"], 1, "<code>pre[4] - pre[1]</code> is the sum of <code>a[1..3]</code> = 1 + 4 + 1 = 6."),
  kc("prefix"),
]))

# ------------------------------------------------------------------ frequency
S.append(section("freq", 5, "Frequency counting: count arrays", "To count how many times each value occurs, make an array of <b>counters</b>. The <b>value itself becomes the index</b>, so there is no searching at all.", [
  defs([("Frequency", "How many times a value occurs."),
        ("Counter array", "<code>cnt[x]</code> holds the number of times <code>x</code> was seen."),
        ("<code>ch - 'a'</code>", "Turns a lowercase letter into 0..25: 'a' → 0, 'b' → 1, …, 'z' → 25.")]),
  real("tally", "A tally sheet at an election booth: one box per candidate. Each ballot adds one mark in its box. At the end every count is ready."),
  syntax("int[] cnt = new int[10];          // digits 0..9\nfor (int x : a) cnt[x]++;\n\nint[] cnt = new int[26];          // letters a..z\nfor (char ch : s.toCharArray()) cnt[ch - 'a']++;"),
  jprog("Frequency of digits and of letters", '''
int[] a = {3, 1, 3, 2, 1, 3, 9};
int[] cnt = new int[10];
for (int x : a)
    cnt[x]++;
for (int d = 0; d < 10; d++)
    if (cnt[d] > 0)
        System.out.println(d + " -> " + cnt[d]);
String s = "banana";
int[] f = new int[26];
for (char ch : s.toCharArray())
    f[ch - 'a']++;
System.out.println(f['a' - 'a'] + " " + f['n' - 'a']);''', [("2", "Ten counters, one per digit."), ("4", "The value 3 increases <code>cnt[3]</code>: no search."), ("5–7", "Print only digits that occurred."), ("11", "Letters map to indexes with <code>ch - 'a'</code>.")]),
  demo("freq", "Counting digits and letters: watch the counters grow", "Explore"),
  table(["Method", "Time", "When"], [
    ["Nested loop (count each value by scanning)", "O(n²)", "Never for big data"],
    ["Sort, then count equal neighbours", "O(n log n)", "Values can be anything"],
    ["Counter array", "<b>O(n)</b>", "Values are small, non-negative (digits, letters, marks 0–100)"],
  ]),
  '<h3><span class="lbl ex">Problem ladder</span> Easy to hard: try before opening the solution</h3>',
  ladder([
    ("Read n digits (0–9). Print each digit that appears and how many times.", "cnt[10]", ["Size 10.", "Print only counters above 0."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] cnt = new int[10];\nfor (int i = 0; i < n; i++)\n    cnt[sc.nextInt()]++;\nfor (int d = 0; d < 10; d++)\n    if (cnt[d] > 0)\n        System.out.println(d + \" -> \" + cnt[d]);", "8\n4 2 4 4 7 2 0 7"),
    ("Print the most frequent letter of a lowercase word (smaller letter on a tie).", "cnt[26] and a scan", ["Count first.", "Scan with `>` (not `>=`) to keep the smaller letter on ties."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint[] cnt = new int[26];\nfor (char ch : s.toCharArray())\n    cnt[ch - 'a']++;\nint best = 0;\nfor (int k = 1; k < 26; k++)\n    if (cnt[k] > cnt[best])\n        best = k;\nSystem.out.println((char) ('a' + best));", "banana"),
    ("Print the first character that does not repeat, or `None`.", "Count, then scan the word again", ["Pass 1: count.", "Pass 2: first character with count 1 (the word keeps the order)."], "Scanner sc = new Scanner(System.in);\nString s = sc.next();\nint[] cnt = new int[26];\nfor (char ch : s.toCharArray())\n    cnt[ch - 'a']++;\nchar ans = '-';\nfor (char ch : s.toCharArray())\n    if (cnt[ch - 'a'] == 1) {\n        ans = ch;\n        break;\n    }\nSystem.out.println(ans == '-' ? \"None\" : String.valueOf(ans));", "swiss"),
    ("Two lowercase words: print `Anagram` or `Not anagram`.", "+1 for one word, -1 for the other", ["Anagram = same letters, same counts.", "All 26 counters must end at 0."], "Scanner sc = new Scanner(System.in);\nString a = sc.next(), b = sc.next();\nint[] cnt = new int[26];\nfor (char ch : a.toCharArray())\n    cnt[ch - 'a']++;\nfor (char ch : b.toCharArray())\n    cnt[ch - 'a']--;\nboolean ok = true;\nfor (int c : cnt)\n    if (c != 0)\n        ok = false;\nSystem.out.println(ok ? \"Anagram\" : \"Not anagram\");", "listen silent"),
    ("n numbers from 1 to n-1 contain exactly one repeated value. Print it.", "Counter array finds it in one pass", ["`cnt` of size n.", "The first value whose counter becomes 2 is the duplicate."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] cnt = new int[n];\nint dup = -1;\nfor (int i = 0; i < n; i++) {\n    int x = sc.nextInt();\n    if (++cnt[x] == 2 && dup == -1)\n        dup = x;\n}\nSystem.out.println(dup);", "6\n3 1 4 2 4 5"),
  ]),
  mistakes([
    ["<code>cnt[ch]++</code> without <code>- 'a'</code>", "<code>ch</code> is 97..122: index out of bounds for size 26", "<code>cnt[ch - 'a']++</code>"],
    ["<code>new int[9]</code> for digits 0–9", "Digit 9 is out of bounds", "Size 10"],
    ["Counter array for values like 1 000 000 000 or negatives", "Needs a giant array or a negative index", "Sort, or use <code>HashMap</code> (later)"],
    ["Forgetting that counters start at 0 only for a <b>new</b> array", "Old counts leak into the next test", "Create a fresh array each time"],
  ]),
  jpredict("What is the output?", "String s = \"hello\";\nint[] cnt = new int[26];\nfor (char ch : s.toCharArray())\n    cnt[ch - 'a']++;\nSystem.out.println(cnt['l' - 'a'] + \" \" + cnt['o' - 'a']);", ["1 1", "2 1", "2 2", "1 2"], 1, "'l' appears twice and 'o' once."),
  kc("freq"),
]))

# ------------------------------------------------------------------ choose
S.append(section("choose", 6, "Choosing the technique", "Seeing the pattern is the real skill. Read the problem, look for the <b>clue words</b>, and pick the tool before you write a single loop.", [
  table(["Clue in the problem", "Technique", "Time"], [
    ["Sorted array; a pair or triple with a given sum", "Two pointers, opposite ends", "O(n)"],
    ["Palindrome; reverse; compare both ends", "Two pointers, opposite ends", "O(n)"],
    ["Remove duplicates or zeros in place; keep order", "Two pointers, slow / fast", "O(n)"],
    ["Many sums over ranges <code>l..r</code>; left sum = right sum", "Prefix sum", "O(n) build, O(1) query"],
    ["How many times? Most frequent? Anagram? Duplicate?", "Frequency (counter array)", "O(n)"],
    ["Values are huge or negative and you need counts", "Sort first, or HashMap (later)", "O(n log n)"],
  ]),
  '<div class="grid2 rv"><div class="callout"><b>Before you code</b><br>1. What is being asked: a pair, a range, a count?<br>2. Is the data sorted, or small in range?<br>3. How many queries? One or many?<br>4. Write the brute force first, then ask what it repeats.</div>'
  '<div class="callout ok"><b>Complexity cheat sheet (n = 100 000)</b><br>O(n) ≈ 100 thousand steps<br>O(n log n) ≈ 1.7 million steps<br>O(n²) ≈ 10 <b>billion</b> steps</div></div>',
  jpredict("How many times does <code>count++</code> run?", "int[] a = {2, 7, 11, 15};\nint count = 0;\nfor (int i = 0; i < a.length; i++)\n    for (int j = i + 1; j < a.length; j++)\n        count++;\nSystem.out.println(count);", ["4", "6", "8", "16"], 1, "All pairs: n(n−1)/2 = 4 × 3 / 2 = 6. A two-pointer scan needs at most 3 checks here."),
  jpredict("What is the output?", "int[] a = {1, 2, 3, 4};\nint steps = 0, i = 0, j = a.length - 1;\nwhile (i < j) {\n    steps++;\n    if (a[i] + a[j] < 10) i++;\n    else j--;\n}\nSystem.out.println(steps);", ["2", "3", "4", "6"], 1, "Every sum is below 10, so <code>i</code> moves each round: (0,3), (1,3), (2,3). 3 rounds."),
  mistakes([
    ["Using prefix sum for a single query", "More code and memory than a loop", "Loop once; use prefix for many queries"],
    ["Using two pointers on unsorted data for pair sum", "Wrong answers", "Sort first or use another method"],
    ["Using a counter array for negative numbers", "Negative index exception", "Shift values or use another structure"],
  ]),
  kc("choose"),
]))

HERO = '''<div class="hero rv">
  <div class="tag">Day 08 · Afternoon · 1:15 PM – 4:30 PM · Java Arrays</div>
  <h1>Array problem solving — <span class="g">Two Pointers, Prefix Sum &amp; Frequency</span></h1>
  <p>Three patterns that replace slow nested loops with <b>one pass</b>. <b>Two pointers</b>: concept and dry run, pair with target sum, move zeros, reverse. <b>Prefix sum</b>: range sum queries and equilibrium index. <b>Frequency counting</b>: count arrays for digits and letters. Every topic has a step-by-step visualizer, a problem ladder and a knowledge check.</p>
  <div class="chips"><span class="chip">two pointers</span><span class="chip">pair with target sum</span><span class="chip">move zeros</span><span class="chip">reverse</span><span class="chip">prefix sum</span><span class="chip">range queries</span><span class="chip">equilibrium index</span><span class="chip">count arrays</span><span class="chip">choosing the technique</span></div>
</div>
'''
MAIN = HERO + "\n".join(S)
TOC = [("plan", "Learning planner"), ("twoptr", "Two pointers: concept"), ("pairs", "Pair sum · zeros · reverse"), ("prefix", "Prefix sum"), ("freq", "Frequency counting"), ("choose", "Choosing the technique")]
