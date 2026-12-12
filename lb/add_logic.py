import re, html, sys, os
ROOT=__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))
LB=__import__("os").path.dirname(__import__("os").path.abspath(__file__))
CSS=open(f"{LB}/logic.css").read(); JS=open(f"{LB}/logic.js").read()
def md(t):
    t=html.escape(t,quote=False).replace("&lt;b&gt;","<b>").replace("&lt;/b&gt;","</b>"); return re.sub(r"`([^`]+)`",r"<code>\1</code>",t)
METHOD=[("Read the problem","Underline what is given and what is asked."),
 ("Write input and output","Name the variables and their types before any code."),
 ("Solve one example by hand","Use a small case. Notice every move you make."),
 ("Spot the pattern","Is it a swap, a counter, a total, a champion, a flag?"),
 ("Write the steps in words","Plain sentences, no C yet."),
 ("Code it, then dry-run","Trace with the example, then try 0, 1 and the biggest case.")]

# page data: key -> dict(keys, lead, work[6], probs[6])
D={}
D["01/fn"]=dict(keys=["swap","expr","formula"],
 lead="Day 1 gave you variables, types and operators. Logic is how you <b>turn a sentence into those pieces</b>. Learn the method once and the three patterns below, and most Day 1 problems become the same shape.",
 wp="Convert a temperature from Celsius to Fahrenheit.",
 work=["“Read a temperature in Celsius and print it in Fahrenheit.” Given: Celsius. Asked: Fahrenheit.",
  "Input: `c` (int). Output: `f` (int). Formula known: F = C × 9 / 5 + 32.",
  "100 °C → 100 × 9 = 900 → 900 / 5 = 180 → 180 + 32 = 212.",
  "<b>Input → process → output</b>, with one formula in the middle.",
  "Read c. Multiply by 9. Divide by 5. Add 32. Print.",
  "Code: `int f = c * 9 / 5 + 32;` Check 0 → 32 and 100 → 212. Trap: `9 / 5 * c` gives 1 × c."],
 probs=[
 ("Print your name, roll number and department on three lines.","Input → process → output",["No input needed: only output.","One `printf` per line, each ends with `\\n`.","Open the Formula pattern: the output step is just `printf`."],'printf("Name: Asha\\n");\nprintf("Roll: 101\\n");\nprintf("Dept: ECE\\n");'),
 ("Swap two numbers using a third variable.","Swap",["Writing `a = b;` first destroys a's value.","Park one value in a spare box first.","Run the Swap pattern with 5 and 9 and watch `t`."],"int t = a;\na = b;\nb = t;"),
 ("Read Celsius and print Fahrenheit.","Input → process → output",["Which formula connects the two?","Multiply before you divide.","`9 / 5` is 1 in integer maths: keep `c * 9` together."],'int c;\nscanf("%d", &c);\nprintf("%d", c * 9 / 5 + 32);'),
 ("Read a radius and print the area of a circle. Use a constant for PI.","Input → process → output",["Area = PI × r × r.","Use `float` or `double` for the answer.","`const float PI = 3.14159;` keeps the number named."],'const float PI = 3.14159f;\nfloat r;\nscanf("%f", &r);\nprintf("%.2f", PI * r * r);'),
 ("Read principal, rate and years. Print the simple interest.","Input → process → output",["SI = P × R × N / 100.","Three inputs, one output.","Use `float` so that 8.5% does not become 8."],'float p, r, n;\nscanf("%f %f %f", &p, &r, &n);\nprintf("%.2f", p * r * n / 100);'),
 ("Read seconds and print them as hours, minutes and seconds.","Order of evaluation",["Hours: how many whole 3600s fit?","The leftover seconds come from `%`.","Do it twice: once for hours, once for minutes."],"int h = t / 3600;\nint m = (t % 3600) / 60;\nint s = t % 60;")]
)
D["01/an"]=dict(keys=["expr","classify","digits","swap"],
 lead="Operators are the tools. Logic is knowing <b>which tool to pick</b>. `%` and `/` alone solve a surprising number of problems: even/odd, digits, divisibility.",
 wp="Find the last digit of a number and the number without it.",
 work=["“Given a number, print its last digit and the number with that digit removed.”",
  "Input: `n` (int). Output: `last`, `rest`.",
  "n = 4825 → last digit 5, the rest is 482.",
  "<b>Extract digit</b>: `% 10` takes the last digit, `/ 10` drops it.",
  "Read n. last = n mod 10. rest = n divided by 10. Print both.",
  "Code: `last = n % 10; rest = n / 10;` Check 7 → 7 and 0. Check 100 → 0 and 10."],
 probs=[
 ("Read a number. Print whether it is even or odd.","Test with %",["What is the remainder when you divide by 2?","Even numbers leave remainder 0.","Run the Test with % pattern with 12 7 20."],'if (n % 2 == 0)\n    printf("Even");\nelse\n    printf("Odd");'),
 ("Print the last digit and the number without its last digit.","Extract digits",["Which operator gives a remainder?","Which operator removes the last digit?","Open Extract digits and watch `n` shrink."],"int last = n % 10;\nint rest = n / 10;"),
 ("Read a 3-digit number and print the sum of its digits. No loop.","Extract digits",["Take the last digit first.","Remove it, then take the next.","Do it three times, or use `n / 100`, `(n / 10) % 10`, `n % 10`."],"int a = n % 10;\nint b = (n / 10) % 10;\nint c = n / 100;\nprintf(\"%d\", a + b + c);"),
 ("Read a number. Say whether it is divisible by both 3 and 5.","Test with %",["Divisible by k means remainder 0.","Both means two tests joined by `&&`.","15 should say yes, 9 should say no."],'if (n % 3 == 0 && n % 5 == 0)\n    printf("Yes");\nelse\n    printf("No");'),
 ("Without running it, predict `r` for `int r = 10 + 6 / 4 * 2 % 3;`","Order of evaluation",["`/`, `*`, `%` come before `+`.","Equal priority goes left to right.","Check yourself in the Order of evaluation pattern."],"6 / 4 = 1\n1 * 2 = 2\n2 % 3 = 2\n10 + 2 = 12"),
 ("Swap two integers without a third variable.","Swap",["Think of the pair as one total.","Keep the sum in `a`, then recover each value by subtracting.","Warning: it can overflow for very big numbers."],"a = a + b;\nb = a - b;\na = a - b;")])
