import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "java8"))
from h8 import *
S = []

S.append(section("plan", 1, "Learning planner", "This morning a child class <b>inherited</b> from a parent. This afternoon the same name starts to behave <b>differently</b> depending on the object: that is <b>polymorphism</b> (\"many forms\"). Java gives it in two flavours: <b>compile-time</b> (method overloading) and <b>run-time</b> (method overriding with dynamic dispatch). Four topics and a short daily assessment. Tick a topic when you finish its check.", [
  '<div class="stage rv" data-planner></div>',
  '<div class="grid2 rv"><div class="callout"><b>One line, many behaviours</b>A drawing program calls <code>shape.draw()</code> on a list of shapes. A circle draws a circle, a square draws a square, and the loop never checks which is which. New shapes can be added later without touching the loop.</div>'
  '<div class="callout ok"><b>Two kinds</b><b>Overloading</b>: same class, same name, different parameters; chosen by the <b>compiler</b>. <b>Overriding</b>: child class, same name <b>and</b> parameters, new body; chosen by the <b>JVM at run time</b>.</div></div>',
]))

# ------------------------------------------------------------------ 1 overloading
S.append(section("overload", 2, "Compile-time polymorphism: method overloading", "<b>Overloading</b> means writing <b>several methods with the same name</b> in one class, each with a <b>different parameter list</b>. The compiler looks at the arguments of a call and picks the matching one <b>before the program runs</b>.", [
  defs([("Polymorphism", "Greek for \"many forms\": one name, many behaviours."),
        ("Method overloading", "Same method name, <b>different parameters</b> (number, types or order), in the <b>same class</b> (or inherited)."),
        ("Method signature", "A method's <b>name plus its parameter types</b>. Overloads have the same name but different signatures. The return type is <b>not</b> part of it."),
        ("Compile-time (static) binding", "The compiler decides which overload to call, from the <b>declared types</b> of the arguments."),
        ("Widening", "Automatic conversion to a larger type: <code>byte → short → int → long → float → double</code> and <code>char → int</code>.")]),
  real("the word \"play\"", "You \"play cricket\", \"play the guitar\" and \"play a song\". The verb is the same; what you do depends on <b>what you play</b>. In the same way <code>print(5)</code>, <code>print(2.5)</code> and <code>print(\"Hi\")</code> use one name; Java picks the version from the <b>argument</b>."),
  syntax("class Calc {\n    int add(int a, int b)          { return a + b; }\n    double add(double a, double b) { return a + b; }       // different types\n    int add(int a, int b, int c)   { return a + b + c; }   // different count\n}\n\nc.add(2, 3);        // int version\nc.add(2.5, 1.5);    // double version\nc.add(1, 2, 3);     // three-parameter version"),
  table(["Change between two methods", "Valid overload?"], [
    ["Different <b>number</b> of parameters", "Yes"],
    ["Different <b>types</b> of parameters", "Yes"],
    ["Different <b>order</b> of types: <code>(int, String)</code> vs <code>(String, int)</code>", "Yes"],
    ["Only the <b>return type</b> differs", "<b>No</b>: compile error (already defined)"],
    ["Only the <b>parameter names</b> differ", "<b>No</b>: same signature"],
    ["Only the access modifier or <code>static</code> differs", "<b>No</b>: same signature"],
  ]),
  demo("overload", "Which add() runs? Pick a call and watch the compiler narrow down the candidates"),
  jprog("One name print(), four parameter lists", '''
class Printer {
    void print(int n) {
        System.out.println("int: " + n);
    }

    void print(double d) {
        System.out.println("double: " + d);
    }

    void print(String s) {
        System.out.println("String: " + s);
    }

    void print(char c) {
        System.out.println("char: " + c);
    }
}

public class Main {
    public static void main(String[] args) {
        Printer p = new Printer();
        p.print(5);
        p.print(2.5);
        p.print("Hi");
        p.print('x');
    }
}''', [("2–16", "Four methods share the name <code>print</code>; each takes a different type."), ("22", "The argument is an <code>int</code> → <code>print(int)</code>."), ("23", "<code>2.5</code> is a <code>double</code> → <code>print(double)</code>."), ("24–25", "A <code>String</code> and a <code>char</code> each find their own version.")]),
  jprog("Different number of parameters", '''
class Area {
    int of(int side) {
        return side * side;
    }

    int of(int l, int w) {
        return l * w;
    }

    double of(double r) {
        return 3.14 * r * r;
    }
}

public class Main {
    public static void main(String[] args) {
        Area a = new Area();
        System.out.println(a.of(4));
        System.out.println(a.of(4, 5));
        System.out.println(a.of(2.0));
    }
}''', [("18", "One <code>int</code> → the square version."), ("19", "Two <code>int</code>s → the rectangle version."), ("20", "One <code>double</code> → the circle version. The same name <code>of</code> serves three shapes.")]),
  jprog("Widening decides when there is no exact match", '''
class T {
    void f(int x) {
        System.out.println("int " + x);
    }

    void f(long x) {
        System.out.println("long " + x);
    }

    void f(double x) {
        System.out.println("double " + x);
    }
}

public class Main {
    public static void main(String[] args) {
        T t = new T();
        byte b = 5;
        char c = 'A';
        long l = 7;
        float fl = 1.5f;
        t.f(b);
        t.f(c);
        t.f(l);
        t.f(fl);
    }
}''', [("22", "<code>byte</code> has no <code>f(byte)</code>: it widens to the <b>nearest</b> larger type, <code>int</code>."), ("23", "<code>char</code> also widens to <code>int</code>, so it prints the number <b>65</b>."), ("24", "<code>long</code> is an exact match."), ("25", "<code>float</code> cannot become <code>int</code> or <code>long</code> (that would lose the fraction), so <code>f(double)</code> is used.")]),
  jpredict("What is the output?", "class C {\n    void f(int a, int b) {\n        System.out.print(\"ii \");\n    }\n    void f(long a, long b) {\n        System.out.print(\"ll \");\n    }\n    void f(double a, double b) {\n        System.out.print(\"dd \");\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        C c = new C();\n        c.f(1, 2);\n        c.f(1L, 2);\n        c.f(1, 2.0);\n        c.f(1.5f, 2);\n    }\n}", ["ii ll dd dd", "ii ii dd dd", "ii ll ll dd", "ii ll dd ll"], 0, "<code>(1, 2)</code> exact → ii. <code>(1L, 2)</code>: long, then int widened to long → ll (closest). <code>(1, 2.0)</code> → only the double version fits → dd. <code>(1.5f, 2)</code>: a float cannot become long, so dd."),
  jpredict("What is the output?", "class P {\n    void show(Object o) {\n        System.out.print(\"Object \");\n    }\n    void show(String s) {\n        System.out.print(\"String \");\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        P p = new P();\n        Object o = \"hello\";\n        p.show(o);\n        p.show(\"hello\");\n    }\n}", ["Object String", "String String", "Object Object", "String Object"], 0, "Overloads are chosen from the <b>declared type</b> of the argument at compile time. <code>o</code> is declared as <code>Object</code>, even though it holds a String, so <code>show(Object)</code> runs. The literal <code>\"hello\"</code> is a String."),
  mistakes([
    ["Two methods that differ only in the <b>return type</b>", "<i>method is already defined</i>: the compiler cannot choose from the call alone", "Change the parameter list"],
    ["Hoping that different <b>parameter names</b> make an overload", "Names are not part of the signature: <code>(int a)</code> and <code>(int b)</code> are the same", "Change the number, type or order of parameters"],
    ["Confusing overloading with overriding", "Overloading: same class, <b>different</b> parameters. Overriding: child class, <b>same</b> parameters", "Ask: \"same parameters in a child class?\" → override"],
    ["An ambiguous call, for example <code>f(null)</code> with <code>f(String)</code> and <code>f(Integer)</code>", "Two overloads fit equally well: compile error", "Cast the argument: <code>f((String) null)</code>"],
  ]),
  ladder([
    ("Class `MathUtil` with `max(int, int)`, `max(int, int, int)` and `max(double, double)`. Print `max(3, 9)`, `max(4, 8, 6)` and `max(2.5, 1.5)`.", "Overload by count and type", ["Use `Math.max` or an `if`.", "Each call picks its own version."], "class MathUtil {\n    int max(int a, int b) {\n        return a > b ? a : b;\n    }\n\n    int max(int a, int b, int c) {\n        return max(max(a, b), c);\n    }\n\n    double max(double a, double b) {\n        return a > b ? a : b;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        MathUtil m = new MathUtil();\n        System.out.println(m.max(3, 9));\n        System.out.println(m.max(4, 8, 6));\n        System.out.println(m.max(2.5, 1.5));\n    }\n}", None),
    ("Class `Display` with `show(int n)` printing `Number n`, `show(String s)` printing `Text s` and `show(int[] a)` printing `Array of <length>`. Call each once.", "Overload with an array", ["`a.length` gives the size.", "Passing `new int[]{1, 2, 3}` selects the array version."], "class Display {\n    void show(int n) {\n        System.out.println(\"Number \" + n);\n    }\n\n    void show(String s) {\n        System.out.println(\"Text \" + s);\n    }\n\n    void show(int[] a) {\n        System.out.println(\"Array of \" + a.length);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Display d = new Display();\n        d.show(7);\n        d.show(\"Java\");\n        d.show(new int[]{1, 2, 3});\n    }\n}", None),
    ("Read `a b word`. Class `Joiner` has `join(int, int)` returning the **sum** and `join(String, String)` returning the **concatenation**. Print `join(a, b)` and `join(word, word)`.", "Same name, int vs String", ["The return type may differ between overloads.", "`word + word` concatenates."], "import java.util.*;\n\nclass Joiner {\n    int join(int a, int b) {\n        return a + b;\n    }\n\n    String join(String a, String b) {\n        return a + b;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int a = sc.nextInt(), b = sc.nextInt();\n        String w = sc.next();\n        Joiner j = new Joiner();\n        System.out.println(j.join(a, b));\n        System.out.println(j.join(w, w));\n    }\n}", "3 4 Hi"),
    ("`perimeter(int s)` for a square, `perimeter(int l, int w)` for a rectangle and `perimeter(int a, int b, int c)` for a triangle. Print the perimeter of a square of side 3, a 4 × 5 rectangle and a 3-4-5 triangle.", "Overload by number of sides", ["Each version has a different number of parameters.", "Square: `4 * s`."], "class Shapes {\n    int perimeter(int s) {\n        return 4 * s;\n    }\n\n    int perimeter(int l, int w) {\n        return 2 * (l + w);\n    }\n\n    int perimeter(int a, int b, int c) {\n        return a + b + c;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Shapes s = new Shapes();\n        System.out.println(s.perimeter(3));\n        System.out.println(s.perimeter(4, 5));\n        System.out.println(s.perimeter(3, 4, 5));\n    }\n}", None),
  ]),
  kc("overload"),
]))

