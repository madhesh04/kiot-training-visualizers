import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "java8"))
from h8 import *
P = lambda s: s.strip("\n")
S = []

S.append(section("plan", 1, "Learning planner", "Yesterday you built <b>families</b> of classes. Today you decide <b>what a family must promise</b>. An <b>abstract class</b> is a half-finished parent: it holds the shared code and leaves <b>gaps</b> that every child must fill in. Three topics: <code>abstract</code> classes and methods, <b>constructors</b> inside abstract classes, and the <b>template-style</b> design that uses both.", [
  '<div class="stage rv" data-planner></div>',
  '<div class="grid2 rv"><div class="callout"><b>What is abstraction?</b>Showing <b>what</b> something does and hiding <b>how</b>. You press the power button of a TV remote without knowing the electronics inside. In Java an abstract class says "every shape has an <code>area()</code>" and each shape decides <b>how</b> to calculate it.</div>'
  '<div class="callout ok"><b>When to make a class abstract</b>When the class is a <b>general idea</b> and no real object of it makes sense: you never meet a plain "Shape" or a plain "Employee", only circles and managers. Make the idea abstract and the real things concrete.</div></div>',
]))

# ------------------------------------------------------------------ 1 abstract class
S.append(section("abstract", 2, "Abstract classes and methods", "An <b>abstract class</b> is declared with the keyword <code>abstract</code> and <b>cannot be instantiated</b>. It may contain <b>abstract methods</b>: methods with <b>no body</b> that every concrete child must implement.", [
  defs([("Abstraction", "Showing the <b>essential</b> (what an object does) and hiding the details (how)."),
        ("abstract class", "A class marked <code>abstract</code>. It cannot be created with <code>new</code>, but it can be <b>extended</b> and used as a <b>reference type</b>."),
        ("abstract method", "A method with <b>no body</b>, ending in <code>;</code>: <code>abstract double area();</code>. It is a promise the children must keep."),
        ("concrete method", "A normal method with a body. An abstract class may contain any number of them."),
        ("Implementing", "A child writing the body of an inherited abstract method (the same name and parameters)."),
        ("Concrete class", "A normal, complete class. A child of an abstract class is concrete only when it implements <b>all</b> inherited abstract methods.")]),
  real("a driving licence form", "The government has a <b>blank form</b> with fixed fields (name, photo, category). The form itself is not a licence: it cannot be used to drive. Each person fills in the gaps and gets a <b>real licence</b>. The blank form is the <b>abstract class</b>; each filled licence is a <b>concrete child</b>."),
  syntax(P('''
abstract class Shape {
    abstract double area();        // no body, ends with ;

    void info() {                  // normal method: has a body
        System.out.println("Area = " + area());
    }
}

class Circle extends Shape {
    double area() {                // the child supplies the body
        return 3.14 * 2 * 2;
    }
}

Shape s = new Circle();            // OK: reference of the abstract type
// Shape t = new Shape();          // error: Shape is abstract
''')),
  table(["Question", "Abstract class"], [
    ["Can I write <code>new</code> on it?", "<b>No</b>: <i>Shape is abstract; cannot be instantiated</i>"],
    ["Can it have abstract methods?", "Yes: any number, no body"],
    ["Can it have normal methods and fields?", "Yes: this is the main advantage"],
    ["Can it have constructors?", "Yes (next topic)"],
    ["Can a class with an abstract method be non-abstract?", "<b>No</b>: the class itself must be <code>abstract</code>"],
    ["Can I use it as a reference type?", "Yes: <code>Shape s = new Circle();</code>"],
    ["What must a child do?", "Implement <b>every</b> abstract method, or be <code>abstract</code> itself"],
  ]),
  demo("abstractcls", "abstract class: try the correct version, then see what the compiler says to the two common mistakes"),
  jprog("A complete program: a family of shapes", P('''
abstract class Shape {
    String name;

    abstract double area();

    void show() {
        System.out.println(name + " area = " + area());
    }
}

class Circle extends Shape {
    int r;

    Circle(int r) {
        this.r = r;
        name = "Circle";
    }

    double area() {
        return 3.14 * r * r;
    }
}

class Rect extends Shape {
    int l, w;

    Rect(int l, int w) {
        this.l = l;
        this.w = w;
        name = "Rect";
    }

    double area() {
        return l * w;
    }
}

public class Main {
    public static void main(String[] args) {
        Shape[] list = { new Circle(2), new Rect(3, 4) };
        for (Shape s : list) {
            s.show();
        }
    }
}'''), [("1–9", "The <b>abstract parent</b>: a shared field, one <b>gap</b> (<code>area()</code>) and one ready-made method that uses the gap."), ("11–22", "<code>Circle</code> implements <code>area()</code> with the circle formula and sets the inherited <code>name</code>."), ("24–36", "<code>Rect</code> implements the <b>same method</b> in its own way."), ("40", "An array of the <b>abstract type</b> holds different concrete objects."), ("41–43", "<code>s.show()</code> is inherited code; inside it <code>area()</code> runs the version of the <b>real object</b>: circle for the first, rectangle for the second.")]),
  jprog("Abstract methods can take parameters and return values", P('''
abstract class Account {
    int balance;

    Account(int balance) {
        this.balance = balance;
    }

    abstract int interest(int years);

    void report(int years) {
        System.out.println("Interest after " + years + " years: " + interest(years));
    }
}

class Savings extends Account {
    Savings(int balance) {
        super(balance);
    }

    int interest(int years) {
        return balance * 4 * years / 100;
    }
}

public class Main {
    public static void main(String[] args) {
        Account a = new Savings(1000);
        a.report(3);
    }
}'''), [("8", "An abstract method may have <b>parameters</b> and a <b>return type</b>: the child must match both exactly."), ("10–12", "<code>report</code> is written <b>once</b> and works for every kind of account."), ("20–22", "<code>Savings</code> gives the formula: 4 percent a year on 1000 for 3 years = 120."), ("27", "The reference is the abstract <code>Account</code>; the object is a <code>Savings</code>.")]),
  jpredict("What is the output?", P('''
abstract class Pet {
    abstract String sound();

    void speak() {
        System.out.println(sound() + "!");
    }
}
class Dog extends Pet {
    String sound() {
        return "Woof";
    }
}
class Cat extends Pet {
    String sound() {
        return "Meow";
    }
}
public class Main {
    public static void main(String[] args) {
        Pet p = new Cat();
        p.speak();
        p = new Dog();
        p.speak();
    }
}'''), ["Meow!\nWoof!", "Woof!\nMeow!", "!\n!", "Compile error"], 0, "<code>speak()</code> is inherited from Pet, but <code>sound()</code> is resolved on the <b>real object</b>: Cat first (<code>Meow!</code>), then the reference is re-pointed to a Dog (<code>Woof!</code>)."),
  jpredict("What is the output?", P('''
abstract class A {
    int x = 5;
    abstract int twice();

    int plusOne() {
        return x + 1;
    }
}
class B extends A {
    int twice() {
        return x * 2;
    }
}
public class Main {
    public static void main(String[] args) {
        A a = new B();
        System.out.println(a.twice() + a.plusOne());
    }
}'''), ["16", "10", "6", "Compile error"], 0, "<code>twice()</code> = 5 * 2 = 10 and <code>plusOne()</code> = 6. The sum is <b>16</b>: the abstract class's <b>own field</b> <code>x</code> is part of the object."),
  mistakes([
    ["<code>Shape s = new Shape();</code> on an abstract class", "<i>Shape is abstract; cannot be instantiated</i>", "Create a <b>concrete child</b>: <code>new Circle()</code>. Keep <code>Shape</code> as the reference type"],
    ["A child that forgets one abstract method", "<i>Circle is not abstract and does not override abstract method area() in Shape</i>", "Implement every abstract method, or declare the child <code>abstract</code> too"],
    ["<code>abstract double area() { return 0; }</code>", "<i>abstract methods cannot have a body</i>", "An abstract method ends with <code>;</code>. If you want a body, remove <code>abstract</code>"],
    ["An abstract method inside a normal class", "<i>Shape is not abstract and does not override abstract method area()</i>", "The class holding any abstract method must be marked <code>abstract</code>"],
    ["Using <code>abstract</code> together with <code>final</code> or <code>private</code> on a method", "The two meanings contradict: abstract needs a child to replace it", "An abstract method must be overridable: no <code>final</code>, no <code>private</code>"],
  ]),
  ladder([
    ("Create `abstract class Animal` with an abstract `String sound()` and a normal `void speak()` that prints the sound. Make `Dog` (`Woof`) and `Cow` (`Moo`). Call `speak()` on one of each through `Animal` references.", "Abstract method and a shared method",
     ["`speak()` calls `sound()` and prints it.", "Declare the variables as `Animal a = new Dog();`."],
     "abstract class Animal {\n    abstract String sound();\n\n    void speak() {\n        System.out.println(sound());\n    }\n}\n\nclass Dog extends Animal {\n    String sound() {\n        return \"Woof\";\n    }\n}\n\nclass Cow extends Animal {\n    String sound() {\n        return \"Moo\";\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Animal a = new Dog();\n        Animal b = new Cow();\n        a.speak();\n        b.speak();\n    }\n}", None),
    ("Read `r` and `l w`. `abstract class Shape` has `abstract int area()`. `Square(side)` and `Rect(l, w)` extend it. Put one of each in a `Shape[]`, and print the **total** area using one loop.", "Abstract array and a loop",
     ["Square area is `side * side`; use `r` as the side.", "`total += s.area();`"],
     "import java.util.*;\n\nabstract class Shape {\n    abstract int area();\n}\n\nclass Square extends Shape {\n    int side;\n\n    Square(int side) {\n        this.side = side;\n    }\n\n    int area() {\n        return side * side;\n    }\n}\n\nclass Rect extends Shape {\n    int l, w;\n\n    Rect(int l, int w) {\n        this.l = l;\n        this.w = w;\n    }\n\n    int area() {\n        return l * w;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int r = sc.nextInt(), l = sc.nextInt(), w = sc.nextInt();\n        Shape[] list = { new Square(r), new Rect(l, w) };\n        int total = 0;\n        for (Shape s : list) {\n            total += s.area();\n        }\n        System.out.println(total);\n    }\n}", "5 3 4"),
    ("Read a salary. `abstract class Staff` has `int salary` (set in a constructor) and `abstract int bonus()`, plus `int total()` returning salary + bonus. `Teacher` gives a bonus of 10 percent, `Clerk` a bonus of 5 percent. Print the total of each for the same salary.", "Shared field, two formulas",
     ["The child constructor calls `super(salary)`.", "`return salary * 10 / 100;` for the teacher."],
     "import java.util.*;\n\nabstract class Staff {\n    int salary;\n\n    Staff(int salary) {\n        this.salary = salary;\n    }\n\n    abstract int bonus();\n\n    int total() {\n        return salary + bonus();\n    }\n}\n\nclass Teacher extends Staff {\n    Teacher(int s) {\n        super(s);\n    }\n\n    int bonus() {\n        return salary * 10 / 100;\n    }\n}\n\nclass Clerk extends Staff {\n    Clerk(int s) {\n        super(s);\n    }\n\n    int bonus() {\n        return salary * 5 / 100;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int s = sc.nextInt();\n        Staff a = new Teacher(s);\n        Staff b = new Clerk(s);\n        System.out.println(a.total());\n        System.out.println(b.total());\n    }\n}", "20000"),
    ("`abstract class Vehicle` has `abstract int wheels()` and `String describe()` returning `\"I have \" + wheels() + \" wheels\"`. Write `Bike` (2) and `Car` (4) and print `describe()` for an array of both.", "Abstract method used by a shared method",
     ["`describe()` is written once in Vehicle.", "Use an `Vehicle[]` and a for-each loop."],
     "abstract class Vehicle {\n    abstract int wheels();\n\n    String describe() {\n        return \"I have \" + wheels() + \" wheels\";\n    }\n}\n\nclass Bike extends Vehicle {\n    int wheels() {\n        return 2;\n    }\n}\n\nclass Car extends Vehicle {\n    int wheels() {\n        return 4;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Vehicle[] v = { new Bike(), new Car() };\n        for (Vehicle x : v) {\n            System.out.println(x.describe());\n        }\n    }\n}", None),
  ]),
  kc("abstract"),
]))

