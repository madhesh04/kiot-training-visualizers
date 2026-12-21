import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "java8"))
from h8 import *
S = []

S.append(section("plan", 1, "Learning planner", "This afternoon your objects learn to <b>start correctly</b> and to <b>protect their data</b>. <b>Constructors</b> set up a new object, <b>this()</b> chaining and the <b>copy constructor</b> avoid repeated code, <b>access modifiers</b> with <b>getters and setters</b> hide the fields (encapsulation), and <b>validation</b> in setters keeps the data correct. Tick a topic when you finish its check.", [
  '<div class="stage rv" data-planner></div>',
  '<div class="grid2 rv"><div class="callout"><b>This morning</b>You made objects with <code>new Student()</code> and then filled the fields line by line. It is easy to forget a field, and anyone can write <code>s.marks = -999</code>. Today fixes both problems.</div>'
  '<div class="callout ok"><b>The two ideas</b><br>1. <b>Constructor</b>: the object is created already filled in.<br>2. <b>Encapsulation</b>: fields are <b>private</b>; the class decides how they may change.</div></div>',
]))

# ------------------------------------------------------------------ 1 constructors
S.append(section("ctor", 2, "Constructors: default, parameterised and overloaded", "A <b>constructor</b> is a special block of code that runs <b>automatically</b> every time you write <code>new</code>. Its job is to give the new object a correct starting state, so you do not have to assign every field by hand.", [
  defs([("Constructor", "Looks like a method but has the <b>same name as the class</b> and <b>no return type</b> (not even <code>void</code>). Runs once per <code>new</code>."),
        ("Default constructor", "A constructor with <b>no parameters</b>. If you write <b>no</b> constructor at all, Java adds an empty one for you."),
        ("Parameterised constructor", "Takes arguments and uses them to set the fields: <code>Student(String name, int marks)</code>."),
        ("Constructor overloading", "Several constructors in one class with <b>different parameter lists</b> (number, type or order). Java picks the one that matches the arguments.")]),
  real("buying a new phone", "A phone leaves the factory already set up. A <b>default</b> setup gives you standard settings. A <b>parameterised</b> order lets you choose colour and storage. Several order forms for different needs = <b>overloading</b>."),
  syntax("class Student {\n    String name;\n    int marks;\n\n    Student() {                          // default (no-arg)\n        name = \"Unknown\";\n        marks = 0;\n    }\n\n    Student(String name, int marks) {    // parameterised\n        this.name = name;\n        this.marks = marks;\n    }\n}\n\nStudent a = new Student();               // picks the first\nStudent b = new Student(\"Asha\", 80);    // picks the second"),
  table(["Rule", "Detail"], [
    ["Name", "Exactly the class name (same capital letters)"],
    ["Return type", "<b>None</b>. Writing <code>void</code> turns it into an ordinary method"],
    ["Called", "Automatically by <code>new</code>; you cannot call it like a method"],
    ["Compiler's free constructor", "Added <b>only if you write no constructor</b>. As soon as you write one, the free one is gone"],
    ["Overloading", "Different parameter lists. The return type is not involved (there is none)"],
    ["Can it be <code>static</code> / <code>final</code>?", "No"],
  ]),
  demo("ctor", "Three constructors: Java picks one from the arguments (change the inputs)"),
  jprog("Default values versus a constructor", '''
class Student {
    String name;
    int marks;

    Student(String n, int m) {
        name = n;
        marks = m;
    }

    void show() {
        System.out.println(name + " " + marks);
    }
}

public class Main {
    public static void main(String[] args) {
        Student s1 = new Student("Asha", 80);
        Student s2 = new Student("Ravi", 65);
        s1.show();
        s2.show();
    }
}''', [("5–8", "The constructor receives the values and stores them: no more field-by-field assignment in <code>main</code>."), ("17–18", "<code>new Student(...)</code> creates the object <b>and</b> fills it in one line."), ("2", "Names of parameters can differ from the fields (<code>n</code>, <code>m</code>); tomorrow's idiom uses <code>this.name = name</code>.")]),
  jprog("Overloaded constructors", '''
class Box {
    int length, width, height;

    Box() {
        length = width = height = 1;
    }

    Box(int side) {
        length = width = height = side;
    }

    Box(int l, int w, int h) {
        length = l;
        width = w;
        height = h;
    }

    int volume() {
        return length * width * height;
    }
}

public class Main {
    public static void main(String[] args) {
        System.out.println(new Box().volume());
        System.out.println(new Box(4).volume());
        System.out.println(new Box(2, 3, 5).volume());
    }
}''', [("5", "No arguments: a unit cube."), ("9", "One <code>int</code>: a cube of that side."), ("13–17", "Three <code>int</code>s: any box."), ("28–30", "The <b>number of arguments</b> decides which constructor runs. You can use <code>new</code> without a variable when you need the object only once.")]),
  '<div class="grid2 rv"><div class="callout warn"><b>The disappearing default constructor</b><br>If a class has <code>Student(String n, int m)</code> and <b>no</b> no-arg constructor, then <code>new Student()</code> is a <b>compile error</b>. Writing any constructor removes the free one. If you still want <code>new Student()</code>, write it yourself.</div>'
  '<div class="callout"><b>Constructor vs method</b><br>A constructor has the class name, no return type, runs on <code>new</code>, and runs once per object. A method has a return type, is called by name, and can run many times.</div></div>',
  jpredict("What is the output?", "class P {\n    int a;\n    P() {\n        a = 5;\n    }\n    P(int a) {\n        this.a = a * 2;\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        P x = new P();\n        P y = new P(4);\n        System.out.println(x.a + \" \" + y.a);\n    }\n}", ["5 8", "5 4", "0 8", "8 5"], 0, "<code>new P()</code> runs the first constructor (a = 5). <code>new P(4)</code> runs the second (a = 4 × 2 = 8)."),
  jpredict("What is the output?", "class W {\n    String s = \"field\";\n    W() {\n        s = \"ctor\";\n    }\n    void W() {\n        s = \"method\";\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        W w = new W();\n        System.out.println(w.s);\n    }\n}", ["ctor", "field", "method", "Compile error"], 0, "<code>void W()</code> is an <b>ordinary method</b> (it has a return type). Only <code>W()</code> is the constructor, and <code>new</code> runs it: <b>ctor</b>. The method is never called."),
  mistakes([
    ["<code>void Student() { ... }</code>", "Has a return type, so it is a <b>method</b>; the constructor never runs", "<code>Student() { ... }</code>"],
    ["Writing only a parameterised constructor and calling <code>new Student()</code>", "Compile error: no default constructor", "Add a no-arg constructor"],
    ["Two constructors with the same parameter types, only different names (<code>Student(int a)</code>, <code>Student(int b)</code>)", "Duplicate: Java sees the same signature", "Differ in number, type or order of parameters"],
    ["Calling the constructor like <code>s.Student(\"A\", 5)</code>", "Constructors run only through <code>new</code>", "Create a new object, or add a setter method"],
    ["Class named <code>Student</code>, constructor <code>student()</code>", "Different capital letter = a method with no return type: compile error", "Same name, same case"],
  ]),
  ladder([
    ("Create `Book` with `title` and `price`. A constructor sets both. Create two books and print them.", "Parameterised constructor", ["`Book(String title, int price)`.", "Assign the fields inside."], "class Book {\n    String title;\n    int price;\n\n    Book(String t, int p) {\n        title = t;\n        price = p;\n    }\n\n    void show() {\n        System.out.println(title + \" Rs.\" + price);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Book b1 = new Book(\"Java Basics\", 450);\n        Book b2 = new Book(\"C Primer\", 320);\n        b1.show();\n        b2.show();\n    }\n}", None),
    ("`Student` with a no-arg constructor (name `\"NA\"`, marks 0) **and** a constructor taking both. Create one with each and print.", "Default + parameterised", ["Both constructors have the class name.", "Different parameter lists."], "class Student {\n    String name;\n    int marks;\n\n    Student() {\n        name = \"NA\";\n        marks = 0;\n    }\n\n    Student(String name, int marks) {\n        this.name = name;\n        this.marks = marks;\n    }\n\n    void show() {\n        System.out.println(name + \" \" + marks);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        new Student().show();\n        new Student(\"Asha\", 90).show();\n    }\n}", None),
    ("`Rectangle` with three constructors: `()` makes 1×1, `(int side)` makes a square, `(int l, int w)` makes a rectangle. Print the area of each.", "Overloading", ["A method `area()` returns `length * width`.", "The constructors only differ in parameters."], "class Rectangle {\n    int length, width;\n\n    Rectangle() {\n        length = 1;\n        width = 1;\n    }\n\n    Rectangle(int side) {\n        length = side;\n        width = side;\n    }\n\n    Rectangle(int l, int w) {\n        length = l;\n        width = w;\n    }\n\n    int area() {\n        return length * width;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        System.out.println(new Rectangle().area());\n        System.out.println(new Rectangle(5).area());\n        System.out.println(new Rectangle(4, 6).area());\n    }\n}", None),
    ("Read `n` and `m` with `Scanner`. Create a `Student` with a constructor that sets `marks = m`, but **never below 0** (use 0 if `m` is negative).", "Logic inside a constructor", ["A constructor can contain `if` statements like any code.", "`this.marks = m < 0 ? 0 : m;`"], "import java.util.*;\n\nclass Student {\n    int roll, marks;\n\n    Student(int roll, int m) {\n        this.roll = roll;\n        this.marks = m < 0 ? 0 : m;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int m = sc.nextInt();\n        Student s = new Student(n, m);\n        System.out.println(s.roll + \" \" + s.marks);\n    }\n}", "7 -20"),
    ("Create an array of 3 `Student` objects directly from two arrays (names and marks) using the constructor, then print the topper's name.", "Constructor inside a loop", ["`st[i] = new Student(names[i], marks[i]);`", "Compare marks to find the topper."], "class Student {\n    String name;\n    int marks;\n\n    Student(String name, int marks) {\n        this.name = name;\n        this.marks = marks;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        String[] names = {\"Asha\", \"Ravi\", \"Meena\"};\n        int[] marks = {72, 91, 85};\n        Student[] st = new Student[3];\n        for (int i = 0; i < 3; i++)\n            st[i] = new Student(names[i], marks[i]);\n        Student top = st[0];\n        for (int i = 1; i < 3; i++)\n            if (st[i].marks > top.marks)\n                top = st[i];\n        System.out.println(top.name);\n    }\n}", None),
  ]),
  kc("ctor"),
]))