# ------------------------------------------------------------------ 2 overriding and dynamic dispatch
S.append(section("override", 3, "Runtime polymorphism: overriding and dynamic dispatch", "<b>Overriding</b> means a child class gives its <b>own body</b> to a method it inherited, keeping the <b>same name and the same parameters</b>. When you call that method through a parent reference, Java picks the version of the <b>real object</b> <b>at run time</b>: <b>dynamic method dispatch</b>.", [
  defs([("Method overriding", "A subclass re-defines an inherited method with the <b>same signature</b> (name and parameters) and a compatible return type."),
        ("Dynamic method dispatch", "The JVM chooses <b>at run time</b> which version to run, based on the <b>object's real class</b>, not the reference's type."),
        ("Reference type vs object type", "<code>Animal a = new Dog();</code> The <b>reference</b> type is Animal (decides what the compiler allows). The <b>object</b> type is Dog (decides which body runs)."),
        ("@Override", "An annotation that makes the compiler <b>verify</b> that the method really overrides a parent method. If not, it reports an error."),
        ("Runtime polymorphism", "One call, <b>different behaviours</b> depending on the object: <code>shape.area()</code>, <code>animal.sound()</code>.")]),
  real("a bell in school", "When the bell rings, every class does something different: one starts an assembly, another goes to lunch, another changes lab. The signal is the same (<code>bell()</code>), but each group (object) responds in <b>its own way</b>. The bell does not need to know who is who."),
  table(["", "Overloading", "Overriding"], [
    ["Where", "Same class", "Parent and child"],
    ["Method name", "Same", "Same"],
    ["Parameters", "<b>Different</b>", "<b>Same</b>"],
    ["Chosen by", "Compiler (compile time)", "JVM (run time), from the object"],
    ["Purpose", "Convenient variations", "Child-specific behaviour"],
    ["Polymorphism type", "Compile-time (static)", "Run-time (dynamic)"],
  ]),
  demo("dispatch", "One call a.sound() in a loop: watch the real object choose the method (change the object letters)"),
  jprog("Shapes: one array, one call, three behaviours", '''
class Shape {
    double area() {
        return 0;
    }
}

class Circle extends Shape {
    double r;

    Circle(double r) {
        this.r = r;
    }

    @Override
    double area() {
        return 3.14 * r * r;
    }
}

class Rect extends Shape {
    double l, w;

    Rect(double l, double w) {
        this.l = l;
        this.w = w;
    }

    @Override
    double area() {
        return l * w;
    }
}

public class Main {
    public static void main(String[] args) {
        Shape[] s = { new Circle(2), new Rect(3, 4), new Shape() };
        for (Shape x : s) {
            System.out.println(x.area());
        }
    }
}''', [("2–4", "The parent's default <code>area()</code>."), ("14–17", "<code>Circle</code> <b>overrides</b> it with the circle formula."), ("28–31", "<code>Rect</code> overrides it with length × width."), ("36", "One <code>Shape[]</code> holds a Circle, a Rect and a plain Shape."), ("38", "The <b>same call</b> <code>x.area()</code> runs three different bodies: 12.56, 12.0 and 0.0. The loop never asks \"what kind of shape?\".")]),
  jprog("super.method() inside an override, and the sum over a mixed array", '''
class Employee {
    int pay() {
        return 30000;
    }
}

class Manager extends Employee {
    @Override
    int pay() {
        return super.pay() + 20000;
    }
}

class Intern extends Employee {
    @Override
    int pay() {
        return 10000;
    }
}

public class Main {
    public static void main(String[] args) {
        Employee[] staff = { new Employee(), new Manager(), new Intern() };
        int total = 0;
        for (Employee e : staff) {
            total += e.pay();
        }
        System.out.println(total);
    }
}''', [("10", "An override can still <b>reuse</b> the parent's body with <code>super.pay()</code> and add to it."), ("17", "Intern ignores the parent and returns its own value."), ("23", "The staff array is typed <code>Employee</code> but holds three different kinds."), ("26", "Each <code>e.pay()</code> runs the right version: 30000 + 50000 + 10000 = <b>90000</b>.")]),
  demo("override", "@Override: a correct override versus two silent mistakes (choose Dog's method)"),
  '<div class="grid2 rv"><div class="callout warn"><b>Rules of overriding</b><ul><li>Same <b>name</b> and <b>parameter list</b></li><li>Return type the <b>same</b> (or a child type)</li><li>Access can stay or become <b>wider</b>, never narrower (<code>public</code> cannot become <code>private</code>)</li><li><code>static</code>, <code>private</code> and <code>final</code> methods <b>cannot</b> be overridden</li></ul></div>'
  '<div class="callout"><b>Only methods are polymorphic</b><br><b>Fields</b> are not overridden. <code>A x = new B();</code> then <code>x.name</code> uses the <b>reference</b> type (A), but <code>x.who()</code> uses the <b>object</b> type (B). See the program below.</div></div>',
  jprog("Methods follow the object, fields follow the reference", '''
class A {
    String name = "A-field";

    String who() {
        return "A-method";
    }
}

class B extends A {
    String name = "B-field";

    @Override
    String who() {
        return "B-method";
    }
}

public class Main {
    public static void main(String[] args) {
        A x = new B();
        System.out.println(x.name + " " + x.who());
    }
}''', [("20", "The reference <code>x</code> is of type <b>A</b>; the object is a <b>B</b>."), ("21", "<code>x.name</code>: fields are resolved by the <b>reference type</b> → <code>A-field</code>. <code>x.who()</code>: methods are resolved by the <b>object type</b> → <code>B-method</code>.")]),
  jpredict("What is the output?", "class A {\n    void hi() {\n        System.out.print(\"A \");\n    }\n}\nclass B extends A {\n    void hi() {\n        System.out.print(\"B \");\n    }\n}\nclass C extends B {\n}\npublic class Main {\n    public static void main(String[] args) {\n        A[] arr = { new A(), new B(), new C() };\n        for (A x : arr) {\n            x.hi();\n        }\n    }\n}", ["A B B", "A B C", "A A A", "A B A"], 0, "<code>C</code> does not override <code>hi()</code>, so it inherits <b>B's</b> version. Objects: A → <code>A</code>, B → <code>B</code>, C → <code>B</code>."),
  jpredict("What is the output?", "class P {\n    String tag = \"p\";\n    String get() {\n        return \"pm\";\n    }\n}\nclass Q extends P {\n    String tag = \"q\";\n    String get() {\n        return \"qm\";\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        P x = new Q();\n        System.out.println(x.tag + \" \" + x.get());\n    }\n}", ["p qm", "q qm", "p pm", "q pm"], 0, "The field comes from the <b>reference</b> type P → <code>p</code>. The method comes from the <b>object</b> Q → <code>qm</code>."),
  mistakes([
    ["A typo or a changed parameter in the child's method and <b>no</b> <code>@Override</code>", "It silently becomes a <b>new</b> method; the parent's one still runs", "Always write <code>@Override</code>: the compiler then checks it"],
    ["Expecting <code>void show(int x)</code> in the child to override <code>void show()</code>", "Different parameters: it is an <b>overload</b>", "Keep the parameter list exactly the same"],
    ["Making the overriding method less visible (<code>public</code> → default)", "Compile error: cannot reduce visibility", "Keep it <code>public</code> (or wider)"],
    ["Expecting <b>fields</b> to be overridden", "Fields are resolved by the reference type", "Use methods (getters) for behaviour that must vary"],
    ["Trying to override a <code>static</code> method", "A static method is <b>hidden</b>, not overridden: no dynamic dispatch", "Use an instance method"],
  ]),
  ladder([
    ("`Animal.sound()` prints `Some sound`. `Dog`, `Cat` and `Cow` override it (`Woof`, `Meow`, `Moo`). Put one of each in an `Animal[]` and call `sound()` in a loop.", "Override and loop", ["Use `@Override`.", "The loop variable is of type `Animal`."], "class Animal {\n    void sound() {\n        System.out.println(\"Some sound\");\n    }\n}\n\nclass Dog extends Animal {\n    @Override\n    void sound() {\n        System.out.println(\"Woof\");\n    }\n}\n\nclass Cat extends Animal {\n    @Override\n    void sound() {\n        System.out.println(\"Meow\");\n    }\n}\n\nclass Cow extends Animal {\n    @Override\n    void sound() {\n        System.out.println(\"Moo\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Animal[] zoo = { new Dog(), new Cat(), new Cow() };\n        for (Animal a : zoo) {\n            a.sound();\n        }\n    }\n}", None),
    ("`Account(int balance)` has `int interest()` returning 0. `Savings` overrides it: 4% of the balance. `Loan` overrides it: 10%. For balance 1000 print the interest of an `Account`, a `Savings` and a `Loan` using one array.", "Overriding with a stored field", ["The constructor of the child passes the balance up with `super(balance)`.", "`return balance * 4 / 100;`"], "class Account {\n    int balance;\n\n    Account(int balance) {\n        this.balance = balance;\n    }\n\n    int interest() {\n        return 0;\n    }\n}\n\nclass Savings extends Account {\n    Savings(int balance) {\n        super(balance);\n    }\n\n    @Override\n    int interest() {\n        return balance * 4 / 100;\n    }\n}\n\nclass Loan extends Account {\n    Loan(int balance) {\n        super(balance);\n    }\n\n    @Override\n    int interest() {\n        return balance * 10 / 100;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Account[] list = { new Account(1000), new Savings(1000), new Loan(1000) };\n        for (Account a : list) {\n            System.out.println(a.interest());\n        }\n    }\n}", None),
    ("Read `base bonus`. `Employee(int base)` has `int pay()` returning the base. `Manager(int base, int bonus)` overrides `pay()` to return `super.pay() + bonus`. Print the pay of an Employee and of a Manager.", "super.method() in an override", ["`super(base)` in the Manager constructor.", "`return super.pay() + bonus;`"], "import java.util.*;\n\nclass Employee {\n    int base;\n\n    Employee(int base) {\n        this.base = base;\n    }\n\n    int pay() {\n        return base;\n    }\n}\n\nclass Manager extends Employee {\n    int bonus;\n\n    Manager(int base, int bonus) {\n        super(base);\n        this.bonus = bonus;\n    }\n\n    @Override\n    int pay() {\n        return super.pay() + bonus;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int base = sc.nextInt(), bonus = sc.nextInt();\n        Employee e = new Employee(base);\n        Employee m = new Manager(base, bonus);\n        System.out.println(e.pay());\n        System.out.println(m.pay());\n    }\n}", "30000 5000"),
    ("`Vehicle.wheels()` returns 4, `Bike` overrides it to 2, `Truck` to 6. Read a code: `1` → Bike, `2` → Truck, anything else → Vehicle. Store it in a `Vehicle` variable and print `wheels()`.", "Choosing the object at run time", ["Declare `Vehicle v;` then assign in an `if / else if / else`.", "The call `v.wheels()` is the same in every branch."], "import java.util.*;\n\nclass Vehicle {\n    int wheels() {\n        return 4;\n    }\n}\n\nclass Bike extends Vehicle {\n    @Override\n    int wheels() {\n        return 2;\n    }\n}\n\nclass Truck extends Vehicle {\n    @Override\n    int wheels() {\n        return 6;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int code = sc.nextInt();\n        Vehicle v;\n        if (code == 1) {\n            v = new Bike();\n        } else if (code == 2) {\n            v = new Truck();\n        } else {\n            v = new Vehicle();\n        }\n        System.out.println(v.wheels());\n    }\n}", "2"),
  ]),
  kc("override"),
]))