# ------------------------------------------------------------------ 2 constructors in abstract classes
S.append(section("absctor", 3, "Constructors in abstract classes", "You can never write <code>new</code> on an abstract class, yet it <b>can have constructors</b>. They run when a <b>child</b> object is created, through <code>super(...)</code>, and set up the parent's part of the object.", [
  defs([("Constructor of an abstract class", "Ordinary constructor code. It is <b>not</b> called with <code>new</code> directly; a child constructor calls it with <code>super(...)</code>."),
        ("super(...)", "First line of the child constructor: runs the abstract parent's constructor, so the shared fields are initialised <b>first</b>."),
        ("Implicit super()", "If the child writes no <code>super(...)</code>, Java inserts <code>super();</code>. This works only if the parent has a <b>no-argument</b> constructor."),
        ("Shared state", "Fields in the abstract class (name, balance) are stored once in the parent's part of every child object."),
        ("Order", "Parent constructor first, child constructor second, then any method call.")]),
  real("a company joining form", "Every new employee, whatever the role, first fills the <b>common joining form</b> (name, ID, bank details): the abstract parent's constructor. Only then does the <b>role-specific</b> onboarding (a manager's team, a developer's laptop) happen: the child's constructor. HR never hires a plain \"Employee\", but the common form is always filled in."),
  syntax(P('''
abstract class Employee {
    String name;

    Employee(String name) {        // abstract class constructor
        this.name = name;
    }
}

class Manager extends Employee {
    Manager(String name) {
        super(name);               // runs Employee's constructor FIRST
    }
}

// Employee e = new Employee("x");   // error: abstract
Employee e = new Manager("Meena");   // Employee(name) runs, then Manager(name)
''')),
  demo("absctor", "Follow the constructors: parent part first, then child part. Switch off super(name) to see the compile error"),
  jprog("A complete program: order of constructors and methods", P('''
abstract class Base {
    Base() {
        System.out.println("Base constructor");
        init();
    }

    abstract void init();

    void hello() {
        System.out.println("Hello from Base");
    }
}

class Child extends Base {
    int n = 7;

    Child() {
        System.out.println("Child constructor, n = " + n);
    }

    void init() {
        System.out.println("init sees n = " + n);
    }
}

public class Main {
    public static void main(String[] args) {
        Child c = new Child();
        c.hello();
    }
}'''), [("2–5", "The abstract parent's constructor prints, then calls the <b>abstract</b> <code>init()</code>."), ("15", "<code>n = 7</code> is a <b>field initialiser</b> of <code>Child</code>: it runs only <b>after</b> the parent constructor has finished."), ("21–23", "<code>init()</code> is the child's version, called while the parent constructor is still running. At that moment <code>n</code> still holds <b>0</b>, not 7!"), ("28–29", "Order: Base constructor, then <code>init()</code> (child's code, n = 0), then the Child constructor (n = 7).")]),
  jprog("Several children, one shared constructor", P('''
abstract class Item {
    String name;
    int price;
    static int count = 0;

    Item(String name, int price) {
        this.name = name;
        this.price = price;
        count++;
    }

    abstract int tax();

    int total() {
        return price + tax();
    }
}

class Book extends Item {
    Book(String n, int p) {
        super(n, p);
    }

    int tax() {
        return 0;
    }
}

class Gadget extends Item {
    Gadget(String n, int p) {
        super(n, p);
    }

    int tax() {
        return price * 18 / 100;
    }
}

public class Main {
    public static void main(String[] args) {
        Item a = new Book("Java", 400);
        Item b = new Gadget("Mouse", 500);
        System.out.println(a.name + " " + a.total());
        System.out.println(b.name + " " + b.total());
        System.out.println("Items: " + Item.count);
    }
}'''), [("6–10", "The <b>one</b> constructor in the abstract class stores the data and counts every item created, whichever child it is."), ("12", "The only thing that differs between children: how the <b>tax</b> is worked out."), ("21, 31", "Each child passes its data up with <code>super(n, p)</code>: no copy and paste."), ("41–45", "Books are tax free (400); a gadget costs 500 + 18 percent = 590. <code>count</code> reaches 2.")]),
  jpredict("What is the output?", P('''
abstract class P {
    P() {
        System.out.print("P ");
    }
}
class Q extends P {
    Q() {
        System.out.print("Q ");
    }
}
class R extends Q {
    R() {
        System.out.print("R ");
    }
}
public class Main {
    public static void main(String[] args) {
        new R();
    }
}'''), ["P Q R ", "R Q P ", "R ", "Compile error"], 0, "Each constructor starts with an implicit <code>super()</code>, so the chain runs <b>from the top down</b>: abstract P, then Q, then R."),
  jpredict("What is the output?", P('''
abstract class T {
    int v;

    T(int v) {
        this.v = v * 2;
    }
}
class U extends T {
    U(int v) {
        super(v + 1);
        this.v = this.v + 1;
    }
}
public class Main {
    public static void main(String[] args) {
        T t = new U(4);
        System.out.println(t.v);
    }
}'''), ["11", "10", "9", "Compile error"], 0, "<code>super(v + 1)</code> passes 5; the parent stores <code>5 * 2 = 10</code>. Then the child adds 1: <b>11</b>."),
  mistakes([
    ["Child constructor with no <code>super(...)</code> when the abstract parent only has <code>Parent(String name)</code>", "<i>constructor Employee in class Employee cannot be applied to given types</i>", "Write <code>super(name);</code> as the <b>first line</b>"],
    ["<code>super(...)</code> placed after other statements", "<i>call to super must be first statement in constructor</i>", "It must always be the very first line"],
    ["Calling an overridable (abstract) method from the parent's constructor", "The child's fields are <b>not yet set</b>: it sees 0 or null", "Keep constructors simple; do not call methods the child will override"],
    ["Thinking <code>new Employee(...)</code> becomes legal because a constructor exists", "Constructors in an abstract class are called only through <code>super(...)</code>", "Create the <b>child</b> object instead"],
    ["Setting the parent's field again in every child", "Repeated code, easy to forget one", "Put the shared setup in the abstract class constructor and call <code>super</code>"],
  ]),
  ladder([
    ("`abstract class Person` has `String name` and a constructor that stores it. `abstract String role()`. Make `Student` (`Student`) and `Teacher` (`Teacher`). Print `name + \" is a \" + role()` for one of each.", "Constructor plus abstract method",
     ["The children call `super(name)`.", "`role()` returns the text."],
     "abstract class Person {\n    String name;\n\n    Person(String name) {\n        this.name = name;\n    }\n\n    abstract String role();\n}\n\nclass Student extends Person {\n    Student(String n) {\n        super(n);\n    }\n\n    String role() {\n        return \"Student\";\n    }\n}\n\nclass Teacher extends Person {\n    Teacher(String n) {\n        super(n);\n    }\n\n    String role() {\n        return \"Teacher\";\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Person a = new Student(\"Asha\");\n        Person b = new Teacher(\"Ravi\");\n        System.out.println(a.name + \" is a \" + a.role());\n        System.out.println(b.name + \" is a \" + b.role());\n    }\n}", None),
    ("Predict then write: an abstract `Machine` constructor prints `Machine on`; `Printer extends Machine` prints `Printer on` in its constructor. Create one Printer and print `done`. Show the three lines.", "Constructor order",
     ["The abstract parent's constructor runs first.", "No `super()` call needed: Machine has a no-argument constructor."],
     "abstract class Machine {\n    Machine() {\n        System.out.println(\"Machine on\");\n    }\n\n    abstract void work();\n}\n\nclass Printer extends Machine {\n    Printer() {\n        System.out.println(\"Printer on\");\n    }\n\n    void work() {\n        System.out.println(\"Printing\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Machine m = new Printer();\n        System.out.println(\"done\");\n    }\n}", None),
    ("Read `a b`. `abstract class Calc` stores `x` and `y` in a constructor and has `abstract int run()`. `AddCalc` returns the sum, `MulCalc` the product. Print the result of each.", "Two numbers through super",
     ["Both children use `super(x, y)`.", "Use `Calc c1 = new AddCalc(a, b);`."],
     "import java.util.*;\n\nabstract class Calc {\n    int x, y;\n\n    Calc(int x, int y) {\n        this.x = x;\n        this.y = y;\n    }\n\n    abstract int run();\n}\n\nclass AddCalc extends Calc {\n    AddCalc(int x, int y) {\n        super(x, y);\n    }\n\n    int run() {\n        return x + y;\n    }\n}\n\nclass MulCalc extends Calc {\n    MulCalc(int x, int y) {\n        super(x, y);\n    }\n\n    int run() {\n        return x * y;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int a = sc.nextInt(), b = sc.nextInt();\n        Calc c1 = new AddCalc(a, b);\n        Calc c2 = new MulCalc(a, b);\n        System.out.println(c1.run());\n        System.out.println(c2.run());\n    }\n}", "6 7"),
    ("Give `abstract class Ticket` a `static int issued` counter increased in its constructor and an `abstract int fare()`. `Bus` costs 20, `Train` costs 50. Create two buses and one train and print the total fare and `issued`.", "Counter in an abstract constructor",
     ["`issued++;` in the constructor of Ticket.", "A child with no explicit constructor still runs the parent's no-argument constructor."],
     "abstract class Ticket {\n    static int issued = 0;\n\n    Ticket() {\n        issued++;\n    }\n\n    abstract int fare();\n}\n\nclass Bus extends Ticket {\n    int fare() {\n        return 20;\n    }\n}\n\nclass Train extends Ticket {\n    int fare() {\n        return 50;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Ticket[] t = { new Bus(), new Bus(), new Train() };\n        int total = 0;\n        for (Ticket x : t) {\n            total += x.fare();\n        }\n        System.out.println(total + \" \" + Ticket.issued);\n    }\n}", None),
  ]),
  kc("absctor"),
]))