# ------------------------------------------------------------------ 2 chaining and copy
S.append(section("chain", 3, "this() chaining and the copy constructor", "When a class has several constructors, the same lines get repeated. <code>this(...)</code> lets one constructor <b>call another constructor of the same class</b>, so the real setup is written <b>once</b>. A <b>copy constructor</b> builds a new object from an existing one.", [
  defs([("this(...)", "A call to another constructor of the <b>same class</b>. It must be the <b>very first statement</b> of the constructor."),
        ("Constructor chaining", "One constructor calling another, which may call another: a chain that ends in the most complete constructor."),
        ("Copy constructor", "A constructor whose parameter is an object of its own class: <code>Account(Account other)</code>. It copies the field values into the new object."),
        ("Shallow copy", "Copying the fields as they are. For fields that are themselves objects, only the <b>reference</b> is copied.")]),
  real("order forms", "A shop has a short form, a medium form and a full form. The short form just fills in the default answers and then <b>hands over to the full form</b>. You never write the full-form rules twice."),
  syntax("class Account {\n    String owner;\n    int balance;\n\n    Account() {\n        this(\"Unknown\", 0);              // call the 2-arg constructor\n    }\n\n    Account(String owner) {\n        this(owner, 100);                // call the 2-arg constructor\n    }\n\n    Account(String owner, int balance) { // does the real work\n        this.owner = owner;\n        this.balance = balance;\n    }\n\n    Account(Account other) {             // copy constructor\n        this(other.owner, other.balance);\n    }\n}"),
  demo("chain", "Watch the constructor call chain, and the copy constructor (choose how b is created)"),
  jprog("Order of execution in a chain", '''
class Demo {
    Demo() {
        this(5);
        System.out.println("no-arg");
    }

    Demo(int x) {
        this(x, x * 2);
        System.out.println("one-arg " + x);
    }

    Demo(int x, int y) {
        System.out.println("two-arg " + x + " " + y);
    }
}

public class Main {
    public static void main(String[] args) {
        new Demo();
    }
}''', [("3", "The no-arg constructor starts, and immediately jumps to <code>Demo(int)</code>."), ("8", "<code>Demo(int)</code> jumps to <code>Demo(int, int)</code>."), ("13", "The last constructor in the chain finishes <b>first</b>."), ("9, 4", "Then control returns, and each earlier constructor runs its remaining lines: <b>inside out</b>.")]),
  jprog("Copy constructor versus b = a", '''
class Point {
    int x, y;

    Point(int x, int y) {
        this.x = x;
        this.y = y;
    }

    Point(Point p) {
        this(p.x, p.y);
    }
}

public class Main {
    public static void main(String[] args) {
        Point a = new Point(3, 4);
        Point alias = a;
        Point copy = new Point(a);
        a.x = 99;
        System.out.println(alias.x);
        System.out.println(copy.x);
    }
}''', [("9–11", "The copy constructor reads the fields of the other point and builds a <b>new</b> object."), ("18", "<code>alias</code> is the <b>same</b> object as <code>a</code>."), ("19", "<code>copy</code> is a <b>separate</b> object with the same values."), ("21–22", "Changing <code>a</code> shows through <code>alias</code> (99) but not through <code>copy</code> (3).")]),
  table(["", "<code>b = a;</code>", "<code>b = new Point(a);</code>"], [
    ["Objects after the line", "1", "2"],
    ["Changing a's field later", "b sees the change", "b is not affected"],
    ["Use when", "You want two names for one object", "You want an independent duplicate"],
  ]),
  jpredict("What is the output?", "class C {\n    C() {\n        this(1);\n        System.out.print(\"A\");\n    }\n    C(int n) {\n        System.out.print(\"B\");\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        new C();\n    }\n}", ["BA", "AB", "A", "B"], 0, "<code>C()</code> first runs <code>this(1)</code>, which prints <b>B</b>. Control returns to <code>C()</code>, which prints <b>A</b>. Output <b>BA</b>."),
  mistakes([
    ["<code>this(...)</code> as the <b>second</b> statement", "Compile error: it must be the first statement", "Put <code>this(...)</code> first"],
    ["Constructors calling each other in a circle (A calls B, B calls A)", "Compile error: recursive constructor invocation", "End the chain in one 'full' constructor"],
    ["Using <code>this(...)</code> in a normal method", "Only constructors may call <code>this(...)</code>", "Call the method by name"],
    ["Writing <code>Point copy = a;</code> and calling it a copy", "It is an alias of one object", "<code>new Point(a)</code>"],
    ["Copying the fields by hand in a copy constructor and forgetting one", "The copy silently misses data", "Chain to the full constructor with <code>this(...)</code>"],
  ]),
  ladder([
    ("`Account` with `(String owner, int balance)` as the main constructor, and `Account(String owner)` that chains to it with balance 100. Print both.", "this(...) chaining", ["`this(owner, 100);` must be the first line.", "Print with a `show()` method."], "class Account {\n    String owner;\n    int balance;\n\n    Account(String owner, int balance) {\n        this.owner = owner;\n        this.balance = balance;\n    }\n\n    Account(String owner) {\n        this(owner, 100);\n    }\n\n    void show() {\n        System.out.println(owner + \" \" + balance);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        new Account(\"Asha\", 500).show();\n        new Account(\"Ravi\").show();\n    }\n}", None),
    ("Add a no-arg constructor to the class above that chains to the main one with `\"Guest\"` and 0. Show that all three chains work.", "Three-level chain", ["`Account() { this(\"Guest\"); }` also works: it goes through the 1-arg constructor.", "Add `println` in each constructor to see the order."], "class Account {\n    String owner;\n    int balance;\n\n    Account() {\n        this(\"Guest\");\n        System.out.println(\"no-arg\");\n    }\n\n    Account(String owner) {\n        this(owner, 100);\n        System.out.println(\"one-arg\");\n    }\n\n    Account(String owner, int balance) {\n        this.owner = owner;\n        this.balance = balance;\n        System.out.println(\"two-arg\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Account a = new Account();\n        System.out.println(a.owner + \" \" + a.balance);\n    }\n}", None),
    ("Write a copy constructor for `Student` (name, marks). Copy `s1` into `s2`, change `s2.marks`, and print both marks.", "Copy constructor", ["`Student(Student other) { this(other.name, other.marks); }`", "The two objects are independent."], "class Student {\n    String name;\n    int marks;\n\n    Student(String name, int marks) {\n        this.name = name;\n        this.marks = marks;\n    }\n\n    Student(Student other) {\n        this(other.name, other.marks);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Student s1 = new Student(\"Asha\", 70);\n        Student s2 = new Student(s1);\n        s2.marks = 95;\n        System.out.println(s1.marks + \" \" + s2.marks);\n    }\n}", None),
    ("Show the difference: create `a`, then `b = a` and `c = new Point(a)`. Change `a.x` and print `b.x` and `c.x`. Explain in a comment which is an alias.", "Alias vs copy", ["One object is shared by `a` and `b`.", "`c` is a separate object."], "class Point {\n    int x, y;\n\n    Point(int x, int y) {\n        this.x = x;\n        this.y = y;\n    }\n\n    Point(Point p) {\n        this(p.x, p.y);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Point a = new Point(1, 2);\n        Point b = a;\n        Point c = new Point(a);\n        a.x = 50;\n        System.out.println(b.x + \" \" + c.x);\n    }\n}", None),
  ]),
  kc("chain"),
]))