D["02/fn"]=dict(keys=["ladder","leap","max3","calc"],
 lead="Decisions are where students get tangled. The trick is to <b>list the cases first</b>, then decide the order: a ladder when only one branch may run, a compound test when several rules combine.",
 wp="Print the grade for a mark out of 100.",
 work=["“90 and above is A, 75 to 89 is B, 60 to 74 is C, 40 to 59 is D, below 40 is F.”",
  "Input: `m` (int). Output: one letter.",
  "72 → not 90+, not 75+, yes 60+ → C.",
  "<b>Else-if ladder</b>: ranges, one result. Order from the highest down.",
  "If m ≥ 90 then A, else if m ≥ 75 then B, else if m ≥ 60 then C, else if m ≥ 40 then D, else F.",
  "Code the ladder. Test 90, 89, 40, 39, 0, 100: the borders are where bugs live."],
 probs=[
 ("Read a number. Print positive, negative or zero.","Else-if ladder",["Three outcomes, so two conditions plus an else.","Only one may print.","Use the ladder pattern with 3 cases."],'if (n > 0) printf("Positive");\nelse if (n < 0) printf("Negative");\nelse printf("Zero");'),
 ("Read marks and print the grade (A to F).","Else-if ladder",["Start from the highest range.","Each line only needs `>=`, because the earlier ones already failed.","Try 90, 89, 40, 39 in the lab."],"if (m >= 90) g = 'A';\nelse if (m >= 75) g = 'B';\nelse if (m >= 60) g = 'C';\nelse if (m >= 40) g = 'D';\nelse g = 'F';"),
 ("Read a year. Say whether it is a leap year.","Compound condition",["Divisible by 4 is not enough: 1900 is not leap.","Century years need 400.","Write: (4 and not 100) or 400."],"if ((y % 4 == 0 && y % 100 != 0) || y % 400 == 0)\n    printf(\"Leap\");"),
 ("Read three numbers. Print the largest.","Compare and keep",["Assume the first is the largest.","Compare it with the second, then with the third.","Run the lab with 14 9 21."],"int max = a;\nif (b > max) max = b;\nif (c > max) max = c;"),
 ("Make a calculator: read two numbers and an operator, then print the result.","switch on a choice",["The operator is a fixed choice: `switch`.","Every case ends with `break`.","Don't forget `default` and division by zero."],"switch (op) {\ncase '+': r = a + b; break;\ncase '-': r = a - b; break;\ncase '*': r = a * b; break;\ncase '/': r = a / b; break;\ndefault: printf(\"Invalid\");\n}"),
 ("Read three side lengths. Say whether they can form a triangle.","Compound condition",["Any two sides must add up to more than the third.","That is three comparisons.","Join them with `&&`."],"if (a + b > c && b + c > a && a + c > b)\n    printf(\"Valid\");\nelse\n    printf(\"Invalid\");")])
