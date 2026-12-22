import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "java8"))
from h8 import *
P = lambda s: s.strip("\n")
S = []

S.append(section("plan", 1, "Learning planner", "This morning an <b>abstract class</b> gave you a half-finished parent. An <b>interface</b> goes one step further: it is a <b>pure contract</b> listing what a class must be able to do, with no state and almost no code. Four topics: <code>interface</code> and <code>implements</code>, <b>multiple inheritance through interfaces</b>, <code>default</code> and <code>static</code> methods, and finally <b>abstract class versus interface</b>.", [
  '<div class="stage rv" data-planner></div>',
  '<div class="grid2 rv"><div class="callout"><b>What is an interface?</b>A list of <b>abilities</b>: "anything that is <code>Payment</code> can <code>pay(int)</code>". A <code>Upi</code> class and a <code>Card</code> class are unrelated, but if both <b>implement</b> <code>Payment</code>, the rest of the program can treat them the same way.</div>'
  '<div class="callout ok"><b>Class or interface?</b>A class says what something <b>is</b> (<code>extends</code>, one parent). An interface says what something <b>can do</b> (<code>implements</code>, as many as you like). By the end of the afternoon you will choose between them confidently.</div></div>',
]))

# ------------------------------------------------------------------ 1 interface + implements
S.append(section("iface", 2, "interface and implements", "An <b>interface</b> is a type that contains <b>method signatures without bodies</b>. A class <b>implements</b> it by providing a <b>public</b> body for every method. Any object of that class can then be used through the interface type.", [
  defs([("interface", "A contract: <code>interface Payment { void pay(int amount); }</code>. Its methods are automatically <code>public abstract</code>."),
        ("implements", "The keyword a class uses to <b>sign</b> the contract: <code>class Upi implements Payment</code>."),
        ("Contract", "The list of methods every implementing class <b>must</b> provide, exactly with the same name and parameters."),
        ("Interface reference", "A variable of the interface type (<code>Payment p</code>) can point to <b>any</b> object whose class implements it."),
        ("Constant", "A variable in an interface is automatically <code>public static final</code>: a constant shared by all implementers."),
        ("Not instantiable", "Like an abstract class, an interface cannot be created with <code>new</code>.")]),
  real("a power socket", "A wall socket defines a <b>contract</b>: two pins of a certain shape and voltage. A fan, a charger and a TV are completely different machines, but anything with the right plug <b>works</b>. The socket does not care what the device is, only that it follows the contract. <code>Payment</code> is the socket; <code>Upi</code> and <code>Card</code> are devices."),
  syntax(P('''
interface Payment {
    void pay(int amount);          // public abstract: no body
}

class Upi implements Payment {
    public void pay(int amount) {  // must be PUBLIC
        System.out.println("UPI paid " + amount);
    }
}

Payment p = new Upi();             // interface reference, class object
p.pay(500);
// Payment q = new Payment();      // error: Payment is abstract
''')),
  table(["Question", "interface"], [
    ["Keyword to use it", "<code>implements</code> (a class), <code>extends</code> (an interface extending another)"],
    ["Can I write <code>new</code> on it?", "<b>No</b>"],
    ["Methods without a body", "Allowed: they are <code>public abstract</code> automatically"],
    ["Visibility of implementing methods", "Must be <b>public</b>: you cannot reduce access"],
    ["Fields", "Only constants: <code>public static final</code>"],
    ["Constructors", "<b>None</b>: an interface has no object state"],
    ["How many can a class implement?", "<b>Any number</b>, separated by commas"],
  ]),
  demo("iface", "interface: run the correct version, then see what the compiler says to the three common mistakes"),
  jprog("A complete program: two unrelated classes, one contract", P('''
interface Payment {
    void pay(int amount);
}

class Upi implements Payment {
    public void pay(int amount) {
        System.out.println("UPI paid " + amount);
    }
}

class Card implements Payment {
    public void pay(int amount) {
        System.out.println("Card paid " + amount);
    }
}

public class Main {
    public static void main(String[] args) {
        Payment[] list = { new Upi(), new Card() };
        for (Payment p : list) {
            p.pay(500);
        }
    }
}'''), [("1–3", "The <b>contract</b>: one method, no body."), ("5–9", "<code>Upi</code> <b>implements</b> it. The method is <code>public</code>, as the interface requires."), ("11–15", "<code>Card</code> signs the <b>same contract</b> and behaves differently."), ("19", "An array of the <b>interface type</b> holds objects of different classes."), ("20–22", "<code>p.pay(500)</code> runs the <b>real object's</b> version each time: <code>UPI paid 500</code>, then <code>Card paid 500</code>.")]),
  jprog("Constants in an interface", P('''
interface Config {
    int MAX = 3;
    String NAME = "KIOT";

    void show();
}

class App implements Config {
    public void show() {
        System.out.println(NAME + " allows " + MAX);
    }
}

public class Main {
    public static void main(String[] args) {
        new App().show();
        System.out.println(Config.MAX + 1);
    }
}'''), [("2–3", "A variable in an interface is silently <code>public static final</code>: a <b>constant</b>. It must be given a value, and it can never change."), ("10", "The implementing class can use the constants by their plain names."), ("17", "They can also be reached through the interface name, with no object: <code>Config.MAX</code>.")]),
  jpredict("What is the output?", P('''
interface Speaker {
    String speak();
}
class Dog implements Speaker {
    public String speak() {
        return "Woof";
    }
}
class Robot implements Speaker {
    public String speak() {
        return "Beep";
    }
}
public class Main {
    static void talk(Speaker s) {
        System.out.print(s.speak() + " ");
    }
    public static void main(String[] args) {
        talk(new Robot());
        talk(new Dog());
        talk(new Robot());
    }
}'''), ["Beep Woof Beep ", "Woof Beep Woof ", "Beep Beep Beep ", "Compile error"], 0, "<code>talk</code> accepts <b>any</b> <code>Speaker</code>. Each call uses the real object's <code>speak()</code>: Robot, Dog, Robot."),
  jpredict("What is the output?", P('''
interface Limits {
    int LOW = 10;
    int HIGH = LOW * 5;
}
class Check implements Limits {
    boolean ok(int v) {
        return v >= LOW && v <= HIGH;
    }
}
public class Main {
    public static void main(String[] args) {
        Check c = new Check();
        System.out.println(c.ok(30) + " " + c.ok(60) + " " + Limits.HIGH);
    }
}'''), ["true false 50", "true true 50", "false false 10", "Compile error"], 0, "<code>HIGH</code> is a constant: 10 * 5 = 50. 30 is within 10 to 50 (<code>true</code>); 60 is not (<code>false</code>)."),
  mistakes([
    ["Writing the implementing method without <code>public</code>", "<i>attempting to assign weaker access privileges; was public</i>", "Interface methods are public: always write <code>public</code> in the class"],
    ["A class that implements an interface but misses one method", "<i>Card is not abstract and does not override abstract method pay(int) in Payment</i>", "Implement <b>every</b> method of the interface, or make the class <code>abstract</code>"],
    ["<code>new Payment()</code>", "<i>Payment is abstract; cannot be instantiated</i>", "Create an object of an <b>implementing class</b> and hold it in a <code>Payment</code> variable"],
    ["Writing <code>class Upi extends Payment</code>", "A class cannot <code>extend</code> an interface (<i>no interface expected here</i>)", "A class <b>implements</b> an interface; an interface <b>extends</b> another interface"],
    ["Trying to change an interface variable: <code>Config.MAX = 5;</code>", "<i>cannot assign a value to static final variable MAX</i>", "Interface variables are constants"],
  ]),
  ladder([
    ("Create `interface Shape` with `double area()`. `Circle(r)` returns `3.14 * r * r` and `Square(s)` returns `s * s`. Print the area of one of each through `Shape` variables.", "Interface and two implementations",
     ["Write `public double area()`.", "`Shape a = new Circle(2);`"],
     "interface Shape {\n    double area();\n}\n\nclass Circle implements Shape {\n    int r;\n\n    Circle(int r) {\n        this.r = r;\n    }\n\n    public double area() {\n        return 3.14 * r * r;\n    }\n}\n\nclass Square implements Shape {\n    int s;\n\n    Square(int s) {\n        this.s = s;\n    }\n\n    public double area() {\n        return s * s;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Shape a = new Circle(2);\n        Shape b = new Square(3);\n        System.out.println(a.area());\n        System.out.println(b.area());\n    }\n}", None),
    ("`interface Greeter { String greet(String name); }`. `English` returns `Hello <name>`, `Tamil` returns `Vanakkam <name>`. Read a name and a number (1 = English, otherwise Tamil), choose the object and print the greeting.", "Choosing an implementation at run time",
     ["`Greeter g;` then assign inside an `if / else`.", "Call `g.greet(name)` once."],
     "import java.util.*;\n\ninterface Greeter {\n    String greet(String name);\n}\n\nclass English implements Greeter {\n    public String greet(String name) {\n        return \"Hello \" + name;\n    }\n}\n\nclass Tamil implements Greeter {\n    public String greet(String name) {\n        return \"Vanakkam \" + name;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        String name = sc.next();\n        int k = sc.nextInt();\n        Greeter g;\n        if (k == 1) {\n            g = new English();\n        } else {\n            g = new Tamil();\n        }\n        System.out.println(g.greet(name));\n    }\n}", "Asha 2"),
    ("`interface Payable { int amount(); }`. `Salary(base)` returns the base; `Bonus(base)` returns `base / 10`. Put one of each in a `Payable[]` and print the **total** in a loop.", "Interface array and a total",
     ["`total += p.amount();`", "Both classes take the same base through their constructor."],
     "import java.util.*;\n\ninterface Payable {\n    int amount();\n}\n\nclass Salary implements Payable {\n    int base;\n\n    Salary(int base) {\n        this.base = base;\n    }\n\n    public int amount() {\n        return base;\n    }\n}\n\nclass Bonus implements Payable {\n    int base;\n\n    Bonus(int base) {\n        this.base = base;\n    }\n\n    public int amount() {\n        return base / 10;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int b = sc.nextInt();\n        Payable[] list = { new Salary(b), new Bonus(b) };\n        int total = 0;\n        for (Payable p : list) {\n            total += p.amount();\n        }\n        System.out.println(total);\n    }\n}", "30000"),
    ("`interface Stack2 { void push(int x); int pop(); }`. `ArrayStack` implements it with an `int[10]` and a `top` index. Push 5, 8, 2 and print the three pops.", "Interface for a data structure",
     ["`data[top++] = x;` to push and `return data[--top];` to pop.", "Pops come out in reverse order."],
     "interface Stack2 {\n    void push(int x);\n\n    int pop();\n}\n\nclass ArrayStack implements Stack2 {\n    int[] data = new int[10];\n    int top = 0;\n\n    public void push(int x) {\n        data[top++] = x;\n    }\n\n    public int pop() {\n        return data[--top];\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Stack2 s = new ArrayStack();\n        s.push(5);\n        s.push(8);\n        s.push(2);\n        System.out.println(s.pop());\n        System.out.println(s.pop());\n        System.out.println(s.pop());\n    }\n}", None),
  ]),
  kc("iface"),
]))

