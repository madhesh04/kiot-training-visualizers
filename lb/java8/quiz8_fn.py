# Knowledge-check banks for Day 8 FN. Output-prediction answers and coding solutions are RUN as real Java at build time.
Q = {}
Q["decl"] = dict(
 mcq=[
  dict(q="Which line correctly creates an `int` array that holds 5 values?", o=["`int a[5];`", "`int[] a = new int[5];`", "`int a = new int[5];`", "`array int a = 5;`"], a=1, e="`int[] a = new int[5];` declares the reference `a` and creates the array. `int a[5];` is C syntax and does not compile in Java."),
  dict(q="After `int[] a = new int[4];`, what is the value of `a[2]`?", o=["Garbage value", "`0`", "`null`", "Compile error"], a=1, e="Java fills a new numeric array with `0` (booleans with `false`, objects with `null`). Unlike C there are no garbage values."),
  dict(q="An array has length 10. What is the index of its **last** element?", o=["10", "9", "11", "0"], a=1, e="Indexes run from `0` to `length - 1`, so the last one is `9`."),
  dict(q="What happens when you run `a[5]` on an array of length 5?", o=["It returns 0", "It returns the next memory value", "`ArrayIndexOutOfBoundsException` at run time", "Compile error"], a=2, e="Java checks every index while the program runs and throws `ArrayIndexOutOfBoundsException`. The compiler cannot catch it because the index may come from input."),
  dict(q="Where does Java store the cells of `new int[5]`?", o=["On the stack, inside the variable `a`", "On the heap; `a` holds a reference to it", "In a file", "In the CPU registers"], a=1, e="Arrays are objects, so they live on the **heap**. The variable `a` on the stack only stores the reference (address)."),
 ],
 pred=[
  dict(q="What is the output?", src="int[] a = {5, 10, 15};\nSystem.out.println(a[1] + a.length);", o=["13", "103", "18", "Compile error"], a=0, e="`a[1]` is 10 and `a.length` is 3. Both are ints, so `10 + 3 = 13` (no string is involved)."),
  dict(q="What is the output?", src="int[] a = new int[3];\na[1] = 7;\nSystem.out.println(a[0] + \" \" + a[1] + \" \" + a[2]);", o=["7 7 7", "0 7 0", "null 7 null", "Compile error"], a=1, e="Only `a[1]` was assigned. The other cells keep the default value `0`."),
 ],
 code=[
  dict(t="Create an array with the marks **72, 85, 90, 64, 58**. Print the **first** and the **last** element on separate lines. Use `length` for the last one.", out="72\n58", h="The last index is `a.length - 1`.", sol="int[] marks = {72, 85, 90, 64, 58};\nSystem.out.println(marks[0]);\nSystem.out.println(marks[marks.length - 1]);"),
  dict(t="This loop crashes. Fix it so it fills `a` with 0, 2, 4 and prints the array.", lab="BROKEN PROGRAM", inp="int[] a = new int[3];\nfor (int i = 0; i <= a.length; i++)\n    a[i] = i * 2;\nSystem.out.println(Arrays.toString(a));", out="[0, 2, 4]", h="The loop runs one time too many. Look at the condition.", sol="int[] a = new int[3];\nfor (int i = 0; i < a.length; i++)\n    a[i] = i * 2;\nSystem.out.println(Arrays.toString(a));", why="`i <= a.length` lets `i` become 3, but the last valid index is 2. Use `i < a.length`."),
 ],
 con=dict(q="Explain what happens in memory for `int[] a = new int[5];`. Mention **stack**, **heap** and the **default values**.", a="`new int[5]` creates an array object with **5 int cells** on the **heap** and fills each with the default value **0**. The variable `a` lives on the **stack** and stores the **reference** (address) of that heap object. `a.length` is 5 and the valid indexes are 0 to 4; anything else throws `ArrayIndexOutOfBoundsException`."),
)
Q["io"] = dict(
 mcq=[
  dict(q="You read `n` from the keyboard and then write `int[] a = new int[n];`. Is this allowed?", o=["No, the size must be a constant", "Yes, the size can be any int expression", "Only if n < 100", "Only inside main"], a=1, e="In Java the size is decided when the array is **created**, so a variable is fine. (Old C needed a constant size.)"),
  dict(q="Which loop visits **every** element of `a` exactly once?", o=["`for (int i = 1; i <= a.length; i++)`", "`for (int i = 0; i < a.length; i++)`", "`for (int i = 0; i <= a.length; i++)`", "`for (int i = 0; i < a.length - 1; i++)`"], a=1, e="Start at 0 and stop before `a.length`: `i < a.length`. The others skip an element or go out of bounds."),
  dict(q="What does `System.out.println(a)` print for an `int[] a`?", o=["The elements", "Something like `[I@1b6d3586`", "`null`", "The length"], a=1, e="Printing an array object shows its type and hash (address-like), not the data. Use a loop or `Arrays.toString(a)`."),
  dict(q="Which call prints `[3, 8, 1]` for `int[] a = {3, 8, 1}`?", o=["`System.out.println(a)`", "`Arrays.toString(a)` inside `println`", "`a.toString()`", "`System.out.print(a.length)`"], a=1, e="`System.out.println(Arrays.toString(a));` gives `[3, 8, 1]`. `a.toString()` gives the same unhelpful address text as printing `a`."),
  dict(q="`for (int i = 0; i < n; i++) a[i] = sc.nextInt();` reads how many numbers?", o=["1", "`n`", "`n - 1`", "Until the end of the file"], a=1, e="The body runs `n` times and each run calls `nextInt()` once, so `n` numbers are read."),
 ],
 pred=[
  dict(q="What is the output?", src="int[] a = {1, 2, 3, 4};\nfor (int i = a.length - 1; i >= 0; i--)\n    System.out.print(a[i] + \" \");", o=["1 2 3 4", "4 3 2 1", "4 3 2 1 0", "Exception"], a=1, e="The loop starts at the last index (3) and counts down to 0, printing the array **backwards**."),
  dict(q="What is the output?", src="int[] a = new int[4];\nfor (int i = 0; i < a.length; i++)\n    a[i] = i * i;\nSystem.out.print(a[2] + a[3]);", o=["49", "13", "5", "94"], a=1, e="The array becomes 0, 1, 4, 9. `a[2] + a[3] = 4 + 9 = 13`."),
 ],
 code=[
  dict(t="Read `n`, then `n` numbers. Print the numbers on **one line** separated by a space.", inp="5\n3 8 1 9 4", out="3 8 1 9 4", h="Two loops: one `a[i] = sc.nextInt()`, one `print(a[i] + \" \")`.", sol="Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nfor (int i = 0; i < n; i++)\n    System.out.print(a[i] + \" \");"),
  dict(t="Read `n` and `n` numbers. Print only the **even** numbers on one line.", inp="6\n1 2 3 4 5 6", out="2 4 6", h="Inside the print loop add `if (a[i] % 2 == 0)`.", sol="Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nfor (int i = 0; i < n; i++)\n    if (a[i] % 2 == 0)\n        System.out.print(a[i] + \" \");"),
 ],
 con=dict(q="Why do many programs read the array in one loop and print it in a second loop? When is one loop enough?", a="The first loop **stores** the values so they can be used again later (to find the maximum, to reverse, to print them backwards). Printing in a second loop shows the stored data. One loop is enough only when you use each value **once** and never need it again (for example, printing or adding it right as it is read)."),
)
Q["foreach"] = dict(
 mcq=[
  dict(q="Which is the correct enhanced for loop over `int[] a`?", o=["`for (int x in a)`", "`for (int x : a)`", "`for (x : a)`", "`foreach (int x : a)`"], a=1, e="The syntax is `for (type variable : array)`. Java has no `in` and no `foreach` keyword."),
  dict(q="Inside `for (int x : a)`, the variable `x` is…", o=["The index of the element", "A copy of the element's value", "The address of the element", "Always 0"], a=1, e="`x` receives a **copy** of each element, one per round. Changing `x` never changes the array."),
  dict(q="Which task is best done with the enhanced for loop?", o=["Print every element", "Reverse the array in place", "Print the index of each element", "Fill the array with squares"], a=0, e="For-each is perfect for **reading all** elements front to back. Reversing, indexing and filling need an index."),
  dict(q="Which task **cannot** be done with for-each?", o=["Sum of all elements", "Count elements greater than 10", "Set every element to 0", "Find the largest element"], a=2, e="To store a value in a cell you need the index (`a[i] = 0`). For-each has no index and works on copies."),
  dict(q="A big advantage of the enhanced for loop is…", o=["It is faster than any other loop", "No index, so no off-by-one mistakes", "It can skip elements", "It works only on int arrays"], a=1, e="There is no `i`, no `length` and no condition to get wrong. It is about **safer, shorter** code, not speed."),
 ],
 pred=[
  dict(q="What is the output?", src="int[] a = {1, 2, 3};\nfor (int x : a)\n    x = x * 10;\nSystem.out.println(a[0] + a[1] + a[2]);", o=["60", "6", "10", "Compile error"], a=1, e="`x` is only a copy, so the array stays `{1, 2, 3}`. The sum is 6."),
  dict(q="What is the output?", src="int[] a = {1, 2, 3};\nfor (int i = 0; i < a.length; i++)\n    a[i] = a[i] * 10;\nint s = 0;\nfor (int x : a)\n    s += x;\nSystem.out.println(s);", o=["6", "60", "30", "600"], a=1, e="The first loop writes 10, 20, 30 into the array. The for-each then adds them: 60."),
 ],
 code=[
  dict(t="Use an enhanced for loop to print the **sum** of `{4, 7, 1, 8}`.", out="20", h="`int sum = 0;` then `for (int x : a) sum += x;`", sol="int[] a = {4, 7, 1, 8};\nint sum = 0;\nfor (int x : a)\n    sum += x;\nSystem.out.println(sum);"),
  dict(t="Use an enhanced for loop to **count the even numbers** in `{3, 8, 12, 5, 6}`.", out="3", h="Keep a counter; add 1 when `x % 2 == 0`.", sol="int[] a = {3, 8, 12, 5, 6};\nint count = 0;\nfor (int x : a)\n    if (x % 2 == 0)\n        count++;\nSystem.out.println(count);"),
 ],
 con=dict(q="When would you choose the classic `for` loop instead of the enhanced `for` loop? Give two situations.", a="Use the classic `for` when you need the **index** (print position, compare neighbours `a[i]` and `a[i+1]`) or when you must **change** elements (`a[i] = ...`, fill, reverse, swap). Also when you want to loop over only part of the array or in reverse order. Use for-each when you only need to **read every element** once, front to back."),
)
Q["practice"] = dict(
 mcq=[
  dict(q="Why start `int max = a[0];` instead of `int max = 0;`?", o=["`a[0]` is faster", "It also works when all numbers are negative", "Java forbids 0", "There is no difference"], a=1, e="If every number is negative, `max = 0` would never be replaced and the answer 0 would be wrong. Start from a real element."),
  dict(q="How many comparisons are needed to find the maximum of `n` elements (starting from `a[0]`)?", o=["`n`", "`n - 1`", "`n * n`", "`n / 2`"], a=1, e="`a[0]` is the start, and each of the other `n - 1` elements is compared once."),
  dict(q="The sum variable should start at…", o=["`a[0]`", "`1`", "`0`", "`a.length`"], a=2, e="Zero is the identity for addition. (For a product you start at 1.)"),
  dict(q="In the in-place reverse with `i` and `j`, the loop runs while…", o=["`i <= j`", "`i < j`", "`i != 0`", "`j > a.length`"], a=1, e="Swap pairs until the two indexes meet or cross. With `i < j` the middle element of an odd-length array is not swapped with itself."),
  dict(q="What goes wrong if you swap **all** n pairs when reversing (loop `i` from 0 to n-1)?", o=["Nothing, it still reverses", "The array is reversed twice, so it ends up unchanged", "An exception", "The array becomes empty"], a=1, e="Each pair would be swapped twice (once from each end), which puts everything back where it started."),
 ],
 pred=[
  dict(q="What is the output?", src="int[] a = {5, -2, 9, -7};\nint min = a[0];\nfor (int i = 1; i < a.length; i++)\n    if (a[i] < min) min = a[i];\nSystem.out.println(min);", o=["-2", "-7", "5", "9"], a=1, e="`min` becomes -2 and then -7. The smallest value is -7."),
  dict(q="What is the output?", src="int[] a = {1, 2, 3, 4, 5};\nfor (int i = 0, j = a.length - 1; i < j; i++, j--) {\n    int t = a[i]; a[i] = a[j]; a[j] = t;\n}\nSystem.out.println(a[0] + \" \" + a[4]);", o=["1 5", "5 1", "5 5", "1 1"], a=1, e="After reversing, the array is {5, 4, 3, 2, 1}: `a[0] = 5`, `a[4] = 1`."),
 ],
 code=[
  dict(t="Read `n` and `n` numbers. Print the **maximum** and the **minimum** on one line, separated by a space.", inp="5\n4 9 -2 7 5", out="9 -2", h="Start both `max` and `min` from `a[0]`, then one loop from index 1.", sol="Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nint max = a[0], min = a[0];\nfor (int i = 1; i < n; i++) {\n    if (a[i] > max) max = a[i];\n    if (a[i] < min) min = a[i];\n}\nSystem.out.println(max + \" \" + min);"),
  dict(t="Read `n` and `n` numbers. Print them in **reverse order** on one line, **without** changing the array.", inp="4\n1 2 3 4", out="4 3 2 1", h="Loop from `n - 1` down to 0.", sol="Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nfor (int i = n - 1; i >= 0; i--)\n    System.out.print(a[i] + \" \");"),
 ],
 con=dict(q="Explain how the in-place reverse works with two indexes `i` and `j`. Why does it need only n/2 swaps?", a="Put `i` on the first element and `j` on the last. **Swap** `a[i]` and `a[j]` (using a temporary variable), then move inwards: `i++`, `j--`. Each swap fixes **two** positions, so only **n/2** swaps are needed. The loop stops when `i` meets or crosses `j`; going further would swap the same pairs back and undo the work."),
)
Q["arrays"] = dict(
 mcq=[
  dict(q="Which import gives you `Arrays.sort`?", o=["`import java.io.*;`", "`import java.util.Arrays;`", "`import java.lang.Arrays;`", "None, it is always available"], a=1, e="`Arrays` is in `java.util`. `import java.util.*;` also works."),
  dict(q="What does `Arrays.sort(a)` return?", o=["A new sorted array", "The sorted array's length", "Nothing (`void`); it sorts `a` itself", "A boolean"], a=2, e="`sort` works **in place** and returns nothing. `a = Arrays.sort(a);` is a compile error."),
  dict(q="`Arrays.toString(new int[]{3, 1})` returns…", o=["`3 1`", "`[3, 1]`", "`{3, 1}`", "`[I@15db9742`"], a=1, e="The format is square brackets with comma and space between values: `[3, 1]`."),
  dict(q="`int[] a = {1, 2}; int[] b = {1, 2};` What is `a == b`?", o=["`true`", "`false`", "Compile error", "`null`"], a=1, e="`==` compares **references**. They are two different arrays, so `false`. `Arrays.equals(a, b)` compares contents and gives `true`."),
  dict(q="`Arrays.binarySearch(a, key)` gives a correct answer only if `a` is…", o=["Of even length", "Sorted in ascending order", "Filled with positive numbers", "Created with `new`"], a=1, e="Binary search halves the range assuming the data is sorted. On an unsorted array the result is undefined."),
 ],
 pred=[
  dict(q="What is the output?", src="int[] a = {4, 1, 3};\nArrays.sort(a);\nSystem.out.println(a[0] + \" \" + a[2]);", o=["4 3", "1 4", "1 3", "3 4"], a=1, e="Sorted array: {1, 3, 4}. `a[0] = 1`, `a[2] = 4`."),
  dict(q="What is the output?", src="int[] a = new int[3];\nArrays.fill(a, 5);\nSystem.out.println(Arrays.toString(a));", o=["[0, 0, 5]", "[5, 5, 5]", "[5]", "[5, 0, 0]"], a=1, e="`fill` writes the value into **every** cell."),
 ],
 code=[
  dict(t="Read `n` and `n` numbers. Sort them and print with `Arrays.toString`.", inp="5\n9 2 7 1 5", out="[1, 2, 5, 7, 9]", h="Read into an array, then `Arrays.sort(a)`.", sol="Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nArrays.sort(a);\nSystem.out.println(Arrays.toString(a));"),
  dict(t="Read `n` and `n` numbers. Print them in **descending** order on one line.", inp="4\n3 9 1 6", out="9 6 3 1", h="Sort ascending, then print the array from the last index down to 0.", sol="Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[] a = new int[n];\nfor (int i = 0; i < n; i++)\n    a[i] = sc.nextInt();\nArrays.sort(a);\nfor (int i = n - 1; i >= 0; i--)\n    System.out.print(a[i] + \" \");"),
 ],
 con=dict(q="Why does `System.out.println(a)` not show the elements, and what two ways do you have to see them? Also say when `==` and `Arrays.equals` differ.", a="An array is an **object**; printing it shows its type and hash (like `[I@1b6d3586`), not the data. Either **loop** over the elements or use `Arrays.toString(a)`. `==` compares the **references** (are they the same array object?), while `Arrays.equals(a, b)` compares the **length and every element**. Two separate arrays with identical values are `==` false but `Arrays.equals` true."),
)
Q["twod"] = dict(
 mcq=[
  dict(q="Which line creates a table with 3 rows and 4 columns?", o=["`int[][] m = new int[4][3];`", "`int[][] m = new int[3][4];`", "`int m[3,4];`", "`int[3][4] m;`"], a=1, e="`new int[rows][columns]`, so `new int[3][4]` has 3 rows of 4 cells."),
  dict(q="For `int[][] m = new int[3][4];`, what is `m.length`?", o=["12", "4", "3", "7"], a=2, e="`m.length` is the length of the **outer** array = number of **rows** = 3."),
  dict(q="For the same array, what is `m[0].length`?", o=["3", "4", "12", "0"], a=1, e="`m[0]` is row 0, an `int[4]`, so its length (the number of columns) is 4."),
  dict(q="In `m[i][j]`, what does `i` select?", o=["The column", "The row", "The value", "The array type"], a=1, e="First index = **row**, second index = **column**. Think `m[row][column]`."),
  dict(q="What is `m[1][1]` right after `int[][] m = new int[2][2];`?", o=["Garbage", "0", "`null`", "1"], a=1, e="All cells of a new int array start at 0."),
 ],
 pred=[
  dict(q="What is the output?", src="int[][] m = {{1, 2, 3}, {4, 5, 6}};\nSystem.out.println(m[1][2] + \" \" + m.length + \" \" + m[0].length);", o=["6 2 3", "3 2 3", "6 3 2", "5 2 3"], a=0, e="`m[1][2]` is row 1, column 2 = 6. There are 2 rows and each row has 3 columns."),
  dict(q="What is the output?", src="int[][] m = {{1, 2}, {3, 4}};\nint s = 0;\nfor (int i = 0; i < 2; i++)\n    s += m[i][i];\nSystem.out.println(s);", o=["10", "5", "4", "6"], a=1, e="`m[0][0] + m[1][1] = 1 + 4 = 5`: the main diagonal."),
 ],
 code=[
  dict(t="Read `r` and `c`, then the `r × c` matrix. Print the **sum of all elements**.", inp="2 3\n1 2 3\n4 5 6", out="21", h="Two nested loops: read into `m[i][j]`, then add them (or add while reading).", sol="Scanner sc = new Scanner(System.in);\nint r = sc.nextInt(), c = sc.nextInt();\nint[][] m = new int[r][c];\nint sum = 0;\nfor (int i = 0; i < r; i++)\n    for (int j = 0; j < c; j++) {\n        m[i][j] = sc.nextInt();\n        sum += m[i][j];\n    }\nSystem.out.println(sum);"),
  dict(t="Same input. Print the **sum of each row**, one per line.", inp="2 3\n1 2 3\n4 5 6", out="6\n15", h="Reset a row total to 0 at the start of each row (inside the outer loop).", sol="Scanner sc = new Scanner(System.in);\nint r = sc.nextInt(), c = sc.nextInt();\nint[][] m = new int[r][c];\nfor (int i = 0; i < r; i++)\n    for (int j = 0; j < c; j++)\n        m[i][j] = sc.nextInt();\nfor (int i = 0; i < r; i++) {\n    int rowSum = 0;\n    for (int j = 0; j < c; j++)\n        rowSum += m[i][j];\n    System.out.println(rowSum);\n}"),
 ],
 con=dict(q="Java calls a 2D array an \"array of arrays\". Explain this, and what `m.length` and `m[0].length` mean.", a="`int[][] m` is an **outer array** whose elements are **references to row arrays**. `m[i]` is itself an `int[]`. So `m.length` is the number of **rows** (length of the outer array) and `m[0].length` is the number of **columns** in row 0 (length of that row array). Because each row is a separate object, rows can even have different lengths."),
)
Q["jagged"] = dict(
 mcq=[
  dict(q="What is a jagged array?", o=["A 2D array whose rows can have different lengths", "An array with random values", "A 3D array", "An array that is not sorted"], a=0, e="Because a 2D array is an array of row arrays, each row can be created with its own length."),
  dict(q="After `int[][] j = new int[3][];`, what is `j[0]`?", o=["`0`", "An empty array", "`null`", "Compile error"], a=2, e="Only the outer array exists. Each row reference is `null` until you write `j[0] = new int[...]`."),
  dict(q="`j[0][0] = 5;` runs before `j[0]` was created. What happens?", o=["Works, j[0] is created automatically", "`NullPointerException`", "`ArrayIndexOutOfBoundsException`", "Compile error"], a=1, e="`j[0]` is `null`, and there is no array behind it to put a value in: `NullPointerException`."),
  dict(q="Which loop bound is right for the columns of row `i` in a jagged array `j`?", o=["`k < j.length`", "`k < j[i].length`", "`k < 3`", "`k < j[0].length`"], a=1, e="Each row has its own length, so ask **that row**: `j[i].length`."),
  dict(q="Which statement creates a valid jagged array with rows of length 1, 2 and 3?", o=["`int[][] j = {{1}, {1, 2}, {1, 2, 3}};`", "`int[][] j = new int[3][3];`", "`int[][] j = new int[1][2][3];`", "`int j = {1, 2, 3};`"], a=0, e="The initialiser list lets every row have its own size. `new int[3][3]` is rectangular."),
 ],
 pred=[
  dict(q="What is the output?", src="int[][] j = new int[3][];\nj[0] = new int[1];\nj[1] = new int[3];\nj[2] = new int[2];\nSystem.out.println(j[0].length + j[1].length + j[2].length);", o=["3", "6", "9", "Exception"], a=1, e="`1 + 3 + 2 = 6` cells in total."),
  dict(q="What is the output?", src="int[][] j = {{1}, {2, 3}, {4, 5, 6}};\nSystem.out.println(j[2][1] + \" \" + j[1].length);", o=["5 2", "3 3", "5 3", "6 2"], a=0, e="`j[2][1]` is row 2, column 1 = 5. Row 1 has 2 elements."),
 ],
 code=[
  dict(t="Read `n`. Build a triangular jagged array where row `i` has `i + 1` cells, filled with 1, 2, 3, ... in order. Print it.", inp="4", out="1\n2 3\n4 5 6\n7 8 9 10", h="`j[i] = new int[i + 1];` then fill with a counter; print rows with `j[i].length`.", sol="Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[][] j = new int[n][];\nint cnt = 1;\nfor (int i = 0; i < n; i++) {\n    j[i] = new int[i + 1];\n    for (int k = 0; k < j[i].length; k++)\n        j[i][k] = cnt++;\n}\nfor (int i = 0; i < n; i++) {\n    for (int k = 0; k < j[i].length; k++)\n        System.out.print(j[i][k] + (k < j[i].length - 1 ? \" \" : \"\"));\n    System.out.println();\n}"),
  dict(t="Read `n` rows. Each row starts with its length, then its values. Print the **sum of each row**.", inp="3\n2 1 2\n1 5\n3 4 4 4", out="3\n5\n12", h="Read the length first, create `j[i] = new int[len]`, then read the values.", sol="Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint[][] j = new int[n][];\nfor (int i = 0; i < n; i++) {\n    int len = sc.nextInt();\n    j[i] = new int[len];\n    for (int k = 0; k < len; k++)\n        j[i][k] = sc.nextInt();\n}\nfor (int i = 0; i < n; i++) {\n    int s = 0;\n    for (int x : j[i])\n        s += x;\n    System.out.println(s);\n}"),
 ],
 con=dict(q="Give one situation where a jagged array is a better choice than a rectangular 2D array, and say why.", a="When rows naturally have **different sizes**: marks of several students who took a different number of subjects, a triangle (Pascal's triangle), or the list of friends of each person. A rectangular array would waste memory on empty cells and force you to store \"unused\" markers. A jagged array stores **exactly what is needed** for each row, and the loops use `j[i].length` to match."),
)