D["02/an"]=dict(keys=["sumloop","prime","digits","triangle","fib"],
 lead="Every loop problem is three questions: <b>what repeats, where does it start, when does it stop</b>. After that you only choose the pattern: total, flag, digit-peeling, rows and columns, or two moving values.",
 wp="Print the sum of numbers from 1 to n.",
 work=["“Read n and print 1 + 2 + … + n.”",
  "Input: `n`. Output: `sum`. A loop variable `i` is needed.",
  "n = 5 → 1 → 3 → 6 → 10 → 15.",
  "<b>Counter + accumulator</b>: `i` counts, `sum` keeps the total.",
  "Start sum at 0. For i from 1 to n, add i to sum. Print sum.",
  "Code the loop. Check n = 1 (1) and n = 0 (0). Trap: forgetting `sum = 0`."],
 probs=[
 ("Read n and print the sum 1 + 2 + … + n.","Counter + accumulator",["Where must `sum` start?","Which values does `i` take?","Run the pattern with n = 5."],"int sum = 0;\nfor (int i = 1; i <= n; i++)\n    sum += i;"),
 ("Read n and print its multiplication table up to 10.","Counter + accumulator",["Nothing is accumulated: just print each line.","Print `n * i` for i from 1 to 10.","Use `printf(\"%d x %d = %d\\n\", ...)`."],'for (int i = 1; i <= 10; i++)\n    printf("%d x %d = %d\\n", n, i, n * i);'),
 ("Read n and print n! (factorial).","Counter + accumulator",["Same shape as the sum, but multiply.","Start at 1, not 0.","Use `long` for bigger values."],"long f = 1;\nfor (int i = 2; i <= n; i++)\n    f *= i;"),
 ("Read n and tell whether it is prime.","Flag + break",["Assume prime. Look for one divisor to disprove it.","Try i from 2 up to n − 1.","Stop as soon as you find one."],"int prime = (n > 1);\nfor (int i = 2; i < n; i++)\n    if (n % i == 0) { prime = 0; break; }"),
 ("Read a number and print it reversed.","Extract digits",["Peel the last digit, then add it to the end of the answer.","`rev = rev * 10 + d`.","Loop until the number reaches 0."],"int rev = 0;\nwhile (n > 0) {\n    rev = rev * 10 + n % 10;\n    n /= 10;\n}"),
 ("Print a half pyramid of n rows.","Nested loops",["Row i has i stars.","Outer loop: rows. Inner loop: stars in that row.","Don't forget `\\n` after each row."],'for (int i = 1; i <= n; i++) {\n    for (int j = 1; j <= i; j++)\n        printf("*");\n    printf("\\n");\n}')])
D["03/fn"]=dict(keys=["arrsum","arrmax","search","arev","freq","countcond"],
 lead="With arrays the loop <b>visits every element</b>. The only question is what you do at each visit: add it, compare it, test it, or move it. Those four verbs give six patterns.",
 wp="Find the largest element of an array.",
 work=["“Given n marks, print the highest.”",
  "Input: array `a` of `n` ints. Output: `max`.",
  "4 9 2 7 5 → keep 4, 9 beats 4, 2 no, 7 no, 5 no → 9.",
  "<b>Champion</b>: carry the best-so-far and challenge it with every new element.",
  "Take a[0] as the champion. For each remaining element, if it is bigger, it becomes the champion.",
  "Code it. Check one element, all equal, all negative. Trap: starting `max` at 0 breaks when every number is negative."],
 probs=[
 ("Read n numbers. Print their sum and average.","Accumulate",["Sum starts at 0.","Average = sum / n.","Cast one side: `(float)sum / n`."],"int sum = 0;\nfor (int i = 0; i < n; i++)\n    sum += a[i];\nprintf(\"%.2f\", (float)sum / n);"),
 ("Print the largest and the smallest element.","Champion",["Two champions: max and min.","Both start at a[0].","Run Champion and flip the comparison for the smallest."],"int max = a[0], min = a[0];\nfor (int i = 1; i < n; i++) {\n    if (a[i] > max) max = a[i];\n    if (a[i] < min) min = a[i];\n}"),
 ("Read a key. Print its index, or −1 if it is not there.","Linear search",["Start with found = −1.","Stop at the first match.","Run Linear search with 7 and with 8."],"int found = -1;\nfor (int i = 0; i < n; i++)\n    if (a[i] == key) { found = i; break; }"),
 ("Reverse the array in place.","Two indices closing in",["One index at each end.","Swap, then move both inward.","Loop while `i < j`."],"for (int i = 0, j = n - 1; i < j; i++, j--) {\n    int t = a[i]; a[i] = a[j]; a[j] = t;\n}"),
 ("Count how many numbers are even and how many are odd.","Count with a condition",["Two counters.","Test each element with `% 2`.","Try the Count lab and change the threshold idea to a remainder test."],"int e = 0, o = 0;\nfor (int i = 0; i < n; i++)\n    if (a[i] % 2 == 0) e++; else o++;"),
 ("Print how many times each value 0–9 appears.","Frequency array",["One counter per value.","The value itself is the index of its counter.","`f[a[i]]++`."],"int f[10] = {0};\nfor (int i = 0; i < n; i++)\n    f[a[i]]++;")])
