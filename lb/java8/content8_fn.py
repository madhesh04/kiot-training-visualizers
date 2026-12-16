from h8 import *
S = []

S.append(section("plan", 1, "Learning planner", "Today is <b>Arrays in Java</b>. Seven topics in two parts: <b>Part 1</b> covers 1D arrays; <b>Part 2</b> adds the <b>Arrays</b> class, 2D arrays and jagged arrays. Each topic has an animated visualizer and a knowledge check. Tick a topic when you finish its check.", [
  '<div class="stage rv" data-planner></div>',
  '<div class="grid2 rv"><div class="callout"><b>How to use each topic</b>Read the idea, run the visualizer step by step (▶ Play, ⏸ Pause, ◀ Previous, Next Step ▶, ⏮ Reset), change the inputs, predict the output, then take the knowledge check.</div>'
  '<div class="callout ok"><b>You already know C arrays</b>The ideas (index from 0, loops over cells) are the same. Watch the <b>"Java vs C"</b> notes: Java checks bounds, knows <code>length</code>, and puts arrays on the heap.</div></div>',
]))

# ------------------------------------------------------------------ 1D: declare
S.append(section("decl", 2, "Declaring, creating and initialising arrays", "An <b>array</b> stores many values of the <b>same type</b> under one name, in numbered cells. You do three things: <b>declare</b> a reference, <b>create</b> the array, <b>initialise</b> the cells.", [
  defs([("Array", "A fixed-size collection of elements of one type, stored one after another."),
        ("Element", "One value stored in the array."),
        ("Index", "The position of an element. The first index is <b>0</b>, the last is <code>length - 1</code>."),
        ("length", "A field that holds the number of cells: <code>a.length</code> (no brackets)."),
        ("Reference", "The variable <code>a</code> stores the <b>address</b> of the array object on the heap, not the cells themselves.")]),
  real("lockers", "A row of numbered lockers: all the same size, numbered from 0, and the number of lockers is fixed when the row is built."),
  syntax("// 1. declare   2. create   3. initialise\ntype[] name;                         // declare\nname = new type[size];               // create (cells get default values)\nname[index] = value;                 // initialise one cell\n\ntype[] name = new type[size];        // declare + create\ntype[] name = {v1, v2, v3};          // declare + create + initialise"),
  table(["", "C", "Java"], [
    ["Declare", "<code>int a[5];</code>", "<code>int[] a = new int[5];</code>"],
    ["Size", "Constant (or VLA)", "Any int expression, fixed after creation"],
    ["Length", "You must remember it", "<code>a.length</code>"],
    ["Default values", "Garbage (local arrays)", "<code>0</code> / <code>false</code> / <code>null</code>"],
    ["Bad index", "Undefined behaviour", "<code>ArrayIndexOutOfBoundsException</code>"],
    ["Where stored", "Stack (local)", "Heap; the variable holds a reference"],
  ]),
  jprog("Three ways to create an array", '''
int[] marks = new int[3];            // 0 0 0
marks[0] = 70;
marks[1] = 85;
int[] days = {31, 28, 31, 30};       // size 4
String[] names = {"Asha", "Ravi"};   // works for any type
System.out.println(marks[0] + " " + marks[2]);
System.out.println(days.length);
System.out.println(names[1]);''', [("1", "Creates 3 cells. Every cell starts at <code>0</code>."), ("2–3", "Assign by index. <code>marks[2]</code> is never assigned, so it stays 0."), ("4", "Initialiser list: Java counts the values for you."), ("5", "Arrays work for any type, including <code>String</code>."), ("6–8", "Index reads and <code>length</code>.")]),
  demo("declare", "Declare → create → initialise: stack and heap"),
  demo("idx", "Valid and invalid indexes (try 5, -1, 8)", "Explore"),
  demo("oob", "The classic off-by-one mistake"),
  mistakes([
    ["<code>int a[5] = {1,2,3};</code> style from C: <code>int[] a = new int[3]{1,2,3};</code>", "Compile error: cannot give both a size and values", "Either <code>new int[3]</code> or <code>{1, 2, 3}</code>"],
    ["<code>for (i = 0; i &lt;= a.length; i++)</code>", "<code>ArrayIndexOutOfBoundsException</code> on the last round", "<code>i &lt; a.length</code>"],
    ["<code>a.length()</code> with brackets", "Compile error: <code>length</code> is a field of arrays (a method for <code>String</code>)", "<code>a.length</code>"],
    ["Using the array before <code>new</code>", "<code>NullPointerException</code> or compile error", "Create it first: <code>a = new int[n];</code>"],
    ["Expecting to grow the array", "Array size is fixed forever", "Create a new, bigger array and copy"],
  ]),
  jpredict("What is the output?", "int[] a = new int[3];\na[1] = 7;\nSystem.out.println(a[0] + \" \" + a[1] + \" \" + a[2]);", ["7 7 7", "0 7 0", "null 7 null", "Compile error"], 1, "Only <code>a[1]</code> was assigned; the other cells keep the default <code>0</code>."),
  kc("decl"),
]))

