import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "java8"))
from h8 import *
S = []

S.append(section("plan", 1, "Learning planner", "Today you start <b>Object-Oriented Programming (OOP)</b>. Until now every program was one <code>main</code> method with separate variables. From today you group <b>data and the code that uses it</b> into a <b>class</b>, and make many <b>objects</b> from it. Four topics: classes and objects, the <code>this</code> keyword, static members and how objects sit in memory. Tick a topic when you finish its check.", [
  '<div class="stage rv" data-planner></div>',
  '<div class="grid2 rv"><div class="callout"><b>Why OOP?</b>A student has a name, roll number and marks, and can be shown, updated or graded. With separate variables and arrays this gets messy. A <code>Student</code> class keeps the data and the actions together, and you create as many students as you need.</div>'
  '<div class="callout ok"><b>Java vs C</b>In C you used a <code>struct</code> for data and separate functions. A Java <b>class</b> holds the fields <b>and</b> the methods, and objects are created with <code>new</code> on the <b>heap</b>. No <code>malloc</code>, no <code>free</code>.</div></div>',
]))

# ------------------------------------------------------------------ 1 class and object
S.append(section("classobj", 2, "Class, object, attributes and methods", "A <b>class</b> is a blueprint. An <b>object</b> is a real thing built from that blueprint. The blueprint lists the <b>attributes</b> (data) and the <b>methods</b> (actions).", [
  defs([("Class", "A blueprint or template that describes what its objects have and can do. Written once: <code>class Student { ... }</code>."),
        ("Object", "One actual instance of a class, created with <code>new</code>. Every object has its <b>own copy</b> of the fields."),
        ("Attribute (field)", "A variable declared inside the class, outside any method: <code>String name;</code>. Also called an <b>instance variable</b>."),
        ("Method", "A block of code inside the class that works on the object's data: <code>void show() { ... }</code>."),
        ("Reference variable", "A variable like <code>Student s1</code> that holds the <b>address</b> of an object, not the object itself.")]),
  real("house plan", "An architect draws <b>one plan</b> (the class). From it, many houses can be built (objects). Every house has its own paint colour and its own owner (the fields), but all of them can open the door and switch on a light (the methods)."),
  syntax("class ClassName {\n    // attributes (fields)\n    Type fieldName;\n\n    // methods\n    ReturnType methodName(parameters) {\n        // code\n    }\n}\n\nClassName obj = new ClassName();   // create an object\nobj.fieldName = value;             // use a field (dot operator)\nobj.methodName();                  // call a method"),
  table(["", "Class", "Object"], [
    ["What it is", "A blueprint (an idea)", "A real thing in memory"],
    ["Created with", "<code>class</code> keyword, once", "<code>new</code>, as many times as needed"],
    ["Memory", "Not used for each student", "Uses heap memory for its fields"],
    ["Example", "<code>Student</code>", "<code>s1</code> = Asha, 80 · <code>s2</code> = Ravi, 65"],
  ]),
  demo("objects", "Create two Student objects: same class, separate fields (change the inputs)"),
  jprog("A complete program: class, objects and a method", '''
class Student {
    String name;
    int marks;

    void show() {
        System.out.println(name + " scored " + marks);
    }

    boolean passed() {
        return marks >= 40;
    }
}

public class Main {
    public static void main(String[] args) {
        Student s1 = new Student();
        s1.name = "Asha";
        s1.marks = 80;
        Student s2 = new Student();
        s2.name = "Ravi";
        s2.marks = 35;
        s1.show();
        s2.show();
        System.out.println(s1.passed());
        System.out.println(s2.passed());
    }
}''', [("1–11", "The class <code>Student</code>: two fields and two methods."), ("15–16", "<code>new Student()</code> makes the object; <code>s1</code> holds its address."), ("17–18", "The dot operator sets the fields of <b>that</b> object."), ("23–26", "Methods run on the object before the dot. <code>passed()</code> <b>returns</b> a value.")]),
  '<div class="grid2 rv"><div class="callout"><b>Default values</b><br>Fields get a value automatically when the object is created:<br><code>int</code> → 0 · <code>double</code> → 0.0 · <code>boolean</code> → false · <code>char</code> → \'\\u0000\' · <b>reference (String, objects)</b> → <code>null</code>.<br>(Local variables inside methods get <b>no</b> default: you must assign them.)</div>'
  '<div class="callout warn"><b>Where does main go?</b><br>Java starts at <code>public static void main</code>. Put it in a separate class (here <code>Main</code>) that creates and uses the other classes. The file is named after the <b>public</b> class: <code>Main.java</code>.</div></div>',
  jprog("Default values of fields", '''
class Item {
    int count;
    double price;
    boolean sold;
    String title;
}

public class Main {
    public static void main(String[] args) {
        Item it = new Item();
        System.out.println(it.count);
        System.out.println(it.price);
        System.out.println(it.sold);
        System.out.println(it.title);
    }
}''', [("10", "Only <code>new</code> was called; no field was assigned."), ("11–14", "Each field shows its <b>default</b>: 0, 0.0, false, null.")]),
  jpredict("What is the output?", "class P {\n    int x;\n    void inc() {\n        x++;\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        P a = new P();\n        P b = new P();\n        a.inc();\n        a.inc();\n        b.inc();\n        System.out.println(a.x + \" \" + b.x);\n    }\n}", ["2 1", "3 3", "1 2", "3 0"], 0, "Each object has its <b>own</b> <code>x</code>. <code>a</code> was incremented twice (2) and <code>b</code> once (1)."),
  mistakes([
    ["<code>Student s1;</code> then <code>s1.name = \"Asha\";</code>", "No object yet: <code>s1</code> is <code>null</code> → <code>NullPointerException</code>", "<code>Student s1 = new Student();</code> first"],
    ["Calling <code>show()</code> without an object", "<code>show</code> belongs to an object, not to the class", "<code>s1.show();</code>"],
    ["<code>Student.name = \"Asha\";</code>", "<code>name</code> is an instance field: it needs an object, not the class name", "<code>s1.name = \"Asha\";</code>"],
    ["Forgetting <code>()</code>: <code>new Student;</code>", "Compile error", "<code>new Student()</code>"],
    ["Declaring the field inside <code>main</code>", "It is then a local variable, not an attribute of the object", "Declare fields in the class, outside the methods"],
  ]),
  ladder([
    ("Create a class `Book` with `title` and `pages`. Create two books and print both with a `show()` method.", "Class + two objects", ["Fields: `String title; int pages;`.", "`void show()` prints `title + \" - \" + pages`."], "class Book {\n    String title;\n    int pages;\n\n    void show() {\n        System.out.println(title + \" - \" + pages);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Book b1 = new Book();\n        b1.title = \"Java Basics\";\n        b1.pages = 250;\n        Book b2 = new Book();\n        b2.title = \"C Primer\";\n        b2.pages = 180;\n        b1.show();\n        b2.show();\n    }\n}", None),
    ("A `Rectangle` has `length` and `width`. Add methods `area()` and `perimeter()` that **return** the values. Print both for a 5 × 3 rectangle.", "Methods that return", ["`int area() { return length * width; }`", "Call them inside `println`."], "class Rectangle {\n    int length;\n    int width;\n\n    int area() {\n        return length * width;\n    }\n\n    int perimeter() {\n        return 2 * (length + width);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Rectangle r = new Rectangle();\n        r.length = 5;\n        r.width = 3;\n        System.out.println(r.area());\n        System.out.println(r.perimeter());\n    }\n}", None),
    ("Read a student's name and three marks with `Scanner`. Store them in a `Student` object and print the name and the **average** (method `average()` returns a double).", "Fields filled from input", ["Create the object, then assign fields from `sc.next()` and `sc.nextInt()`.", "`double average() { return (m1 + m2 + m3) / 3.0; }`"], "import java.util.*;\n\nclass Student {\n    String name;\n    int m1, m2, m3;\n\n    double average() {\n        return (m1 + m2 + m3) / 3.0;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        Student s = new Student();\n        s.name = sc.next();\n        s.m1 = sc.nextInt();\n        s.m2 = sc.nextInt();\n        s.m3 = sc.nextInt();\n        System.out.println(s.name + \" \" + s.average());\n    }\n}", "Asha 80 70 90"),
    ("Make a `BankAccount` with `balance`. Methods `deposit(int amt)` and `withdraw(int amt)` (only if enough money). Do a deposit of 500, a withdrawal of 200 and one of 900, then print the balance.", "Methods with parameters and a condition", ["`withdraw` checks `amt <= balance` before subtracting.", "The last withdrawal must be ignored."], "class BankAccount {\n    int balance;\n\n    void deposit(int amt) {\n        balance += amt;\n    }\n\n    void withdraw(int amt) {\n        if (amt <= balance)\n            balance -= amt;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        BankAccount acc = new BankAccount();\n        acc.deposit(500);\n        acc.withdraw(200);\n        acc.withdraw(900);\n        System.out.println(acc.balance);\n    }\n}", None),
    ("Create an **array of 3 Student objects**, give each a name and marks, and print the name of the topper.", "Array of objects", ["`Student[] st = new Student[3];` only makes 3 empty slots (null).", "Each slot needs `st[i] = new Student();`."], "class Student {\n    String name;\n    int marks;\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        String[] names = {\"Asha\", \"Ravi\", \"Meena\"};\n        int[] marks = {72, 91, 85};\n        Student[] st = new Student[3];\n        for (int i = 0; i < 3; i++) {\n            st[i] = new Student();\n            st[i].name = names[i];\n            st[i].marks = marks[i];\n        }\n        Student top = st[0];\n        for (int i = 1; i < 3; i++)\n            if (st[i].marks > top.marks)\n                top = st[i];\n        System.out.println(top.name);\n    }\n}", None),
  ]),
  kc("classobj"),
]))