# ------------------------------------------------------------------ 3 template design
S.append(section("template", 4, "Template-style design", "A <b>template-style</b> abstract class writes the <b>whole algorithm</b> once, fixes the <b>order of its steps</b>, and leaves only the steps that <b>change</b> as abstract methods. Children plug in just those steps.", [
  defs([("Template method", "A <b>concrete</b> method in the abstract class that calls a fixed sequence of steps, some of them abstract."),
        ("Hook step", "An abstract (or overridable) method that children fill in: the part that varies."),
        ("final method", "Marking the template method <code>final</code> stops children from changing the order of the steps."),
        ("Inversion of control", "The <b>parent</b> calls the child's code, not the other way round: \"don't call us, we'll call you\"."),
        ("Benefit", "The common code is written <b>once</b>; a new variation needs only the few steps that are different.")]),
  real("making a hot drink", "Tea and coffee follow the same recipe: <b>boil water, brew, pour into a cup, add extras</b>. Boiling and pouring are identical. Only <b>brew</b> (steep tea or filter coffee) and <b>extras</b> (lemon or milk) differ. The recipe is the <b>template</b>; brew and extras are the <b>abstract steps</b>."),
  syntax(P('''
abstract class Drink {
    final void make() {            // the template: fixed order
        boil();
        brew();                    // varies
        pour();
        addExtras();               // varies
    }

    void boil() { ... }            // shared step
    abstract void brew();          // child's step
    void pour() { ... }            // shared step
    abstract void addExtras();     // child's step
}
''')),
  demo("template", "Template-style design: the parent fixes the order, the child fills the open step"),
  jprog("A complete program: a drink-making template", P('''
abstract class Drink {
    final void make() {
        System.out.println("Boil water");
        brew();
        System.out.println("Pour into cup");
        extras();
    }

    abstract void brew();

    abstract void extras();
}

class Tea extends Drink {
    void brew() {
        System.out.println("Steep the tea");
    }

    void extras() {
        System.out.println("Add lemon");
    }
}

class Coffee extends Drink {
    void brew() {
        System.out.println("Filter the coffee");
    }

    void extras() {
        System.out.println("Add milk");
    }
}

public class Main {
    public static void main(String[] args) {
        Drink d = new Tea();
        d.make();
        System.out.println("---");
        d = new Coffee();
        d.make();
    }
}'''), [("2–7", "The <b>template</b>: shared steps are written here; <code>brew()</code> and <code>extras()</code> are calls to the <b>gaps</b>. <code>final</code> locks the order."), ("9–11", "The two <b>abstract</b> steps that vary."), ("14–22", "<code>Tea</code> only writes its two steps; it never repeats <i>boil</i> or <i>pour</i>."), ("37–41", "<code>make()</code> is the same method for both objects, but the <b>middle</b> lines change with the object.")]),
  jprog("A template with a hook and a decision", P('''
abstract class Exam {
    final void conduct() {
        System.out.println("Hand out papers");
        write();
        if (needsViva()) {
            System.out.println("Hold viva");
        }
        System.out.println("Collect papers");
    }

    abstract void write();

    boolean needsViva() {
        return false;
    }
}

class TheoryExam extends Exam {
    void write() {
        System.out.println("Write 3 hours");
    }
}

class LabExam extends Exam {
    void write() {
        System.out.println("Run programs");
    }

    @Override
    boolean needsViva() {
        return true;
    }
}

public class Main {
    public static void main(String[] args) {
        new TheoryExam().conduct();
        System.out.println("---");
        new LabExam().conduct();
    }
}'''), [("2–9", "The template contains a <b>decision</b> that depends on a step the child may change."), ("13–15", "<code>needsViva()</code> is <b>not abstract</b>: it has a <b>default</b> answer (<code>false</code>). Such an optional step is called a <b>hook</b>."), ("18–22", "<code>TheoryExam</code> fills the one required step and keeps the default hook."), ("29–32", "<code>LabExam</code> also <b>overrides</b> the hook, so the viva step appears for it only.")]),
  jpredict("What is the output?", P('''
abstract class Task {
    final void run() {
        System.out.print("S ");
        step();
        System.out.print("E ");
    }

    abstract void step();
}
class A extends Task {
    void step() {
        System.out.print("A ");
    }
}
class B extends Task {
    void step() {
        System.out.print("B1 B2 ");
    }
}
public class Main {
    public static void main(String[] args) {
        new A().run();
        new B().run();
    }
}'''), ["S A E S B1 B2 E ", "A S E B1 B2 S E ", "S E S E ", "Compile error"], 0, "The <b>template</b> <code>run()</code> always prints <code>S</code>, then the child's step, then <code>E</code>. Only the middle changes."),
  jpredict("Will this compile and what is the output?", P('''
abstract class Base {
    final void go() {
        System.out.println("base go");
    }
}
class Kid extends Base {
    void go() {
        System.out.println("kid go");
    }
}
public class Main {
    public static void main(String[] args) {
        new Kid().go();
    }
}'''.replace("    void go() {\n        System.out.println(\"kid go\");", "    void other() {\n        System.out.println(\"kid go\");").replace("new Kid().go();", "new Kid().go();")), ["base go", "kid go", "Compile error", "No output"], 0, "The child wrote a <b>different</b> method (<code>other</code>), so the <code>final go()</code> is simply inherited and runs: <code>base go</code>. (Trying to <b>override</b> a final template method would be a compile error.)"),
  mistakes([
    ["Forgetting <code>final</code> on the template method", "A child can override the whole method and break the guaranteed order", "Mark the template <code>final</code>"],
    ["Making every step abstract", "Children repeat code that could be shared", "Put steps that are <b>always the same</b> in the parent as normal methods"],
    ["Making a step abstract that most children leave as it is", "Every child must write it even when empty", "Give it a <b>default body</b> (a hook) and let only some children override it"],
    ["Calling the steps from <code>main</code> in the right order each time", "Callers can forget a step or reorder them", "Call only the template method: <code>obj.make();</code>"],
    ["Using inheritance when the steps never differ", "No variation means no need for a template", "A plain method is enough"],
  ]),
  ladder([
    ("Write `abstract class Greeter` with a `final void greet()` that prints `Welcome`, then calls `abstract String name()` printed as `Hello <name>`, then prints `Bye`. Make `Student` return `Asha` and `Teacher` return `Ravi`. Greet both.", "Basic template",
     ["The template prints, calls the abstract step, prints again.", "Use `System.out.println(\"Hello \" + name());`."],
     "abstract class Greeter {\n    final void greet() {\n        System.out.println(\"Welcome\");\n        System.out.println(\"Hello \" + name());\n        System.out.println(\"Bye\");\n    }\n\n    abstract String name();\n}\n\nclass Student extends Greeter {\n    String name() {\n        return \"Asha\";\n    }\n}\n\nclass Teacher extends Greeter {\n    String name() {\n        return \"Ravi\";\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        new Student().greet();\n        new Teacher().greet();\n    }\n}", None),
    ("Read `n`. `abstract class Counter` has a `final void run(int n)` that loops `i` from 1 to `n` and calls `abstract void each(int i)` for every value. `Show` prints `i`; `Square` prints `i * i`. Run both for the same `n`.", "Template with a loop",
     ["The loop lives in the parent.", "Each child writes only the body of one iteration."],
     "import java.util.*;\n\nabstract class Counter {\n    final void run(int n) {\n        for (int i = 1; i <= n; i++) {\n            each(i);\n        }\n        System.out.println();\n    }\n\n    abstract void each(int i);\n}\n\nclass Show extends Counter {\n    void each(int i) {\n        System.out.print(i + \" \");\n    }\n}\n\nclass Square extends Counter {\n    void each(int i) {\n        System.out.print(i * i + \" \");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        new Show().run(n);\n        new Square().run(n);\n    }\n}", "5"),
    ("A `Game` template `play()` prints `Start`, calls `abstract void turn()` **twice**, then prints `Over`. `Chess` prints `Move piece`, `Cricket` prints `Bowl`. Play both.", "Repeated step",
     ["Call `turn();` two times in the template.", "The child code runs both times."],
     "abstract class Game {\n    final void play() {\n        System.out.println(\"Start\");\n        turn();\n        turn();\n        System.out.println(\"Over\");\n    }\n\n    abstract void turn();\n}\n\nclass Chess extends Game {\n    void turn() {\n        System.out.println(\"Move piece\");\n    }\n}\n\nclass Cricket extends Game {\n    void turn() {\n        System.out.println(\"Bowl\");\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        new Chess().play();\n        new Cricket().play();\n    }\n}", None),
    ("Read `marks`. `abstract class Result` has `final void show(int m)`: it prints `Marks: m`, then `grade(m)` (abstract, returns a String) and a hook `bonus()` that returns 0 by default. `Normal` grades `A` for 60 or more else `B`. `Sports` does the same and its bonus is 5. `show` prints `Final: m + bonus()`.", "Template with a hook",
     ["`bonus()` is a normal method returning 0; `Sports` overrides it.", "Use `Result r = new Sports();`."],
     "import java.util.*;\n\nabstract class Result {\n    final void show(int m) {\n        System.out.println(\"Marks: \" + m);\n        System.out.println(\"Grade: \" + grade(m));\n        System.out.println(\"Final: \" + (m + bonus()));\n    }\n\n    abstract String grade(int m);\n\n    int bonus() {\n        return 0;\n    }\n}\n\nclass Normal extends Result {\n    String grade(int m) {\n        return m >= 60 ? \"A\" : \"B\";\n    }\n}\n\nclass Sports extends Result {\n    String grade(int m) {\n        return m >= 60 ? \"A\" : \"B\";\n    }\n\n    int bonus() {\n        return 5;\n    }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int m = sc.nextInt();\n        new Normal().show(m);\n        new Sports().show(m);\n    }\n}", "58"),
  ]),
  kc("template"),
]))

HERO = '''<div class="hero rv">
  <div class="tag">Day 13 · Forenoon · 9:00 AM – 12:15 PM · OOP in Java</div>
  <h1>Abstraction: <span class="g">abstract classes, constructors &amp; templates</span></h1>
  <p>An <b>abstract class</b> is a half-finished parent: it keeps the code every child shares and leaves <b>gaps</b> (abstract methods) for the children to fill. You learn <b>abstract classes and methods</b>, the <b>constructors</b> that still run inside them, and the <b>template-style</b> design that fixes an algorithm's order and lets each child supply just the steps that differ. Every program here has been run on real Java.</p>
  <div class="chips"><span class="chip">abstract class</span><span class="chip">abstract method</span><span class="chip">concrete method</span><span class="chip">no new on abstract</span><span class="chip">super(...)</span><span class="chip">template method</span><span class="chip">final</span><span class="chip">hook</span></div>
</div>
'''
MAIN = HERO + "\n".join(S)
TOC = [("plan", "Learning planner"), ("abstract", "Abstract classes and methods"), ("absctor", "Constructors in abstract classes"), ("template", "Template-style design")]