# ------------------------------------------------------------------ 3 upcasting
S.append(section("upcast", 4, "Upcasting, downcasting and instanceof", "A parent reference can point to a child object. This is called <b>upcasting</b>, and it is what makes polymorphism work. The reference then shows only the <b>parent's</b> members. To use a child-only member you must <b>downcast</b>, safely, with <code>instanceof</code>.", [
  defs([("Upcasting", "Assigning a child object to a parent reference: <code>Animal a = new Dog();</code>. Automatic and always safe."),
        ("Downcasting", "Converting a parent reference back to a child type: <code>Dog d = (Dog) a;</code>. Needs an explicit cast and is checked at run time."),
        ("instanceof", "<code>a instanceof Dog</code> is <code>true</code> if the object really is a Dog (or a child of Dog)."),
        ("ClassCastException", "The run-time error you get when a downcast is wrong: casting a Dog object to Cat."),
        ("@Override", "The annotation from the last topic: it guarantees you are really overriding, which keeps dynamic dispatch working.")]),
  real("a TV remote", "A basic remote has only TV buttons (<code>on</code>, <code>volume</code>). Even if the box behind the screen is a smart TV with apps, that remote cannot open them. The <b>device</b> is a smart TV (object), the <b>remote</b> shows only the plain TV buttons (reference type). To use apps you need the <b>smart remote</b>: a downcast."),
  table(["", "Decided by", "Example"], [
    ["Which methods the compiler <b>allows</b>", "The <b>reference</b> type (compile time)", "<code>a.fetch()</code> fails if <code>a</code> is an Animal reference"],
    ["Which method body <b>runs</b>", "The <b>object</b> type (run time)", "<code>a.sound()</code> runs the Dog's version"],
  ]),
  demo("upcast", "Upcast a Dog to Animal, see what is hidden, then downcast safely (choose the next lines)"),
  jprog("One method accepts any Animal (upcasting happens at the call)", '''
class Animal {
    void sound() {
        System.out.println("Some sound");
    }
}

class Dog extends Animal {
    @Override
    void sound() {
        System.out.println("Woof");
    }

    void fetch() {
        System.out.println("fetch");
    }
}

class Cat extends Animal {
    @Override
    void sound() {
        System.out.println("Meow");
    }
}

class Trainer {
    void train(Animal a) {
        a.sound();
        if (a instanceof Dog) {
            ((Dog) a).fetch();
        }
    }
}

public class Main {
    public static void main(String[] args) {
        Trainer t = new Trainer();
        t.train(new Dog());
        t.train(new Cat());
    }
}''', [("26", "The parameter type is <code>Animal</code>, so <b>any</b> Animal, Dog or Cat works: the argument is upcast automatically."), ("27", "<code>a.sound()</code> is dispatched on the real object: Woof, then Meow."), ("28–29", "<code>fetch()</code> exists only in Dog. The code <b>checks first</b> with <code>instanceof</code>, then casts."), ("37–38", "A Dog gets sound + fetch; a Cat gets only its sound.")]),
  syntax("Animal a = new Cat();\nDog d = (Dog) a;      // compiles, but fails at run time:\n                       // Exception ... ClassCastException:\n                       // class Cat cannot be cast to class Dog\n\nif (a instanceof Dog) {   // the guard prevents the crash\n    Dog d = (Dog) a;\n}"),
  '<div class="callout warn rv"><b>Cast rules</b><br>Upcast: automatic. Downcast: explicit <code>(Dog) a</code>, and Java checks the real object when the line runs. You can only cast between classes in the <b>same family</b>: <code>(String) dogObject</code> does not even compile. A cast never changes the object; it only changes which members you can see through the reference.</div>',
  jpredict("What is the output?", "class A {\n    void f() {\n        System.out.print(\"A \");\n    }\n}\nclass B extends A {\n    @Override\n    void f() {\n        System.out.print(\"B \");\n    }\n    void g() {\n        System.out.print(\"g \");\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        A a = new B();\n        a.f();\n        ((B) a).g();\n        ((B) a).f();\n    }\n}", ["B g B", "A g A", "B g A", "Compile error"], 0, "The object is a B all the time. <code>a.f()</code> → B's body. The cast only lets you see <code>g()</code>. <code>((B) a).f()</code> is again B's body."),
  jpredict("What is the output?", "class A {\n}\nclass B extends A {\n}\nclass C extends B {\n}\npublic class Main {\n    public static void main(String[] args) {\n        A x = new B();\n        System.out.println((x instanceof A) + \" \" + (x instanceof B) + \" \" + (x instanceof C));\n    }\n}", ["true true false", "true false false", "true true true", "false true false"], 0, "The object is a <b>B</b>. It is an A (parent), it is a B, but it is <b>not</b> a C (a child of B)."),
  mistakes([
    ["Calling a child-only method through a parent reference: <code>a.fetch()</code>", "<i>cannot find symbol</i>: the compiler checks the <b>reference</b> type", "Downcast first: <code>((Dog) a).fetch()</code>"],
    ["Downcasting without checking: <code>(Dog) a</code> when <code>a</code> may be a Cat", "<code>ClassCastException</code> at run time", "Guard with <code>if (a instanceof Dog)</code>"],
    ["Casting between unrelated classes", "Compile error: incompatible types", "Casts only work up or down the same family tree"],
    ["Thinking a cast changes the object", "It only changes how the <b>reference</b> sees it; the object stays what it was created as", "Create the right object with <code>new</code>"],
  ]),
  ladder([
    ("`Instrument` has `play()`; `Guitar` prints `Strum` and `Piano` prints `Ding`. Write `class Stage { void perform(Instrument i) { i.play(); } }` and call it once with each.", "Polymorphic parameter", ["The parameter type is the parent class.", "Pass `new Guitar()` and `new Piano()`."], "class Instrument {\n    void play() {\n        System.out.println(\"...\");\n    }\n}\n\nclass Guitar extends Instrument {\n    @Override\n    void play() {\n        System.out.println(\"Strum\");\n    }\n}\n\nclass Piano extends Instrument {\n    @Override\n    void play() {\n        System.out.println(\"Ding\");\n    }\n}\n\nclass Stage {\n    void perform(Instrument i) {\n        i.play();\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Stage s = new Stage();\n        s.perform(new Guitar());\n        s.perform(new Piano());\n    }\n}", None),
    ("Make an `Animal[]` with 2 Dogs and 3 Cats (in any order). Use `instanceof` to count how many are Dogs and how many are Cats and print both counts.", "instanceof in a loop", ["Loop with `for (Animal a : zoo)`.", "`if (a instanceof Dog) dogs++; else if (a instanceof Cat) cats++;`"], "class Animal {\n}\n\nclass Dog extends Animal {\n}\n\nclass Cat extends Animal {\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Animal[] zoo = { new Dog(), new Cat(), new Cat(), new Dog(), new Cat() };\n        int dogs = 0, cats = 0;\n        for (Animal a : zoo) {\n            if (a instanceof Dog) {\n                dogs++;\n            } else if (a instanceof Cat) {\n                cats++;\n            }\n        }\n        System.out.println(\"Dogs \" + dogs);\n        System.out.println(\"Cats \" + cats);\n    }\n}", None),
    ("`Employee e = new Manager();` where only `Manager` has `approve()` (prints `Approved`). Call `approve()` using a **safe** downcast.", "Safe downcast", ["`if (e instanceof Manager) { ((Manager) e).approve(); }`", "The reference type alone hides `approve()`."], "class Employee {\n}\n\nclass Manager extends Employee {\n    void approve() {\n        System.out.println(\"Approved\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Employee e = new Manager();\n        if (e instanceof Manager) {\n            ((Manager) e).approve();\n        }\n    }\n}", None),
    ("Read `1` or `2`. For `1` make an `Animal a = new Dog()`, otherwise `new Cat()`. Call `a.sound()`; if it is a Dog also call its `fetch()`.", "Upcast chosen at run time", ["One variable of type `Animal`, two possible objects.", "Guard the `fetch()` call with `instanceof`."], "import java.util.*;\n\nclass Animal {\n    void sound() {\n        System.out.println(\"Some sound\");\n    }\n}\n\nclass Dog extends Animal {\n    @Override\n    void sound() {\n        System.out.println(\"Woof\");\n    }\n\n    void fetch() {\n        System.out.println(\"fetch\");\n    }\n}\n\nclass Cat extends Animal {\n    @Override\n    void sound() {\n        System.out.println(\"Meow\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        Animal a = sc.nextInt() == 1 ? new Dog() : new Cat();\n        a.sound();\n        if (a instanceof Dog) {\n            ((Dog) a).fetch();\n        }\n    }\n}", "1"),
  ]),
  kc("upcast"),
]))