# ------------------------------------------------------------------ 3 access modifiers
S.append(section("encap", 4, "Access modifiers, getters and setters", "<b>Encapsulation</b> means wrapping data and the code that uses it in one class and <b>hiding the data</b>. Fields are made <b>private</b>; the outside world uses <b>public getters and setters</b>. Then the class, and only the class, decides how its data can change.", [
  defs([("Access modifier", "A keyword that says <b>who may use</b> a class, field, method or constructor: <code>private</code>, <i>(default)</i>, <code>protected</code>, <code>public</code>."),
        ("Encapsulation", "Hiding the fields (<code>private</code>) and offering controlled access through methods."),
        ("Getter", "A method that <b>returns</b> a field: <code>getName()</code>. Boolean fields often use <code>isActive()</code>."),
        ("Setter", "A method that <b>changes</b> a field: <code>setName(String name)</code>.")]),
  real("bank counter", "You cannot walk into the vault and take cash (the field is <b>private</b>). You go to the counter (<b>public methods</b>) and ask. The cashier checks your account, the limit and your signature before giving the money."),
  table(["Modifier", "Same class", "Same package", "Subclass (other package)", "Everywhere"], [
    ["<code>private</code>", "✔", "✘", "✘", "✘"],
    ["<i>(default, no keyword)</i>", "✔", "✔", "✘", "✘"],
    ["<code>protected</code>", "✔", "✔", "✔", "✘"],
    ["<code>public</code>", "✔", "✔", "✔", "✔"],
  ]),
  '<div class="callout rv"><b>Rule of thumb</b>Fields: <code>private</code>. Methods that make up the class\'s service: <code>public</code>. Helper methods used only inside the class: <code>private</code>. <code>protected</code> is for inheritance (later in the course).</div>',
  demo("getset", "A private field is reached only through public methods"),
  jprog("Private fields with getters and setters", '''
class Student {
    private String name;
    private int marks;

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public int getMarks() {
        return marks;
    }

    public void setMarks(int marks) {
        this.marks = marks;
    }
}

public class Main {
    public static void main(String[] args) {
        Student s = new Student();
        s.setName("Asha");
        s.setMarks(88);
        System.out.println(s.getName() + " " + s.getMarks());
    }
}''', [("2–3", "Both fields are <code>private</code>: invisible outside <code>Student</code>."), ("5–11", "A getter returns the field; a setter assigns it. The names follow the pattern <code>get</code> / <code>set</code> + field name with a capital letter."), ("26–28", "<code>main</code> works only through the public methods.")]),
  jprog("Read-only and computed properties", '''
class Rectangle {
    private final int length;
    private final int width;

    public Rectangle(int length, int width) {
        this.length = length;
        this.width = width;
    }

    public int getLength() {
        return length;
    }

    public int getArea() {
        return length * width;
    }
}

public class Main {
    public static void main(String[] args) {
        Rectangle r = new Rectangle(6, 4);
        System.out.println(r.getLength());
        System.out.println(r.getArea());
    }
}''', [("2–3", "<code>final</code> fields can be set only once, in the constructor: no setter, so the value is <b>read-only</b>."), ("15–17", "A getter does not have to return a stored field. <code>getArea()</code> is <b>calculated</b> on demand.")]),
  '<div class="grid2 rv"><div class="callout"><b>Why not just make fields public?</b><br>• Nobody can store <code>marks = -999</code>.<br>• You can change how the data is stored later without breaking the code that uses the class.<br>• You can make a field <b>read-only</b> (getter only).<br>• You can add logging or calculation without touching callers.</div>'
  '<div class="callout warn"><b>What the compiler says</b><br>Writing <code>s.marks = 50;</code> when <code>marks</code> is private gives: <code>marks has private access in Student</code>. That error is the protection working.</div></div>',
  jpredict("What is the output?", "class A {\n    private int v = 3;\n    public int getV() {\n        return v;\n    }\n    public void setV(int v) {\n        this.v = v + 1;\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        A a = new A();\n        a.setV(10);\n        System.out.println(a.getV());\n    }\n}", ["11", "10", "3", "4"], 0, "<code>setV(10)</code> stores <code>10 + 1 = 11</code>. The class controls what happens to the data. <code>getV()</code> returns <b>11</b>."),
  jpredict("What is the output?", "class S {\n    private int n = 5;\n    int twice() {\n        return n * 2;\n    }\n    boolean same(S other) {\n        return this.n == other.n;\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        S x = new S();\n        S y = new S();\n        System.out.println(x.twice() + \" \" + x.same(y));\n    }\n}", ["10 true", "10 false", "5 true", "Compile error"], 0, "Private means private to the <b>class</b>, not to the object: <code>same</code> may read <code>other.n</code>. Both n are 5: <b>10 true</b>."),
  mistakes([
    ["Making all fields <code>public</code> \"for simplicity\"", "Any code can put in invalid values", "<code>private</code> fields + getters/setters"],
    ["Setter <code>setAge(int age) { age = age; }</code>", "Assigns the parameter to itself (no <code>this</code>)", "<code>this.age = age;</code>"],
    ["A getter that returns <code>void</code>", "Nothing comes back", "The return type equals the field's type"],
    ["Adding a setter for <b>every</b> field automatically", "Weakens the protection (anyone can still change anything)", "Add setters only where changing is allowed; use <code>final</code> or getter-only otherwise"],
    ["Getter named <code>getmarks()</code> or <code>getMark()</code>", "Frameworks and teammates expect <code>getMarks()</code>", "<code>get</code> + field name, capitalised"],
  ]),
  ladder([
    ("Make `Employee` with private `name` and `salary` and public getters and setters. Create one, set the values and print them.", "Getters and setters", ["`getSalary()` returns `int`.", "Use `this.` in the setters."], "class Employee {\n    private String name;\n    private int salary;\n\n    public String getName() {\n        return name;\n    }\n\n    public void setName(String name) {\n        this.name = name;\n    }\n\n    public int getSalary() {\n        return salary;\n    }\n\n    public void setSalary(int salary) {\n        this.salary = salary;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Employee e = new Employee();\n        e.setName(\"Meena\");\n        e.setSalary(30000);\n        System.out.println(e.getName() + \" \" + e.getSalary());\n    }\n}", None),
    ("Give `Circle` a private `radius`, a constructor, `getRadius()` and a computed `getArea()` (use 3.14). No setter: the circle is read-only.", "Read-only class", ["`private final double radius;`", "`return 3.14 * radius * radius;`"], "class Circle {\n    private final double radius;\n\n    public Circle(double radius) {\n        this.radius = radius;\n    }\n\n    public double getRadius() {\n        return radius;\n    }\n\n    public double getArea() {\n        return 3.14 * radius * radius;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Circle c = new Circle(5);\n        System.out.println(c.getRadius());\n        System.out.println(c.getArea());\n    }\n}", None),
    ("`BankAccount` with a private `balance`, `deposit(int)` and `withdraw(int)` (only when there is enough money) and a `getBalance()`. No `setBalance`. Do: deposit 1000, withdraw 300, withdraw 2000, then print.", "No setter by design", ["Without `setBalance`, the only ways to change the balance are the two rules.", "`withdraw` ignores amounts above the balance."], "class BankAccount {\n    private int balance;\n\n    public void deposit(int amt) {\n        if (amt > 0)\n            balance += amt;\n    }\n\n    public void withdraw(int amt) {\n        if (amt > 0 && amt <= balance)\n            balance -= amt;\n    }\n\n    public int getBalance() {\n        return balance;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        BankAccount a = new BankAccount();\n        a.deposit(1000);\n        a.withdraw(300);\n        a.withdraw(2000);\n        System.out.println(a.getBalance());\n    }\n}", None),
    ("Read a name and a salary. Build an `Employee` through a constructor with private fields. Print `name earns salary` using the getters.", "Constructor + getters", ["No setters are needed here.", "Use `sc.next()` and `sc.nextInt()`."], "import java.util.*;\n\nclass Employee {\n    private String name;\n    private int salary;\n\n    public Employee(String name, int salary) {\n        this.name = name;\n        this.salary = salary;\n    }\n\n    public String getName() {\n        return name;\n    }\n\n    public int getSalary() {\n        return salary;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        Employee e = new Employee(sc.next(), sc.nextInt());\n        System.out.println(e.getName() + \" earns \" + e.getSalary());\n    }\n}", "Meena 30000"),
  ]),
  kc("encap"),
]))