# ------------------------------------------------------------------ 2 multiple inheritance via interfaces
S.append(section("multi", 3, "Multiple inheritance via interfaces", "A class may extend <b>only one class</b>, but it can <b>implement many interfaces</b>. An interface may also <b>extend several interfaces</b>. This is Java's safe form of multiple inheritance: you gain many abilities and nothing can clash, because interfaces carry <b>no state</b> and (normally) no code.", [
  defs([("Multiple inheritance", "Getting members from more than one parent. Not allowed with classes; allowed with <b>interfaces</b>."),
        ("implements A, B", "A class listing several interfaces: it must provide the methods of <b>all</b> of them."),
        ("interface C extends A, B", "An interface combining several others. A class implementing C must implement everything from A, B and C."),
        ("extends first, then implements", "<code>class Phone extends Device implements Camera, Player</code>: the one parent class comes first."),
        ("Interface-typed view", "A reference of type <code>Camera</code> sees <b>only</b> Camera's methods, even when the object has more.")]),
  real("a person with many roles", "One person can be a <b>student</b>, a <b>cricketer</b> and a <b>singer</b> at the same time. Each role is a <b>set of things they can do</b>. When you meet them in the nets you treat them as a cricketer and ignore the rest. That is one object seen through <b>several interfaces</b>."),
  syntax(P('''
interface Camera { void shoot(); }
interface Player { void play(); }

class Phone implements Camera, Player {   // two contracts
    public void shoot() { ... }
    public void play()  { ... }
}

interface Smart extends Camera, Player { }   // interface extends interfaces

class Device { void charge() { ... } }
class Tablet extends Device implements Camera, Player { ... }   // one class + interfaces
''')),
  demo("multi", "One object, several interfaces: see what each reference is allowed to call"),
  jprog("A complete program: one object, two abilities", P('''
interface Swimmer {
    void swim();
}

interface Flyer {
    void fly();
}

class Duck implements Swimmer, Flyer {
    public void swim() {
        System.out.println("Duck swims");
    }

    public void fly() {
        System.out.println("Duck flies");
    }
}

public class Main {
    static void race(Swimmer s) {
        s.swim();
    }

    static void show(Flyer f) {
        f.fly();
    }

    public static void main(String[] args) {
        Duck d = new Duck();
        race(d);
        show(d);
    }
}'''), [("1–7", "Two <b>independent</b> abilities."), ("9", "One class signs <b>both</b> contracts, separated by a comma."), ("10–16", "It must write both methods, both <code>public</code>."), ("20–26", "<code>race</code> accepts anything that can swim; <code>show</code> accepts anything that can fly. The same <code>Duck</code> qualifies for both."), ("30–31", "The same object <code>d</code> is passed to both methods.")]),
  jprog("Interfaces extending interfaces, and a class plus interfaces", P('''
interface Readable {
    void read();
}

interface Writable {
    void write();
}

interface Editable extends Readable, Writable {
    void undo();
}

class Base {
    void log() {
        System.out.println("log");
    }
}

class Doc extends Base implements Editable {
    public void read() {
        System.out.println("read");
    }

    public void write() {
        System.out.println("write");
    }

    public void undo() {
        System.out.println("undo");
    }
}

public class Main {
    public static void main(String[] args) {
        Doc d = new Doc();
        d.log();
        d.read();
        d.write();
        d.undo();
        Readable r = d;
        r.read();
    }
}'''), [("9–11", "<code>Editable extends Readable, Writable</code>: an interface can have <b>several parents</b> and adds its own method."), ("19", "<code>extends Base</code> first (the one parent class), then <code>implements Editable</code> (which brings read, write and undo)."), ("20–30", "The class must implement <b>all three</b> methods from the interface family."), ("40–41", "Seen as a <code>Readable</code>, the object offers only <code>read()</code>.")]),
  jpredict("What is the output?", P('''
interface A {
    void a();
}
interface B {
    void b();
}
class C implements A, B {
    public void a() {
        System.out.print("a ");
    }
    public void b() {
        System.out.print("b ");
    }
}
public class Main {
    public static void main(String[] args) {
        C c = new C();
        A x = c;
        B y = c;
        y.b();
        x.a();
        c.b();
    }
}'''), ["b a b ", "a b b ", "b a ", "Compile error"], 0, "One object, three references. <code>y.b()</code> prints <code>b</code>, <code>x.a()</code> prints <code>a</code>, <code>c.b()</code> prints <code>b</code> again."),
  jpredict("What is the output?", P('''
interface Walk {
    default String move() {
        return "walk";
    }
}
interface Swim {
    String tag();
}
class Frog implements Walk, Swim {
    public String tag() {
        return "frog";
    }
}
public class Main {
    public static void main(String[] args) {
        Frog f = new Frog();
        System.out.println(f.tag() + " " + f.move());
    }
}'''), ["frog walk", "walk frog", "frog null", "Compile error"], 0, "<code>tag()</code> is implemented by Frog. <code>move()</code> is a <b>default</b> method of <code>Walk</code>, inherited without any code in Frog."),
  mistakes([
    ["<code>class Phone extends Camera, Player</code> (classes)", "<i>'{' expected</i>: only one <code>extends</code> parent is allowed", "Use interfaces: <code>class Phone implements Camera, Player</code>"],
    ["<code>class Tablet implements Device extends Base</code>", "The order is wrong", "Always <code>extends</code> first: <code>class Tablet extends Base implements Device</code>"],
    ["Calling a method of the other interface through a narrower reference: <code>Camera c = p; c.play();</code>", "<i>cannot find symbol: method play(), location: variable c of type Camera</i>", "Use a reference that knows the method (<code>Player</code> or <code>Phone</code>), or cast"],
    ["Forgetting one method when implementing two interfaces", "<i>is not abstract and does not override abstract method</i>", "The class must provide <b>every</b> method of <b>every</b> interface"],
    ["<code>interface Smart implements Camera, Player</code>", "An interface does not implement anything", "An interface <b>extends</b> other interfaces"],
  ]),
  ladder([
    ("`interface Printable { void print(); }` and `interface Scannable { void scan(); }`. `Machine` implements both (`Printing`, `Scanning`). Create one Machine and call both methods through the interface types.", "One class, two interfaces",
     ["Write `Printable p = m;` and `Scannable s = m;`.", "Both methods must be `public`."],
     "interface Printable {\n    void print();\n}\n\ninterface Scannable {\n    void scan();\n}\n\nclass Machine implements Printable, Scannable {\n    public void print() {\n        System.out.println(\"Printing\");\n    }\n\n    public void scan() {\n        System.out.println(\"Scanning\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Machine m = new Machine();\n        Printable p = m;\n        Scannable s = m;\n        p.print();\n        s.scan();\n    }\n}", None),
    ("`class Animal` has `void eat()` printing `Eating`. `interface Runner { void run(); }`. `Dog extends Animal implements Runner`, run prints `Dog runs`. Call `eat()` and `run()` on a Dog.", "extends plus implements",
     ["`extends` comes before `implements`.", "`eat()` is inherited; `run()` is implemented."],
     "class Animal {\n    void eat() {\n        System.out.println(\"Eating\");\n    }\n}\n\ninterface Runner {\n    void run();\n}\n\nclass Dog extends Animal implements Runner {\n    public void run() {\n        System.out.println(\"Dog runs\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Dog d = new Dog();\n        d.eat();\n        d.run();\n    }\n}", None),
    ("`interface Reader { String read(); }`, `interface Writer { void write(String s); }`, `interface Storage extends Reader, Writer { }`. `Memory` implements Storage and keeps one String. Write `hello` then read it back and print it.", "Interface extending two interfaces",
     ["`Memory implements Storage` must implement `read` and `write`.", "Keep the text in a field."],
     "interface Reader {\n    String read();\n}\n\ninterface Writer {\n    void write(String s);\n}\n\ninterface Storage extends Reader, Writer {\n}\n\nclass Memory implements Storage {\n    String data = \"\";\n\n    public String read() {\n        return data;\n    }\n\n    public void write(String s) {\n        data = s;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Storage m = new Memory();\n        m.write(\"hello\");\n        System.out.println(m.read());\n    }\n}", None),
    ("Read `n`. `interface Even { boolean isEven(int x); }` and `interface Prime { boolean isPrime(int x); }`. `NumberTool` implements both. Print `n` followed by `even` or `odd`, then `prime` or `not prime`, on one line separated by spaces.", "Two checks in one class",
     ["Prime test: `x > 1` and no divisor from 2 up to `x - 1`.", "Build the line with `System.out.println(n + \" \" + ... )`."],
     "import java.util.*;\n\ninterface Even {\n    boolean isEven(int x);\n}\n\ninterface Prime {\n    boolean isPrime(int x);\n}\n\nclass NumberTool implements Even, Prime {\n    public boolean isEven(int x) {\n        return x % 2 == 0;\n    }\n\n    public boolean isPrime(int x) {\n        if (x < 2) {\n            return false;\n        }\n        for (int i = 2; i < x; i++) {\n            if (x % i == 0) {\n                return false;\n            }\n        }\n        return true;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        NumberTool t = new NumberTool();\n        System.out.println(n + \" \" + (t.isEven(n) ? \"even\" : \"odd\") + \" \" + (t.isPrime(n) ? \"prime\" : \"not prime\"));\n    }\n}", "7"),
  ]),
  kc("multi"),
]))