# ------------------------------------------------------------------ 1D: read & print
S.append(section("io", 3, "Reading input and printing arrays", "Most programs <b>read</b> the values into an array with a loop and then <b>print</b> them with another loop. The size comes from the first number the user types.", [
  syntax("Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();            // size first\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();        // read\nfor (int i = 0; i < n; i++)\n    System.out.print(a[i] + \" \");   // print"),
  jprog("Read n numbers and print them", '''
Scanner sc = new Scanner(System.in);
int n = sc.nextInt();
int[] a = new int[n];
for (int i = 0; i < n; i++)
    a[i] = sc.nextInt();
for (int i = 0; i < n; i++)
    System.out.print(a[i] + " ");''', [("2", "First token = how many numbers follow."), ("3", "Create the array with exactly that size."), ("4–5", "Loop <code>n</code> times; each round reads one number into <code>a[i]</code>."), ("6–7", "Second loop prints each element followed by a space.")], stdin="5\n10 20 30 40 50"),
  demo("arrio", "Reading with Scanner, then printing: follow the input"),
  table(["Goal", "Code", "Output for {3, 8, 1}"], [
    ["One line, spaces", "<code>for (...) System.out.print(a[i] + \" \");</code>", "<code>3 8 1</code>"],
    ["One element per line", "<code>for (...) System.out.println(a[i]);</code>", "3 ⏎ 8 ⏎ 1"],
    ["Quick debug view", "<code>System.out.println(Arrays.toString(a));</code>", "<code>[3, 8, 1]</code>"],
    ["Wrong", "<code>System.out.println(a);</code>", "<code>[I@1b6d3586</code> (an address)"],
  ]),
  mistakes([
    ["Reading <code>n</code> numbers but creating <code>new int[n - 1]</code>", "Exception on the last read", "Size = n"],
    ["Creating the array <b>before</b> reading <code>n</code>", "Size is unknown or wrong", "Read n first, then <code>new int[n]</code>"],
    ["<code>System.out.println(a[i] + \" \")</code> in the loop", "Every number on its own line", "Use <code>print</code> for one line"],
    ["Printing <code>a</code> directly", "Address instead of values", "A loop or <code>Arrays.toString(a)</code>"],
  ]),
  jpredict("What is the output?", "int[] a = {1, 2, 3, 4};\nfor (int i = a.length - 1; i >= 0; i--)\n    System.out.print(a[i] + \" \");", ["1 2 3 4", "4 3 2 1", "4 3 2 1 0", "Exception"], 1, "The loop starts at the last index and counts down, so the array prints backwards."),
  kc("io"),
]))