# ------------------------------------------------------------------ 4 validation
S.append(section("valid", 5, "Data validation in setters", "A setter is the right place to <b>check</b> a new value before it enters the object. If the check fails, the setter can <b>reject</b> the value, <b>correct</b> it, or <b>report</b> the problem. Either way, the object never holds invalid data.", [
  defs([("Validation", "Checking that a value is acceptable (range, not empty, positive …) before using it."),
        ("Invariant", "A rule that must always be true for an object, e.g. <code>0 &lt;= marks &lt;= 100</code>."),
        ("Reject", "Ignore the bad value, keep the old one, and tell the caller (message, <code>false</code>, or an exception)."),
        ("Clamp", "Replace the bad value by the nearest acceptable one.")]),
  real("lift button", "A lift has floors 0 to 10. If you press 15, the lift does not go to floor 15. It either ignores the button (<b>reject</b>) or takes you to the top floor (<b>clamp</b>)."),
  table(["Check", "Code in the setter", "Typical field"], [
    ["Range", "<code>if (m >= 0 &amp;&amp; m <= 100)</code>", "marks, age, percentage"],
    ["Positive", "<code>if (amount > 0)</code>", "price, balance, quantity"],
    ["Not empty", "<code>if (name != null &amp;&amp; !name.isEmpty())</code>", "name, title"],
    ["Allowed values", "<code>if (grade == 'A' || grade == 'B')</code>", "grade, gender code"],
    ["Format", "<code>if (phone.length() == 10)</code>", "phone, pincode"],
  ]),
  demo("valid", "Setter with validation: reject or clamp (try your own values)"),
  jprog("Reject with a message and return a result", '''
class Student {
    private int marks;

    public boolean setMarks(int m) {
        if (m < 0 || m > 100) {
            System.out.println("Marks must be 0 to 100");
            return false;
        }
        marks = m;
        return true;
    }

    public int getMarks() {
        return marks;
    }
}

public class Main {
    public static void main(String[] args) {
        Student s = new Student();
        System.out.println(s.setMarks(82));
        System.out.println(s.setMarks(120));
        System.out.println(s.getMarks());
    }
}''', [("5–8", "Check first; leave early with <code>return false</code> when the value is bad."), ("9–10", "Reaching this line means the value was valid."), ("23–25", "The caller can use the <code>boolean</code> to react. The invalid 120 never entered the object: marks is still 82.")]),
  jprog("Validate inside the constructor too", '''
class Account {
    private String owner;
    private int balance;

    public Account(String owner, int balance) {
        setOwner(owner);
        setBalance(balance);
    }

    public void setOwner(String owner) {
        if (owner != null && !owner.isEmpty())
            this.owner = owner;
        else
            this.owner = "Unknown";
    }

    public void setBalance(int balance) {
        this.balance = Math.max(0, balance);
    }

    public String toString() {
        return owner + " " + balance;
    }
}

public class Main {
    public static void main(String[] args) {
        System.out.println(new Account("Asha", 500));
        System.out.println(new Account("", -40));
    }
}''', [("6–7", "The constructor <b>reuses the setters</b>, so the same rules apply from the very first moment."), ("11–15", "An empty name is replaced by <code>\"Unknown\"</code>."), ("19", "A negative balance becomes 0: <b>clamping</b> with <code>Math.max</code>."), ("22–24", "<code>toString()</code> lets <code>println</code> print the object nicely.")]),
  jpredict("What is the output?", "class T {\n    private int age;\n    void setAge(int a) {\n        if (a > 0 && a < 120)\n            age = a;\n    }\n    int getAge() {\n        return age;\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        T t = new T();\n        t.setAge(25);\n        t.setAge(-3);\n        t.setAge(200);\n        System.out.println(t.getAge());\n    }\n}", ["25", "200", "-3", "0"], 0, "Only the first call passes the check. The other two are ignored, so <b>25</b> stays."),
  mistakes([
    ["Validation done in <code>main</code> before each call", "Easy to forget; other code can skip it", "Put the check <b>inside the setter</b> once"],
    ["Setter that validates but a <b>public</b> field next to it", "Callers use the field and skip the setter", "Make the field <code>private</code>"],
    ["Constructor assigns <code>this.marks = m</code> directly", "Validation is bypassed at creation", "Call the setter from the constructor"],
    ["Rejecting silently with no message or result", "The caller never learns the value was not stored", "Print a message, return <code>boolean</code>, or throw an exception (later)"],
    ["Wrong range test: <code>m > 0 || m < 100</code>", "True for every number", "Use <code>&amp;&amp;</code> for a range: <code>m >= 0 &amp;&amp; m <= 100</code>"],
  ]),
  ladder([
    ("`Student` with private `marks`. `setMarks` accepts only 0–100 (otherwise prints `Invalid`). Try 75, 130 and print the stored marks.", "Range check", ["`if (m >= 0 && m <= 100)`.", "Else print `Invalid`."], "class Student {\n    private int marks;\n\n    public void setMarks(int m) {\n        if (m >= 0 && m <= 100)\n            marks = m;\n        else\n            System.out.println(\"Invalid\");\n    }\n\n    public int getMarks() {\n        return marks;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Student s = new Student();\n        s.setMarks(75);\n        s.setMarks(130);\n        System.out.println(s.getMarks());\n    }\n}", None),
    ("`Product` with a private `price`. `setPrice` must reject zero or negative values and return `true` or `false`. Print both results.", "boolean setter", ["Return `false` before assigning.", "Return `true` at the end."], "class Product {\n    private int price;\n\n    public boolean setPrice(int p) {\n        if (p <= 0)\n            return false;\n        price = p;\n        return true;\n    }\n\n    public int getPrice() {\n        return price;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Product p = new Product();\n        System.out.println(p.setPrice(499));\n        System.out.println(p.setPrice(-5));\n        System.out.println(p.getPrice());\n    }\n}", None),
    ("`Person` with a private `age`. Valid age: 0 to 120. Invalid values are **clamped**. Set 150, then -5, print the age after each.", "Clamping", ["`age = Math.max(0, Math.min(120, a));`", "The result after 150 is 120, after -5 it is 0."], "class Person {\n    private int age;\n\n    public void setAge(int a) {\n        age = Math.max(0, Math.min(120, a));\n    }\n\n    public int getAge() {\n        return age;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Person p = new Person();\n        p.setAge(150);\n        System.out.println(p.getAge());\n        p.setAge(-5);\n        System.out.println(p.getAge());\n    }\n}", None),
    ("A `Student` has a private `name`. The setter rejects `null` and empty text (keeps the old name). Read a name from input (use `nextLine`) and print the stored name or `Unknown` if none was stored.", "Text validation", ["Start with `name = \"Unknown\"` as the field's value.", "`if (n != null && !n.trim().isEmpty())`."], "import java.util.*;\n\nclass Student {\n    private String name = \"Unknown\";\n\n    public void setName(String n) {\n        if (n != null && !n.trim().isEmpty())\n            name = n.trim();\n    }\n\n    public String getName() {\n        return name;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        Student s = new Student();\n        s.setName(sc.nextLine());\n        System.out.println(s.getName());\n    }\n}", "   "),
    ("Full mini task: `BankAccount` with a constructor `(String owner, int opening)`, private fields, `deposit` (amount > 0), `withdraw` (0 < amount <= balance) and `getBalance`. Open with 1000, deposit 500, deposit -10, withdraw 2000, withdraw 700. Print the balance.", "Everything together", ["The constructor can call `deposit`-style logic or set the field directly if `opening >= 0`.", "Invalid operations change nothing."], "class BankAccount {\n    private String owner;\n    private int balance;\n\n    public BankAccount(String owner, int opening) {\n        this.owner = owner;\n        this.balance = opening >= 0 ? opening : 0;\n    }\n\n    public void deposit(int amt) {\n        if (amt > 0)\n            balance += amt;\n    }\n\n    public void withdraw(int amt) {\n        if (amt > 0 && amt <= balance)\n            balance -= amt;\n    }\n\n    public int getBalance() {\n        return balance;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        BankAccount a = new BankAccount(\"Asha\", 1000);\n        a.deposit(500);\n        a.deposit(-10);\n        a.withdraw(2000);\n        a.withdraw(700);\n        System.out.println(a.getBalance());\n    }\n}", None),
  ]),
  kc("valid"),
]))