# ------------------------------------------------------------------ 3 default and static
S.append(section("defstat", 4, "default and static methods", "Since Java 8 an interface can contain <b>methods with a body</b>. A <code>default</code> method is <b>inherited</b> by every implementing class (which may override it). A <code>static</code> method belongs to the <b>interface itself</b> and is called with the interface name.", [
  defs([("default method", "A method with a body, marked <code>default</code>. Implementing classes inherit it, and may <b>override</b> it (the override must be <code>public</code>)."),
        ("static method", "A method with a body, marked <code>static</code>, called as <code>InterfaceName.method()</code>. It is <b>not inherited</b> by implementing classes."),
        ("Why default?", "To <b>add</b> a method to an old interface without breaking every class that already implements it."),
        ("Conflict rule", "If a class inherits two defaults with the same signature from two interfaces, it <b>must override</b> the method itself."),
        ("Interface.super.method()", "Inside the overriding method, calls one specific interface's default.")]),
  real("a phone's factory settings", "A phone ships with <b>default</b> settings (ringtone, brightness): you use them as they are, or <b>change</b> them. The manufacturer's <b>helper tools</b> (reset, update) belong to the company, not to your phone: those are the <b>static</b> methods, called on the maker, not on your device."),
  syntax(P('''
interface Vehicle {
    int wheels();                      // abstract: must implement

    default void describe() {          // default: inherited, may be overridden
        System.out.println("I have " + wheels() + " wheels");
    }

    static void rules() {              // static: call on the interface
        System.out.println("Drive safe");
    }
}

new Bike().describe();                 // uses the default
Vehicle.rules();                       // interface name, not an object
''')),
  table(["Kind", "Body?", "Inherited by classes?", "Called with", "Can be overridden?"], [
    ["abstract (plain)", "No", "Must be implemented", "an object", "Must be implemented"],
    ["<code>default</code>", "Yes", "<b>Yes</b>", "an object", "Yes (public)"],
    ["<code>static</code>", "Yes", "<b>No</b>", "<code>InterfaceName.m()</code>", "No"],
  ]),
  demo("defstat", "default and static: see inheriting, overriding, a static call, and the clash of two defaults"),
  jprog("A complete program: a default method that most classes keep", P('''
interface Logger {
    void log(String msg);

    default void warn(String msg) {
        log("WARN: " + msg);
    }
}

class ConsoleLogger implements Logger {
    public void log(String msg) {
        System.out.println(msg);
    }
}

class UpperLogger implements Logger {
    public void log(String msg) {
        System.out.println(msg.toUpperCase());
    }

    public void warn(String msg) {
        System.out.println("!!! " + msg);
    }
}

public class Main {
    public static void main(String[] args) {
        Logger a = new ConsoleLogger();
        Logger b = new UpperLogger();
        a.warn("disk full");
        b.log("hello");
        b.warn("disk full");
    }
}'''), [("4–6", "<code>warn</code> is a <b>default</b>: it already has code, written in terms of the abstract <code>log</code>."), ("9–13", "<code>ConsoleLogger</code> writes only <code>log</code> and <b>inherits</b> <code>warn</code> for free."), ("20–22", "<code>UpperLogger</code> <b>overrides</b> the default with its own <code>warn</code>."), ("29", "Inherited default: it calls <code>log</code>, so the message is printed as <code>WARN: disk full</code>."), ("31", "The overridden version prints <code>!!! disk full</code>.")]),
  jprog("A static method on the interface, and a default with a conflict fixed", P('''
interface Camera {
    default void start() {
        System.out.println("Camera on");
    }

    static String brand() {
        return "LensCo";
    }
}

interface Player {
    default void start() {
        System.out.println("Player on");
    }
}

class Phone implements Camera, Player {
    public void start() {
        Camera.super.start();
        Player.super.start();
    }
}

public class Main {
    public static void main(String[] args) {
        new Phone().start();
        System.out.println(Camera.brand());
    }
}'''), [("2–4, 12–14", "Both interfaces give <code>start()</code> a default body."), ("6–8", "<code>static</code> method: it lives on the interface, so it is called as <code>Camera.brand()</code>."), ("17–22", "<b>Conflict</b>: <code>Phone</code> inherits two defaults with the same signature, so it <b>must override</b> <code>start()</code> itself. <code>Camera.super.start()</code> picks one interface's version."), ("26–27", "Phone's own method runs both defaults; the static method is called on the interface name.")]),
  jpredict("What is the output?", P('''
interface Hello {
    default String say() {
        return "default";
    }
}
class A implements Hello {
}
class B implements Hello {
    public String say() {
        return "custom";
    }
}
public class Main {
    public static void main(String[] args) {
        Hello x = new A();
        Hello y = new B();
        System.out.println(x.say() + " " + y.say());
    }
}'''), ["default custom", "custom custom", "default default", "Compile error"], 0, "<code>A</code> does not override, so it <b>inherits the default</b>. <code>B</code> overrides, so <b>its</b> version runs."),
  jpredict("What is the output?", P('''
interface Util {
    static int twice(int x) {
        return x * 2;
    }

    default int quad(int x) {
        return Util.twice(Util.twice(x));
    }
}
class Impl implements Util {
}
public class Main {
    public static void main(String[] args) {
        Impl i = new Impl();
        System.out.println(i.quad(3) + " " + Util.twice(5));
    }
}'''), ["12 10", "6 10", "12 5", "Compile error"], 0, "<code>quad</code> is an inherited default: <code>twice(twice(3))</code> = 12. The static <code>twice</code> is called through the interface name: 10."),
  mistakes([
    ["<code>b.rules();</code> or <code>Bike.rules();</code> for a static interface method", "<i>cannot find symbol</i> / <i>illegal static interface method call</i>: static interface methods are <b>not inherited</b>", "Call it on the interface: <code>Vehicle.rules();</code>"],
    ["Overriding a default without <code>public</code>", "<i>attempting to assign weaker access privileges; was public</i>", "Always write <code>public</code> when overriding"],
    ["Two interfaces with the same default and no override in the class", "<i>class Phone inherits unrelated defaults for start() from types Camera and Player</i>", "Override the method in the class; use <code>Camera.super.start()</code> to reuse one"],
    ["Writing <code>default</code> in a class", "<code>default</code> is not a method modifier for classes (<i>illegal start of type</i>)", "Only interfaces use <code>default</code> methods; classes just write normal methods"],
    ["Using default methods to hold state", "An interface has no instance fields", "If you need fields, use an abstract class"],
  ]),
  ladder([
    ("`interface Animal { String name(); default void intro() { System.out.println(\"I am \" + name()); } }`. `Dog` returns `Dog`; `Cat` returns `Cat` and overrides `intro()` to print `Meow, I am Cat`. Call `intro()` on each.", "Default and an override",
     ["`Dog` writes only `name()`.", "The override must be `public`."],
     "interface Animal {\n    String name();\n\n    default void intro() {\n        System.out.println(\"I am \" + name());\n    }\n}\n\nclass Dog implements Animal {\n    public String name() {\n        return \"Dog\";\n    }\n}\n\nclass Cat implements Animal {\n    public String name() {\n        return \"Cat\";\n    }\n\n    public void intro() {\n        System.out.println(\"Meow, I am \" + name());\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        new Dog().intro();\n        new Cat().intro();\n    }\n}", None),
    ("`interface MathOps { static int square(int x) { return x * x; } static int cube(int x) { return x * x * x; } }`. Read `n` and print its square and cube using the interface name.", "Static interface methods",
     ["No class is needed.", "`MathOps.square(n)`"],
     "import java.util.*;\n\ninterface MathOps {\n    static int square(int x) {\n        return x * x;\n    }\n\n    static int cube(int x) {\n        return x * x * x;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        System.out.println(MathOps.square(n));\n        System.out.println(MathOps.cube(n));\n    }\n}", "4"),
    ("`interface Greet` and `interface Welcome` both have `default String text()` (`Hi` and `Welcome`). `Guest implements Greet, Welcome` must override `text()` and return the two joined with a space (use `Greet.super.text()` and `Welcome.super.text()`). Print it.", "Resolving a default conflict",
     ["The class overrides `text()` and builds the result from both.", "`return Greet.super.text() + \" \" + Welcome.super.text();`"],
     "interface Greet {\n    default String text() {\n        return \"Hi\";\n    }\n}\n\ninterface Welcome {\n    default String text() {\n        return \"Welcome\";\n    }\n}\n\nclass Guest implements Greet, Welcome {\n    public String text() {\n        return Greet.super.text() + \" \" + Welcome.super.text();\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        System.out.println(new Guest().text());\n    }\n}", None),
    ("An old interface `Shape` has `double area()`. Add a `default String describe()` that returns `\"Area is \" + area()` **without touching** the two existing classes `Sq(side)` and `Rc(l, w)`. Print `describe()` for both.", "Adding a default to an existing interface",
     ["Only the interface changes.", "Existing classes still compile and now have `describe()`."],
     "interface Shape {\n    double area();\n\n    default String describe() {\n        return \"Area is \" + area();\n    }\n}\n\nclass Sq implements Shape {\n    double side = 3;\n\n    public double area() {\n        return side * side;\n    }\n}\n\nclass Rc implements Shape {\n    double l = 2, w = 5;\n\n    public double area() {\n        return l * w;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        System.out.println(new Sq().describe());\n        System.out.println(new Rc().describe());\n    }\n}", None),
  ]),
  kc("defstat"),
]))

