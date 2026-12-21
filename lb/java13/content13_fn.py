import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "java8"))
from h8 import *
S = []

S.append(section("plan", 1, "Learning planner", "Until now one class stood alone. Today you connect classes into a <b>family</b>: a child class <b>inherits</b> everything its parent has, and adds more. Inheritance is the biggest way Java <b>reuses code</b>. Four topics: <code>extends</code> and the kinds of inheritance, the <code>super</code> keyword, the order in which constructors run, and why a class cannot have two parents. Tick a topic when you finish its check.", [
  '<div class="stage rv" data-planner></div>',
  '<div class="grid2 rv"><div class="callout"><b>Why inheritance?</b>A <code>Dog</code>, a <code>Cat</code> and a <code>Cow</code> all have a name and can eat. Instead of writing <code>name</code> and <code>eat()</code> three times, write them once in <code>Animal</code> and let the others <b>extend</b> it. Fix a bug once, and every child gets the fix.</div>'
  '<div class="callout ok"><b>Is-a test</b>Use <code>extends</code> only when you can say <b>"X is a Y"</b>: a Dog is an Animal, a Manager is an Employee. If you can only say "X has a Y" (a Car has an Engine), use a <b>field</b>, not <code>extends</code>.</div></div>',
]))

# ------------------------------------------------------------------ 1 extends
S.append(section("inherit", 2, "Inheritance: extends and its kinds", "<b>Inheritance</b> lets a new class (the <b>child</b>) take over the fields and methods of an existing class (the <b>parent</b>) and add its own. The keyword is <code>extends</code>.", [
  defs([("Inheritance", "A class acquiring the fields and methods of another class. It models an <b>is-a</b> relationship."),
        ("Superclass (parent, base)", "The class being inherited from: <code>Animal</code> in <code>class Dog extends Animal</code>."),
        ("Subclass (child, derived)", "The class that inherits: <code>Dog</code>. It gets the parent's members and may add new ones."),
        ("extends", "The keyword that creates the link: <code>class Child extends Parent</code>."),
        ("Reuse", "Code written once in the parent works for every child. This is the main benefit."),
        ("Object", "The class at the very top: every class without an <code>extends</code> silently extends <code>java.lang.Object</code>.")]),
  real("a family", "A child inherits the family name and the house rules from the parents without anyone writing them again. The child then adds their own things: a hobby, a skill. A <b>Puppy</b> inherits from <b>Dog</b>, which inherits from <b>Animal</b>, just like a grandchild has traits from both parents and grandparents."),
  syntax("class Parent {\n    // fields and methods shared by all children\n}\n\nclass Child extends Parent {\n    // inherits everything accessible from Parent\n    // plus its own new fields and methods\n}\n\nChild c = new Child();\nc.parentMethod();   // allowed: inherited\nc.childMethod();    // its own"),
  table(["Kind", "Shape", "Allowed with classes?"], [
    ["Single", "<code>B extends A</code>", "Yes"],
    ["Multilevel", "<code>C extends B</code>, <code>B extends A</code> (a chain)", "Yes"],
    ["Hierarchical", "<code>B extends A</code> and <code>C extends A</code> (one parent, many children)", "Yes"],
    ["Multiple", "<code>C extends A, B</code> (two parents)", "<b>No</b>: see the last topic"],
  ]),
  demo("inherit", "extends in action: choose the kind of hierarchy and watch the method lookup go up the chain"),
  jprog("A complete program: Employee and Manager", '''
class Employee {
    String name;
    int salary;

    void show() {
        System.out.println(name + " earns " + salary);
    }
}

class Manager extends Employee {
    int bonus;

    void showBonus() {
        System.out.println(name + " bonus " + bonus);
    }
}

public class Main {
    public static void main(String[] args) {
        Manager m = new Manager();
        m.name = "Meena";
        m.salary = 50000;
        m.bonus = 8000;
        m.show();
        m.showBonus();
        Employee e = new Employee();
        e.name = "Ravi";
        e.salary = 30000;
        e.show();
    }
}''', [("1–8", "The <b>parent</b>: fields and a method that every employee needs."), ("10–16", "<code>Manager extends Employee</code>: it gets <code>name</code>, <code>salary</code> and <code>show()</code> automatically and adds <code>bonus</code> and <code>showBonus()</code>."), ("21–22", "<code>name</code> and <code>salary</code> were never declared in Manager: they are <b>inherited</b>."), ("24", "<code>show()</code> is an inherited method, called on a Manager."), ("26–29", "A plain <code>Employee</code> has no <code>bonus</code>: inheritance only flows <b>downwards</b>, from parent to child.")]),
  '<div class="grid2 rv"><div class="callout warn"><b>What is NOT visible to the child?</b><br><code>private</code> members are inherited by the object but the child\'s code <b>cannot name them</b>. Use a getter, or declare the field <code>protected</code> (visible to children and to the same package). Constructors are <b>never</b> inherited: each class writes its own.</div>'
  '<div class="callout"><b>Everything is an Object</b><br>If a class has no <code>extends</code>, Java makes it extend <code>Object</code>. That is why every object already has methods like <code>toString()</code> and <code>equals()</code>, even if you never wrote them.</div></div>',
  jprog("private, protected and a getter", '''
class Person {
    private String name;
    protected int age;

    void setName(String n) {
        name = n;
    }

    String getName() {
        return name;
    }
}

class Student extends Person {
    void intro() {
        // System.out.println(name);   // error: name has private access in Person
        System.out.println(getName() + " is " + age);
    }
}

public class Main {
    public static void main(String[] args) {
        Student s = new Student();
        s.setName("Asha");
        s.age = 19;
        s.intro();
    }
}''', [("2", "<code>private</code>: only the code inside <code>Person</code> can use <code>name</code>, even for a child."), ("3", "<code>protected</code>: the child (and the same package) can use <code>age</code> directly."), ("16", "Naming <code>name</code> here would not compile: <i>name has private access in Person</i>."), ("17", "The child reaches the private data through the parent's <b>public getter</b>."), ("24–25", "<code>setName</code> is inherited; the private field is set <b>by the parent's own method</b>.")]),
  jprog("is-a uses extends, has-a uses a field", '''
class Engine {
    int hp = 90;
}

class Car {
    Engine engine = new Engine();   // has-a: a Car HAS an Engine

    void show() {
        System.out.println("Car with " + engine.hp + " hp");
    }
}

class SportsCar extends Car {       // is-a: a SportsCar IS a Car
}

public class Main {
    public static void main(String[] args) {
        new SportsCar().show();
    }
}''', [("6", "A car <b>contains</b> an engine: the engine is an object stored in a <b>field</b> (composition). <code>Car extends Engine</code> would be wrong."), ("13", "A sports car <b>is a kind of</b> car: <code>extends</code> is right, and it inherits <code>show()</code> and the engine."), ("18", "<code>new SportsCar()</code> creates an object and calls the <b>inherited</b> method straight away.")]),
  jpredict("What is the output?", "class A {\n    int x = 10;\n}\nclass B extends A {\n    int y = 5;\n}\npublic class Main {\n    public static void main(String[] args) {\n        B b = new B();\n        b.x = b.x + b.y;\n        A a = new A();\n        System.out.println(b.x + \" \" + a.x);\n    }\n}", ["15 10", "15 15", "10 10", "Compile error"], 0, "The B object has its <b>own copy</b> of the inherited <code>x</code>: 10 + 5 = 15. The separate A object still has <code>x = 10</code>."),
  jpredict("What is the output?", "class Shape {\n    String describe() {\n        return \"shape\";\n    }\n}\nclass Circle extends Shape {\n    String describe2() {\n        return \"circle\";\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        Circle c = new Circle();\n        System.out.println(c.describe() + \" \" + c.describe2());\n    }\n}", ["shape circle", "circle shape", "shape", "Compile error"], 0, "<code>describe()</code> is inherited from Shape; <code>describe2()</code> is Circle's own. Both work on a Circle."),
  mistakes([
    ["<code>class Car extends Engine</code>", "A car is <b>not</b> an engine; it <b>has</b> one", "Put an <code>Engine</code> object in a field of Car"],
    ["Re-declaring the parent's field in the child (<code>String name;</code> again)", "It creates a <b>second, hidden</b> field and the parent's code and the child's code now see different values", "Declare it once, in the parent"],
    ["Using <code>e.bonus</code> on a plain <code>Employee</code>", "<code>bonus</code> exists only in Manager: <i>cannot find symbol</i>", "Inheritance goes <b>down</b> only: children get the parent's members, never the reverse"],
    ["Reading a parent's <code>private</code> field directly in the child", "<i>name has private access</i>", "Use a getter or make the field <code>protected</code>"],
    ["Using <code>extends</code> just to reuse one method", "The \"is-a\" test fails and the design gets confusing", "Use a field (has-a) or a helper class"],
  ]),
  ladder([
    ("Create `Vehicle` with `String brand` and `void honk()` (prints `Beep`). Create `Bike extends Vehicle` with `int gears`. Make a Bike, set brand and gears, call `honk()` and print `brand + \" \" + gears`.", "Single inheritance", ["`class Bike extends Vehicle`.", "`brand` and `honk()` are inherited: use them on the Bike object."], "class Vehicle {\n    String brand;\n\n    void honk() {\n        System.out.println(\"Beep\");\n    }\n}\n\nclass Bike extends Vehicle {\n    int gears;\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Bike b = new Bike();\n        b.brand = \"Hero\";\n        b.gears = 6;\n        b.honk();\n        System.out.println(b.brand + \" \" + b.gears);\n    }\n}", None),
    ("Multilevel: `Person` (name, `greet()` prints `Hello <name>`) → `Student` (adds `roll`) → `Topper` (adds `rank`). Create a Topper, fill all three fields, call `greet()` and print the roll and rank.", "Multilevel chain", ["Each class extends the one before it.", "A Topper has name, roll and rank all in one object."], "class Person {\n    String name;\n\n    void greet() {\n        System.out.println(\"Hello \" + name);\n    }\n}\n\nclass Student extends Person {\n    int roll;\n}\n\nclass Topper extends Student {\n    int rank;\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Topper t = new Topper();\n        t.name = \"Asha\";\n        t.roll = 7;\n        t.rank = 1;\n        t.greet();\n        System.out.println(t.roll + \" \" + t.rank);\n    }\n}", None),
    ("Hierarchical: `Shape` has `String color`. `Rectangle` (length, width) and `Square` (side) both extend Shape and each has `int area()`. Print the colour and area of one of each.", "One parent, two children", ["Both children inherit `color`.", "`area()` is written separately in each child."], "class Shape {\n    String color;\n}\n\nclass Rectangle extends Shape {\n    int length, width;\n\n    int area() {\n        return length * width;\n    }\n}\n\nclass Square extends Shape {\n    int side;\n\n    int area() {\n        return side * side;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Rectangle r = new Rectangle();\n        r.color = \"Red\";\n        r.length = 5;\n        r.width = 3;\n        Square s = new Square();\n        s.color = \"Blue\";\n        s.side = 4;\n        System.out.println(r.color + \" \" + r.area());\n        System.out.println(s.color + \" \" + s.area());\n    }\n}", None),
    ("Read a deposit and an interest percentage. `Account` has `balance` and `deposit(int)`. `SavingsAccount extends Account` adds `addInterest(int percent)`: balance grows by that percent. Print the final balance.", "Child adds behaviour using inherited data", ["`balance += balance * percent / 100;` inside the child method.", "The child can use `balance` if it is not private."], "import java.util.*;\n\nclass Account {\n    int balance;\n\n    void deposit(int amt) {\n        balance += amt;\n    }\n}\n\nclass SavingsAccount extends Account {\n    void addInterest(int percent) {\n        balance += balance * percent / 100;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        SavingsAccount a = new SavingsAccount();\n        a.deposit(sc.nextInt());\n        a.addInterest(sc.nextInt());\n        System.out.println(a.balance);\n    }\n}", "1000 10"),
  ]),
  kc("inherit"),
]))