D["03/an"]=dict(keys=["recfact","recsum","swapptr","stat","arrsum"],
 lead="Functions are for <b>naming a piece of logic once</b>. Decide three things for every function: what goes in, what comes out, and whether it must change the caller's variables.",
 wp="Write a function that returns n factorial.",
 work=["“A function `fact(n)` that returns n!.”",
  "Input: `n` (int). Output: the product, returned.",
  "fact(4) = 4 × fact(3) = 4 × 3 × fact(2) = … = 24.",
  "<b>Recursion</b>: a stopping case and a smaller copy of the same problem.",
  "If n is 1, return 1. Otherwise return n times fact(n − 1).",
  "Code it. Check 1 and 5. Trap: no base case means the calls never stop."],
 probs=[
 ("Write `square(n)` and `cube(n)`. Print both for a number.","Input → return",["Which type goes in, which comes out?","The function returns, `main` prints.","Call each function inside `printf`."],"int square(int n) { return n * n; }\nint cube(int n)   { return n * n * n; }"),
 ("Write `isEven(n)` that returns 1 or 0.","Test with %",["The answer is a yes or a no.","`return n % 2 == 0;` is enough.","Use the result in an `if`."],"int isEven(int n) {\n    return n % 2 == 0;\n}"),
 ("Write `swap(int *a, int *b)` and call it from main.","Change the caller's variables",["Passing the values copies them.","Pass addresses with `&`.","Run the lab and watch x and y change."],"void swap(int *a, int *b) {\n    int t = *a; *a = *b; *b = t;\n}\nswap(&x, &y);"),
 ("Write a recursive `fact(n)`.","Recursion",["Base case first.","Smaller call: `n - 1`.","Run Recursion: factorial."],"int fact(int n) {\n    if (n == 1) return 1;\n    return n * fact(n - 1);\n}"),
 ("Write `sumArray(int a[], int n)` that returns the total.","Accumulate",["The array decays to a pointer, so pass `n` too.","Same loop as the sum pattern.","Return the total."],"int sumArray(int a[], int n) {\n    int s = 0;\n    for (int i = 0; i < n; i++) s += a[i];\n    return s;\n}"),
 ("Write a function that prints how many times it has been called.","static",["A normal local variable resets each call.","Make the counter `static`.","Run the static lab."],"void count(void) {\n    static int c = 0;\n    c++;\n    printf(\"%d\\n\", c);\n}")])
D["04/fn"]=dict(keys=["walk","vowels","palin","words","upper","srev"],
 lead="A string is an array that <b>ends with '\\0'</b>. Almost every string problem is: walk to the terminator, and at each character decide what to do.",
 wp="Count the vowels in a word.",
 work=["“Read a word and print how many vowels it has.”",
  "Input: `s` (string). Output: `v` (int).",
  "“Education” → E d u c a t i o n → E, u, a, i, o = 5.",
  "<b>Walk + count with a condition</b>: visit each character, test it, add 1.",
  "v = 0. For each character until `\\0`: if it is a, e, i, o or u (any case), add 1. Print v.",
  "Code it with `tolower`. Check an empty string, a word with capitals, a word with no vowels."],
 probs=[
 ("Read a word and count a given character in it.","Count with a condition",["Two inputs: the word and the character.","Compare each `s[i]` with it.","Run Vowels and change the test."],"int c = 0;\nfor (int i = 0; s[i] != '\\0'; i++)\n    if (s[i] == ch) c++;"),
 ("Remove all spaces from a string.","Walk + write",["Keep a second index for where the next kept letter goes.","Copy only non-spaces.","Finish with `\\0`."],"int j = 0;\nfor (int i = 0; s[i] != '\\0'; i++)\n    if (s[i] != ' ') s[j++] = s[i];\ns[j] = '\\0';"),
 ("Check whether two words are anagrams.","Frequency array",["Same letters, same counts.","One array of 26 counters: add for the first word, subtract for the second.","All zero means anagram."],"int f[26] = {0};\nfor (i = 0; a[i]; i++) f[a[i]-'a']++;\nfor (i = 0; b[i]; i++) f[b[i]-'a']--;"),
 ("Make every word start with a capital.","Word boundaries",["A word starts after a space.","Capitalise the first letter of each word.","Use the flag idea from the Word count lab."],"int start = 1;\nfor (i = 0; s[i]; i++) {\n    if (start && s[i] != ' ') s[i] = toupper(s[i]);\n    start = (s[i] == ' ');\n}"),
 ("Count letters, digits and spaces separately.","Count with a condition",["Three counters.","`isalpha`, `isdigit`, and a test for `' '`.","Use an if / else-if chain."],"for (i = 0; s[i]; i++) {\n    if (isalpha(s[i])) l++;\n    else if (isdigit(s[i])) d++;\n    else if (s[i] == ' ') sp++;\n}"),
 ("Find the first character that never repeats.","Frequency array",["First count every letter.","Then walk again and stop at the first with count 1.","Two passes."],"int f[256] = {0};\nfor (i = 0; s[i]; i++) f[(unsigned char)s[i]]++;\nfor (i = 0; s[i]; i++)\n    if (f[(unsigned char)s[i]] == 1) { printf(\"%c\", s[i]); break; }")])