# ------------------------------------------------------------------ 2 this keyword
S.append(section("thiskw", 3, "The this keyword", "Inside a method, how does Java know <b>which object</b> you mean by <code>marks</code>? Every method call receives a hidden reference to the <b>current object</b>. That reference is called <code>this</code>.", [
  defs([("this", "A reference to the <b>object that is calling</b> the method (or being built by a constructor)."),
        ("Shadowing", "A local variable or parameter with the <b>same name as a field</b> hides the field inside that method."),
        ("this.field", "Forces Java to use the <b>field</b> of the current object, not the local variable."),
        ("Method chaining", "Returning <code>this</code> from a method so that calls can follow one another: <code>b.setA(1).setB(2)</code>.")]),
  real("\"me\" in a sentence", "When Asha says \"my name is Asha\", the word <i>my</i> means Asha. When Ravi says it, <i>my</i> means Ravi. <code>this</code> is the word <i>my</i> for objects: the same method code, but <code>this</code> is whoever called it."),
  table(["Use of <code>this</code>", "Example", "Why"], [
    ["Separate field from parameter", "<code>this.name = name;</code>", "Both are called <code>name</code>"],
    ["Pass the current object to another method", "<code>printer.print(this);</code>", "The method needs the whole object"],
    ["Return the current object", "<code>return this;</code>", "Method chaining"],
    ["Call another constructor (tomorrow)", "<code>this(name, 0);</code>", "Reuse constructor code"],
  ]),
  demo("thiskw", "this and shadowing: choose the body of set() and watch what the field becomes"),
  jprog("this.field = parameter", '''
class Student {
    String name;
    int marks;

    void set(String name, int marks) {
        this.name = name;
        this.marks = marks;
    }

    void show() {
        System.out.println(this.name + " " + this.marks);
    }
}

public class Main {
    public static void main(String[] args) {
        Student s = new Student();
        s.set("Asha", 80);
        s.show();
    }
}''', [("5", "Parameters have the <b>same names</b> as the fields (good, readable names)."), ("6–7", "<code>this.name</code> is the field; <code>name</code> alone is the parameter."), ("11", "Inside <code>show</code> there is no clash, so <code>this.</code> is optional.")]),
  jprog("Returning this: method chaining", '''
class Counter {
    int value;

    Counter add(int n) {
        value += n;
        return this;
    }
}

public class Main {
    public static void main(String[] args) {
        Counter c = new Counter();
        c.add(5).add(10).add(2);
        System.out.println(c.value);
    }
}''', [("5–8", "The method <b>returns the same object</b> it was called on."), ("14", "So <code>c.add(5)</code> is <code>c</code> again and the next <code>.add(10)</code> works on it.")]),
  jpredict("What is the output?", "class T {\n    int v = 1;\n    void f(int v) {\n        v = v + 10;\n        this.v = this.v + v;\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        T t = new T();\n        t.f(2);\n        System.out.println(t.v);\n    }\n}", ["13", "3", "12", "11"], 0, "Parameter <code>v</code> becomes 2 + 10 = 12. Then <code>this.v = 1 + 12</code> = <b>13</b>."),
  mistakes([
    ["<code>void set(int w) { w = w; }</code> with a field <code>w</code>", "Assigns the parameter to itself; the field never changes (no error!)", "<code>this.w = w;</code>"],
    ["Using <code>this</code> inside a <b>static</b> method", "A static method has no current object: compile error", "Pass an object in, or make the method non-static"],
    ["Thinking <code>this</code> is a keyword you must always write", "It is optional when no name clashes", "Use it when a parameter has the field's name"],
    ["Parameter names like <code>n1</code> to avoid the clash", "Works, but readers then guess what <code>n1</code> means", "Use real names and <code>this.</code>"],
  ]),
  ladder([
    ("Write a `Point` class with `x`, `y` and a method `set(int x, int y)` using `this`. Print the point as `(x, y)`.", "this.field = parameter", ["Same names for parameters and fields.", "A `show()` method prints the values."], "class Point {\n    int x, y;\n\n    void set(int x, int y) {\n        this.x = x;\n        this.y = y;\n    }\n\n    void show() {\n        System.out.println(\"(\" + x + \", \" + y + \")\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Point p = new Point();\n        p.set(3, 7);\n        p.show();\n    }\n}", None),
    ("A `set(String name, int marks)` method written as `name = name; marks = marks;` leaves the fields empty. Fix it so that the program prints `Asha 80`.", "Find the bug", ["The parameters hide the fields.", "Add `this.` on the left side of each assignment."], "class Student {\n    String name;\n    int marks;\n\n    void set(String name, int marks) {\n        this.name = name;\n        this.marks = marks;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Student s = new Student();\n        s.set(\"Asha\", 80);\n        System.out.println(s.name + \" \" + s.marks);\n    }\n}", None),
    ("Make a `Counter` whose `increment()` returns `this`, so that `c.increment().increment().increment()` gives 3.", "return this", ["Return type is the class itself: `Counter increment()`.", "Increase `count` before returning."], "class Counter {\n    int count;\n\n    Counter increment() {\n        count++;\n        return this;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Counter c = new Counter();\n        c.increment().increment().increment();\n        System.out.println(c.count);\n    }\n}", None),
    ("Write a `Box` with `w` and `h` and a method `boolean isBigger(Box other)` that compares this box's area with the other's. Print the result for 4×5 and 3×6.", "this vs another object", ["Use `this.w * this.h` and `other.w * other.h`.", "Both objects are of the same class, so private data of both is reachable."], "class Box {\n    int w, h;\n\n    boolean isBigger(Box other) {\n        return this.w * this.h > other.w * other.h;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Box a = new Box();\n        a.w = 4;\n        a.h = 5;\n        Box b = new Box();\n        b.w = 3;\n        b.h = 6;\n        System.out.println(a.isBigger(b));\n    }\n}", None),
  ]),
  kc("thiskw"),
]))