# ------------------------------------------------------------------ 2 super
S.append(section("superkw", 3, "The super keyword", "Inside a child class, <code>super</code> means <b>the parent part of this same object</b>. It has three jobs: call a parent <b>constructor</b>, call a parent <b>method</b> that the child has replaced, and read a parent <b>variable</b> that the child has hidden.", [
  defs([("super(...)", "Calls a <b>constructor</b> of the parent. It must be the <b>first line</b> of the child's constructor."),
        ("super.method()", "Calls the <b>parent's version</b> of a method, even though the child has defined its own with the same name."),
        ("super.field", "Reads the <b>parent's field</b> when the child declared a field with the same name (the child's one hides it)."),
        ("Method overriding", "A child writing a method with the <b>same name and parameters</b> as the parent's, to replace it. (Fully covered in the afternoon.)"),
        ("Field hiding", "A child field with the same name as a parent's field: both exist, <code>super.</code> reaches the parent's.")]),
  real("\"ask my parents\"", "If someone asks you something and you answer in your own way, that is overriding. If you say \"first let me ask my parents, and then I will add my part\", that is <code>super.method()</code>. <code>super(...)</code> is the parents being <b>introduced first</b> when a new child is born."),
  table(["Form", "Where", "Meaning"], [
    ["<code>super(args);</code>", "First line of a constructor", "Run the parent constructor that matches <code>args</code>"],
    ["<code>super.show();</code>", "Inside an instance method", "Run the parent's <code>show()</code>"],
    ["<code>super.name</code>", "Inside an instance method or constructor", "The parent's <code>name</code> field"],
  ]),
  demo("superkw", "super in one program: constructor, method and field (choose whether info() calls super.info())"),
  jprog("super(...) passes data up to the parent constructor", '''
class Person {
    String name;

    Person(String name) {
        this.name = name;
        System.out.println("Person created: " + name);
    }
}

class Student extends Person {
    int roll;

    Student(String name, int roll) {
        super(name);
        this.roll = roll;
        System.out.println("Student created: " + roll);
    }
}

public class Main {
    public static void main(String[] args) {
        Student s = new Student("Asha", 101);
        System.out.println(s.name + " " + s.roll);
    }
}''', [("4–7", "The parent constructor needs a <code>name</code>."), ("14", "<code>super(name)</code> hands the name up. The parent builds its part <b>first</b>."), ("15–16", "Only then does the child's own code run."), ("23", "<code>name</code> was set by the parent; <code>roll</code> by the child.")]),
  '<div class="callout warn rv"><b>The most common error</b><br>If the parent has <b>only</b> a constructor with parameters, the child <b>must</b> call it with <code>super(...)</code>. Otherwise the compiler tries to insert <code>super();</code> and stops:<br><code>error: constructor Animal in class Animal cannot be applied to given types; required: String</code></div>',
  jprog("super.method() and super.field", '''
class Shape {
    String color = "white";

    void draw() {
        System.out.println("Drawing a shape");
    }
}

class Circle extends Shape {
    String color = "red";

    void draw() {
        super.draw();
        System.out.println("Drawing a " + color + " circle (parent color: " + super.color + ")");
    }
}

public class Main {
    public static void main(String[] args) {
        Circle c = new Circle();
        c.draw();
    }
}''', [("2", "The parent's field."), ("10", "The child declares a field with the <b>same name</b>: it <b>hides</b> the parent's, but the parent's still exists."), ("12–15", "<code>Circle.draw()</code> replaces <code>Shape.draw()</code>; <code>super.draw()</code> reuses the parent's work first."), ("14", "<code>color</code> = the child's <code>\"red\"</code>; <code>super.color</code> = the parent's <code>\"white\"</code>.")]),
  jpredict("What is the output?", "class P {\n    P() {\n        System.out.print(\"P \");\n    }\n    P(int n) {\n        System.out.print(\"P\" + n + \" \");\n    }\n}\nclass Q extends P {\n    Q() {\n        super(7);\n        System.out.print(\"Q \");\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        new Q();\n    }\n}", ["P7 Q", "P Q", "Q P7", "Q"], 0, "<code>super(7)</code> chooses the <b>int</b> constructor of P, which prints <code>P7</code>. Then the child's body prints <code>Q</code>. The no-arg constructor of P is <b>not</b> used."),
  jpredict("What is the output?", "class A {\n    int f() {\n        return 2;\n    }\n}\nclass B extends A {\n    int f() {\n        return super.f() * 5;\n    }\n}\nclass C extends B {\n    int f() {\n        return super.f() + 1;\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        System.out.println(new C().f());\n    }\n}", ["11", "3", "10", "7"], 0, "<code>C.f()</code> = <code>B.f() + 1</code>. <code>B.f()</code> = <code>A.f() * 5</code> = 10. So 10 + 1 = 11. Each <code>super</code> goes <b>one level up</b>."),
  mistakes([
    ["Writing <code>super(name);</code> <b>after</b> another statement", "<code>super(...)</code> must be the <b>first line</b> of the constructor", "Move it to the top; do the rest below"],
    ["Parent has only <code>Person(String name)</code> and the child writes no <code>super(...)</code>", "The compiler inserts <code>super();</code> which does not exist: compile error", "Call <code>super(name);</code> explicitly"],
    ["Using both <code>this(...)</code> and <code>super(...)</code> in one constructor", "Each must be the first line: only one can be", "Let <code>this(...)</code> chain to a constructor that calls <code>super(...)</code>"],
    ["Using <code>super</code> inside a <code>static</code> method", "Static code has no object, so there is no parent part of it", "Use <code>super</code> only in instance methods and constructors"],
  ]),
  ladder([
    ("`Person(String name)` and `Employee extends Person` with `int id`. Employee's constructor takes both and passes `name` up with `super`. Print the name and id of one employee.", "super(...) in a constructor", ["`Employee(String name, int id) { super(name); this.id = id; }`.", "The parent stores the name."], "class Person {\n    String name;\n\n    Person(String name) {\n        this.name = name;\n    }\n}\n\nclass Employee extends Person {\n    int id;\n\n    Employee(String name, int id) {\n        super(name);\n        this.id = id;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Employee e = new Employee(\"Meena\", 501);\n        System.out.println(e.name + \" \" + e.id);\n    }\n}", None),
    ("`Bank` has `int rate()` returning 5. `SBI extends Bank` overrides `rate()` to return **the parent's rate plus 2**, using `super`. Print the SBI rate.", "super.method()", ["`return super.rate() + 2;`", "Do not copy the number 5: reuse the parent."], "class Bank {\n    int rate() {\n        return 5;\n    }\n}\n\nclass SBI extends Bank {\n    int rate() {\n        return super.rate() + 2;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        SBI s = new SBI();\n        System.out.println(s.rate());\n    }\n}", None),
    ("`Parent` and `Child` both declare `String tag` (values `\"P\"` and `\"C\"`). A `Child` method `show()` prints both tags using `tag` and `super.tag`.", "Field hiding and super.field", ["`tag` alone is the child's.", "`super.tag` is the parent's."], "class Parent {\n    String tag = \"P\";\n}\n\nclass Child extends Parent {\n    String tag = \"C\";\n\n    void show() {\n        System.out.println(tag + \" \" + super.tag);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        new Child().show();\n    }\n}", None),
    ("Read `l w h`. `Rectangle(int l, int w)` stores length and width. `Box extends Rectangle` has `Box(int l, int w, int h)` which passes `l` and `w` to `super`, and a method `volume()`. Print the volume.", "Passing several values up", ["`super(l, w);` as the first line.", "`volume() { return length * width * h; }`"], "import java.util.*;\n\nclass Rectangle {\n    int length, width;\n\n    Rectangle(int l, int w) {\n        length = l;\n        width = w;\n    }\n}\n\nclass Box extends Rectangle {\n    int h;\n\n    Box(int l, int w, int h) {\n        super(l, w);\n        this.h = h;\n    }\n\n    int volume() {\n        return length * width * h;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int l = sc.nextInt(), w = sc.nextInt(), h = sc.nextInt();\n        Box b = new Box(l, w, h);\n        System.out.println(b.volume());\n    }\n}", "2 3 4"),
  ]),
  kc("superkw"),
]))