# ------------------------------------------------------------------ foreach
S.append(section("foreach", 4, "Enhanced for loop", "The <b>enhanced for loop</b> (for-each) visits every element, front to back, <b>without an index</b>. Shorter and safer than the classic loop, but it only <b>reads</b>.", [
  syntax("for (type variable : array) {\n    // variable holds a COPY of the current element\n}"),
  jprog("Sum with for-each", '''
int[] a = {4, 7, 1, 8};
int sum = 0;
for (int x : a)
    sum += x;
System.out.println(sum);''', [("3", "Read it as: <i>for each int x in a</i>."), ("4", "<code>x</code> is 4, then 7, then 1, then 8."), ("5", "20.")]),
  demo("foreach", "for-each: it reads, but it cannot change the array"),
  table(["Use for-each when…", "Use the classic <code>for</code> when…"], [
    ["You only <b>read</b> every element (sum, print, count, max)", "You need the <b>index</b> (position, neighbours <code>a[i+1]</code>)"],
    ["You want no off-by-one risk", "You must <b>change</b> elements (<code>a[i] = …</code>, fill, reverse)"],
    ["You go front to back over the whole array", "You go backwards, skip elements, or loop a part only"],
  ]),
  mistakes([
    ["<code>for (int x : a) x = x * 2;</code>", "Array unchanged: <code>x</code> is a copy", "<code>for (int i...) a[i] = a[i] * 2;</code>"],
    ["Wanting the position inside for-each", "There is no index variable", "Use the classic <code>for</code>"],
    ["<code>for (int x : a.length)</code>", "Compile error: <code>length</code> is a number, not an array", "<code>for (int x : a)</code>"],
  ]),
  jpredict("What is the output?", "int[] a = {1, 2, 3};\nfor (int x : a)\n    x = x * 10;\nSystem.out.println(a[0] + a[1] + a[2]);", ["60", "6", "10", "Compile error"], 1, "<code>x</code> is a copy. The array is still <code>{1, 2, 3}</code> and the sum is 6."),
  kc("foreach"),
]))