# ------------------------------------------------------------------ 3 static
S.append(section("static", 4, "Static members", "Normal (instance) fields belong to <b>each object</b>. A <b>static</b> member belongs to the <b>class itself</b>: there is exactly <b>one copy</b>, shared by all objects, and it exists even before the first object is made.", [
  defs([("Instance member", "Belongs to an object. Each object has its own copy. Needs an object to use it."),
        ("Static variable", "One copy for the whole class, shared by every object. Used for counters and constants."),
        ("Static method", "Belongs to the class. Called as <code>ClassName.method()</code>. Cannot use <code>this</code> or instance fields directly."),
        ("static final", "A constant: one shared, unchangeable value, e.g. <code>static final double PI = 3.14159;</code>")]),
  real("school notice board", "Every student has their own bag (instance field). The school has <b>one</b> notice board and one bell (static): everyone sees the same board, and when it changes it changes for all."),
  table(["", "Instance (no static)", "static"], [
    ["Copies", "One per object", "<b>One</b> per class"],
    ["Belongs to", "The object", "The class"],
    ["Access", "<code>obj.field</code>", "<code>ClassName.field</code> (an object also works but is poor style)"],
    ["Created", "When <code>new</code> runs", "When the class is loaded"],
    ["Method can use", "Instance and static members, and <code>this</code>", "<b>Only static</b> members; no <code>this</code>"],
    ["Typical use", "Name, marks, balance", "Counter of objects, constants, utility methods"],
  ]),
  demo("statics", "One shared static counter, separate instance names"),
  jprog("Counting objects and a utility method", '''
class Ticket {
    static int sold = 0;
    static final int PRICE = 120;
    int number;

    void issue() {
        sold++;
        number = sold;
    }

    static int revenue() {
        return sold * PRICE;
    }
}

public class Main {
    public static void main(String[] args) {
        Ticket t1 = new Ticket();
        Ticket t2 = new Ticket();
        Ticket t3 = new Ticket();
        t1.issue();
        t2.issue();
        t3.issue();
        System.out.println(t1.number + " " + t2.number + " " + t3.number);
        System.out.println(Ticket.sold);
        System.out.println(Ticket.revenue());
    }
}''', [("2–3", "<code>sold</code> is shared; <code>PRICE</code> is a shared constant."), ("7–8", "Each issue increases the shared counter and gives the ticket its own number."), ("12–14", "A static method can use static fields only."), ("26–28", "Static members are reached with the <b>class name</b>.")]),
  jprog("Math is full of static methods", '''
System.out.println(Math.max(7, 12));
System.out.println(Math.pow(2, 5));
System.out.println(Math.sqrt(81));
System.out.println(Math.abs(-9));
System.out.println(Integer.parseInt("42") + 1);
System.out.println(Character.isDigit('7'));''', [("1–4", "You never write <code>new Math()</code>: these are <b>static methods</b> called on the class."), ("5–6", "<code>Integer.parseInt</code> and <code>Character.isDigit</code> are static too.")]),
  '<div class="grid2 rv"><div class="callout"><b>Why is <code>main</code> static?</b><br>Java must start the program <b>before any object exists</b>. A static method can be called with no object, so <code>public static void main</code> is the entry point.</div>'
  '<div class="callout warn"><b>The classic error</b><br>Inside a static method you cannot touch an instance field directly: <code>non-static variable cannot be referenced from a static context</code>. Create an object and use <code>obj.field</code> instead.</div></div>',
  jpredict("What is the output?", "class C {\n    static int s = 0;\n    int i = 0;\n    void go() {\n        s++;\n        i++;\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        C a = new C();\n        C b = new C();\n        a.go();\n        a.go();\n        b.go();\n        System.out.println(C.s + \" \" + a.i + \" \" + b.i);\n    }\n}", ["3 2 1", "3 3 3", "2 2 1", "1 2 1"], 0, "<code>s</code> is shared: 3 calls in total. <code>i</code> is per object: a has 2, b has 1."),
  mistakes([
    ["Using an instance field inside a static method", "Compile error: no object to take it from", "Pass an object, or make the method non-static"],
    ["Making <b>every</b> field static", "All objects then share one name and one marks value", "Static only for data that is really shared"],
    ["Writing <code>this.count</code> for a static field", "Misleading; static fields belong to the class", "<code>Student.count</code>"],
    ["Expecting <code>static</code> data to reset for each object", "It lives as long as the program runs", "Use an instance field for per-object data"],
  ]),
  ladder([
    ("Make a `Student` class with a `static int count`. Each time `register()` is called on an object, the count increases. Register 3 students and print the count.", "Static counter", ["`static int count = 0;`", "Print it with `Student.count`."], "class Student {\n    static int count = 0;\n    String name;\n\n    void register(String n) {\n        name = n;\n        count++;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Student a = new Student();\n        Student b = new Student();\n        Student c = new Student();\n        a.register(\"Asha\");\n        b.register(\"Ravi\");\n        c.register(\"Meena\");\n        System.out.println(Student.count);\n    }\n}", None),
    ("Write a class `MathUtil` with static methods `square(int)` and `isEven(int)`. Call them without creating an object.", "Utility class", ["`static int square(int n) { return n * n; }`", "Call with `MathUtil.square(7)`."], "class MathUtil {\n    static int square(int n) {\n        return n * n;\n    }\n\n    static boolean isEven(int n) {\n        return n % 2 == 0;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        System.out.println(MathUtil.square(7));\n        System.out.println(MathUtil.isEven(10));\n    }\n}", None),
    ("A `Circle` has an instance field `radius` and a constant `static final double PI = 3.14`. Add `area()` and print it for radius 10.", "static final constant", ["`return PI * radius * radius;`", "A `final` value cannot be reassigned."], "class Circle {\n    static final double PI = 3.14;\n    double radius;\n\n    double area() {\n        return PI * radius * radius;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Circle c = new Circle();\n        c.radius = 10;\n        System.out.println(c.area());\n    }\n}", None),
    ("Give every `Employee` an **automatic id** from a static counter: the first employee gets 101, the next 102 and so on. Create three and print their ids.", "Static counter as id generator", ["`static int next = 101;`", "In `init()` set `id = next++;`."], "class Employee {\n    static int next = 101;\n    int id;\n\n    void init() {\n        id = next++;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Employee e1 = new Employee();\n        Employee e2 = new Employee();\n        Employee e3 = new Employee();\n        e1.init();\n        e2.init();\n        e3.init();\n        System.out.println(e1.id + \" \" + e2.id + \" \" + e3.id);\n    }\n}", None),
  ]),
  kc("static"),
]))

