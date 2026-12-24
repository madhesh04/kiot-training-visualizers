"""Java cheat sheet (Day 7-14, follows the TOC). Every output and error text is produced by real Java at build time.
Usage: python3 lb/cheatsheet/build.py   -> cheatsheet/index.html + PDF"""
import os, re, sys, html, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "java8"))
import jrun
KW = set("abstract boolean break byte case char class continue default do double else extends final float for if implements import instanceof int interface long new package private protected public return short static super switch this throw try catch void while true false null var".split())
def hl(s):
    out = []
    for m in re.finditer(r'(//[^\n]*)|("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')|(@\w+)|(\b\d[\w.]*)|([A-Za-z_]\w*)|(\s+|.)', s):
        t = html.escape(m.group(0), quote=False)
        c = "cm" if m.group(1) else "st" if m.group(2) else "an" if m.group(3) else "nu" if m.group(4) else None
        if m.group(5): c = "kw" if m.group(5) in KW else "ty" if m.group(5)[0].isupper() else None
        out.append(f'<i class="{c}">{t}</i>' if c else t)
    return "".join(out)
def md(s):
    s = re.sub(r"`([^`]+)`", lambda m: "<code>" + html.escape(m.group(1), quote=False) + "</code>", s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
LONG = []
def pre(c):
    c = re.sub(r'(?<=\S) {2,}//', '  //', c); LONG.extend(l for l in c.split('\n') if len(l) > 54)
    return f'<pre>{hl(c)}</pre>'
def outp(o): return f'<div class="out"><span>Output</span><pre>{html.escape(o)}</pre></div>'
def ind(s, n): return "\n".join((" " * n + l) if l else l for l in s.split("\n"))
def F(body, stdin="", show=True):
    body = body.strip("\n"); o = jrun.run("import java.util.*;\npublic class Main {\n  public static void main(String[] args) {\n" + body + "\n  }\n}\n", stdin)
    return pre(body) + (outp(o) if show else "")
def M(methods, body, stdin="", show=True):
    methods, body = methods.strip("\n"), body.strip("\n")
    o = jrun.run("import java.util.*;\npublic class Main {\n" + methods + "\n  public static void main(String[] args) {\n" + body + "\n  }\n}\n", stdin)
    return pre(methods + "\n\n// in main\n" + body) + (outp(o) if show else "")
def K(classes, body):
    classes, body = classes.strip("\n"), body.strip("\n")
    o = jrun.run("import java.util.*;\n" + classes + "\npublic class Main {\n  public static void main(String[] args) {\n" + body + "\n  }\n}\n")
    return pre(classes + "\n\n// in main\n" + body) + outp(o)
def FULL(src, stdin):
    src = src.strip("\n"); o = jrun.run(src, stdin)
    return pre(src) + f'<div class="out"><span>Input</span><pre>{html.escape(stdin)}</pre></div>' + outp(o)
def err(classes, body):
    """real javac message, or the runtime exception line"""
    d = tempfile.mkdtemp(); p = os.path.join(d, "Main.java")
    open(p, "w").write("import java.util.*;\n" + classes + "\npublic class Main {\n  public static void main(String[] args) {\n" + body + "\n  }\n}\n")
    c = subprocess.run(["javac", "-g", "-d", d, p], capture_output=True, text=True)
    if c.returncode: return re.search(r"error: (.*)", c.stderr).group(1)
    r = subprocess.run(["java", "-cp", d, "Main"], capture_output=True, text=True, input="")
    assert r.returncode, "expected an error: " + body
    return re.search(r'Exception in thread "main" (.*)', r.stderr).group(1).replace("java.lang.", "").replace("java.util.", "")
def ul(*xs): return "<ul>" + "".join(f"<li>{md(x)}</li>" for x in xs) + "</ul>"
def trap(s): return f'<p class="trap"><b>Trap</b> {md(s)}</p>'
def tbl(head, rows, cls=""): return f'<table class="{cls}"><thead><tr>' + "".join(f"<th>{md(h)}</th>" for h in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{md(c)}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table>"
def exprs(rows, pre_=""):
    """rows of (expression, why): the value column is what Java really prints"""
    o = jrun.run("import java.util.*;\npublic class Main {\n  public static void main(String[] args) {\n" + pre_ + "\n" + "\n".join(f"System.out.println({e});" for e, _ in rows) + "\n  }\n}\n").split("\n")
    assert len(o) == len(rows); return [[f"`{e}`", f"`{v}`", w] for (e, w), v in zip(rows, o)]
def card(t, *body, wide=False): return f'<div class="card{" wide" if wide else ""}"><h3>{md(t)}</h3>{"".join(body)}</div>'
SECS = []
def sec(i, day, title, *cards): SECS.append((i, day, title, "".join(cards)))

sec("d7", "Day 7", "Java fundamentals",
 card("JDK, JRE, JVM", ul("**JDK** = JRE + tools such as `javac` (write and compile)", "**JRE** = JVM + libraries (run)", "**JVM** runs the bytecode", "`Main.java` → `javac` → `Main.class` (bytecode) → JVM. The same bytecode runs on any system with a JVM.")),
 card("Program skeleton with input", FULL('''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        sc.nextLine();          // eat the leftover Enter
        String name = sc.nextLine();
        System.out.println(name + " " + n);
    }
}''', "7\nAsha Devi"), ul("`nextInt()`, `nextDouble()`, `next()` (one word), `nextLine()` (whole line)", "One char: `sc.next().charAt(0)`"), trap("`nextLine()` straight after `nextInt()` returns an empty string. Add one extra `nextLine()`.")),
 card("Data types", tbl(["Type", "Size", "Default*", "Example"], [["`byte`", "1 byte", "0", "-128 to 127"], ["`short`", "2 bytes", "0", "-32768 to 32767"], ["`int`", "4 bytes", "0", "about ±2.1 billion"], ["`long`", "8 bytes", "0", "`5000000000L`"], ["`float`", "4 bytes", "0.0", "`3.5f`"], ["`double`", "8 bytes", "0.0", "`3.5`"], ["`char`", "2 bytes", "`'\\u0000'`", "`'A'` (65)"], ["`boolean`", "JVM decides", "false", "`true`"]]), "<p class='note'>*Defaults apply to fields and array elements only. A local variable has no default and must be given a value.</p>"),
 card("Casting", F('''
int a = 7;
double d = a;            // widening: automatic
int b = (int) 9.99;      // narrowing: needs a cast
char c = (char) ('A' + 2);
System.out.println(d + " " + b + " " + c);'''), ul("Order: byte → short → int → long → float → double", "`(int)` cuts the decimal part, it does not round")),
 card("Operators", tbl(["Expression", "Result", "Why"], exprs([("7 / 2", "int / int gives int"), ("7 / 2.0", "one double makes it double"), ("-7 % 3", "sign follows the left number"), ("5 & 3", "0101 & 0011 = 0001"), ("5 | 3", "0111"), ("5 ^ 3", "0110, same bits give 0"), ("1 << 3", "multiply by 2, three times"), ('(5 > 3) ? "yes" : "no"', "ternary")])), ul("`x++` use, then add. `++x` add, then use.", "`&&` and `||` short-circuit: the right side may never run", "Precedence: `++ --` → `* / %` → `+ -` → `< >` → `== !=` → `&&` → `||` → `? :` → `=`")),
 card("if / else-if / switch", F('''
int day = 2;
switch (day) {
    case 1: System.out.print("Mon "); break;
    case 2: System.out.print("Tue ");   // no break!
    case 3: System.out.print("Wed "); break;
    default: System.out.print("Other ");
}'''), trap("Without `break`, the next cases also run (fall-through). `switch` works on int, char, String and enum, but not on long, double or boolean here."), ul("In an else-if ladder only the **first** true block runs, so put the strictest condition first")),
 card("Loops", F('''
for (int i = 1; i <= 3; i++)
    System.out.print(i + " ");
int n = 3;
while (n > 0) { System.out.print(n + " "); n--; }
do { System.out.print("once"); } while (false);'''), ul("`for`: count known. `while`: condition known. `do-while`: runs **at least once**.", "`break` leaves the loop, `continue` skips to the next round"), trap("`for (...);` with a semicolon has an empty body.")),
 card("Methods and overloading", M('''
static int add(int a, int b) { return a + b; }
static double add(double a, double b) {
    return a + b;
}
static void change(int x) { x = 99; }''', '''
int x = 5;
change(x);
System.out.println(add(2, 3) + " " + add(2.5, 1));
System.out.println(x);'''), ul("**Overloading**: same name, different parameter list (number, type or order)", "Java is always **pass by value**: `change(x)` gets a copy", "`static` methods are called without an object"), trap("A different return type **alone** is not overloading. It is a compile error.")),
)

sec("d8", "Day 8", "Arrays: 1D, 2D, jagged",
 card("1D arrays", F('''
int[] a = new int[3];           // 0 0 0
int[] b = {4, 9, 2};
a[0] = 7;
System.out.println(a[0] + " " + a[1]);
System.out.println(b.length);'''), ul("Index goes from `0` to `length - 1`, and the size is fixed", "`length` has **no brackets** for arrays; Strings use `length()`", "`int[] c = b;` copies the **reference**: both names share one array. For a real copy use `b.clone()`.")),
 card("Read, max, min, sum, reverse", F('''
Scanner sc = new Scanner(System.in);
int n = sc.nextInt();
int[] a = new int[n];
for (int i = 0; i < n; i++) a[i] = sc.nextInt();

int max = a[0], min = a[0], sum = 0;
for (int x : a) {
    if (x > max) max = x;
    if (x < min) min = x;
    sum += x;
}
System.out.println(max + " " + min + " " + sum);
for (int i = n - 1; i >= 0; i--)
    System.out.print(a[i] + " ");''', "4\n3 8 1 6"), trap("Start max and min from `a[0]`, not 0. Zero fails when every number is negative.")),
 card("Enhanced for loop", F('''
int[] a = {1, 2, 3};
for (int x : a) x = x * 10;      // changes a copy only
System.out.println(a[0]);'''), ul("Use it to **read** every element", "Use a normal `for` when you need the index, want to change elements, or go backwards")),
 card("Arrays class (`import java.util.*;`)", F('''
int[] a = {5, 1, 4};
Arrays.sort(a);
System.out.println(Arrays.toString(a));
int[] f = new int[3];
Arrays.fill(f, 7);
System.out.println(Arrays.toString(f));
int[] b = {1, 4, 5};
System.out.println(a == b);
System.out.println(Arrays.equals(a, b));'''), trap("`System.out.println(a)` prints something like `[I@1b6d3586`. Use `Arrays.toString(a)`, or `Arrays.deepToString(m)` for 2D.")),
 card("2D and jagged arrays", F('''
int[][] m = {{1, 2, 3}, {4, 5, 6}};
for (int i = 0; i < m.length; i++) {          // rows
    for (int j = 0; j < m[i].length; j++)     // columns
        System.out.print(m[i][j] + " ");
    System.out.println();
}
int[][] j = new int[3][];                     // jagged
for (int i = 0; i < 3; i++) j[i] = new int[i + 1];
System.out.println(j[2].length);'''), ul("`m.length` = rows, `m[i].length` = columns in row i"), trap("In `new int[3][]` each row is `null` until you create it.")),
)

sec("d9", "Day 9", "Array problem solving",
 card("Two pointers: pair with target sum", F('''
int[] a = {1, 3, 4, 6, 9};      // must be SORTED
int target = 10, l = 0, r = a.length - 1;
while (l < r) {
    int s = a[l] + a[r];
    if (s == target) {
        System.out.println(a[l] + " " + a[r]);
        break;
    }
    if (s < target) l++;        // need a bigger sum
    else r--;                   // need a smaller sum
}''')),
 card("Two pointers: reverse in place", F('''
int[] a = {1, 2, 3, 4};
for (int l = 0, r = a.length - 1; l < r; l++, r--) {
    int t = a[l]; a[l] = a[r]; a[r] = t;
}
System.out.println(Arrays.toString(a));''')),
 card("Move zeros to the end", F('''
int[] a = {0, 5, 0, 3, 8};
int k = 0;                       // next place for a non-zero
for (int x : a) if (x != 0) a[k++] = x;
while (k < a.length) a[k++] = 0;
System.out.println(Arrays.toString(a));''')),
 card("Prefix sum: range queries", F('''
int[] a = {2, 4, 1, 5};
int[] p = new int[a.length + 1];
for (int i = 0; i < a.length; i++)
    p[i + 1] = p[i] + a[i];
int l = 1, r = 3;                // sum of a[1..3]
System.out.println(p[r + 1] - p[l]);'''), ul("Build once O(n), then each query is O(1)", "Sum of `a[l..r]` = `p[r+1] - p[l]`")),
 card("Equilibrium index", F('''
int[] a = {1, 3, 5, 2, 2};
int total = 0, left = 0;
for (int x : a) total += x;
for (int i = 0; i < a.length; i++) {
    if (left == total - left - a[i]) {
        System.out.println(i);
        break;
    }
    left += a[i];
}'''), ul("Left sum = right sum, and `a[i]` itself is in neither")),
 card("Frequency counting", F('''
int[] a = {2, 5, 2, 3, 5, 2};
int[] c = new int[10];           // values are 0 to 9
for (int x : a) c[x]++;
for (int v = 0; v < c.length; v++)
    if (c[v] > 0)
        System.out.print(v + "=" + c[v] + " ");'''), trap("The count array needs size **max value + 1**, not the number of elements.")),
)

sec("d10", "Day 10", "Strings",
 card("Immutability and the String pool", F('''
String s = "java";
s.toUpperCase();                 // result thrown away
System.out.println(s);
String a = "hi", b = "hi", c = new String("hi");
System.out.println(a == b);
System.out.println(a == c);
System.out.println(a.equals(c));'''), ul("A String never changes. Methods return a **new** String: `s = s.toUpperCase();`", "Literals share one object in the pool; `new` always makes another object"), trap("`==` compares references. Compare text with `equals()`.")),
 card("Common String methods", tbl(["For `s = \"Hello Java\"`", "Result", "Note"], exprs([("s.length()", "with brackets"), ("s.charAt(1)", "index starts at 0"), ("s.substring(0, 4)", "end index not included"), ("s.substring(6)", "from 6 to the end"), ("s.indexOf('a')", "first match, -1 if absent"), ("s.contains(\"Java\")", ""), ("s.toLowerCase()", ""), ("s.replace('l', 'L')", "every match"), ("s.split(\" \").length", "gives String[]"), ("\"  hi \".trim()", "removes outer spaces"), ("\"apple\".compareTo(\"banana\")", "negative: comes first"), ("\"Hi\".equalsIgnoreCase(\"hI\")", "")], 'String s = "Hello Java";')), ul("String → int: `Integer.parseInt(\"42\")`", "int → String: `String.valueOf(42)`", "String ↔ char[]: `s.toCharArray()`, `new String(arr)`")),
 card("StringBuilder", F('''
StringBuilder sb = new StringBuilder("abc");
sb.append("de").insert(0, "X").deleteCharAt(1);
System.out.println(sb);
sb.setCharAt(0, 'Z');
System.out.println(sb.reverse());
System.out.println(sb.length());'''), tbl(["", "String", "StringBuilder", "StringBuffer"], [["Can change?", "No", "Yes", "Yes"], ["Thread-safe", "Yes", "No", "Yes"], ["Speed in loops", "Slow", "**Fastest**", "Slower"]]), trap("`StringBuilder` does not compare text with `equals()`. Use `sb.toString().equals(...)`.")),
 card("Character methods", tbl(["Expression", "Result", "Note"], exprs([("Character.isDigit('7')", ""), ("Character.isLetter('x')", ""), ("Character.isLetterOrDigit('#')", ""), ("Character.isUpperCase('a')", ""), ("Character.toUpperCase('b')", ""), ("'7' - '0'", "digit char to int"), ("'d' - 'a'", "letter to index 0 to 25"), ("(char) ('a' + 3)", "index back to letter")]))),
 card("Letter frequency", F('''
String s = "banana";
int[] f = new int[26];
for (char ch : s.toCharArray()) f[ch - 'a']++;
for (int i = 0; i < 26; i++)
    if (f[i] > 0)
        System.out.print((char) (i + 'a') + ":"
            + f[i] + " ");'''), ul("Works for lowercase only. For any character use `int[256]` and `f[ch]++`.")),
 card("Sliding window: max sum of k elements", F('''
int[] a = {2, 1, 5, 1, 3};
int k = 3, sum = 0;   // first window:
for (int i = 0; i < k; i++) sum += a[i];
int best = sum;
for (int i = k; i < a.length; i++) {
    sum += a[i] - a[i - k];                  // add new, drop old
    best = Math.max(best, sum);
}
System.out.println(best);''')),
)

sec("d11", "Day 11", "Classes and encapsulation",
 card("Class, object, `this`, `static`", K('''
class Student {
    String name;               // one per object
    static int count = 0;      // one shared by the class

    Student(String name) {
        this.name = name;      // field = parameter
        count++;
    }
    void show() { System.out.println(name); }
}''', '''
Student a = new Student("Asha");
Student b = new Student("Ravi");
b.show();
System.out.println(Student.count);'''), ul("`this` = the current object", "A static method cannot use `this` or non-static members directly"), trap("`name = name;` without `this` assigns the parameter to itself. The field stays `null`.")),
 card("Stack and heap", K('''
class Box { int v = 1; }''', '''
Box p = new Box();
Box q = p;               // same object, two references
q.v = 50;
System.out.println(p.v);'''), ul("**Stack**: method calls, local variables, references", "**Heap**: objects and their fields, arrays", "An object with no reference left can be garbage collected")),
 card("Constructors", K('''
class Pen {
    String color; int price;

    // calls the constructor below
    Pen() { this("blue", 10); }
    Pen(String color, int price) {
        this.color = color; this.price = price;
    }
    // copy constructor
    Pen(Pen o) { this(o.color, o.price); }
}''', '''
Pen a = new Pen();
Pen b = new Pen(a);
b.price = 25;
System.out.println(a.color + " " + a.price);
System.out.println(b.price);'''), ul("Same name as the class, **no return type**, runs on `new`", "Java adds a default constructor **only if you write none**", "`this(...)` must be the **first line**"), trap("`void Pen() { }` is a normal method, not a constructor.")),
 card("Access modifiers", tbl(["Modifier", "Same class", "Same package", "Subclass, other package", "Everywhere"], [["`private`", "✓", "", "", ""], ["(none)", "✓", "✓", "", ""], ["`protected`", "✓", "✓", "✓", ""], ["`public`", "✓", "✓", "✓", "✓"]])),
 card("Encapsulation and validation", K('''
class Account {
    private int balance;

    public int getBalance() { return balance; }
    public void deposit(int amt) {
        if (amt <= 0) {
            System.out.println("Invalid");
            return;
        }
        balance += amt;
    }
}''', '''
Account a = new Account();
a.deposit(500);
a.deposit(-20);
System.out.println(a.getBalance());'''), ul("`private` fields + `public` getters and setters", "The setter is the gate: check the value before you store it")),
)

sec("d12", "Day 12", "Inheritance and polymorphism",
 card("`extends`, `super`, constructor order", K('''
class Animal {
    String type = "animal";
    Animal(String n) {
        System.out.println("Animal " + n);
    }
    void sound() {
        System.out.println("some sound");
    }
}
class Dog extends Animal {
    String type = "dog";
    Dog() {
        super("Tom");               // must be first
        System.out.println("Dog");
    }
    @Override void sound() {
        super.sound();              // parent version
        System.out.println("Woof " + super.type);
    }
}''', '''
new Dog().sound();'''), ul("Constructors run **parent first**, then child", "If you write no `super(...)`, Java adds `super()`. This fails when the parent has no no-argument constructor.", "Constructors and `private` members are not inherited")),
 card("Types of inheritance", tbl(["Type", "Shape", "With classes?"], [["Single", "A → B", "Yes"], ["Multilevel", "A → B → C", "Yes"], ["Hierarchical", "A → B, A → C", "Yes"], ["Multiple", "A, B → C", "**No** (use interfaces)"]]), ul("Why not? If A and B both have `show()`, C would not know which to use (the diamond problem).")),
 card("Overloading vs overriding", tbl(["", "Overloading", "Overriding"], [["Where", "Usually the same class", "Parent and child"], ["Parameters", "**Different**", "**Same**"], ["Return type", "Can be anything", "Same (or a subtype)"], ["Decided at", "Compile time", "Run time"], ["Access", "Any", "Cannot be weaker"], ["`static`, `final`, `private`", "Can be overloaded", "Cannot be overridden"]])),
 card("Upcasting and dynamic dispatch", K('''
class Shape {
    String name = "shape";
    void draw() { System.out.println("Shape"); }
    static void info() {
        System.out.println("Shape info");
    }
}
class Circle extends Shape {
    String name = "circle";
    @Override
    void draw() { System.out.println("Circle"); }
    static void info() {
        System.out.println("Circle info");
    }
    void roll() { }
}''', '''
Shape s = new Circle();           // upcasting
s.draw();                         // object decides
System.out.println(s.name);       // type decides
Shape.info();
if (s instanceof Circle) ((Circle) s).roll();'''), ul("**Method** call: the real object decides", "**Field** or **static** method: the reference type decides"), trap("`s.roll()` does not compile: `Shape` has no `roll()`, even though the object is a Circle.")),
 card("`final` keyword", tbl(["On", "Meaning"], [["variable", "value cannot be changed after it is set"], ["method", "cannot be overridden (can still be overloaded)"], ["class", "cannot be extended, for example `String`"]]), trap("`final int[] a` still allows `a[0] = 5`. Only the reference is fixed.")),
)

sec("d13", "Day 13", "Abstraction and interfaces",
 card("Abstract class, constructor, template style", K('''
abstract class Report {
    String title;
    Report(String t) { title = t; }     // allowed

    abstract String body();             // child must write

    final void print() {                // template: fixed steps
        System.out.println("== " + title);
        System.out.println(body());
    }
}
class Sales extends Report {
    Sales() { super("Sales"); }
    String body() { return "Sold 40"; }
}''', '''
Report r = new Sales();
r.print();'''), ul("Cannot use `new` on it, but it **can** have a constructor, fields and normal methods", "A class with an abstract method must be declared `abstract`", "A child must write every abstract method, or be abstract too", "An abstract method cannot be `private`, `static` or `final`")),
 card("Interface array: one loop, many classes", K('''
interface Shape { double area(); }
class Sq implements Shape {
    int s; Sq(int s) { this.s = s; }
    public double area() { return s * s; }
}
class Rect implements Shape {
    int l, b;
    Rect(int l, int b) { this.l = l; this.b = b; }
    public double area() { return l * b; }
}''', '''
Shape[] a = { new Sq(3), new Rect(2, 5) };
double t = 0;
for (Shape x : a) t += x.area();
System.out.println(t);''')),
 card("Interface and multiple inheritance", K('''
interface Camera {
    int MAX = 10;                       // public static final
    void click();                       // public abstract
    default void start() {
        System.out.println("Camera on");
    }
    static void help() {
        System.out.println("Help");
    }
}
interface Player {
    default void start() {
        System.out.println("Player on");
    }
}
class Phone implements Camera, Player {
    public void click() {
        System.out.println("Click");
    }
    public void start() {               // clash: must override
        Camera.super.start();
        Player.super.start();
    }
}''', '''
Camera c = new Phone();
c.click();
c.start();
Camera.help();                          // interface name only
System.out.println(Camera.MAX);'''), trap("The class must write `public` on interface methods. Without it the access is weaker, and it does not compile."), ul("Order: `class A extends B implements C, D`", "An interface **extends** other interfaces")),
 card("Abstract class vs interface", tbl(["", "Abstract class", "Interface"], [["Keyword", "`extends`", "`implements`"], ["How many?", "**One**", "**Many**"], ["Fields", "Any", "Constants only"], ["Constructor", "**Yes**", "No"], ["Methods with body", "Normal methods", "`default`, `static`, `private`"], ["Access of methods", "Any", "`public` by default"], ["Use it for", "is-a, shared state and code", "can-do, a contract"]])),
)

sec("d14", "Day 14", "Comparable, Comparator, lambda",
 card("Comparable: the natural order", K('''
class Student implements Comparable<Student> {
    String name; int marks;
    Student(String n, int m) { name = n; marks = m; }

    public int compareTo(Student o) {
        // ascending
        return Integer.compare(this.marks, o.marks);
    }
    public String toString() {
        return name + ":" + marks;
    }
}''', '''
Student[] a = { new Student("Ravi", 82),
    new Student("Asha", 95),
    new Student("Meena", 71) };
Arrays.sort(a);
System.out.println(Arrays.toString(a));'''), ul("Result **negative**: this comes first. **Zero**: equal. **Positive**: this comes after.", "Descending: swap the two arguments"), trap("Sorting objects without `Comparable` or a `Comparator` compiles, then throws `ClassCastException`.")),
 card("Comparator: any other order", K('''
class Item {
    String name; int price;
    Item(String n, int p) { name = n; price = p; }
    public String toString() {
        return name + ":" + price;
    }
}
class ByName implements Comparator<Item> {
    public int compare(Item a, Item b) {
        return a.name.compareTo(b.name);
    }
}''', '''
Item[] a = { new Item("Pen", 10),
    new Item("Bag", 900), new Item("Cap", 5) };
Arrays.sort(a, new ByName());
System.out.println(Arrays.toString(a));
// price, high to low
Arrays.sort(a, (x, y) -> y.price - x.price);
System.out.println(Arrays.toString(a));'''), tbl(["", "Comparable", "Comparator"], [["Package", "`java.lang`", "`java.util`"], ["Method", "`compareTo(o)`", "`compare(a, b)`"], ["Written in", "The class itself", "A separate class or lambda"], ["Orders", "One", "Many"]])),
 card("Functional interface and lambda", K('''
@FunctionalInterface
interface Calc {
    // exactly ONE abstract method
    int apply(int a, int b);
}''', '''
Calc add = (a, b) -> a + b;
Calc max = (a, b) -> {
    if (a > b) return a;
    return b;
};
System.out.println(add.apply(4, 5));
System.out.println(max.apply(4, 5));'''), ul("`(parameters) -> expression` or `(parameters) -> { statements; return x; }`", "One parameter: brackets are optional, `x -> x * x`. None: `() -> 5`.", "It can still have any number of `default` and `static` methods", "Built-in examples: `Runnable`, `Comparator`"), trap("With `{ }` you must write `return`. Outer local variables used in a lambda must not change.")),
)

E = [
 ("`int x = 5.5;`", err("", "int x = 5.5;"), "Cast it, or use `double`"),
 ("Local variable used before it has a value", err("", "int x; System.out.println(x);"), "Give it a value first"),
 ("Method with a missing `return`", err("class T { int f(int a) { if (a > 0) return 1; } }", ""), "Return on every path"),
 ("Wrong name or missing import", err("", "System.out.println(total);"), "Check spelling, case and imports"),
 ("`new Shape()` on an abstract class", err("abstract class Shape { }", "new Shape();"), "Create a child object"),
 ("Child skips an abstract method", err("abstract class Shape { abstract int area(); }\nclass Sq extends Shape { }", ""), "Write the method"),
 ("Interface method without `public`", err("interface Pay { void pay(); }\nclass Upi implements Pay { void pay() { } }", ""), "Add `public`"),
 ("Reading a `private` field outside", err("class A { private int v; }", "System.out.println(new A().v);"), "Use the getter"),
 ("Changing a `final` variable", err("", "final int m = 1; m = 2;"), "Remove `final`, or don't assign again"),
 ("Overriding a `final` method", err("class A { final void f() { } }\nclass B extends A { void f() { } }", ""), "Use another name"),
]
R = [
 ("`a[3]` in an array of 3", err("", "int[] a = new int[3]; a[3] = 1;"), "Loop with `i < a.length`"),
 ("`\"abc\".charAt(5)`", err("", 'System.out.println("abc".charAt(5));'), "Loop with `i < s.length()`"),
 ("Method call on `null`", err("", "String[] s = new String[1]; s[0].length();"), "Create the object first"),
 ("`10 / 0` with ints", err("", "int z = 0; System.out.println(10 / z);"), "Check for zero"),
 ("`Integer.parseInt(\"4a\")`", err("", 'Integer.parseInt("4a");'), "Digits only"),
]
TR = exprs([('1 + 2 + "3"', "left to right: 3, then join"), ('"1" + 2 + 3', "String first, so everything joins"), ("'a' + 1", "char + int gives int"), ('"" + \'a\' + 1', "String join"), ("(int) 'A'", "character code"), ("10 / 4 * 4", "2 * 4"), ("5 + 3 * 2 - 1", "* first"), ("i++ + ++i", "i = 5: 5 + 7"), ("(byte) 130", "overflow wraps round"), ("Integer.MAX_VALUE + 1", "int overflow"), ("0.1 + 0.2 == 0.3", "double is not exact"), ("10 / 0.0", "no exception with double"), ('"abc".substring(1, 1).length()', "empty string"), ("new int[2][3].length", "rows")], "int i = 5;")

P = [
 ("Reverse a number, palindrome", F('''
int n = 1221, t = n, rev = 0;
while (t > 0) {
    rev = rev * 10 + t % 10;
    t /= 10;
}
System.out.println(rev + " " + (rev == n));''')),
 ("Prime check", M('''
static boolean isPrime(int n) {
    if (n < 2) return false;
    for (int i = 2; i * i <= n; i++)
        if (n % i == 0) return false;
    return true;
}''', 'System.out.println(isPrime(29) + " " + isPrime(1));')),
 ("GCD and LCM", M('''
static int gcd(int a, int b) {
    return b == 0 ? a : gcd(b, a % b);
}''', '''
int g = gcd(12, 18);
System.out.println(g + " " + 12 * 18 / g);''')),
 ("Second largest", F('''
int[] a = {9, 4, 9, 7};
int m1 = Integer.MIN_VALUE, m2 = m1;
for (int x : a) {
    if (x > m1) { m2 = m1; m1 = x; }
    else if (x > m2 && x != m1) m2 = x;
}
System.out.println(m2);''')),
 ("Palindrome string", F('''
String s = "madam";
int l = 0, r = s.length() - 1;
while (l < r && s.charAt(l) == s.charAt(r)) {
    l++; r--;
}
System.out.println(l >= r);''')),
 ("Anagram", F('''
char[] x = "listen".toCharArray();
char[] y = "silent".toCharArray();
Arrays.sort(x); Arrays.sort(y);
System.out.println(Arrays.equals(x, y));''')),
 ("First non-repeating letter", F('''
String s = "swiss";
char ans = '-';
for (char c : s.toCharArray())
    if (s.indexOf(c) == s.lastIndexOf(c)) {
        ans = c;
        break;
    }
System.out.println(ans);''')),
 ("Reverse each word", F('''
String s = "java is fun";
StringBuilder out = new StringBuilder();
for (String w : s.split(" "))
    out.append(new StringBuilder(w).reverse())
       .append(" ");
System.out.println(out.toString().trim());''')),
 ("Matrix transpose", F('''
int[][] m = {{1, 2, 3}, {4, 5, 6}};
for (int j = 0; j < m[0].length; j++) {
    for (int i = 0; i < m.length; i++)
        System.out.print(m[i][j] + " ");
    System.out.println();
}''')),
]
ESS = [
 card("Printing with printf", F('''
int total = 17, n = 4;
double avg = (double) total / n;
System.out.printf("%.2f%n", avg);
System.out.printf("%d items, %s%n", n, "ok");
System.out.printf("Discount: %.1f%%%n", 12.5);'''),
   ul("`%d` whole number, `%.2f` two decimals, `%s` text", "`%n` new line, `%%` prints a `%` sign")),
 card("Long running product", F('''
int[] a = {2000, 3000, 4000};
long product = 1;  // start at 1, not 0
int wrong = 1;
for (int x : a) { product *= x; wrong *= x; }
System.out.println(product);
System.out.println(wrong);  // int overflow''')),
 card("Reading line by line", FULL('''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String title = sc.nextLine();
        String city = sc.nextLine();
        double price =
            Double.parseDouble(sc.nextLine());
        System.out.println("[" + title + "]");
        System.out.println(city + " " + price);
    }
}''', "\nNew Delhi\n45.5"), trap("`next()` skips blank lines, so an empty value is lost. Use `nextLine()` for every line.")),
 card("null and empty checks", M('''
static String check(String s) {
    if (s == null || s.isEmpty()) return "missing";
    else return "ok";
}''', '''
System.out.println(check(null));
System.out.println(check(""));
System.out.println(check("A1"));'''), ul("Check `null` first. `s.isEmpty()` on `null` throws an exception.", "To check in order, use `if / else if`: the first failed rule wins.")),
 card("Flag: is it in a set of characters?", F('''
String marks = ".,;?";
String s = "Hello, world";
boolean found = false;
for (int i = 0; i < s.length(); i++)
    if (marks.indexOf(s.charAt(i)) >= 0) {
        found = true;
        break;
    }
System.out.println(found);''')),
 card("Collect characters, or print -1", F('''
String s = "code";
String digits = "0123456789";
StringBuilder out = new StringBuilder();
for (char c : s.toCharArray())
    if (digits.indexOf(c) >= 0) out.append(c);
if (out.length() == 0) System.out.println(-1);
else System.out.println(out);''')),
 card("Filter into new rows (jagged)", F('''
int[][] a = {{5, 8, 15}, {1, 2}};
int[][] b = new int[a.length][];
for (int i = 0; i < a.length; i++) {
    int count = 0;  // 1. count the matches
    for (int x : a[i]) if (x % 5 == 0) count++;
    b[i] = new int[count];  // 2. exact size
    int k = 0;              // 3. copy them
    for (int x : a[i])
        if (x % 5 == 0) b[i][k++] = x;
}
for (int[] row : b) {
    if (row.length == 0) System.out.print(-1);
    for (int j = 0; j < row.length; j++)
        {
        if (j > 0) System.out.print(" ");
        System.out.print(row[j]);
    }
    System.out.println();
}'''), ul("`x % 2 == 0` means even. A row can have size 0.", "Print the space **before** every value except the first, so no space trails.")),
]
sec("ess", "Exam essentials", "Input, output and checks", *ESS)
sec("last", "Final revision", "Traps and templates",
 card("What does it print?", tbl(["Expression", "Prints", "Why"], TR)),
 card("Compile errors", tbl(["Cause", "javac says", "Fix"], [[a, f"`{b}`", c] for a, b, c in E], "wrap")),
 card("Runtime exceptions", tbl(["Cause", "Exception", "Fix"], [[a, f"`{b}`", c] for a, b, c in R], "wrap")),
 card("In the exam", ul("**MCQs**: trace on paper. Check int division, `==` on Strings, missing `break`, and which object a reference really points to.", "**Coding**: read the input and output format twice, then write the skeleton first: Scanner, input loop, logic, print.", "Match the output exactly: spaces, new lines and capital letters.", "Test n = 1, all equal, negatives and zero.", "Use the class name the question or platform asks for (usually `Main`). A constructor's name must match its class.")),
 *[card(t, b) for t, b in P])

CSS = open(os.path.join(HERE, "style.css"), encoding="utf8").read()
import base64
FONT = "@font-face{font-family:Inconsolata;src:url(data:font/woff2;base64," + base64.b64encode(open(os.path.join(HERE, "inconsolata-latin-400-normal.woff2"), "rb").read()).decode() + ") format('woff2')}"
nav = "".join(f'<a href="#{i}">{d}</a>' for i, d, _, _ in SECS)
PDF = "Java_Cheat_Sheet_Day_7_to_14.pdf"
page = f'''<!DOCTYPE html>
<html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Java Cheat Sheet: Day 7 to 14 | KIOT Training</title><style>{FONT}{CSS}</style></head><body>
<header class="bar"><a class="home" href="../index.html">← All days</a><nav>{nav}</nav><a class="btn" href="{PDF}" download>PDF</a><button class="btn" id="th" aria-label="Light or dark theme">◐</button></header>
<main><div class="top"><h1>Java Cheat Sheet</h1><p>KIOT Batch 2028 · Day 7 to Day 14 · Assessment: 20 MCQs + 5 coding problems, 50 marks</p></div>
{"".join(f'<section id="{i}"><h2><span>{d}</span>{t}</h2><div class="cards">{b}</div></section>' for i, d, t, b in SECS)}
</main><script>
(function(){{var r=document.documentElement;try{{var s=localStorage.getItem("cs-theme");if(s)r.dataset.theme=s}}catch(e){{}}
document.getElementById("th").onclick=function(){{r.dataset.theme=r.dataset.theme==="dark"?"light":"dark";try{{localStorage.setItem("cs-theme",r.dataset.theme)}}catch(e){{}}}}}})();
</script></body></html>'''
out = os.path.join(ROOT, "cheatsheet"); f = os.path.join(out, "index.html"); open(f, "w", encoding="utf8").write(page)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(); g.goto("file://" + f)
    g.pdf(path=os.path.join(out, PDF), format="A4", print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template="<span></span>",
          footer_template='<div style="font:7pt sans-serif;color:#666;width:100%;text-align:center">Java Cheat Sheet · KIOT · <span class="pageNumber"></span> / <span class="totalPages"></span></div>')
    b.close()
print("built", len(page)); print("\n".join(LONG))