D["04/an"]=dict(keys=["ptrsum","srev","swapptr","heap"],
 lead="A pointer problem is an array problem where <b>you move the address instead of the index</b>. Draw the boxes, draw the arrow, and move the arrow one step at a time.",
 wp="Sum an array using a pointer.",
 work=["“Add all elements of an int array without writing `a[i]`.”",
  "Input: `a` and `n`. Output: `sum`.",
  "10 20 30 40 50: p starts at a[0], read, move, read, move, … → 150.",
  "<b>Walk with a pointer</b>: read `*p`, then `p++`.",
  "p = a. While p is before the end: add what p points to, then move p.",
  "Code `for (p = a; p < a + n; p++)`. Trap: never read `*p` once it passes the end."],
 probs=[
 ("Return a pointer to the largest element of an array.","Walk with a pointer",["Keep a pointer `best`, not a number.","Update it when `*p > *best`.","Return `best`."],"int *best = a;\nfor (int *p = a + 1; p < a + n; p++)\n    if (*p > *best) best = p;\nreturn best;"),
 ("Write `minmax(int a[], int n, int *min, int *max)`.","Change the caller's variables",["One function, two answers.","Two pointer parameters carry them back.","Assign through `*min` and `*max`."],"*min = *max = a[0];\nfor (int i = 1; i < n; i++) {\n    if (a[i] < *min) *min = a[i];\n    if (a[i] > *max) *max = a[i];\n}"),
 ("Copy an array reversed into a new dynamic array.","Allocate, use, free",["`malloc(n * sizeof(int))`.","Check for NULL.","Fill from the back, then `free`."],"int *r = malloc(n * sizeof(int));\nif (r == NULL) return 1;\nfor (int i = 0; i < n; i++) r[i] = a[n - 1 - i];\nfree(r);"),
 ("Count words using a `char *` pointer.","Walk with a pointer",["Move the pointer, not an index.","Use the in-word flag.","Stop at `'\\0'`."],"int w = 0, in = 0;\nfor (char *p = s; *p; p++) {\n    if (*p != ' ' && !in) { w++; in = 1; }\n    else if (*p == ' ') in = 0;\n}"),
 ("Write your own `strlen`, `strcpy` and `strcmp` with pointers.","Two pointers",["`strlen`: walk until `*p == 0`, subtract.","`strcpy`: copy until the terminator.","`strcmp`: walk both until they differ."],"int len(char *s) { char *p = s; while (*p) p++; return p - s; }"),
 ("Grow a dynamic array with `realloc` when it is full.","Allocate, use, free",["Keep the old pointer until realloc succeeds.","Double the capacity.","Never use a freed pointer."],"int *t = realloc(a, 2 * cap * sizeof(int));\nif (t == NULL) { free(a); return 1; }\na = t; cap *= 2;")])
D["05/fn"]=dict(keys=["recbest","arrmax","swap","freq"],
 lead="A structure problem is an array problem where each box holds <b>several fields</b>. Decide which field you compare, and keep the <b>index of the record</b>, so you can read its other fields afterwards.",
 wp="Find the topper among 4 students.",
 work=["“Given roll numbers and marks of students, print the roll number of the topper.”",
  "Input: n records (roll, marks). Output: the roll of the highest marks.",
  "72, 91, 65, 88: the best so far is 72, then 91 beats it, 65 and 88 do not. Topper = record 1.",
  "<b>Champion</b> with an <b>index</b>: remember where the best one is, not just its value.",
  "best = 0. For each next record, if its marks beat s[best].marks, best = i. Print s[best].roll.",
  "Code the loop from 1. Trap: keeping only the max marks loses the roll number."],
 probs=[
 ("Read 5 students and print the average marks.","Accumulate",["A running total.","Add `s[i].marks` in a loop.","Divide by 5.0 for a decimal result."],"float sum = 0;\nfor (int i = 0; i < 5; i++) sum += s[i].marks;\nprintf(\"%.2f\", sum / 5);"),
 ("Print students who scored above the class average.","Two passes",["First pass: compute the average.","Second pass: compare each record to it.","Print the name or roll."],"for (int i = 0; i < n; i++)\n    if (s[i].marks > avg) printf(\"%d\\n\", s[i].roll);"),
 ("Find the student with the lowest marks.","Champion with an index",["Same as the topper.","Flip `>` to `<`.","Keep the index."],"int low = 0;\nfor (int i = 1; i < n; i++)\n    if (s[i].marks < s[low].marks) low = i;"),
 ("Swap two whole records.","Swap",["A structure can be assigned in one go.","You need a spare record `tmp`.","`tmp = a; a = b; b = tmp;`"],"struct Student tmp = s[i];\ns[i] = s[j];\ns[j] = tmp;"),
 ("Sort students by marks, highest first.","Swap neighbours",["Bubble sort on `s[j].marks`.","Swap the whole records.","Compare with `<` for descending order."],"for (int i = 0; i < n - 1; i++)\n    for (int j = 0; j < n - 1 - i; j++)\n        if (s[j].marks < s[j + 1].marks) {\n            struct Student t = s[j]; s[j] = s[j + 1]; s[j + 1] = t;\n        }"),
 ("Add 5 grace marks to every student through a pointer.","Walk with a pointer",["`struct Student *p = s;`","Use `p->marks += 5;`","Move with `p++`."],"for (struct Student *p = s; p < s + n; p++)\n    p->marks += 5;")])