# ------------------------------------------------------------------ 3 constructor order
S.append(section("order", 4, "Constructor execution order", "When you create a child object, <b>whose</b> constructor runs first? Always the <b>parent's</b>. A child can only be built on top of a finished parent, so the chain of constructors runs from the <b>top of the family down</b>.", [
  defs([("Implicit super()", "If a constructor does not begin with <code>this(...)</code> or <code>super(...)</code>, the compiler inserts <code>super();</code> as its <b>first line</b>."),
        ("Constructor chain", "Each constructor calls its parent's, up to <code>Object</code>. Bodies then run <b>from the top downwards</b>."),
        ("Field initialisers", "Fields with a value (<code>int x = 5;</code>) are set <b>right after</b> <code>super()</code> returns and <b>before</b> the rest of the constructor body.")]),
  real("building a house", "A builder lays the <b>foundation</b> (grandparent), then builds the <b>ground floor</b> (parent), then the <b>first floor</b> (child). You cannot build the first floor first. Constructors work the same way: each one waits until the level beneath it is finished."),
  table(["Step", "What happens for <code>new C()</code> where C extends B extends A"], [
    ["1", "<code>C()</code> starts and <b>pauses</b> at its (invisible) <code>super()</code>"],
    ["2", "<code>B()</code> starts and pauses at <code>super()</code>"],
    ["3", "<code>A()</code> runs its body (then <code>Object</code> is already done)"],
    ["4", "<code>B()</code> resumes: field initialisers, then its body"],
    ["5", "<code>C()</code> resumes: field initialisers, then its body"],
  ]),
  demo("ctorder", "Constructor chain: choose which class to create and watch the call stack"),
  jprog("super(5) skips the choice: parent constructors with arguments", '''
class Grand {
    Grand() {
        System.out.println("Grand: no-arg");
    }
}

class Parent extends Grand {
    Parent(int n) {
        System.out.println("Parent: " + n);
    }
}

class Kid extends Parent {
    Kid() {
        super(5);
        System.out.println("Kid: done");
    }
}

public class Main {
    public static void main(String[] args) {
        new Kid();
    }
}''', [("9–11", "<code>Parent(int)</code> has no explicit call, so the compiler adds <code>super();</code> and Grand's no-arg constructor runs first."), ("16", "<code>Kid()</code> chooses the <b>int</b> constructor of Parent."), ("Output", "<b>Grand → Parent → Kid</b>: always top-down, whatever the arguments are.")]),
  jprog("super() first, then field initialisers, then the body", '''
class Base {
    Base() {
        System.out.println("Base constructor");
    }
}

class Derived extends Base {
    int x = init("field x");

    Derived() {
        System.out.println("Derived constructor");
    }

    static int init(String s) {
        System.out.println(s);
        return 1;
    }
}

public class Main {
    public static void main(String[] args) {
        new Derived();
    }
}''', [("9", "A field with an initial value: it runs <code>init(...)</code> when the field is set."), ("2–4", "The parent constructor finishes first."), ("Output", "<b>Base constructor</b>, then <b>field x</b> (child's initialiser), then <b>Derived constructor</b> (rest of the body).")]),
  jpredict("What is the output?", "class A {\n    A() {\n        System.out.print(\"A \");\n    }\n}\nclass B extends A {\n    B() {\n        System.out.print(\"B \");\n    }\n}\nclass C extends B {\n    C() {\n        System.out.print(\"C \");\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        new C();\n        new B();\n    }\n}", ["A B C A B", "C B A B A", "A B C B A", "C B A A B"], 0, "<code>new C()</code> prints <code>A B C</code> (top-down). <code>new B()</code> prints <code>A B</code>: B's parent runs first as well."),
  jpredict("What is the output?", "class P {\n    P() {\n        System.out.print(\"P \");\n    }\n}\nclass Q extends P {\n    Q() {\n        this(1);\n        System.out.print(\"Q0 \");\n    }\n    Q(int n) {\n        System.out.print(\"Q\" + n + \" \");\n    }\n}\npublic class Main {\n    public static void main(String[] args) {\n        new Q();\n    }\n}", ["P Q1 Q0", "Q0 Q1 P", "P Q0 Q1", "Q1 P Q0"], 0, "<code>Q()</code> calls <code>this(1)</code> first. <code>Q(int)</code> has the implicit <code>super()</code>, so <b>P</b> prints, then <b>Q1</b>, then control returns to <code>Q()</code> which prints <b>Q0</b>."),
  mistakes([
    ["Expecting the child constructor's output before the parent's", "The parent part is always built first", "Read the chain from the top of the family downwards"],
    ["Putting setup code in the child that the parent constructor needs", "The parent finishes <b>before</b> the child's body starts", "Pass the needed values up with <code>super(args)</code>"],
    ["Forgetting that <code>new B()</code> also runs <code>A()</code>", "Every constructor in the chain runs, even for a middle class", "Count one constructor per level of the family"],
    ["Thinking <code>super()</code> must be written", "It is added automatically, but only if a <b>no-arg</b> parent constructor exists", "Write <code>super(args)</code> yourself when the parent needs arguments"],
  ]),
  ladder([
    ("Create `Vehicle`, `Car extends Vehicle` and `SportsCar extends Car`. Each constructor prints its own class name. Create one `SportsCar` and say the printed order <b>before</b> you run it.", "Order of a three-level chain", ["Parents first.", "Only one object is created, but three constructors run."], "class Vehicle {\n    Vehicle() {\n        System.out.println(\"Vehicle\");\n    }\n}\n\nclass Car extends Vehicle {\n    Car() {\n        System.out.println(\"Car\");\n    }\n}\n\nclass SportsCar extends Car {\n    SportsCar() {\n        System.out.println(\"SportsCar\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        new SportsCar();\n    }\n}", None),
    ("`Parent(String name)` prints `Parent <name>`. `Child(String name, int age)` calls `super(name)` and prints `Child <age>`. Create `new Child(\"Asha\", 12)`.", "Arguments passed up the chain", ["`super(name);` is the first line.", "The parent prints first."], "class Parent {\n    Parent(String name) {\n        System.out.println(\"Parent \" + name);\n    }\n}\n\nclass Child extends Parent {\n    Child(String name, int age) {\n        super(name);\n        System.out.println(\"Child \" + age);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        new Child(\"Asha\", 12);\n    }\n}", None),
    ("`Parent` has `static int count` increased inside its constructor. Create two `Child` objects and one `Parent`. Print `count`. Explain why it is 3.", "Parent constructor runs for every child", ["Each `new Child()` runs the parent constructor too.", "`static` keeps one shared counter."], "class Parent {\n    static int count = 0;\n\n    Parent() {\n        count++;\n    }\n}\n\nclass Child extends Parent {\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        new Child();\n        new Child();\n        new Parent();\n        System.out.println(Parent.count);\n    }\n}", None),
    ("Read `n`. `Parent(int x)` prints `Parent got <x>`. `Child(int n)` calls `super(n * 2)` and prints `Child got <n>`. Create a Child with the input.", "Computing the value for super", ["You can use an expression in `super(...)`.", "The parent prints first, with the doubled value."], "import java.util.*;\n\nclass Parent {\n    Parent(int x) {\n        System.out.println(\"Parent got \" + x);\n    }\n}\n\nclass Child extends Parent {\n    Child(int n) {\n        super(n * 2);\n        System.out.println(\"Child got \" + n);\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        new Child(sc.nextInt());\n    }\n}", "4"),
  ]),
  kc("order"),
]))