# ------------------------------------------------------------------ 4 final keyword
S.append(section("finalkw", 5, "The final keyword", "<code>final</code> means <b>\"this cannot change\"</b>. It can be put on a <b>variable</b> (value is locked), a <b>method</b> (cannot be overridden) or a <b>class</b> (cannot be extended). It is the opposite of what polymorphism allows, used on purpose to protect something.", [
  defs([("final variable", "Assigned <b>once</b>; any later assignment is a compile error. Used for constants and fixed values."),
        ("Constant", "<code>static final</code> variable, written in UPPER_CASE: <code>static final double PI = 3.14159;</code>. One shared, unchangeable value."),
        ("Blank final", "A <code>final</code> field with no value at its declaration; it <b>must</b> be assigned exactly once in every constructor."),
        ("final method", "A method that children <b>cannot override</b>."),
        ("final class", "A class that <b>cannot be extended</b>. <code>String</code>, <code>Integer</code> and <code>Math</code> are final classes.")]),
  real("a sealed envelope", "A final variable is a <b>sealed envelope</b>: whatever you put in at the start stays there. A final method is a <b>rule printed in the rulebook</b> that no branch may rewrite. A final class is a <b>closed family tree</b>: nobody can be added below it."),
  table(["Put on a", "Effect", "Error if you break it"], [
    ["Variable", "Value can be set only once", "<i>cannot assign a value to final variable</i>"],
    ["Method", "Cannot be overridden in a child", "<i>cannot override ... overridden method is final</i>"],
    ["Class", "Cannot be extended", "<i>cannot inherit from final X</i>"],
  ]),
  demo("finalkw", "Pick variable, method or class: see what final protects and the compiler error you get"),
  jprog("A constant and a blank final field", '''
class Circle {
    static final double PI = 3.14159;
    final int id;

    Circle(int id) {
        this.id = id;
    }

    double area(int r) {
        return PI * r * r;
    }
}

public class Main {
    public static void main(String[] args) {
        Circle c = new Circle(7);
        System.out.println(c.id + " " + c.area(2));
    }
}''', [("2", "<code>static final</code>: one shared constant, never reassigned."), ("3", "A <b>blank final</b>: no value yet."), ("5–7", "It must be assigned exactly once in the constructor. After that <code>id</code> can never change."), ("10", "The method <b>reads</b> the constant; reading is always allowed.")]),
  jprog("final locks the reference, not the contents", '''
public class Main {
    public static void main(String[] args) {
        final int[] a = {1, 2, 3};
        a[0] = 99;
        // a = new int[3];   // compile error: cannot assign a value to final variable a
        final StringBuilder sb = new StringBuilder("Hi");
        sb.append(" there");
        System.out.println(a[0] + " " + sb);
    }
}''', [("3", "<code>a</code> is a final <b>reference</b>: it must always point to this same array."), ("4", "But the <b>elements</b> of the array can still change: this is allowed."), ("5", "Pointing <code>a</code> to a new array is <b>not</b> allowed."), ("6–7", "The same with the StringBuilder: the object may change, the variable may not be re-pointed.")]),
  jpredict("What is the output?", "class P {\n    static int next = 1;\n    final int id;\n    P() {\n        id = next++;\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        P a = new P();\n        P b = new P();\n        System.out.println(a.id + \" \" + b.id);\n    }\n}", ["1 2", "1 1", "2 2", "Compile error"], 0, "Each object has its <b>own</b> <code>final</code> field, assigned once in its constructor: the first gets 1, the second 2. Nothing is reassigned, so it compiles."),
  jpredict("What is the output?", "public class Main {\n    public static void main(String[] args) {\n        final int[] a = {1, 2, 3};\n        a[1] = 20;\n        System.out.println(a[0] + a[1] + a[2]);\n    }\n}", ["24", "6", "Compile error", "23"], 0, "<code>final</code> locks the reference, not the elements. <code>a[1]</code> becomes 20, so 1 + 20 + 3 = <b>24</b>."),
  mistakes([
    ["Believing <code>final</code> makes an object unchangeable", "It locks only the <b>variable</b>; the object's contents may still change", "For fully unchangeable objects write the class without setters (like String)"],
    ["Assigning a final field <b>twice</b>, or never assigning a blank final", "Compile error (<i>might not have been initialized</i>)", "Assign it exactly once, in the declaration or in every constructor"],
    ["Trying to override a <code>final</code> method", "<i>overridden method is final</i>", "Remove <code>final</code> or add a differently named method"],
    ["Mixing up <code>final</code>, <code>finally</code> and <code>finalize()</code>", "Three unrelated things: a modifier, an exception block (later) and an old cleanup method", "<code>final</code> = cannot change"],
  ]),
  ladder([
    ("Read a mark. With `static final int MAX = 100;`, print the percentage `mark * 100 / MAX`.", "A named constant", ["Declare the constant in the class (or in Main).", "Use the name instead of the number 100."], "import java.util.*;\n\npublic class Main {\n    static final int MAX = 100;\n\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int mark = sc.nextInt();\n        System.out.println(mark * 100 / MAX + \"%\");\n    }\n}", "72"),
    ("`Account` has `final int accNo` assigned in the constructor and a changeable `balance`. Create two accounts (101 and 102), deposit 500 into the second, and print both numbers with their balances.", "Blank final field", ["`final int accNo;` has no value yet.", "Assign it once in the constructor with `this.accNo = accNo;`."], "class Account {\n    final int accNo;\n    int balance;\n\n    Account(int accNo) {\n        this.accNo = accNo;\n    }\n\n    void deposit(int amt) {\n        balance += amt;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Account a = new Account(101);\n        Account b = new Account(102);\n        b.deposit(500);\n        System.out.println(a.accNo + \" \" + a.balance);\n        System.out.println(b.accNo + \" \" + b.balance);\n    }\n}", None),
    ("Create `final int[] marks = new int[3]`, fill it with 40, 50, 60 and print the sum. In a comment, say why this is allowed although `marks` is final.", "final array, changing elements", ["Only the reference is locked.", "Write the sum with a loop."], "public class Main {\n    public static void main(String[] args) {\n        final int[] marks = new int[3];\n        marks[0] = 40;\n        marks[1] = 50;\n        marks[2] = 60;\n        int sum = 0;\n        for (int m : marks) {\n            sum += m;\n        }\n        // Allowed: final locks the variable `marks` (it cannot point to another array),\n        // not the elements inside the array.\n        System.out.println(sum);\n    }\n}", None),
    ("`Bank` has a `final void rules()` printing `No overdraft` and a normal `greet()`. `SBI extends Bank` overrides `greet()` (prints `Welcome to SBI`). Call both methods on an SBI object.", "final method inherited, normal method overridden", ["Do not try to override `rules()`.", "The child can still **call** the final method."], "class Bank {\n    final void rules() {\n        System.out.println(\"No overdraft\");\n    }\n\n    void greet() {\n        System.out.println(\"Welcome\");\n    }\n}\n\nclass SBI extends Bank {\n    @Override\n    void greet() {\n        System.out.println(\"Welcome to SBI\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        SBI s = new SBI();\n        s.rules();\n        s.greet();\n    }\n}", None),
  ]),
  kc("finalkw"),
]))