# ------------------------------------------------------------------ 5 putting together
S.append(section("build", 6, "Putting it together: a well-designed class", "A good class has <b>private fields</b>, <b>constructors</b> that give a valid start, <b>setters that validate</b>, <b>getters</b> for reading, and methods that carry out the class's job. Use this checklist every time you write a class.", [
  table(["Step", "Question to ask", "Code"], [
    ["1. Fields", "What data does each object hold?", "<code>private</code> fields"],
    ["2. Constructors", "What must be known to create a valid object?", "Parameterised constructor; chain with <code>this(...)</code>"],
    ["3. Rules", "Which values are illegal?", "Validate in setters; call the setters from the constructor"],
    ["4. Reading", "What may the outside see?", "Getters (only for what is needed)"],
    ["5. Behaviour", "What does the object do?", "Methods such as <code>deposit()</code>, <code>area()</code>"],
    ["6. Shared data", "Is anything common to all objects?", "<code>static</code> counter or constant"],
  ]),
  jprog("A complete example", '''
class Student {
    private static int count = 0;
    private final int roll;
    private String name;
    private int marks;

    public Student(String name, int marks) {
        count++;
        this.roll = count;
        setName(name);
        setMarks(marks);
    }

    public Student(String name) {
        this(name, 0);
    }

    public void setName(String name) {
        this.name = (name == null || name.isEmpty()) ? "Unknown" : name;
    }

    public void setMarks(int marks) {
        if (marks >= 0 && marks <= 100)
            this.marks = marks;
    }

    public int getRoll() {
        return roll;
    }

    public String getGrade() {
        if (marks >= 90) return "A";
        if (marks >= 75) return "B";
        if (marks >= 40) return "C";
        return "F";
    }

    public static int getCount() {
        return count;
    }

    public String toString() {
        return roll + " " + name + " " + marks + " " + getGrade();
    }
}

public class Main {
    public static void main(String[] args) {
        Student a = new Student("Asha", 92);
        Student b = new Student("Ravi");
        Student c = new Student("", 140);
        b.setMarks(78);
        System.out.println(a);
        System.out.println(b);
        System.out.println(c);
        System.out.println(Student.getCount());
    }
}''', [("2", "A <b>static</b> counter shared by all students."), ("3", "<code>final</code>: the roll number is set once and has no setter."), ("7–12", "The constructor reuses the validating setters."), ("15–17", "A chained constructor for students without marks."), ("20, 24–26", "Validation in the setters."), ("42–44", "A <b>static</b> getter for the shared counter."), ("47–49", "<code>toString()</code> controls how <code>println(student)</code> looks.")]),
  jpredict("What is the output?", "class R {\n    private int v;\n    R(int v) {\n        setV(v);\n    }\n    void setV(int v) {\n        if (v > 0)\n            this.v = v;\n    }\n    int getV() {\n        return v;\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        R r1 = new R(5);\n        R r2 = new R(-5);\n        r1.setV(-1);\n        System.out.println(r1.getV() + \" \" + r2.getV());\n    }\n}", ["5 0", "-1 -5", "5 -5", "0 0"], 0, "<code>r1</code> keeps 5 (the later -1 is rejected). <code>r2</code> was created with -5, which the setter (called by the constructor) rejected, so its <code>v</code> stays at the default <b>0</b>."),
  '<div class="grid2 rv"><div class="callout ok"><b>Looking ahead</b><br>Next topics (Inheritance, Polymorphism, Abstraction, Interfaces) all build on this: private data, clear constructors and a small public interface.</div>'
  '<div class="callout"><b>Common exam questions</b><br>• Difference between constructor and method<br>• What is constructor overloading? What is <code>this()</code>?<br>• Why make fields private?<br>• Default vs parameterised constructor</div></div>',
  mistakes([
    ["Skipping constructors and setting fields one by one in <code>main</code>", "Objects may be half-filled", "Constructor gives a valid start"],
    ["Every method <code>public</code>, every field <code>public</code>", "No encapsulation at all", "Public only what callers need"],
    ["Static counter that is <code>public</code> and writable", "Anyone can reset it", "<code>private static</code> with a getter"],
  ]),
  ladder([
    ("Design a `Book` class: private `title`, `price`, a constructor with validation (price must be positive, otherwise 1), getters, and a method `discount(int percent)` that returns the discounted price. Print the price after a 10% discount of a 500 book.", "Full class design", ["`price - price * percent / 100`.", "Validate in `setPrice` and call it from the constructor."], "class Book {\n    private String title;\n    private int price;\n\n    public Book(String title, int price) {\n        this.title = title;\n        setPrice(price);\n    }\n\n    public void setPrice(int price) {\n        this.price = price > 0 ? price : 1;\n    }\n\n    public String getTitle() {\n        return title;\n    }\n\n    public int getPrice() {\n        return price;\n    }\n\n    public int discount(int percent) {\n        return price - price * percent / 100;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Book b = new Book(\"Java\", 500);\n        System.out.println(b.discount(10));\n    }\n}", None),
    ("Give every `Ticket` an automatic id from a private static counter (first id 1). Create three tickets and print their ids and the total count.", "Static id generator + final field", ["`private static int next = 1;`", "`private final int id;` set in the constructor with `id = next++`."], "class Ticket {\n    private static int next = 1;\n    private final int id;\n\n    public Ticket() {\n        id = next++;\n    }\n\n    public int getId() {\n        return id;\n    }\n\n    public static int getCount() {\n        return next - 1;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Ticket a = new Ticket();\n        Ticket b = new Ticket();\n        Ticket c = new Ticket();\n        System.out.println(a.getId() + \" \" + b.getId() + \" \" + c.getId());\n        System.out.println(Ticket.getCount());\n    }\n}", None),
  ]),
  kc("build"),
]))

HERO = '''<div class="hero rv">
  <div class="tag">Day 10 · Afternoon · 1:15 PM – 4:30 PM · OOP in Java</div>
  <h1>Constructors &amp; <span class="g">Encapsulation</span></h1>
  <p>Objects that <b>start correctly</b> and <b>protect their data</b>. <b>Constructors</b>: default, parameterised, overloaded; <b>this()</b> chaining and the <b>copy constructor</b>; <b>access modifiers</b> with <b>getters and setters</b>; and <b>validation in setters</b>. Every topic has a step-by-step visualizer, a problem ladder and a knowledge check.</p>
  <div class="chips"><span class="chip">constructor</span><span class="chip">overloading</span><span class="chip">this()</span><span class="chip">copy constructor</span><span class="chip">private</span><span class="chip">public</span><span class="chip">getter</span><span class="chip">setter</span><span class="chip">encapsulation</span><span class="chip">validation</span></div>
</div>
'''
MAIN = HERO + "\n".join(S)
TOC = [("plan", "Learning planner"), ("ctor", "Constructors"), ("chain", "this() and copy constructor"), ("encap", "Access modifiers, getters, setters"), ("valid", "Validation in setters"), ("build", "Putting it together")]