# ------------------------------------------------------------------ 4 no multiple inheritance
S.append(section("nomulti", 5, "Why no multiple inheritance with classes", "A Java class can have <b>exactly one</b> parent class. <code>class C extends A, B</code> does not compile. The reason is <b>ambiguity</b>: if both parents have the same method, which one would the child get?", [
  defs([("Multiple inheritance", "A class with <b>two or more</b> parent classes. Allowed in C++, <b>not</b> in Java (for classes)."),
        ("Ambiguity", "Two inherited members with the same name and different bodies: the compiler cannot know which one you mean."),
        ("Diamond problem", "B and C both extend A, and D extends B and C. D inherits A <b>twice</b> through two paths. The classic reason designers avoided multiple inheritance."),
        ("Interface", "A Java feature that lets one class take abilities from <b>many</b> sources safely. Covered in the next topics (Abstraction and Interface).")]),
  real("two bosses", "If two bosses give you opposite orders for the same task, you freeze. One boss gives a clear line of command. A Java class has one parent for the same reason: the lookup path for every method is a <b>single line upwards</b>."),
  demo("diamond", "Try extends Father, Mother: see why it fails, then see the one-parent version"),
  jprog("Multilevel inheritance is fine: a single line upwards", '''
class Grandparent {
    void house() {
        System.out.println("Grandparent's house");
    }
}

class Parent extends Grandparent {
    void car() {
        System.out.println("Parent's car");
    }
}

class Child extends Parent {
    void bike() {
        System.out.println("Child's bike");
    }
}

public class Main {
    public static void main(String[] args) {
        Child c = new Child();
        c.house();
        c.car();
        c.bike();
    }
}''', [("8", "<code>Parent</code> has one parent: <code>Grandparent</code>."), ("14", "<code>Child</code> has one parent: <code>Parent</code>, so indirectly it also inherits from <code>Grandparent</code>."), ("22–24", "Each call has exactly <b>one</b> way to be found: Child → Parent → Grandparent. No ambiguity.")]),
  syntax("// NOT allowed for classes\nclass Child extends Father, Mother { }\n\n// Allowed: one class parent plus many interfaces (next topics)\nclass Child extends Father implements Swimmer, Singer { }"),
  '<div class="grid2 rv"><div class="callout"><b>So how do I get abilities from two places?</b><br>Pick the <b>one</b> class that gives the main identity as the parent. For extra abilities use an <b>interface</b>, or put an object inside a field (has-a) and ask it to do the work.</div>'
  '<div class="callout ok"><b>What the lookup rule is</b><br>When you call a method, Java starts at the object\'s own class and walks <b>up</b> the single chain until it finds it. The first match wins: the <b>nearest</b> ancestor.</div></div>',
  jpredict("What is the output?", "class G {\n    String who() {\n        return \"G\";\n    }\n}\nclass P extends G {\n    String who() {\n        return \"P\";\n    }\n}\nclass C extends P {\n}\npublic class Main {\n    public static void main(String[] args) {\n        System.out.println(new C().who());\n    }\n}", ["P", "G", "C", "Compile error"], 0, "C has no <code>who()</code>, so the search goes up: <b>P</b> has one, and the first match wins. G's version is never reached."),
  jpredict("What is the output?", "class A {\n    int v = 1;\n}\nclass B extends A {\n    int w = v + 1;\n}\nclass C extends B {\n    int z = v + w;\n}\npublic class Main {\n    public static void main(String[] args) {\n        System.out.println(new C().z);\n    }\n}", ["3", "2", "1", "Compile error"], 0, "A's <code>v</code> is 1. B's <code>w = v + 1</code> = 2. C's <code>z = v + w</code> = 1 + 2 = 3. A C object has all three fields."),
  mistakes([
    ["<code>class C extends A, B</code>", "<i>'{' expected</i>: only one class can follow <code>extends</code>", "Choose one parent; use interfaces for the rest"],
    ["<code>class A extends B</code> and <code>class B extends A</code>", "A cycle: <i>cyclic inheritance</i> compile error", "Inheritance must form a tree with one root (<code>Object</code>)"],
    ["Making a long chain just to reuse a method", "Each level makes the code harder to follow", "Keep hierarchies shallow (2 or 3 levels) and use the is-a test"],
    ["Thinking the child gets only the parent, not the grandparent", "A multilevel child inherits <b>everything</b> up the chain", "A Child of Parent of Grandparent has all their accessible members"],
  ]),
  ladder([
    ("Build `Animal` → `Mammal` → `Dog`, each with one method printing its level (`animal`, `mammal`, `dog`). Create a Dog and call all three methods. In a comment, explain why `Dog extends Mammal, Pet` would not compile.", "Multilevel chain", ["Each class adds one method.", "A Dog object can call all three."], "class Animal {\n    void animal() {\n        System.out.println(\"animal\");\n    }\n}\n\nclass Mammal extends Animal {\n    void mammal() {\n        System.out.println(\"mammal\");\n    }\n}\n\nclass Dog extends Mammal {\n    void dog() {\n        System.out.println(\"dog\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Dog d = new Dog();\n        d.animal();\n        d.mammal();\n        d.dog();\n        // class Dog extends Mammal, Pet {}   // not allowed: two parent classes\n    }\n}", None),
    ("`Person` (name) → `Employee` (salary) → `Manager` (bonus). Add `int totalPay()` to Manager returning salary + bonus. Print the name and total pay.", "Using inherited fields in the last child", ["The Manager object has name, salary and bonus.", "`return salary + bonus;`"], "class Person {\n    String name;\n}\n\nclass Employee extends Person {\n    int salary;\n}\n\nclass Manager extends Employee {\n    int bonus;\n\n    int totalPay() {\n        return salary + bonus;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Manager m = new Manager();\n        m.name = \"Meena\";\n        m.salary = 40000;\n        m.bonus = 5000;\n        System.out.println(m.name + \" \" + m.totalPay());\n    }\n}", None),
    ("School: `Person` (name). `Teacher extends Person` (subject) and `Student extends Person` (roll). Create one of each and print a line for each.", "Hierarchical siblings", ["Teacher and Student share only what Person has.", "They are separate classes: no Teacher field exists in a Student."], "class Person {\n    String name;\n}\n\nclass Teacher extends Person {\n    String subject;\n}\n\nclass Student extends Person {\n    int roll;\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Teacher t = new Teacher();\n        t.name = \"Latha\";\n        t.subject = \"Java\";\n        Student s = new Student();\n        s.name = \"Asha\";\n        s.roll = 12;\n        System.out.println(t.name + \" teaches \" + t.subject);\n        System.out.println(s.name + \" roll \" + s.roll);\n    }\n}", None),
    ("Read `a` and `n`. `Basic` has `int add(int x, int y)`. `Advanced extends Basic` adds `int multiply(int x, int y)`. `Scientific extends Advanced` adds `int power(int base, int n)` (use a loop). Print `a + n`, `a * n` and `a ^ n` using one `Scientific` object.", "Multilevel utility classes", ["One object of the last class can call all three methods.", "`power`: multiply `result` by `base` n times."], "import java.util.*;\n\nclass Basic {\n    int add(int x, int y) {\n        return x + y;\n    }\n}\n\nclass Advanced extends Basic {\n    int multiply(int x, int y) {\n        return x * y;\n    }\n}\n\nclass Scientific extends Advanced {\n    int power(int base, int n) {\n        int result = 1;\n        for (int i = 0; i < n; i++) {\n            result *= base;\n        }\n        return result;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int a = sc.nextInt(), n = sc.nextInt();\n        Scientific s = new Scientific();\n        System.out.println(s.add(a, n));\n        System.out.println(s.multiply(a, n));\n        System.out.println(s.power(a, n));\n    }\n}", "6 3"),
  ]),
  kc("nomulti"),
]))

HERO = '''<div class="hero rv">
  <div class="tag">Day 13 · Forenoon · 9:00 AM – 12:15 PM · OOP in Java</div>
  <h1>Inheritance: <span class="g">extends, super &amp; constructor order</span></h1>
  <p>A <b>child class</b> takes over everything its <b>parent</b> has and adds more. You learn <b>extends</b> and the three kinds of inheritance, the <b>super</b> keyword (constructor, method, field), the order in which <b>constructors</b> run, and why Java allows only <b>one parent class</b>. Every topic has a step-by-step visualizer, a problem ladder and a knowledge check.</p>
  <div class="chips"><span class="chip">extends</span><span class="chip">is-a</span><span class="chip">single</span><span class="chip">multilevel</span><span class="chip">hierarchical</span><span class="chip">super</span><span class="chip">super()</span><span class="chip">super.method()</span><span class="chip">constructor order</span><span class="chip">diamond problem</span></div>
</div>
'''
MAIN = HERO + "\n".join(S)
TOC = [("plan", "Learning planner"), ("inherit", "extends and its kinds"), ("superkw", "The super keyword"), ("order", "Constructor order"), ("nomulti", "No multiple inheritance")]