# ------------------------------------------------------------------ 5 daily assessment practice
S.append(section("assess", 6, "Daily assessment practice", "Two complete programs that mix today's ideas, in the style of the daily assessment. Try each on paper or in the IDE <b>before</b> opening the solution: read the input, build the objects, call through the parent reference.", [
  '<div class="callout ok rv"><b>Checklist for each program</b>1) Which is the parent class and which are children? 2) Which method is overridden? 3) Is the variable of the parent type? 4) Did I use <code>@Override</code>? 5) Does the output format match the sample exactly?</div>',
  ladder([
    ("Read a type code and a base salary. `Employee.salary()` returns the base. `Manager` adds 20% (`base * 120 / 100`), `Developer` adds 10% (`base * 110 / 100`). Code `1` = Manager, `2` = Developer, anything else = Employee. Print the salary. Store the object in an `Employee` variable.", "Daily assessment 1: overriding + upcasting", ["Pass the base salary to each constructor with `super(base)`.", "Create the object in an `if / else if / else`, then call `e.salary()` once."], "import java.util.*;\n\nclass Employee {\n    int base;\n\n    Employee(int base) {\n        this.base = base;\n    }\n\n    int salary() {\n        return base;\n    }\n}\n\nclass Manager extends Employee {\n    Manager(int base) {\n        super(base);\n    }\n\n    @Override\n    int salary() {\n        return base * 120 / 100;\n    }\n}\n\nclass Developer extends Employee {\n    Developer(int base) {\n        super(base);\n    }\n\n    @Override\n    int salary() {\n        return base * 110 / 100;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int code = sc.nextInt();\n        int base = sc.nextInt();\n        Employee e;\n        if (code == 1) {\n            e = new Manager(base);\n        } else if (code == 2) {\n            e = new Developer(base);\n        } else {\n            e = new Employee(base);\n        }\n        System.out.println(e.salary());\n    }\n}", "1 50000"),
    ("Read `r`, then `l` and `w`. `Shape.area()` returns 0. `Circle(r)` overrides it with `3.14 * r * r`; `Rect(l, w)` overrides it with `l * w`. Put a Circle and a Rect in a `Shape[]` and print both areas using a loop.", "Daily assessment 2: array of parent type + dynamic dispatch", ["Use `double` for the radius and sides so the areas print with decimals.", "One loop `for (Shape s : shapes)` and one call `s.area()`."], "import java.util.*;\n\nclass Shape {\n    double area() {\n        return 0;\n    }\n}\n\nclass Circle extends Shape {\n    double r;\n\n    Circle(double r) {\n        this.r = r;\n    }\n\n    @Override\n    double area() {\n        return 3.14 * r * r;\n    }\n}\n\nclass Rect extends Shape {\n    double l, w;\n\n    Rect(double l, double w) {\n        this.l = l;\n        this.w = w;\n    }\n\n    @Override\n    double area() {\n        return l * w;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        double r = sc.nextDouble(), l = sc.nextDouble(), w = sc.nextDouble();\n        Shape[] shapes = { new Circle(r), new Rect(l, w) };\n        for (Shape s : shapes) {\n            System.out.println(s.area());\n        }\n    }\n}", "2 3 4"),
  ]),
]))