D["05/an"]=dict(keys=["fileloop","freq","arrsum","search"],
 lead="A file problem is a loop problem where the data comes from <b>disk</b> and the loop ends at the <b>end of the file</b>. Open, check, loop on the read's return value, close.",
 wp="Add all the numbers stored in a file.",
 work=["“A file nums.txt holds some integers. Print their sum.”",
  "Input: the file. Output: one number, the sum.",
  "File holds 10 20 30 40: read 10, 20, 30, 40, then nothing. Sum = 100.",
  "<b>Read loop</b> with an accumulator: do the work on each value until the read fails.",
  "Open for reading. sum = 0. While fscanf reads one number: add it. Close. Print.",
  "Code it. Traps: no NULL check; `while (!feof(fp))` adds the last value twice; forgetting `fclose`."],
 probs=[
 ("Write the first 10 square numbers to a file, one per line.","Write loop",["Mode `\"w\"`.","`fprintf(fp, \"%d\\n\", i * i)`.","Close the file."],"FILE *fp = fopen(\"sq.txt\", \"w\");\nfor (int i = 1; i <= 10; i++) fprintf(fp, \"%d\\n\", i * i);\nfclose(fp);"),
 ("Count the lines in a text file.","Read loop",["Read one character at a time.","Count `'\\n'`.","Stop at EOF."],"int ch, lines = 0;\nwhile ((ch = fgetc(fp)) != EOF)\n    if (ch == '\\n') lines++;"),
 ("Find the largest number in a file.","Champion",["Read the first number to start.","Then compare each next one.","Handle the empty file."],"int x, max;\nif (fscanf(fp, \"%d\", &max) == 1)\n    while (fscanf(fp, \"%d\", &x) == 1)\n        if (x > max) max = x;"),
 ("Count how often each letter appears in a file.","Frequency array",["`int f[26] = {0};`","Convert with `tolower`.","`f[ch - 'a']++` for letters only."],"int f[26] = {0}, ch;\nwhile ((ch = fgetc(fp)) != EOF) {\n    ch = tolower(ch);\n    if (ch >= 'a' && ch <= 'z') f[ch - 'a']++;\n}"),
 ("Copy one file into another, names from the command line.","Read loop",["`argc` must be 3.","Open both and check both.","`fgetc` then `fputc` until EOF."],"int ch;\nwhile ((ch = fgetc(in)) != EOF)\n    fputc(ch, out);"),
 ("Search a file of names for a given word.","Linear search",["Read word by word with `fscanf(\"%s\")`.","Compare with `strcmp`.","Stop when found."],"char w[50]; int found = 0;\nwhile (fscanf(fp, \"%49s\", w) == 1)\n    if (strcmp(w, key) == 0) { found = 1; break; }")])