# ------------------------------------------------------------------ 4 abstract class vs interface
S.append(section("vs", 5, "Abstract class vs interface", "Both let you write code against a <b>general type</b> and plug in different classes. They differ in <b>what they may contain</b> and <b>how many</b> a class can use. Choosing the right one is a design skill that comes up in every interview.", [
  defs([("Abstract class", "A <b>partly built parent</b>: fields, constructors, normal and abstract methods. A class can extend <b>only one</b>. Models <b>\"is-a\"</b> with shared state."),
        ("Interface", "A <b>contract</b>: abstract methods, default and static methods, constants. A class can implement <b>many</b>. Models <b>\"can-do\"</b> abilities."),
        ("Rule of thumb", "Shared <b>state and code</b> in a family: abstract class. A <b>capability</b> that unrelated classes can share: interface."),
        ("Both together", "A class may <code>extends</code> one abstract class <b>and</b> <code>implements</code> several interfaces.")]),
  real("a job and a skill", "<b>Employee</b> is a job family: everyone has a name, an ID and a joining form (state and code), so it is an <b>abstract class</b>. <b>Can drive</b>, <b>can speak French</b> are skills that any employee, or even a robot, might have: <b>interfaces</b>."),
  table(["Feature", "Abstract class", "Interface"], [
    ["Keyword to use it", "<code>extends</code>", "<code>implements</code>"],
    ["How many can a class use?", "<b>One</b>", "<b>Many</b>"],
    ["Instance fields (state)", "<b>Yes</b>", "No (only constants)"],
    ["Constructors", "<b>Yes</b>", "No"],
    ["Abstract methods", "Yes", "Yes (by default)"],
    ["Methods with a body", "Any access level", "<code>default</code> and <code>static</code> only"],
    ["Access of methods", "Any", "<code>public</code>"],
    ["Create objects with <code>new</code>?", "No", "No"],
    ["Models", "<b>is-a</b> family, shared state", "<b>can-do</b> ability, a contract"],
  ]),
  demo("vs", "Ask the three questions for each situation and see which one fits"),
  jprog("A complete program: an abstract class and an interface together", P('''
interface Payable {
    int pay();
}

abstract class Employee implements Payable {
    String name;

    Employee(String name) {
        this.name = name;
    }

    void show() {
        System.out.println(name + " gets " + pay());
    }
}

class Fixed extends Employee {
    Fixed(String name) {
        super(name);
    }

    public int pay() {
        return 30000;
    }
}

class Hourly extends Employee {
    int hours;

    Hourly(String name, int hours) {
        super(name);
        this.hours = hours;
    }

    public int pay() {
        return hours * 200;
    }
}

public class Main {
    public static void main(String[] args) {
        Employee[] list = { new Fixed("Asha"), new Hourly("Ravi", 120) };
        for (Employee e : list) {
            e.show();
        }
        Payable p = list[1];
        System.out.println(p.pay());
    }
}'''), [("1–3", "The <b>ability</b>: anything that can be paid."), ("5–15", "The <b>family</b>: shared field, constructor and <code>show()</code>. It implements the interface but leaves <code>pay()</code> abstract for its children."), ("17–25", "<code>Fixed</code> is concrete: it implements <code>pay()</code> (which must be <code>public</code>)."), ("27–38", "<code>Hourly</code> uses the <b>shared constructor</b> and has its own field."), ("42", "The array of the <b>abstract class</b> type calls the shared <code>show()</code>."), ("46–47", "The same object can also be seen as the <b>interface</b> type <code>Payable</code>.")]),
  jpredict("What is the output?", P('''
interface Flyable {
    default String move() {
        return "fly";
    }
}
abstract class Animal {
    String move() {
        return "walk";
    }
}
class Bat extends Animal implements Flyable {
    public String move() {
        return "flap";
    }
}
public class Main {
    public static void main(String[] args) {
        Animal a = new Bat();
        Flyable f = new Bat();
        System.out.println(a.move() + " " + f.move());
    }
}'''), ["flap flap", "walk fly", "flap fly", "Compile error"], 0, "<code>Bat</code> overrides <code>move()</code> for <b>both</b> the class and the interface, and the real object always decides: both references give <code>flap</code>."),
  jpredict("What is the output?", P('''
abstract class Base {
    int v = 1;
    abstract int calc();
}
interface Extra {
    int BONUS = 10;
    int more();
}
class Impl extends Base implements Extra {
    int calc() {
        return v + BONUS;
    }

    public int more() {
        return calc() * 2;
    }
}
public class Main {
    public static void main(String[] args) {
        Impl i = new Impl();
        System.out.println(i.calc() + " " + i.more());
    }
}'''), ["11 22", "10 20", "1 2", "Compile error"], 0, "The field <code>v</code> comes from the abstract class (state), <code>BONUS</code> from the interface (constant): <code>calc()</code> = 11, <code>more()</code> = 22."),
  mistakes([
    ["Using an interface when you need a field that changes", "An interface has no instance fields, only constants", "Use an abstract class for shared state"],
    ["Using an abstract class for an ability that unrelated classes need", "A class can extend only <b>one</b> parent, so you block other designs", "Use an interface for abilities"],
    ["Forgetting that a class can <b>extend one and implement many</b>", "Thinking you must pick only one", "<code>class A extends Base implements X, Y</code> is common"],
    ["Declaring the interface method implementation without <code>public</code>", "<i>attempting to assign weaker access privileges</i>", "Implementations of interface methods are always <code>public</code>"],
    ["Answering \"abstract class has abstract methods, interface does not\"", "Wrong: both can have abstract methods (an interface's are abstract by default)", "The real differences: state, constructors, one-vs-many, default/static"],
  ]),
  ladder([
    ("Design for a school: `interface Gradable { int marks(); }` and `abstract class Person { String name; Person(String n) }`. `Student extends Person implements Gradable` has marks 82. Print `name + \" \" + marks()` through a `Student` variable.", "Abstract class plus interface",
     ["`extends` first, then `implements`.", "Pass the name up with `super(n)`."],
     "interface Gradable {\n    int marks();\n}\n\nabstract class Person {\n    String name;\n\n    Person(String n) {\n        name = n;\n    }\n}\n\nclass Student extends Person implements Gradable {\n    Student(String n) {\n        super(n);\n    }\n\n    public int marks() {\n        return 82;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Student s = new Student(\"Asha\");\n        System.out.println(s.name + \" \" + s.marks());\n    }\n}", None),
    ("`interface Drawable { void draw(); }`. `abstract class Shape implements Drawable { String color; Shape(String c) }`. `Circle` draws `Circle in <color>`, `Box` draws `Box in <color>`. Store both in a `Drawable[]` and draw them.", "Interface array of abstract-class children",
     ["`Shape` does not implement `draw()`: its children do.", "Use `Drawable[]` for the array type."],
     "interface Drawable {\n    void draw();\n}\n\nabstract class Shape implements Drawable {\n    String color;\n\n    Shape(String c) {\n        color = c;\n    }\n}\n\nclass Circle extends Shape {\n    Circle(String c) {\n        super(c);\n    }\n\n    public void draw() {\n        System.out.println(\"Circle in \" + color);\n    }\n}\n\nclass Box extends Shape {\n    Box(String c) {\n        super(c);\n    }\n\n    public void draw() {\n        System.out.println(\"Box in \" + color);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Drawable[] d = { new Circle(\"red\"), new Box(\"blue\") };\n        for (Drawable x : d) {\n            x.draw();\n        }\n    }\n}", None),
    ("Choose and write: a `Bird` and a `Drone` must both be able to `fly()` and they have no common parent. Create the right type, make both classes use it and call `fly()` through an array.", "Choosing the right tool",
     ["Unrelated classes sharing an ability: an interface.", "`Flyable[] f = { new Bird(), new Drone() };`"],
     "interface Flyable {\n    void fly();\n}\n\nclass Bird implements Flyable {\n    public void fly() {\n        System.out.println(\"Bird flaps\");\n    }\n}\n\nclass Drone implements Flyable {\n    public void fly() {\n        System.out.println(\"Drone spins\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Flyable[] f = { new Bird(), new Drone() };\n        for (Flyable x : f) {\n            x.fly();\n        }\n    }\n}", None),
    ("Read `n`. `abstract class Counter` has an `int count` set to `n` by its constructor and a method `int remaining()`. `interface Resettable { void reset(); }`. `Timer extends Counter implements Resettable`; `reset()` sets `count` to 0. Create a Timer with `n`, print `remaining()`, call `reset()` and print `remaining()` again.", "State in the class, ability in the interface",
     ["`remaining()` returns `count`.", "The state lives in the abstract class; reset is the interface ability."],
     "import java.util.*;\n\nabstract class Counter {\n    int count;\n\n    Counter(int n) {\n        count = n;\n    }\n\n    int remaining() {\n        return count;\n    }\n}\n\ninterface Resettable {\n    void reset();\n}\n\nclass Timer extends Counter implements Resettable {\n    Timer(int n) {\n        super(n);\n    }\n\n    public void reset() {\n        count = 0;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        Timer t = new Timer(sc.nextInt());\n        System.out.println(t.remaining());\n        t.reset();\n        System.out.println(t.remaining());\n    }\n}", "25"),
  ]),
  kc("vs"),
]))