# ------------------------------------------------------------------ practice
S.append(section("practice", 5, "Practice: max, min, sum and reverse", "Four patterns you will use again and again. Each one is one <b>pass</b> over the array. Run each in the visualizer, then write it yourself.", [
  demo("arrprac", "Pick a task and step through it"),
  jprog("Max and min in one pass", '''
int[] a = {4, 9, -2, 7, 5};
int max = a[0], min = a[0];
for (int i = 1; i < a.length; i++) {
    if (a[i] > max) max = a[i];
    if (a[i] < min) min = a[i];
}
System.out.println("Max = " + max + ", Min = " + min);''', [("2", "Start both from the <b>first element</b> (not 0)."), ("3", "Loop from index <b>1</b>; element 0 is already counted."), ("4–5", "Replace when a better value is found.")]),
  jprog("Sum and average", '''
int[] a = {4, 9, -2, 7, 5};
int sum = 0;
for (int x : a)
    sum += x;
double avg = (double) sum / a.length;
System.out.println("Sum = " + sum + ", Average = " + avg);''', [("2", "Accumulator starts at 0."), ("5", "Cast <b>before</b> dividing, otherwise <code>int / int</code> drops the decimals.")]),
  jprog("Reverse in place", '''
int[] a = {1, 2, 3, 4, 5};
for (int i = 0, j = a.length - 1; i < j; i++, j--) {
    int t = a[i];
    a[i] = a[j];
    a[j] = t;
}
System.out.println(Arrays.toString(a));''', [("2", "Two indexes: <code>i</code> from the left, <code>j</code> from the right. Stop when they meet."), ("3–5", "Swap using a temporary variable.")]),
  '<h3><span class="lbl ex">Problem ladder</span> Easy to hard: try before opening the solution</h3>',
  ladder([
    ("Print the sum of the elements of an array.", "Accumulator", ["Start `sum` at 0.", "Add each element in a loop.", "Test with one element and with negatives."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint sum = 0;\nfor (int i = 0; i < n; i++)\n    sum += sc.nextInt();\nSystem.out.println(sum);", "4\n5 10 -3 8"),
    ("Print the largest element and the index where it first occurs.", "Track value and position", ["Keep `maxIdx`, not just `max`.", "Update only when the new value is **strictly** greater (first occurrence).", "Compare `a[i]` with `a[maxIdx]`."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nint maxIdx = 0;\nfor (int i = 1; i < n; i++)\n    if (a[i] > a[maxIdx])\n        maxIdx = i;\nSystem.out.println(a[maxIdx] + \" at index \" + maxIdx);", "6\n3 9 2 9 5 1"),
    ("Count how many elements are greater than the average.", "Two passes", ["Pass 1: total and average (as a `double`).", "Pass 2: count elements above it."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nint sum = 0;\nfor (int i = 0; i < n; i++) {\n    a[i] = sc.nextInt();\n    sum += a[i];\n}\ndouble avg = (double) sum / n;\nint count = 0;\nfor (int x : a)\n    if (x > avg)\n        count++;\nSystem.out.println(count);", "5\n2 4 6 8 10"),
    ("Find the second largest element (distinct values).", "Two trackers", ["Keep `first` and `second`.", "If `x > first`: second = first, first = x.", "Else if `x > second && x != first`: second = x."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint first = Integer.MIN_VALUE, second = Integer.MIN_VALUE;\nfor (int i = 0; i < n; i++) {\n    int x = sc.nextInt();\n    if (x > first) {\n        second = first;\n        first = x;\n    } else if (x > second && x != first)\n        second = x;\n}\nSystem.out.println(second);", "6\n12 35 1 10 34 1"),
    ("Check whether the array is a palindrome (reads the same both ways).", "Two indexes from the ends", ["Compare `a[i]` with `a[n - 1 - i]` for the first half.", "Stop at the first mismatch.", "Use a boolean flag."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nboolean pal = true;\nfor (int i = 0; i < n / 2; i++)\n    if (a[i] != a[n - 1 - i]) {\n        pal = false;\n        break;\n    }\nSystem.out.println(pal ? \"Palindrome\" : \"Not palindrome\");", "5\n1 2 3 2 1"),
    ("Rotate the array to the right by one position.", "Save the last, shift, place", ["Save `last = a[n-1]`.", "Shift from the right: `a[i] = a[i-1]` for i from n-1 down to 1.", "Put `last` in `a[0]`."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nint last = a[n - 1];\nfor (int i = n - 1; i > 0; i--)\n    a[i] = a[i - 1];\na[0] = last;\nSystem.out.println(Arrays.toString(a));", "5\n1 2 3 4 5"),
  ]),
  mistakes([
    ["<code>int max = 0;</code> for all-negative data", "Wrong answer 0", "<code>int max = a[0];</code>"],
    ["Looping <code>i</code> from 0 and comparing <code>a[i]</code> with <code>a[i+1]</code>", "Exception on the last round", "Stop at <code>i &lt; a.length - 1</code>"],
    ["Reversing with <code>i &lt; a.length</code>", "Array reversed twice: unchanged", "Loop only while <code>i &lt; j</code>"],
    ["<code>sum / a.length</code> with ints", "Decimal part lost", "<code>(double) sum / a.length</code>"],
  ]),
  jpredict("What is the output?", "int[] a = {5, -2, 9, -7};\nint min = a[0];\nfor (int i = 1; i < a.length; i++)\n    if (a[i] < min) min = a[i];\nSystem.out.println(min);", ["-2", "-7", "5", "9"], 1, "<code>min</code> moves from 5 to -2 to -7."),
  kc("practice"),
]))

# ------------------------------------------------------------------ Part 2: Arrays class
S.append(section("arrays", 6, "The Arrays class: sort, fill, toString", "<b>Part 2.</b> <code>java.util.Arrays</code> has ready-made methods for the jobs you would otherwise code by hand. They are <code>static</code>, so you call them as <code>Arrays.name(...)</code>.", [
  syntax("import java.util.Arrays;      // or: import java.util.*;"),
  table(["Method", "What it does", "Returns", "Example"], [
    ["<code>Arrays.sort(a)</code>", "Sorts <b>in place</b>, ascending", "nothing", "<code>{9,3,7}</code> → <code>{3,7,9}</code>"],
    ["<code>Arrays.fill(a, v)</code>", "Puts <code>v</code> in every cell", "nothing", "<code>fill(a, 5)</code>"],
    ["<code>Arrays.toString(a)</code>", "Readable text of the contents", "<code>String</code>", "<code>\"[3, 7, 9]\"</code>"],
    ["<code>Arrays.copyOf(a, len)</code>", "New array of length <code>len</code> (cut or padded with 0)", "new array", "<code>copyOf(a, 5)</code>"],
    ["<code>Arrays.equals(a, b)</code>", "Same length and same elements?", "<code>boolean</code>", "<code>true</code>"],
    ["<code>Arrays.binarySearch(a, k)</code>", "Fast search in a <b>sorted</b> array", "index, or negative if absent", "<code>binarySearch(a, 7)</code>"],
  ]),
  jprog("Sort, fill and print", '''
int[] a = {9, 3, 7, 1, 5};
Arrays.sort(a);
System.out.println(Arrays.toString(a));
int[] b = new int[4];
Arrays.fill(b, -1);
System.out.println(Arrays.toString(b));
System.out.println(a);          // not useful!''', [("2", "Sorts the <b>same</b> array ascending."), ("3", "<code>Arrays.toString</code> returns the text, <code>println</code> shows it."), ("5", "Every cell becomes -1."), ("7", "Printing the array object itself shows an address, not the values (the number varies).")]) .replace("[I@", "[I@"),
  demo("arrcls", "Try each Arrays method on your own data"),
  jprog("Copy and compare", '''
int[] a = {1, 2, 3};
int[] b = a;                    // same array, two names
int[] c = Arrays.copyOf(a, 3);  // a real copy
b[0] = 99;
System.out.println(a[0]);
System.out.println(c[0]);
System.out.println(a == c);
System.out.println(Arrays.equals(a, c));''', [("2", "<code>b = a</code> copies only the <b>reference</b>."), ("3", "<code>copyOf</code> builds a new array."), ("4", "Changing through <code>b</code> changes <code>a</code> too."), ("7", "<code>==</code> compares references."), ("8", "<code>equals</code> compares contents (99 ≠ 1 now).")]),
  mistakes([
    ["<code>a = Arrays.sort(a);</code>", "Compile error: sort returns nothing", "<code>Arrays.sort(a);</code>"],
    ["<code>System.out.println(a);</code>", "Prints <code>[I@…</code>", "<code>Arrays.toString(a)</code>"],
    ["<code>a == b</code> to compare contents", "Compares addresses", "<code>Arrays.equals(a, b)</code>"],
    ["<code>binarySearch</code> on an unsorted array", "Unpredictable result", "<code>Arrays.sort(a)</code> first"],
    ["Forgetting the import", "Compile error: cannot find symbol <code>Arrays</code>", "<code>import java.util.Arrays;</code>"],
  ]),
  jpredict("What is the output?", "int[] a = {4, 1, 3};\nArrays.sort(a);\nSystem.out.println(a[0] + \" \" + a[2]);", ["4 3", "1 4", "1 3", "3 4"], 1, "Sorted: <code>{1, 3, 4}</code>."),
  kc("arrays"),
]))

# ------------------------------------------------------------------ 2D
S.append(section("twod", 7, "2D arrays: input and printing", "A <b>2D array</b> is a table: rows and columns. In Java it is an <b>array of arrays</b>: the outer array holds one reference per row.", [
  defs([("2D array", "An array whose elements are themselves arrays (rows)."), ("m.length", "Number of <b>rows</b>."), ("m[i].length", "Number of <b>columns</b> in row <code>i</code>."), ("m[i][j]", "Row <code>i</code>, column <code>j</code>, both counted from 0.")]),
  syntax("int[][] m = new int[rows][cols];          // zeros\nint[][] t = {{1, 2, 3},\n             {4, 5, 6}};                 // 2 rows, 3 columns\nm[1][2] = 9;                             // row 1, column 2"),
  table(["", "C", "Java"], [
    ["Declare", "<code>int m[3][4];</code>", "<code>int[][] m = new int[3][4];</code>"],
    ["Rows / columns", "Remember them yourself", "<code>m.length</code> / <code>m[0].length</code>"],
    ["Memory", "One block, row after row", "Outer array of references + separate row arrays"],
    ["Pass to a method", "Needs the column count in the type", "Just <code>int[][] m</code>"],
  ]),
  demo("twodmem", "A 2D array is an array of arrays"),
  jprog("2D array with an initialiser and nested loops", '''
int[][] m = {{1, 2, 3}, {4, 5, 6}};
for (int i = 0; i < m.length; i++) {
    for (int j = 0; j < m[i].length; j++)
        System.out.print(m[i][j] + " ");
    System.out.println();
}''', [("1", "2 rows, 3 columns."), ("2", "Outer loop over rows: <code>m.length</code>."), ("3", "Inner loop over columns of <b>that row</b>: <code>m[i].length</code>."), ("5", "<code>println()</code> ends each row.")]),
  jprog("Read and print a matrix", '''
Scanner sc = new Scanner(System.in);
int r = sc.nextInt(), c = sc.nextInt();
int[][] m = new int[r][c];
for (int i = 0; i < r; i++)
    for (int j = 0; j < c; j++)
        m[i][j] = sc.nextInt();
for (int i = 0; i < r; i++) {
    for (int j = 0; j < c; j++)
        System.out.print(m[i][j] + " ");
    System.out.println();
}''', [("2", "Rows and columns come first."), ("3", "Create the grid with those sizes."), ("4–6", "Values arrive <b>row by row</b>: the inner loop <code>j</code> changes fastest."), ("7–11", "Print with the same two loops and a <code>println()</code> after each row.")], stdin="2 3\n1 2 3\n4 5 6"),
  demo("twodio", "Nested loops: read, then print row by row or column by column"),
  '<h3><span class="lbl ex">Problem ladder</span> Matrix practice</h3>',
  ladder([
    ("Print the sum of all elements of an r × c matrix.", "Nested loops + accumulator", ["One accumulator for the whole matrix.", "Add `m[i][j]` in the inner loop."], "Scanner sc = new Scanner(System.in);\nint r = sc.nextInt(), c = sc.nextInt();\nint sum = 0;\nfor (int i = 0; i < r; i++)\n    for (int j = 0; j < c; j++)\n        sum += sc.nextInt();\nSystem.out.println(sum);", "2 3\n1 2 3\n4 5 6"),
    ("Print the sum of every row, one per line.", "Reset per row", ["Declare the row total **inside** the outer loop.", "Print it after the inner loop."], "Scanner sc = new Scanner(System.in);\nint r = sc.nextInt(), c = sc.nextInt();\nint[][] m = new int[r][c];\nfor (int i = 0; i < r; i++)\n    for (int j = 0; j < c; j++)\n        m[i][j] = sc.nextInt();\nfor (int i = 0; i < r; i++) {\n    int s = 0;\n    for (int j = 0; j < c; j++)\n        s += m[i][j];\n    System.out.println(s);\n}", "2 3\n1 2 3\n4 5 6"),
    ("Print the sum of every column on one line.", "Swap the loops", ["Outer loop = columns, inner loop = rows.", "Read `m[i][j]` with `j` fixed in the outer loop."], "Scanner sc = new Scanner(System.in);\nint r = sc.nextInt(), c = sc.nextInt();\nint[][] m = new int[r][c];\nfor (int i = 0; i < r; i++)\n    for (int j = 0; j < c; j++)\n        m[i][j] = sc.nextInt();\nfor (int j = 0; j < c; j++) {\n    int s = 0;\n    for (int i = 0; i < r; i++)\n        s += m[i][j];\n    System.out.print(s + \" \");\n}", "2 3\n1 2 3\n4 5 6"),
    ("Print the sum of the main diagonal of an n × n matrix.", "Only i == j", ["Use one loop and `m[i][i]`.", "Anti-diagonal is `m[i][n - 1 - i]`."], "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[][] m = new int[n][n];\nfor (int i = 0; i < n; i++)\n    for (int j = 0; j < n; j++)\n        m[i][j] = sc.nextInt();\nint d = 0;\nfor (int i = 0; i < n; i++)\n    d += m[i][i];\nSystem.out.println(d);", "3\n1 2 3\n4 5 6\n7 8 9"),
    ("Print the transpose (rows become columns).", "New array, swap indexes", ["The result is c × r.", "`t[j][i] = m[i][j]`."], "Scanner sc = new Scanner(System.in);\nint r = sc.nextInt(), c = sc.nextInt();\nint[][] m = new int[r][c];\nfor (int i = 0; i < r; i++)\n    for (int j = 0; j < c; j++)\n        m[i][j] = sc.nextInt();\nint[][] t = new int[c][r];\nfor (int i = 0; i < r; i++)\n    for (int j = 0; j < c; j++)\n        t[j][i] = m[i][j];\nfor (int i = 0; i < c; i++) {\n    for (int j = 0; j < r; j++)\n        System.out.print(t[i][j] + \" \");\n    System.out.println();\n}", "2 3\n1 2 3\n4 5 6"),
  ]),
  mistakes([
    ["<code>m[i, j]</code> or <code>m[i][j]</code> with swapped sizes", "Wrong cell or exception", "Always <code>m[row][col]</code>; rows = <code>m.length</code>"],
    ["Inner loop to <code>m.length</code>", "Works only for square matrices", "Inner loop to <code>m[i].length</code>"],
    ["Forgetting <code>println()</code> after the inner loop", "Everything on one line", "Add <code>System.out.println();</code> per row"],
    ["Declaring the row sum outside the outer loop", "Sums keep adding up across rows", "Declare (reset) it inside the outer loop"],
  ]),
  jpredict("What is the output?", "int[][] m = {{1, 2, 3}, {4, 5, 6}};\nSystem.out.println(m[1][2] + \" \" + m.length + \" \" + m[0].length);", ["6 2 3", "3 2 3", "6 3 2", "5 2 3"], 0, "<code>m[1][2]</code> is row 1, column 2 = 6; 2 rows; 3 columns."),
  kc("twod"),
]))

# ------------------------------------------------------------------ jagged
S.append(section("jagged", 8, "Jagged arrays: input and printing", "Because each row is its own array, rows can have <b>different lengths</b>. That is a <b>jagged array</b>. Create the outer array first, then each row.", [
  syntax("int[][] j = new int[3][];     // 3 rows, row lengths not decided yet\nj[0] = new int[1];\nj[1] = new int[3];\nj[2] = new int[2];\n\nint[][] k = {{1}, {2, 3, 4}, {5, 6}};   // same idea with values"),
  demo("jagged", "Build a jagged array row by row (change the row lengths)"),
  jprog("Triangle of numbers", '''
int n = 4;
int[][] t = new int[n][];
int cnt = 1;
for (int i = 0; i < n; i++) {
    t[i] = new int[i + 1];
    for (int k = 0; k < t[i].length; k++)
        t[i][k] = cnt++;
}
for (int i = 0; i < n; i++) {
    for (int k = 0; k < t[i].length; k++)
        System.out.print(t[i][k] + " ");
    System.out.println();
}''', [("2", "Only the outer array: 4 rows, all <code>null</code> so far."), ("5", "Row <code>i</code> gets <code>i + 1</code> cells."), ("7", "<code>cnt++</code> stores the counter, then increases it."), ("10–12", "The inner loop uses that row's own length <code>t[i].length</code>.")]),
  jprog("Read a jagged array (each row starts with its length)", '''
Scanner sc = new Scanner(System.in);
int n = sc.nextInt();
int[][] j = new int[n][];
for (int i = 0; i < n; i++) {
    int len = sc.nextInt();
    j[i] = new int[len];
    for (int k = 0; k < len; k++)
        j[i][k] = sc.nextInt();
}
for (int i = 0; i < n; i++) {
    for (int k = 0; k < j[i].length; k++)
        System.out.print(j[i][k] + " ");
    System.out.println();
}''', [("2", "Number of rows."), ("5–6", "Read the row's length, then create exactly that row."), ("7–8", "Read the row's values."), ("11–13", "Print using <code>j[i].length</code> per row.")], stdin="3\n2 5 6\n1 9\n3 1 2 3"),
  table(["", "Rectangular", "Jagged"], [
    ["Creation", "<code>new int[3][4]</code>", "<code>new int[3][]</code> then <code>j[i] = new int[len]</code>"],
    ["Row lengths", "All equal", "Each row has its own length"],
    ["Column loop bound", "<code>m[0].length</code> works for all rows", "Must use <code>j[i].length</code>"],
    ["Uses", "Grids, matrices, tables", "Triangles, lists of different sizes"],
  ]),
  mistakes([
    ["<code>j[0][0] = 5;</code> before <code>j[0] = new int[..]</code>", "<code>NullPointerException</code>", "Create each row first"],
    ["Inner loop to a fixed number", "<code>ArrayIndexOutOfBoundsException</code> on short rows", "<code>k &lt; j[i].length</code>"],
    ["<code>new int[][3]</code>", "Compile error: the <b>first</b> size is required", "<code>new int[3][]</code>"],
  ]),
  jpredict("What is the output?", "int[][] j = {{1}, {2, 3}, {4, 5, 6}};\nSystem.out.println(j[2][1] + \" \" + j[1].length);", ["5 2", "3 3", "5 3", "6 2"], 0, "<code>j[2][1]</code> is row 2, column 1 = 5; row 1 has 2 cells."),
  kc("jagged"),
]))

HERO = '''<div class="hero rv">
  <div class="tag">Day 08 · Forenoon · 9:00 AM – 12:15 PM · Java Arrays</div>
  <h1>Arrays in Java — <span class="g">1D, Arrays class, 2D &amp; Jagged</span></h1>
  <p>Store many values under one name. <b>Part 1</b>: declare, create and initialise arrays, read and print them, the enhanced for loop, and the max / min / sum / reverse patterns. <b>Part 2</b>: the <b>Arrays</b> class, <b>2D arrays</b> and <b>jagged arrays</b>. Every topic has a step-by-step visualizer, a problem ladder and a knowledge check.</p>
  <div class="chips"><span class="chip">declare · create · initialise</span><span class="chip">index · length</span><span class="chip">Scanner + loops</span><span class="chip">for-each</span><span class="chip">max · min · sum · reverse</span><span class="chip">Arrays.sort · fill · toString</span><span class="chip">2D arrays</span><span class="chip">jagged arrays</span></div>
</div>
'''
MAIN = HERO + "\n".join(S)
TOC = [("plan", "Learning planner"), ("decl", "Declare, create, initialise"), ("io", "Reading and printing"), ("foreach", "Enhanced for loop"), ("practice", "Max · min · sum · reverse"), ("arrays", "The Arrays class"), ("twod", "2D arrays"), ("jagged", "Jagged arrays")]