D["06/fn"]=dict(keys=["bsearch","bubble","insertion","search"],
 lead="Searching and sorting are about <b>fewer comparisons</b>. Ask: what do I know about the data? If it is sorted, halve the range. If not, compare and move values until it is.",
 wp="Find 23 in a sorted list with binary search.",
 work=["“The array is sorted. Tell me the index of 23, or -1.”",
  "Input: sorted array and a key. Output: the index or -1.",
  "2 5 8 12 16 23 38 56: middle is 12, 23 is bigger, so keep the right half.",
  "<b>Halve the range</b>: compare with the middle, throw away half every time.",
  "low = 0, high = n-1. While low <= high: mid, compare, move low or high.",
  "Code it. Traps: `low < high` instead of `<=`; forgetting `mid + 1` / `mid - 1` (endless loop); unsorted data."],
 probs=[
 ("Print the position of the first occurrence of a value, or -1.","Linear search",["Loop and stop at the first match.","Use `break`.","Start with `pos = -1`."],"int pos = -1;\nfor (int i = 0; i < n; i++)\n    if (a[i] == key) { pos = i; break; }"),
 ("Count the comparisons made by a linear search.","Linear search",["Add a counter.","Increase it before every compare.","Print it after the loop."],"int c = 0;\nfor (int i = 0; i < n; i++) {\n    c++;\n    if (a[i] == key) break;\n}"),
 ("Sort 5 numbers with bubble sort and print them.","Swap neighbours",["Two nested loops.","Compare `a[j]` and `a[j+1]`.","Swap through a spare variable."],"for (int i = 0; i < n - 1; i++)\n    for (int j = 0; j < n - 1 - i; j++)\n        if (a[j] > a[j + 1]) { int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t; }"),
 ("Sort with selection sort and count the swaps.","Pick the smallest",["Find `min` of the rest.","Swap only if `min != i`.","Count each swap."],"for (int i = 0; i < n - 1; i++) {\n    int m = i;\n    for (int j = i + 1; j < n; j++) if (a[j] < a[m]) m = j;\n    if (m != i) { int t = a[i]; a[i] = a[m]; a[m] = t; swaps++; }\n}"),
 ("Insert a new value into an already sorted array.","Slide into place",["Start from the last element.","Shift larger values right.","Put the new value in the gap."],"int j = n - 1;\nwhile (j >= 0 && a[j] > v) { a[j + 1] = a[j]; j--; }\na[j + 1] = v; n++;"),
 ("Write binary search as a recursive function.","Halve the range",["Parameters: `a, low, high, key`.","Base case: `low > high` returns -1.","Call with `mid + 1` or `mid - 1`."],"int bs(int a[], int lo, int hi, int key) {\n    if (lo > hi) return -1;\n    int mid = (lo + hi) / 2;\n    if (a[mid] == key) return mid;\n    if (a[mid] < key) return bs(a, mid + 1, hi, key);\n    return bs(a, lo, mid - 1, key);\n}")])
D["06/an"]=dict(keys=["digits","swap","palin","freq"],
 lead="Revision day: most exam problems are a <b>small number of patterns in disguise</b>. Before coding, name the pattern, then trace it with a table.",
 wp="Is 12321 a palindrome number?",
 work=["“Print Yes if the number reads the same forwards and backwards.”",
  "Input: an integer. Output: Yes or No.",
  "12321 reversed is 12321: Yes. 1234 reversed is 4321: No.",
  "<b>Extract digits</b> and rebuild the number backwards, then compare.",
  "Keep the original. rev = 0. While n > 0: take the last digit, rev = rev * 10 + digit. Compare rev with the original.",
  "Code it. Trap: reducing the same variable you want to compare with later."],
 probs=[
 ("Swap two numbers without a third variable.","Swap",["Use + and -.","a = a + b; b = a - b; a = a - b;","Beware of overflow with huge values."],"a = a + b;\nb = a - b;\na = a - b;"),
 ("Count the digits of a number.","Extract digits",["Divide by 10 until zero.","Count the rounds.","Special case: 0 has one digit."],"int c = 0;\ndo { c++; n /= 10; } while (n > 0);"),
 ("Check whether a string is a palindrome.","Two indices",["Compare first and last.","Move both inward.","Stop when they meet."],"int i = 0, j = strlen(s) - 1, ok = 1;\nwhile (i < j) { if (s[i++] != s[j--]) { ok = 0; break; } }"),
 ("Find the most frequent letter in a word.","Frequency array",["26 counters.","`f[c - 'a']++`.","Then find the biggest counter."],"int f[26] = {0};\nfor (int i = 0; s[i]; i++) f[tolower(s[i]) - 'a']++;"),
 ("Print the sum of digits until a single digit remains.","Extract digits",["Outer loop: while sum > 9.","Inner loop: add the digits.","Replace n with the sum."],"while (n > 9) {\n    int s = 0;\n    while (n > 0) { s += n % 10; n /= 10; }\n    n = s;\n}"),
 ("Rotate an array left by one place.","Swap",["Keep a[0] aside.","Shift everything left.","Put the saved value at the end."],"int t = a[0];\nfor (int i = 0; i < n - 1; i++) a[i] = a[i + 1];\na[n - 1] = t;")])
PATLABEL={"Input → process → output":"formula","Swap":"swap","Order of evaluation":"expr","Test with %":"classify","Extract digits":"digits"}