S.append(section("assess", 6, "Daily assessment practice", "Two complete programs that mix today's ideas, in the style of the daily assessment. Try each on paper or in the IDE <b>before</b> opening the solution. Remember: the cumulative Java assessment on Thursday has 20 MCQs and 4 coding problems.", [
  '<div class="callout ok rv"><b>Checklist for each program</b>1) Is there shared state or a constructor? (abstract class) 2) Is it an ability for many unrelated classes? (interface) 3) Did I write <code>public</code> on every interface method? 4) Is the variable of the parent or interface type? 5) Does the output format match the sample exactly?</div>',
  ladder([
    ("Read a mode (`1` = Car, `2` = Bike) and an amount `km`. `interface Vehicle { int cost(int km); }`. `Car` charges `km * 10`, `Bike` charges `km * 3`. Create the object from the mode in a `Vehicle` variable and print the cost.", "Daily assessment 1: interface and a run-time choice",
     ["Declare `Vehicle v;` then assign in an `if / else`.", "Implementations must be `public`."],
     "import java.util.*;\n\ninterface Vehicle {\n    int cost(int km);\n}\n\nclass Car implements Vehicle {\n    public int cost(int km) {\n        return km * 10;\n    }\n}\n\nclass Bike implements Vehicle {\n    public int cost(int km) {\n        return km * 3;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int mode = sc.nextInt();\n        int km = sc.nextInt();\n        Vehicle v;\n        if (mode == 1) {\n            v = new Car();\n        } else {\n            v = new Bike();\n        }\n        System.out.println(v.cost(km));\n    }\n}", "2 50"),
    ("`abstract class Account` stores `balance` (constructor) and has `abstract int fee()` and `int net()` returning `balance - fee()`. `Savings` has a fee of 0, `Current` has a fee of `balance / 100`. Read a balance and print the net amount of both kinds.", "Daily assessment 2: abstract class with a template method",
     ["`net()` is written once in the abstract class.", "Each child passes the balance up with `super(balance)`."],
     "import java.util.*;\n\nabstract class Account {\n    int balance;\n\n    Account(int balance) {\n        this.balance = balance;\n    }\n\n    abstract int fee();\n\n    int net() {\n        return balance - fee();\n    }\n}\n\nclass Savings extends Account {\n    Savings(int b) {\n        super(b);\n    }\n\n    int fee() {\n        return 0;\n    }\n}\n\nclass Current extends Account {\n    Current(int b) {\n        super(b);\n    }\n\n    int fee() {\n        return balance / 100;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int b = sc.nextInt();\n        Account[] list = { new Savings(b), new Current(b) };\n        for (Account a : list) {\n            System.out.println(a.net());\n        }\n    }\n}", "5000"),
  ]),
]))