HERO = '''<div class="hero rv">
  <div class="tag">Day 13 · Afternoon · 1:15 PM – 4:30 PM · OOP in Java</div>
  <h1>Polymorphism: <span class="g">overloading, overriding &amp; final</span></h1>
  <p><b>One name, many behaviours.</b> You learn <b>compile-time</b> polymorphism (method <b>overloading</b>), <b>run-time</b> polymorphism (method <b>overriding</b> and <b>dynamic dispatch</b>), <b>upcasting</b> with <b>@Override</b> and <b>instanceof</b>, and the <b>final</b> keyword. Every topic has a step-by-step visualizer, a problem ladder and a knowledge check, and the day ends with two daily-assessment programs.</p>
  <div class="chips"><span class="chip">overloading</span><span class="chip">overriding</span><span class="chip">dynamic dispatch</span><span class="chip">@Override</span><span class="chip">upcasting</span><span class="chip">downcasting</span><span class="chip">instanceof</span><span class="chip">final</span><span class="chip">static final</span></div>
</div>
'''
MAIN = HERO + "\n".join(S)
TOC = [("plan", "Learning planner"), ("overload", "Method overloading"), ("override", "Overriding and dispatch"), ("upcast", "Upcasting and instanceof"), ("finalkw", "The final keyword"), ("assess", "Daily assessment practice")]
