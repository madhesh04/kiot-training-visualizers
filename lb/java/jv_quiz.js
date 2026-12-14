/* ===== Knowledge-check question banks: per section 5 MCQ + 2 output prediction + 2 coding + 1 concept ===== */
(function () {
  "use strict";
  const Q = window.JV.quiz;

  Q.intro = {
    mcq: [
      { q: "Which tool converts `Hello.java` into bytecode?", o: ["`java`", "`javac`", "JRE", "The text editor"], a: 1, e: "`javac` is the compiler in the JDK. It creates `Hello.class`. The `java` command then starts the JVM to run that class." },
      { q: "What does a `.class` file contain?", o: ["Source code", "Bytecode", "Machine code for Windows only", "HTML"], a: 1, e: "A `.class` file holds platform-independent **bytecode**. The JVM on each operating system executes it." },
      { q: "Which statement about JDK, JRE and JVM is correct?", o: ["The JVM contains the JDK", "The JRE contains the JDK", "The JDK contains the JRE, and the JRE contains the JVM", "They are three names for the same thing"], a: 2, e: "JDK = JRE + development tools. JRE = JVM + core libraries. The JVM is the innermost part that executes bytecode." },
      { q: "Why is Java called platform independent?", o: ["The same bytecode runs on any operating system that has a JVM", "Java needs no compiler", "Java works only on Windows", "The source code is converted to machine code once for all systems"], a: 0, e: "You compile once to bytecode. Each operating system has its own JVM that runs that same bytecode: write once, run anywhere." },
      { q: "Which is the classic signature of the `main` method?", o: ["`public static void main(String[] args)`", "`public void main(String[] args)`", "`public static int main(String[] args)`", "`public static void Main(String args)`"], a: 0, e: "The JVM looks for `public` (visible), `static` (no object needed), `void` (returns nothing), `main` (lower case) and `String[] args`. Newer Java versions also accept simpler forms, but the classic one works everywhere." },
    ],
    pred: [
      { q: "What is the output?", code: 'public class Test {\n    public static void main(String[] args) {\n        System.out.print("Hi ");\n        System.out.println("KIOT");\n        System.out.println("Java");\n    }\n}', o: ["Hi KIOT Java", "Hi KIOT\nJava", "Hi\nKIOT\nJava", "HiKIOT\nJava"], a: 1, e: "`print` stays on the same line; `println` prints and then moves to the next line. So `Hi ` and `KIOT` share a line and `Java` is on the next." },
      { q: "The file is saved as `Hello.java`. What happens when you compile it?", code: 'public class Welcome {\n    public static void main(String[] args) {\n        System.out.println("Hi");\n    }\n}', o: ["It prints Hi", "Compile error: the public class `Welcome` must be in `Welcome.java`", "Runtime error", "It compiles with a warning"], a: 1, e: "A `public` class must be in a file with the **same name**. javac reports that class Welcome is public and should be declared in a file named Welcome.java." },
    ],
    code: [
      { t: "Print your name, roll number and department on **three separate lines**.", out: "Asha\n23ECE101\nECE", h: "Use one `println` per line. The class name must match the file name.", sol: 'public class Details {\n    public static void main(String[] args) {\n        System.out.println("Asha");\n        System.out.println("23ECE101");\n        System.out.println("ECE");\n    }\n}' },
      { t: "This program has several errors. Find and fix them (at least three).", lab: "BROKEN PROGRAM", inp: 'public class hello {\n    public static void main(String args) {\n        system.out.println("Hello Java")\n    }\n}', out: "Hello Java", h: "Look at: capital letters in `System`, the end of the statement, the type of `args`, and the class name.", sol: 'public class Hello {\n    public static void main(String[] args) {\n        System.out.println("Hello Java");\n    }\n}', why: "Fixes: `System` needs a capital S · the statement needs a `;` · `main` needs `String[] args` (an array) · class names start with a capital letter and the file must be `Hello.java`." },
    ],
    con: { q: "Explain in your own words why Java is called *write once, run anywhere*. Use the words **bytecode** and **JVM**.", a: "You write and compile the program once. `javac` produces **bytecode** in a `.class` file that is not tied to any operating system. Every operating system has its own **JVM**, which turns that bytecode into machine code for that computer. So the same `.class` file runs on Windows, Linux or macOS without recompiling." },
  };

  Q.types = {
    mcq: [
      { q: "Which of these is **not** a primitive data type?", o: ["`int`", "`boolean`", "`String`", "`char`"], a: 2, e: "`String` is a class (a reference type). The 8 primitives are `byte, short, int, long, float, double, char, boolean`." },
      { q: "How many bytes does an `int` occupy in Java?", o: ["2", "4", "8", "It depends on the operating system"], a: 1, e: "`int` is always 4 bytes (32 bits) on every platform. In C the size can depend on the compiler and machine." },
      { q: "What is the default value of an `int` **field** of a class (declared outside any method)?", o: ["A garbage value", "`null`", "`0`", "It is a compile error"], a: 2, e: "Fields get defaults: `0` for numbers, `false` for boolean, `'\\u0000'` for char, `null` for objects. **Local** variables get no default and must be assigned before use." },
      { q: "Which line causes a **compile error**?", o: ["`double d = 3;`", "`long l = 100;`", "`float f = 3.14;`", "`int x = 'A';`"], a: 2, e: "`3.14` is a `double` literal. Putting it into a `float` is narrowing, so write `3.14f` or cast it. The other lines are widening and compile." },
      { q: "Which `Scanner` method reads a **whole line**, including spaces?", o: ["`next()`", "`nextLine()`", "`nextInt()`", "`readLine()`"], a: 1, e: "`nextLine()` reads up to the end of the line. `next()` reads one token (stops at whitespace)." },
    ],
    pred: [
      { q: "What is the output?", code: "double x = 9.99;\nint y = (int) x;\nSystem.out.println(y);", o: ["10", "9", "9.99", "Compile error"], a: 1, e: "Casting a `double` to `int` **truncates**: the decimal part is cut off, not rounded. 9.99 becomes 9." },
      { q: "What is the output?", code: "byte b = (byte) 130;\nSystem.out.println(b);", o: ["130", "-126", "126", "Compile error"], a: 1, e: "A `byte` holds -128 to 127. 130 is `1000 0010` in binary; as a signed byte that pattern is -126. Narrowing keeps only the low 8 bits." },
    ],
    code: [
      { t: "Read two integers and print their sum, difference and product.", inp: "12 5", out: "Sum = 17\nDifference = 7\nProduct = 60", h: "Use `sc.nextInt()` twice. Put brackets around the arithmetic inside the text.", sol: 'import java.util.Scanner;\n\npublic class Calc {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int a = sc.nextInt();\n        int b = sc.nextInt();\n        System.out.println("Sum = " + (a + b));\n        System.out.println("Difference = " + (a - b));\n        System.out.println("Product = " + (a * b));\n    }\n}', why: 'Brackets matter: `"Sum = " + a + b` would join the digits as text (`Sum = 125`).' },
      { t: "Read an age (int) and then a full name (with spaces). Print `<name> is <age> years old`.", inp: "21\nAsha Raj", out: "Asha Raj is 21 years old", h: "After `nextInt()` the Enter key is still in the buffer. Read and discard it with an extra `nextLine()` before reading the name.", sol: 'Scanner sc = new Scanner(System.in);\nint age = sc.nextInt();\nsc.nextLine();                 // consume the leftover Enter\nString name = sc.nextLine();\nSystem.out.println(name + " is " + age + " years old");' },
    ],
    con: { q: "Why does `int x = 5.7;` fail while `double d = 5;` works? Use the words **widening** and **narrowing**.", a: "`double d = 5;` is **widening**: a smaller type (int) goes into a bigger one (double). Nothing can be lost, so Java does it automatically. `int x = 5.7;` is **narrowing**: a bigger type goes into a smaller one and the decimal part would be lost, so Java refuses unless you say so with a cast: `int x = (int) 5.7;` gives 5." },
  };

  Q.ops = {
    mcq: [
      { q: "What is `10 / 4` in Java when both numbers are `int`?", o: ["2.5", "2", "3", "2.0"], a: 1, e: "`int / int` is **integer division**: the decimals are dropped, not rounded. Use `10 / 4.0` to get 2.5." },
      { q: "What is `-7 % 3`?", o: ["2", "1", "-1", "-2"], a: 2, e: "The result of `%` takes the sign of the **left** operand. -7 = (-2 × 3) + (-1), so the remainder is -1." },
      { q: "`int a = 3, b = 10; if (a > 5 && ++b > 0) { }`  What is `b` afterwards?", o: ["10", "11", "9", "Compile error"], a: 0, e: "`a > 5` is false. `&&` is **short-circuit**: it skips the right side, so `++b` never runs and `b` stays 10." },
      { q: "Which operator has the **lowest** priority (is evaluated last)?", o: ["`*`", "`==`", "`&&`", "`=`"], a: 3, e: "Assignment `=` is last: the right side is fully calculated, then stored. Order (high to low): `* / %`, `+ -`, `< >`, `== !=`, `&&`, `||`, `?:`, `=`." },
      { q: "What is `5 & 3`?", o: ["8", "1", "7", "15"], a: 1, e: "5 = `101`, 3 = `011`. AND keeps a 1 only where **both** bits are 1: `001` = 1." },
    ],
    pred: [
      { q: "What is the output?", code: 'int a = 5;\nint b = a++ + ++a;\nSystem.out.println(a + " " + b);', o: ["6 10", "7 12", "7 11", "6 11"], a: 1, e: "`a++` gives 5 and then `a` becomes 6. `++a` makes `a` 7 and gives 7. So `b = 5 + 7 = 12` and `a = 7`." },
      { q: "What is the output?", code: 'System.out.println(1 + 2 + "Java" + 1 + 2);', o: ["3Java3", "3Java12", "12Java12", "3Java 12"], a: 1, e: "Left to right: `1 + 2` = 3 (numbers). Then `3 + \"Java\"` = `\"3Java\"`, now a String. After that every `+` is **concatenation**: `3Java1`, then `3Java12`." },
    ],
    code: [
      { t: "Read a number and print `Even` or `Odd` using the **ternary operator**.", inp: "7", out: "Odd", h: "`condition ? valueIfTrue : valueIfFalse`. The condition is `n % 2 == 0`.", sol: 'Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nString r = (n % 2 == 0) ? "Even" : "Odd";\nSystem.out.println(r);' },
      { t: "Read three marks (int) and print their **average with two decimals**.", inp: "80 75 90", out: "Average = 81.67", h: "`(a + b + c) / 3` is integer division and drops the decimals. Divide by `3.0` (a double).", sol: 'Scanner sc = new Scanner(System.in);\nint a = sc.nextInt(), b = sc.nextInt(), c = sc.nextInt();\ndouble avg = (a + b + c) / 3.0;      // 3.0, not 3\nSystem.out.printf("Average = %.2f%n", avg);' },
    ],
    con: { q: "Explain the difference between `i++` and `++i`. Give one statement where the result differs.", a: "Both increase `i` by 1. `i++` (post) gives the **old** value to the expression and then increases; `++i` (pre) increases first and gives the **new** value. With `int i = 5; int x = i++;` we get x = 5 and i = 6. With `int x = ++i;` we get x = 6 and i = 6. On a line of its own (`i++;`) there is no difference." },
  };

  Q.decide = {
    mcq: [
      { q: "What must the condition inside `if ( )` be in Java?", o: ["Any int (0 means false)", "A boolean expression", "Any number or character", "A String"], a: 1, e: "Java needs a `boolean`. `if (1)` or `if (x = 5)` do not compile, unlike in C." },
      { q: "In a `switch`, what happens if a matching case has no `break`?", o: ["Compile error", "Execution falls through into the next case", "The switch stops", "Only `default` runs"], a: 1, e: "Without `break`, execution **falls through** and runs the following statements, even those of the next case, until a `break` or the end of the switch." },
      { q: "Which type can **not** be used as a classic `switch` expression?", o: ["`int`", "`char`", "`String`", "`double`"], a: 3, e: "`switch` works with `byte, short, char, int`, their wrapper classes, `String` and `enum`. `float`, `double`, `long` and `boolean` are not allowed." },
      { q: "In an else-if ladder, how many branches can run?", o: ["All the true ones", "At most one", "Exactly two", "It depends on the braces"], a: 1, e: "The first true condition runs its block and all remaining `else if` / `else` parts are skipped. If nothing is true and there is no `else`, none runs." },
      { q: "When is `switch` a better fit than if-else?", o: ["Checking a range such as 60 to 74", "Choosing one of several fixed values (menu option 1 to 4)", "Comparing two doubles", "Checking `a > b`"], a: 1, e: "`switch` is ideal for matching **fixed values** (menu options, day numbers, characters). Ranges and conditions like `a > b` need if-else." },
    ],
    pred: [
      { q: "What is the output?", code: 'int n = 15;\nif (n % 3 == 0) System.out.print("Fizz ");\nif (n % 5 == 0) System.out.print("Buzz");', o: ["Fizz", "Buzz", "Fizz Buzz", "Nothing"], a: 2, e: "These are **two separate** `if` statements, not an else-if. Both conditions are true for 15, so both lines print: `Fizz Buzz`." },
      { q: "What is the output?", code: 'int d = 2;\nswitch (d) {\n    case 1: System.out.print("A");\n    case 2: System.out.print("B");\n    case 3: System.out.print("C"); break;\n    default: System.out.print("D");\n}', o: ["B", "BC", "BCD", "ABC"], a: 1, e: "`case 2` matches and prints B. There is no `break`, so it falls through into `case 3` and prints C, where `break` stops it. `default` is never reached." },
    ],
    code: [
      { t: "Read an age. Print `Eligible` if it is 18 or more, otherwise `Not eligible`.", inp: "17", out: "Not eligible", h: "Use `if (age >= 18) { ... } else { ... }`.", sol: 'Scanner sc = new Scanner(System.in);\nint age = sc.nextInt();\nif (age >= 18) {\n    System.out.println("Eligible");\n} else {\n    System.out.println("Not eligible");\n}' },
      { t: "Read a number from 1 to 7 and print the day name using `switch`. Print `Invalid` for anything else.", inp: "3", out: "Wednesday", h: "One `case` per day, each ending with `break`. Put `default` last.", sol: 'Scanner sc = new Scanner(System.in);\nint day = sc.nextInt();\nswitch (day) {\n    case 1: System.out.println("Monday");    break;\n    case 2: System.out.println("Tuesday");   break;\n    case 3: System.out.println("Wednesday"); break;\n    case 4: System.out.println("Thursday");  break;\n    case 5: System.out.println("Friday");    break;\n    case 6: System.out.println("Saturday");  break;\n    case 7: System.out.println("Sunday");    break;\n    default: System.out.println("Invalid");\n}', why: "Every case ends with `break`, otherwise it would fall through to the next one." },
    ],
    con: { q: "When would you choose `switch` over an else-if ladder? Give one situation where you cannot use `switch`.", a: "Choose `switch` when **one variable** is compared with several **fixed values** (a menu option, a day number, a character): it is shorter and easier to read. You cannot use it for **ranges or conditions** such as `marks >= 75`, or for `double` values: those need `if` / `else if`." },
  };

  Q.loops = {
    mcq: [
      { q: "Which loop is **exit-controlled** (checks the condition after running the body)?", o: ["`for`", "`while`", "`do-while`", "All three"], a: 2, e: "`do-while` runs the body first and checks afterwards. `for` and `while` are entry-controlled: they check first." },
      { q: "What is the minimum number of times a `do-while` body runs?", o: ["0", "1", "2", "It depends on the condition"], a: 1, e: "The body runs once before the condition is ever checked." },
      { q: "How many times does the body of `for (int i = 0; i < 5; i++)` run?", o: ["4", "5", "6", "Infinite"], a: 1, e: "`i` takes the values 0, 1, 2, 3, 4: **5** iterations. At `i = 5` the condition `5 < 5` is false." },
      { q: "What does `continue` do inside a loop?", o: ["Ends the loop", "Skips the rest of this iteration and moves on to the next one", "Restarts the whole loop from the beginning", "Exits the program"], a: 1, e: "`continue` jumps to the update (in a `for` loop) and then the condition check. `break` is the one that ends the loop." },
      { q: "What does `while (true) { ... }` do?", o: ["Never runs", "Runs forever unless `break`, `return` or an exception stops it", "Runs exactly once", "Gives a compile error"], a: 1, e: "The condition is always true, so only a jump statement (or an exception) can end it. Useful for menus and retry loops." },
    ],
    pred: [
      { q: "What is the output?", code: 'for (int i = 1; i <= 5; i++) {\n    if (i == 3) continue;\n    System.out.print(i + " ");\n}', o: ["1 2 3 4 5", "1 2 4 5", "1 2", "3"], a: 1, e: "When `i` is 3, `continue` skips the print and goes to `i++`. So 3 is missing: `1 2 4 5`." },
      { q: "What is the output?", code: 'int i = 10;\ndo {\n    System.out.print(i + " ");\n    i++;\n} while (i < 5);', o: ["Nothing", "10", "10 11 12 13 14", "An infinite loop"], a: 1, e: "A `do-while` runs the body **first**, then checks. It prints 10, `i` becomes 11, `11 < 5` is false and the loop ends." },
    ],
    code: [
      { t: "Read `n` and print the sum of the numbers 1 to n.", inp: "5", out: "15", h: "Start `sum` at 0 and add `i` inside a `for` loop from 1 to n.", sol: "Scanner sc = new Scanner(System.in);\nint n = sc.nextInt();\nint sum = 0;\nfor (int i = 1; i <= n; i++) {\n    sum += i;\n}\nSystem.out.println(sum);", why: "A formula also works: `n * (n + 1) / 2`." },
      { t: "Read `n` and print a right-angled triangle of stars with `n` rows.", inp: "4", out: "*\n**\n***\n****", h: "Outer loop = rows. Row `i` prints `i` stars. Do not forget `println()` after each row.", sol: 'for (int i = 1; i <= n; i++) {\n    for (int j = 1; j <= i; j++) {\n        System.out.print("*");\n    }\n    System.out.println();\n}' },
    ],
    con: { q: "Compare `for`, `while` and `do-while`. When would you choose each?", a: "`for`: you **know the number of repetitions** (count 1 to n, walk through an array). `while`: repeat **until a condition changes** and it may not run at all (read until the user enters 0). `do-while`: the body must run **at least once**, such as a menu that is shown first and then asks whether to continue. `for` and `while` are **entry-controlled** (check first); `do-while` is **exit-controlled** (check after)." },
  };

  Q.methods = {
    mcq: [
      { q: "What does `void` mean in a method header?", o: ["The method returns an int", "The method returns nothing", "The method has no parameters", "The method is private"], a: 1, e: "`void` is the return type for a method that does not give a value back." },
      { q: "Which method is a valid **overload** of `int add(int a, int b)`?", o: ["`int add(int x, int y)`", "`double add(int a, int b)`", "`double add(double a, double b)`", "`void add(int a, int b)`"], a: 2, e: "Overloads need a **different parameter list** (number, type or order). A different return type alone, or different parameter names, is not enough and gives a compile error." },
      { q: "How does Java pass arguments to methods?", o: ["By reference only", "By value (a copy is passed)", "By address using pointers", "It depends on the data type"], a: 1, e: "Java is always **pass by value**. For primitives the value is copied. For objects the *reference* is copied, so the method can change the object but cannot make the caller's variable point somewhere else." },
      { q: "How do you call a `static` method `square` of class `Calc` from another class?", o: ["`new Calc().square(4)` only", "`Calc.square(4)`", "`square.Calc(4)`", "You cannot call it"], a: 1, e: "A static method belongs to the class, so you call it with the **class name**: `Calc.square(4)`. Calling it through an object compiles but is poor style." },
      { q: "A method declared as `int f()` must...", o: ["print an int", "return an int on every possible path", "take an int parameter", "be static"], a: 1, e: "A non-void method must return a value of its return type on **every** path, otherwise the compiler reports a missing return statement." },
    ],
    pred: [
      { q: "What is the output?", code: 'static int f(int x) { x = x * 2; return x; }\n\npublic static void main(String[] args) {\n    int n = 4;\n    int r = f(n);\n    System.out.println(n + " " + r);\n}', o: ["8 8", "4 8", "4 4", "8 4"], a: 1, e: "`f` receives a **copy** of `n`. It doubles its own copy and returns 8, but `n` in `main` stays 4. Output: `4 8`." },
      { q: "What is the output of the three calls?", code: 'static void show(int x)    { System.out.println("int " + x); }\nstatic void show(double x) { System.out.println("double " + x); }\n\n// in main:\nshow(5);\nshow(5.0);\nshow(\'A\');', o: ["int 5\ndouble 5.0\nint 65", "int 5\ndouble 5.0\ndouble 65.0", "int 5\nint 5\nint 65", "Compile error: ambiguous call"], a: 0, e: "`show(5)` matches `int` exactly and `show(5.0)` matches `double`. `'A'` is a `char`: it widens to `int` (code 65) in preference to `double`, so `int 65` is printed." },
    ],
    code: [
      { t: "Write a method `isEven(int n)` that returns `true` for even numbers. Call it from `main` with 8 and 7.", out: "true\nfalse", h: "Return type `boolean`. The expression `n % 2 == 0` is already true or false: return it directly.", sol: "static boolean isEven(int n) {\n    return n % 2 == 0;\n}\n\npublic static void main(String[] args) {\n    System.out.println(isEven(8));\n    System.out.println(isEven(7));\n}" },
      { t: "Write two **overloaded** methods `area`: one for a circle (radius, `double`) and one for a rectangle (length and breadth, `int`). Call both.", out: "78.53981633974483\n12", h: "Same name, different parameter lists: `area(double)` and `area(int, int)`. Use `Math.PI` for the circle.", sol: "static double area(double r) {\n    return Math.PI * r * r;\n}\nstatic int area(int length, int breadth) {\n    return length * breadth;\n}\n\npublic static void main(String[] args) {\n    System.out.println(area(5.0));\n    System.out.println(area(3, 4));\n}" },
    ],
    con: { q: "Why does changing a parameter inside a method not change the caller's variable? Explain what **pass by value** means.", a: "When you call a method, Java **copies the value** of each argument into the matching parameter. The parameter is a separate variable that lives only in the method's own stack frame. Changing it changes only the copy, and when the method returns, the frame disappears. The caller's variable was never touched. That is **pass by value**." },
  };
})();