HERO = '''<div class="hero rv">
  <div class="tag">Day 13 · Afternoon · 1:15 PM – 4:30 PM · OOP in Java</div>
  <h1>Interface: <span class="g">implements, default &amp; static, abstract vs interface</span></h1>
  <p>An <b>interface</b> is a pure contract: what a class <b>can do</b>, with no state. You learn <b>interface and implements</b>, <b>multiple inheritance</b> through interfaces, <b>default</b> and <b>static</b> methods, and how to choose between an <b>abstract class</b> and an <b>interface</b>. Every topic has a step-by-step visualizer, a problem ladder and a knowledge check, and the day ends with two daily-assessment programs. Every program has been run on real Java.</p>
  <div class="chips"><span class="chip">interface</span><span class="chip">implements</span><span class="chip">public abstract</span><span class="chip">multiple interfaces</span><span class="chip">interface extends interface</span><span class="chip">default</span><span class="chip">static</span><span class="chip">Interface.super</span><span class="chip">abstract class vs interface</span></div>
</div>
'''
MAIN = HERO + "\n".join(S)
TOC = [("plan", "Learning planner"), ("iface", "interface and implements"), ("multi", "Multiple inheritance via interfaces"), ("defstat", "default and static methods"), ("vs", "Abstract class vs interface"), ("assess", "Daily assessment practice")]