def section(key,num,d):
    ks=d["keys"]
    steps="".join(f"<li><b>{md(a)}.</b> {md(b)}</li>" for a,b in METHOD)
    rows="".join(f"<tr><th>{html.escape(a)}</th><td>{md(b)}</td></tr>" for (a,_),b in zip(METHOD,d["work"]))
    probs=""
    for i,(t,pat,hs,keyc) in enumerate(d["probs"],1):
        hints="".join(f'<div class="hint"><b>Hint {j}</b> · {md(h)}</div>' for j,h in enumerate(hs,1))
        probs+=f'''  <details class="qa rv"><summary><span>L{i} · {md(t)} <span class="lbtag">{html.escape(pat)}</span></span></summary><div>
    {hints}
    <details class="fold"><summary>Trainer key</summary><div class="body"><pre class="code" data-plain>{html.escape(keyc)}</pre></div></details>
  </div></details>
'''
    return f'''<!-- LB:BEGIN -->
<section class="topic" id="logic">
  <h2><span class="num">{num:02d}</span> Logic Building</h2>
  <p class="lead">{d["lead"]}</p>

  <div class="defcard rv"><b>How to build logic: six steps for any problem</b>
    <ol class="lbsteps">{steps}</ol>
  </div>

  <h3><span class="lbl tech">Worked example</span> {md(d["wp"])}</h3>
  <div class="tbl-wrap rv"><table class="lbwork">{rows}</table></div>

  <h3><span class="lbl tech">Patterns</span> Which pattern fits? Click one to run it</h3>
  <div class="lbgrid" id="lbCards"></div>

  <h3><span class="lbl anim">Pattern Lab</span> Watch the pattern run, step by step</h3>
  <div class="stage rv" id="lbLab">
    <div class="ctrls">
      <select id="lbSel" aria-label="Pattern"></select>
      <span id="lbInWrap"><label id="lbAl">input</label> <input type="text" id="lbA" maxlength="24" aria-label="Input"></span>
      <span id="lbBw" style="display:none"><label id="lbBl">input 2</label> <input type="text" id="lbB" maxlength="8" style="width:90px" aria-label="Second input"></span>
    </div>
    <div class="fcwrap even" style="margin-top:var(--s3)">
      <div><div id="lbPlayer"></div></div>
      <div class="fcside"><pre class="code" id="lbCode" data-plain></pre></div>
    </div>
    <div id="lbCells" class="lbrow"></div>
    <div id="lbVars" class="lbvars"></div>
    <div id="lbOut" class="lbout"></div>
  </div>

  <h3><span class="lbl tech">Problem ladder</span> Six problems, easy to hard</h3>
  <p class="lead">Extra practice for the evening, separate from the class problems. Each is tagged with its <b>pattern</b>. Try, use a hint, then open the trainer key.</p>
{probs}</section>
<!-- LB:END -->
'''

def process(day,kind):
    key=f"{day}/{kind}"; d=D[key]; path=f"{ROOT}/day-{day}/{kind}.html"
    s=open(path,encoding="utf-8").read()
    s=re.sub(r"<!-- LB:BEGIN -->.*?<!-- LB:END -->\n?","",s,flags=re.S)
    s=re.sub(r"<!-- LBCSS:BEGIN -->.*?<!-- LBCSS:END -->\n?","",s,flags=re.S)
    s=re.sub(r"<!-- LBJS:BEGIN -->.*?<!-- LBJS:END -->\n?","",s,flags=re.S)
    s=re.sub(r'\n?<a href="#logic">[^<]*</a>',"",s)
    n=len(re.findall(r'<section class="topic"',s))+1
    sec=section(key,n,d)
    s=s.replace("</main>",sec+"\n</main>",1)
    # toc link: after last existing toc link
    toc=re.search(r'<nav class="toc">(.*?)<h4>Jump</h4>',s,flags=re.S)
    assert toc
    block=toc.group(1); last=list(re.finditer(r'<a href="#[^"]+">[^<]*</a>',block))[-1]
    ins=toc.start(1)+last.end()
    s=s[:ins]+f'\n  <a href="#logic">{n} · Logic Building</a>'+s[ins:]
    s=s.replace("</head>",f"<!-- LBCSS:BEGIN --><style>\n{CSS}\n</style><!-- LBCSS:END -->\n</head>",1)
    boot="window.LB_KEYS="+str(d["keys"]).replace("'",'"')+";"
    js=f"<!-- LBJS:BEGIN --><script>\n{boot}\ndocument.addEventListener('DOMContentLoaded',function(){{\nconst $$=s=>document.querySelectorAll(s);\n{JS}\n}});\n</script><!-- LBJS:END -->\n"
    i=s.rindex("</body>"); s=s[:i]+js+s[i:]
    open(path,"w",encoding="utf-8").write(s); print(key,"sections",n)
if __name__=="__main__":
    for k in sys.argv[1:] or list(D):
        day,kind=k.split("/"); process(day,kind)