# ------------------------------------------------------------------ 4 memory
S.append(section("memory", 5, "Object memory: stack and heap", "Where do variables and objects live? The JVM keeps two main areas: the <b>stack</b> for method calls and their local variables, and the <b>heap</b> for all objects. A variable of a class type stores only an <b>address</b> (reference).", [
  defs([("Stack", "Memory for method calls. Each call gets a <b>frame</b> with its local variables and parameters. The frame disappears when the method returns."),
        ("Heap", "Memory for <b>objects</b> created with <code>new</code>. Shared by the whole program."),
        ("Reference", "The address of an object, stored in a variable on the stack."),
        ("Garbage collection", "The JVM automatically frees heap objects that <b>no variable can reach</b> any more."),
        ("null", "A reference that points to <b>no object</b>. Using it (<code>s.name</code>) throws <code>NullPointerException</code>.")]),
  real("TV remote", "The <b>object</b> is the TV in the living room (heap). The <b>reference</b> is a remote control in your hand (stack). Two remotes can control the same TV (aliases). Throwing a remote away does not destroy the TV; only when <b>every</b> remote is gone can the TV be taken away (garbage collection)."),
  table(["", "Stack", "Heap"], [
    ["Holds", "Local variables, parameters, references", "Objects and their fields"],
    ["Created", "On each method call", "By <code>new</code>"],
    ["Freed", "Automatically when the method returns", "By the garbage collector when unreachable"],
    ["Size / speed", "Small, very fast", "Large, slower"],
    ["Example", "<code>int x = 5; Student s;</code> (the <b>address</b> in s)", "The Student object with <code>name</code> and <code>marks</code>"],
  ]),
  demo("refs", "Stack and heap: references, aliases, pass by value, garbage"),
  jprog("Two references, one object", '''
class Student {
    int marks;
}

public class Main {
    public static void main(String[] args) {
        Student a = new Student();
        a.marks = 70;
        Student b = a;
        b.marks = 90;
        System.out.println(a.marks);
        Student c = new Student();
        c.marks = 70;
        System.out.println(a == c);
        System.out.println(a == b);
    }
}''', [("8", "<code>b = a</code> copies the <b>address</b>: still one object."), ("9", "Changing through <code>b</code> changes what <code>a</code> sees: <b>90</b>."), ("12–13", "<code>==</code> on objects compares <b>addresses</b>: <code>a</code> and <code>c</code> are different objects (false), <code>a</code> and <code>b</code> are the same (true).")]),
  jprog("A swap method that does not swap", '''
public class Main {
    static void swap(int x, int y) {
        int t = x;
        x = y;
        y = t;
    }

    public static void main(String[] args) {
        int p = 3, q = 8;
        swap(p, q);
        System.out.println(p + " " + q);
    }
}''', [("2–6", "<code>x</code> and <code>y</code> are <b>copies</b> of the values; swapping the copies changes only the method's frame."), ("11", "<code>p</code> and <code>q</code> in <code>main</code> are unchanged: Java is always <b>pass by value</b>.")]),
  jprog("NullPointerException in action", '''
class Student {
    String name = "Asha";
}

public class Main {
    public static void main(String[] args) {
        Student s = null;
        try {
            System.out.println(s.name);
        } catch (NullPointerException e) {
            System.out.println("s points to no object");
        }
        s = new Student();
        System.out.println(s.name);
    }
}''', [("7", "<code>null</code>: the variable holds no address."), ("9–11", "Following a <code>null</code> reference fails at run time. (<code>try/catch</code> is covered later.)"), ("13–14", "After <code>new</code> it works.")]),
  jpredict("What is the output?", "class N {\n    int v;\n}\npublic class Main {\n    static void change(N n) {\n        n.v = 100;\n        n = new N();\n        n.v = 5;\n    }\n    public static void main(String[] args) {\n        N x = new N();\n        x.v = 1;\n        change(x);\n        System.out.println(x.v);\n    }\n}", ["100", "1", "5", "0"], 0, "<code>n.v = 100</code> changes the real object (the copy of the address still points to it). Then <code>n = new N()</code> re-points only the <b>copy</b>; the new object is thrown away. <code>x.v</code> is <b>100</b>."),
  mistakes([
    ["Believing <code>b = a</code> makes a copy of the object", "It copies the address; both change the same object", "Create a second object and copy the fields (or use a copy constructor tomorrow)"],
    ["Comparing objects with <code>==</code> to see if the data is equal", "<code>==</code> compares addresses", "Write an <code>equals</code> method (later) or compare the fields"],
    ["<code>Student[] st = new Student[3];</code> then <code>st[0].name = \"A\";</code>", "The array holds 3 <code>null</code> references: NullPointerException", "<code>st[0] = new Student();</code> first"],
    ["Expecting a method to swap two <code>int</code> variables of the caller", "Pass by value: only copies are swapped", "Return a value, or put the values in an object or array"],
  ]),
  ladder([
    ("Create a `Student s1` with marks 60 and `Student s2 = s1`. Change `s2.marks` to 95 and print `s1.marks`. Explain the answer in a comment.", "Alias", ["Only one object exists.", "Both variables point to it."], "class Student {\n    int marks;\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Student s1 = new Student();\n        s1.marks = 60;\n        Student s2 = s1;\n        s2.marks = 95;\n        System.out.println(s1.marks);\n    }\n}", None),
    ("Write a method `void addBonus(Student s)` that adds 5 marks. Call it for one student and print the marks before and after.", "Passing an object to a method", ["The method gets a copy of the address.", "Changing `s.marks` changes the real object."], "class Student {\n    int marks;\n}\n\npublic class Main {\n    static void addBonus(Student s) {\n        s.marks += 5;\n    }\n\n    public static void main(String[] args) {\n        Student s = new Student();\n        s.marks = 72;\n        System.out.println(s.marks);\n        addBonus(s);\n        System.out.println(s.marks);\n    }\n}", None),
    ("Write `static void addTen(int n) { n += 10; }` and call it with a variable that holds 5. Print the variable afterwards and explain why it is still 5.", "Pass by value for primitives", ["The method works on a copy.", "To keep the result, `return` it and assign."], "public class Main {\n    static void addTen(int n) {\n        n += 10;\n    }\n\n    static int addTenReturn(int n) {\n        return n + 10;\n    }\n\n    public static void main(String[] args) {\n        int v = 5;\n        addTen(v);\n        System.out.println(v);\n        v = addTenReturn(v);\n        System.out.println(v);\n    }\n}", None),
    ("Make an array of 3 `Student` objects with marks 40, 85, 62. Print the **average** marks.", "Array of objects", ["Create each object with `new` inside a loop.", "Sum with a loop, divide by `3.0`."], "class Student {\n    int marks;\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        int[] m = {40, 85, 62};\n        Student[] st = new Student[3];\n        int sum = 0;\n        for (int i = 0; i < 3; i++) {\n            st[i] = new Student();\n            st[i].marks = m[i];\n            sum += st[i].marks;\n        }\n        System.out.println(sum / 3.0);\n    }\n}", None),
  ]),
  kc("memory"),
]))

HERO = '''<div class="hero rv">
  <div class="tag">Day 10 · Forenoon · 9:00 AM – 12:15 PM · OOP in Java</div>
  <h1>OOPs — <span class="g">Classes &amp; Objects</span></h1>
  <p>Your first day of <b>object-oriented programming</b>. A <b>class</b> is a blueprint and an <b>object</b> is a real thing made from it, with its own <b>attributes</b> and <b>methods</b>. You learn the <b>this</b> keyword, <b>static</b> members that belong to the class, and how objects live on the <b>heap</b> while references live on the <b>stack</b>. Every topic has a step-by-step visualizer, a problem ladder and a knowledge check.</p>
  <div class="chips"><span class="chip">class</span><span class="chip">object</span><span class="chip">attributes</span><span class="chip">methods</span><span class="chip">new</span><span class="chip">this</span><span class="chip">static</span><span class="chip">stack</span><span class="chip">heap</span><span class="chip">references</span><span class="chip">garbage collection</span></div>
</div>
'''
MAIN = HERO + "\n".join(S)
TOC = [("plan", "Learning planner"), ("classobj", "Class and object"), ("thiskw", "The this keyword"), ("static", "Static members"), ("memory", "Stack and heap")]
